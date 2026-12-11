/**
 * Modelo de integridade da instancia derivada (R4.2, Fase I — I.1/I.2/I.3/I.4).
 *
 * O problema (secao 13 da missao): o projeto nativo homologado pela R4.1 tem conteudo fixo
 * e por isso coube numa allowlist escrita a mao. Uma composicao parametrizada gera um
 * projeto nativo diferente para cada campanha; o hash final nao pode ser previsto nem
 * pre-listado. As seis saidas faceis que a missao veta — remover o controle de hash,
 * aceitar qualquer projeto, adicionar hash desconhecido a allowlist global, desativar
 * guardrail, ignorar procedencia ou afrouxar teste — nao sao implementadas aqui.
 *
 * A saida e mudar a pergunta: de "este hash esta na lista?" para "este conteudo e
 * derivavel de um template registrado, com parametros validados e midias conferidas?". O
 * registro de templates (`platform/registry/preset-templates.json`) e **descritivo**: prova
 * de onde o conteudo veio, nao concessao de autoridade para renderizar. A autorizao do
 * projeto nativo continua sendo do tenant (`tenants/<tenant>/guardrails.json`), que esta
 * camada so recebe por parametro e nunca escreve; sem a politica fornecida, o resultado sai
 * em `unverified`, nunca como sucesso silencioso.
 *
 * I.1 — quatro camadas distintas: template confiavel (arvore versionada), parametros
 *       validados (variaveis canonicas), instancia derivada (projeto materializado) e
 *       manifesto (o registro que amarra as tres).
 * I.2 — o manifesto registra: id e versao da preset, hash da definicao, hash do template,
 *       hash dos parametros canonicos, hash das midias, identidade do tenant, hash da
 *       composicao gerada, versao do motor, versao do instanciador e identificador do
 *       trabalho.
 * I.3 — dois digests por arvore: `rawSha256` (bytes do disco, formula identica a
 *       `tools/video_studio.py:923`, que e o que a fila confere contra deriva) e
 *       `contentSha256` (texto com CRLF reduzido a LF, estacao-independente). Metadado
 *       volatil fica fora do calculo de integridade: `integrityDigest` exclui o bloco de
 *       trabalho, `documentSha256` cobre o documento inteiro.
 * I.4 — bloqueio seguro: template fora do registro, motor divergente, tenant divergente,
 *       midia alterada, deriva de hash ou campo volatil infiltrado na projecao de
 *       integridade reprovam com codigo proprio. Nao existe nesta camada funcao que
 *       acrescente hash a arquivo algum.
 */
import { createHash } from 'node:crypto'
import { existsSync, lstatSync, readdirSync, readFileSync, realpathSync } from 'node:fs'
import path from 'node:path'

import {
    PRESET_ID_PATTERN,
    PRESET_PINNED_ENGINE_VERSION,
    PRESET_RENDERER,
    PRESET_VERSION_PATTERN,
    type PresetDefinition,
    type PresetInstance,
    type PresetMediaType,
    type PresetValue,
} from './preset-contract.js'

/** Versao unica do manifesto e do registro suportada nesta fatia (I.2). */
export const PRESET_INTEGRITY_SCHEMA_VERSION = 1
export const PRESET_MANIFEST_KIND = 'preset-instance-manifest'
export const PRESET_REGISTRY_KIND = 'preset-template-registry'

/** Identidade do produtor do manifesto: sem ela o hash nao e reproduzivel em outra estacao. */
export const PRESET_INSTANCIATOR_ID = 'preset-integrity'
export const PRESET_INSTANCIATOR_VERSION = '1.0.0'

/** Mesma exclusao de `native_project_inventory`: o diretorio de trabalho do motor nao e projeto. */
export const NATIVE_EXCLUDED_DIRECTORY = '.hyperframes'

/**
 * Extensoes de texto normalizadas no `contentSha256`. O conjunto espelha `TEXT_FILE` de
 * `renderers/hyperframes/adapter/native-project.mjs:204`, que e a formula do hash que o
 * adaptador confronta com a allowlist do tenant (`validateNativeProjectHash`, consumida em
 * `adapter/hf_adapter.mjs:359`): divergir daqui e a allowlist deixar de significar a mesma
 * coisa. Aplicar CRLF->LF somente nessas extensoes reproduz, a partir de um checkout Windows
 * com `core.autocrlf=true`, os hashes registrados para os projetos sem pin de linha (tabela
 * em `docs/planejamento/R42-FASE-I.md`). Binario (.png, .jpg, .woff2, .mp4) e JS vendorizado
 * ficam fora porque a regra `-text` da R4.1 trata esses bytes como significativos; `.srt`
 * tambem fica fora, porque o adaptador nao o normaliza e a legenda VIDEO CLEAN vive fora do
 * projeto nativo.
 */
export const NATIVE_TEXT_EXTENSIONS = ['.htm', '.html', '.css', '.json', '.txt', '.md', '.svg', '.xml', '.webmanifest'] as const

/** Codigo estavel de cada falha do modelo de integridade. */
export type PresetIntegrityFailureCode =
    | 'PRESET_INTEGRITY_INPUT_INVALID'
    | 'PRESET_INTEGRITY_SCHEMA_VERSION_UNSUPPORTED'
    | 'PRESET_INTEGRITY_KIND_INVALID'
    | 'PRESET_INTEGRITY_UNKNOWN_FIELD'
    | 'PRESET_INTEGRITY_DIRECTORY_INVALID'
    | 'PRESET_INTEGRITY_SYMLINK_FORBIDDEN'
    | 'PRESET_INTEGRITY_INDEX_MISSING'
    | 'PRESET_INTEGRITY_PARAMS_MISMATCH'
    | 'PRESET_INTEGRITY_MEDIA_SET_MISMATCH'
    | 'PRESET_INTEGRITY_MEDIA_MISMATCH'
    | 'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED'
    | 'PRESET_INTEGRITY_TEMPLATE_DRIFT'
    | 'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED'
    | 'PRESET_INTEGRITY_TENANT_MISMATCH'
    | 'PRESET_INTEGRITY_ENGINE_MISMATCH'
    | 'PRESET_INTEGRITY_DERIVED_MISMATCH'
    | 'PRESET_INTEGRITY_VOLATILE_FIELD'
    | 'PRESET_INTEGRITY_DIGEST_MISMATCH'

/** O que a conferencia nao conseguiu provar nesta execucao — declarado, nunca omitido. */
export type PresetIntegrityUnverifiedCode =
    | 'PRESET_DERIVED_COMPOSITION_NOT_MATERIALIZED'
    | 'PRESET_TENANT_ALLOWLIST_NOT_CHECKED'
    | 'PRESET_MEDIA_BYTES_NOT_REHASHED'
    | 'PRESET_PARAMS_NOT_RECOMPUTED'
    | 'PRESET_TEMPLATE_TREE_NOT_REHASHED'

/** Dois digests por arvore: bytes reais do disco e conteudo estavel entre estacoes. */
export type NativeDigestMode = 'raw' | 'content'

export interface NativeProjectFileDigest {
    readonly path: string
    readonly bytes: number
    readonly rawSha256: string
    readonly contentSha256: string
}

export interface NativeProjectInventory {
    readonly rawSha256: string
    readonly contentSha256: string
    readonly totalBytes: number
    readonly files: readonly NativeProjectFileDigest[]
}

export type PresetIntegrityResult<T> =
    | { readonly ok: true; readonly value: T }
    | {
        readonly ok: false
        readonly failureCode: PresetIntegrityFailureCode
        readonly subject: string | null
        readonly message: string
    }

function fail<T>(
    failureCode: PresetIntegrityFailureCode,
    subject: string | null,
    message: string,
): PresetIntegrityResult<T> {
    return { ok: false, failureCode, subject, message }
}

export function sha256Hex(input: string | Uint8Array): string {
    return createHash('sha256').update(input).digest('hex')
}

/* --------------------------------------------------------------- I.3: ordem de campos */

/**
 * Serializacao canonica: chaves de objeto em ordem lexicografica em qualquer profundidade,
 * arrays na ordem original, sem espacos de formatacao. A ordem dos campos no arquivo-fonte
 * nao pode mudar o hash. Recusa o que nao tem representacao JSON estavel (undefined, NaN,
 * Infinity, BigInt, funcao, simbolo, relogio, referencia circular) em vez de deixar o
 * `JSON.stringify` descartar chave em silencio.
 */
export function canonicalJsonText(value: unknown): string {
    return emit(value, new WeakSet<object>())
}

function emit(value: unknown, seen: WeakSet<object>): string {
    if (value === null) return 'null'
    const kind = typeof value
    if (kind === 'string') return JSON.stringify(value as string)
    if (kind === 'boolean') return value ? 'true' : 'false'
    if (kind === 'number') {
        if (!Number.isFinite(value as number)) throw new TypeError('numero nao finito nao tem forma canonica')
        return JSON.stringify(value as number)
    }
    if (kind === 'bigint' || kind === 'function' || kind === 'symbol' || kind === 'undefined') {
        throw new TypeError(`tipo ${kind} nao tem forma canonica`)
    }
    const object = value as object
    if (seen.has(object)) throw new TypeError('referencia circular recusada')
    seen.add(object)
    try {
        if (Array.isArray(object)) return `[${object.map((item) => emit(item, seen)).join(',')}]`
        if (object instanceof Date) throw new TypeError('relogio nao entra no conteudo canonico')
        if (object instanceof Map || object instanceof Set) throw new TypeError('colecao nativa nao tem forma canonica')
        const record = object as Record<string, unknown>
        const parts: string[] = []
        for (const key of Object.keys(record).sort()) {
            const member = record[key]
            if (member === undefined) throw new TypeError(`chave ${key} com valor ausente`)
            parts.push(`${JSON.stringify(key)}:${emit(member, seen)}`)
        }
        return `{${parts.join(',')}}`
    } finally {
        seen.delete(object)
    }
}

/** Hash dos parametros canonicos: o objeto `{id: valor}` do motor em ordem estavel. */
export function paramsCanonicalSha256(variables: Readonly<Record<string, PresetValue>>): string {
    return sha256Hex(canonicalJsonText(variables))
}

/* ------------------------------------------------------------ I.3: LF, CRLF e estacoes */

function isTextExtension(relativePath: string): boolean {
    const base = relativePath.slice(relativePath.lastIndexOf('/') + 1)
    const dot = base.lastIndexOf('.')
    if (dot <= 0) return false
    return (NATIVE_TEXT_EXTENSIONS as readonly string[]).includes(base.slice(dot).toLowerCase())
}

/**
 * Remove o CR de toda dupla CRLF; CR sozinho e preservado, porque so a dupla e ruido de
 * checkout. Mesma transformacao do probe que reproduziu os hashes registrados (Fase I).
 */
export function normalizeLineEndings(bytes: Uint8Array): Buffer {
    const input = Buffer.isBuffer(bytes) ? bytes : Buffer.from(bytes.buffer, bytes.byteOffset, bytes.byteLength)
    if (!input.includes(0x0d)) return Buffer.from(input)
    const out = Buffer.allocUnsafe(input.length)
    let written = 0
    let index = 0
    while (index < input.length) {
        const code = input.readUInt8(index)
        index += 1
        if (code === 0x0d && index < input.length && input.readUInt8(index) === 0x0a) continue
        out.writeUInt8(code, written)
        written += 1
    }
    return out.subarray(0, written)
}

/**
 * Digest de uma arvore ja lida na memoria, na formula do gate de producao
 * (`tools/video_studio.py:923`): arquivos ordenados por caminho relativo com barra e
 * `caminho\0 bytes\0` alimentados ao SHA-256. Em `mode: 'content'` o texto e normalizado
 * antes, o que iguala o digest entre checkout com LF, checkout com CRLF e estacoes
 * diferentes.
 */
export function nativeProjectDigest(
    entries: readonly { readonly path: string; readonly bytes: Uint8Array }[],
    mode: NativeDigestMode,
): string {
    const sorted = [...entries].sort((left, right) => (left.path < right.path ? -1 : left.path > right.path ? 1 : 0))
    const hash = createHash('sha256')
    for (const entry of sorted) {
        hash.update(entry.path, 'utf8')
        hash.update(Buffer.from([0]))
        const raw = Buffer.isBuffer(entry.bytes) ? entry.bytes : Buffer.from(entry.bytes.buffer, entry.bytes.byteOffset, entry.bytes.byteLength)
        hash.update(mode === 'content' && isTextExtension(entry.path) ? normalizeLineEndings(raw) : raw)
        hash.update(Buffer.from([0]))
    }
    return hash.digest('hex')
}

/** `realpathSync.native` resolve symlink, junction e reparse point no Windows. */
function physicalPath(target: string): string {
    return typeof realpathSync.native === 'function' ? realpathSync.native(target) : realpathSync(target)
}

/** Contencao por componentes de caminho, sem prefixo textual frouxo. */
function isContained(rootReal: string, targetReal: string): boolean {
    const relative = path.relative(rootReal, targetReal)
    return relative === '' || (relative !== '..' && !relative.startsWith('..' + path.sep) && !path.isAbsolute(relative))
}

/**
 * Inventario fisico de um projeto nativo com as mesmas recusas do gate: symlink ou
 * junction em qualquer componente reprova, o diretorio de trabalho do motor fica de fora,
 * `index.html` e obrigatorio e todo caminho sai com barra e em ordem. Leitura unica: nada
 * aqui cria, move ou apaga arquivo.
 */
export function hashNativeProjectDirectory(absoluteDir: string): PresetIntegrityResult<NativeProjectInventory> {
    if (typeof absoluteDir !== 'string' || absoluteDir.trim() === '' || !path.isAbsolute(absoluteDir)) {
        return fail('PRESET_INTEGRITY_DIRECTORY_INVALID', null, 'O projeto nativo precisa de um caminho absoluto.')
    }
    const root = path.resolve(absoluteDir)
    if (!existsSync(root)) return fail('PRESET_INTEGRITY_DIRECTORY_INVALID', root, `Projeto nativo ausente: ${root}`)
    if (!lstatSync(root).isDirectory()) return fail('PRESET_INTEGRITY_DIRECTORY_INVALID', root, 'O caminho indicado nao e diretorio.')
    const rootReal = physicalPath(root)

    const collected: { path: string; bytes: Buffer }[] = []
    const walk = (directory: string, prefix: string): boolean => {
        const entries = readdirSync(directory, { withFileTypes: true })
            .slice()
            .sort((left, right) => (left.name < right.name ? -1 : left.name > right.name ? 1 : 0))
        for (const entry of entries) {
            const abs = path.join(directory, entry.name)
            const relative = prefix ? `${prefix}/${entry.name}` : entry.name
            const stats = lstatSync(abs)
            if (stats.isSymbolicLink() || !isContained(rootReal, physicalPath(abs))) return false
            if (stats.isDirectory()) {
                if (entry.name === NATIVE_EXCLUDED_DIRECTORY) continue
                if (!walk(abs, relative)) return false
                continue
            }
            if (!stats.isFile()) return false
            collected.push({ path: relative, bytes: readFileSync(abs) })
        }
        return true
    }
    if (!walk(root, '')) {
        return fail('PRESET_INTEGRITY_SYMLINK_FORBIDDEN', root, 'O projeto nativo contem symlink, junction ou entrada que nao e arquivo comum.')
    }
    if (!collected.some((item) => item.path === 'index.html')) {
        return fail('PRESET_INTEGRITY_INDEX_MISSING', root, `Projeto nativo sem index.html: ${root}`)
    }

    const ordered = [...collected].sort((left, right) => (left.path < right.path ? -1 : left.path > right.path ? 1 : 0))
    const files: NativeProjectFileDigest[] = []
    let totalBytes = 0
    for (const item of ordered) {
        const rawSha256 = sha256Hex(item.bytes)
        const contentSha256 = isTextExtension(item.path) ? sha256Hex(normalizeLineEndings(item.bytes)) : rawSha256
        files.push({ path: item.path, bytes: item.bytes.length, rawSha256, contentSha256 })
        totalBytes += item.bytes.length
    }
    return {
        ok: true,
        value: {
            rawSha256: nativeProjectDigest(collected, 'raw'),
            contentSha256: nativeProjectDigest(collected, 'content'),
            totalBytes,
            files,
        },
    }
}

/* -------------------------------------------------------------------- I.2: o manifesto */

/** Campos do bloco de trabalho: volateis, fora do `integrityDigest` (I.3). */
export const PRESET_MANIFEST_VOLATILE_FIELDS = ['jobId', 'generatedAt'] as const

/** Campos de topo do manifesto; qualquer outro campo e recusado (sem cheque em branco). */
export const PRESET_MANIFEST_FIELDS = [
    'schemaVersion',
    'kind',
    'instanciator',
    'preset',
    'template',
    'instance',
    'paramsSha256',
    'media',
    'mediaSetSha256',
    'derivedComposition',
    'work',
    'integrityDigest',
    'documentSha256',
] as const

export interface PresetInstanceMediaDigest {
    readonly slotId: string
    readonly type: PresetMediaType
    readonly path: string
    readonly origin: string
    readonly bytes: number
    readonly sha256: string
}

export interface PresetInstanceManifest {
    readonly schemaVersion: 1
    readonly kind: typeof PRESET_MANIFEST_KIND
    readonly instanciator: { readonly id: string; readonly version: string }
    readonly preset: { readonly id: string; readonly version: string; readonly definitionSha256: string }
    readonly template: {
        readonly tenant: string
        readonly project: string
        readonly engine: string
        readonly engineVersion: string
        readonly rawSha256: string
        readonly contentSha256: string
        readonly files: number
        readonly totalBytes: number
    }
    readonly instance: {
        readonly id: string
        readonly campaignId: string
        readonly tenant: string
        readonly profileIds: readonly string[]
    }
    readonly paramsSha256: string
    readonly media: readonly PresetInstanceMediaDigest[]
    readonly mediaSetSha256: string
    readonly derivedComposition: { readonly rawSha256: string; readonly contentSha256: string; readonly files: number } | null
    readonly work: { readonly jobId: string; readonly generatedAt: string }
    readonly integrityDigest: string
    readonly documentSha256: string
}

/** Corpo do manifesto sem os dois digests: unica fonte do hash do documento. */
type ManifestWithoutDigests = Omit<PresetInstanceManifest, 'integrityDigest' | 'documentSha256'>

export interface BuildPresetInstanceManifestInput {
    readonly definition: PresetDefinition
    readonly instance: PresetInstance
    readonly variables: Readonly<Record<string, PresetValue>>
    readonly templateInventory: NativeProjectInventory
    readonly media: readonly PresetInstanceMediaDigest[]
    readonly jobId: string
    readonly generatedAt: string
    /** Caminho relativo do template; precisa coincidir com o projeto declarado na definicao. */
    readonly templateProject?: string
    /** Definicao como texto canônico, quando o chamador ja a tem em disco. */
    readonly definitionCanonical?: string
    readonly derivedInventory?: NativeProjectInventory | null
    readonly engineVersion?: string
}

function sortedMedia(media: readonly PresetInstanceMediaDigest[]): PresetInstanceMediaDigest[] {
    return media
        .slice()
        .sort((left, right) => (left.slotId < right.slotId ? -1 : left.slotId > right.slotId ? 1 : 0))
        .map((item) => ({
            slotId: item.slotId,
            type: item.type,
            path: item.path,
            origin: item.origin,
            bytes: item.bytes,
            sha256: item.sha256,
        }))
}

/** Agregado das midias em ordem de slot: troca de midia entre slots muda o hash. */
export function mediaSetCanonicalSha256(media: readonly PresetInstanceMediaDigest[]): string {
    return sha256Hex(canonicalJsonText(sortedMedia(media)))
}

/**
 * Monta o manifesto da instancia derivada. Recusa instancia de outra preset, tenant
 * divergente entre definicao e instancia, template que nao o declarado, midia em slot nao
 * declarado ou tipo recusado e slot declarado sem midia: o registro so nasce com as
 * camadas de I.1 ja batendo.
 */
export function buildPresetInstanceManifest(
    input: BuildPresetInstanceManifestInput,
): PresetIntegrityResult<PresetInstanceManifest> {
    const { definition, instance, variables, templateInventory, media } = input
    if (typeof input.jobId !== 'string' || input.jobId.trim() === '') {
        return fail('PRESET_INTEGRITY_INPUT_INVALID', 'jobId', 'O manifesto precisa do identificador do trabalho.')
    }
    if (typeof input.generatedAt !== 'string' || Number.isNaN(Date.parse(input.generatedAt))) {
        return fail('PRESET_INTEGRITY_INPUT_INVALID', 'generatedAt', 'A marca de tempo precisa ser data legivel (ISO 8601).')
    }
    if (instance.presetId !== definition.id || instance.presetVersion !== definition.version) {
        return fail('PRESET_INTEGRITY_INPUT_INVALID', instance.id, 'A instancia apunta para outra preset ou outra versao da definicao.')
    }
    if (instance.tenant !== definition.composition.tenant) {
        return fail('PRESET_INTEGRITY_TENANT_MISMATCH', instance.tenant, `Instancia no tenant ${instance.tenant}, a definicao declara ${definition.composition.tenant}.`)
    }
    const templateProject = input.templateProject ?? definition.composition.project
    if (templateProject !== definition.composition.project) {
        return fail('PRESET_INTEGRITY_INPUT_INVALID', templateProject, `Template difere do projeto declarado na definicao (${definition.composition.project}).`)
    }
    if (!templateInventory.files.some((file) => file.path === 'index.html')) {
        return fail('PRESET_INTEGRITY_INDEX_MISSING', templateProject, 'O inventario do template nao contem index.html.')
    }

    const declaredSlots = new Map(definition.mediaSlots.map((slot) => [slot.id, slot]))
    for (const item of media) {
        const slot = declaredSlots.get(item.slotId)
        if (slot === undefined) return fail('PRESET_INTEGRITY_INPUT_INVALID', item.slotId, 'Midia vinculada a slot nao declarado na definicao.')
        if (!slot.acceptedTypes.includes(item.type)) return fail('PRESET_INTEGRITY_INPUT_INVALID', item.slotId, `Tipo ${item.type} nao aceito pelo slot ${item.slotId}.`)
        if (!HEX64_PATTERN.test(item.sha256)) return fail('PRESET_INTEGRITY_INPUT_INVALID', item.slotId, 'Hash de midia precisa ser sha256 hex minusculo.')
        if (!Number.isInteger(item.bytes) || item.bytes < 0) return fail('PRESET_INTEGRITY_INPUT_INVALID', item.slotId, 'Tamanho de midia precisa ser inteiro nao negativo.')
    }
    const boundSlots = new Set(media.map((item) => item.slotId))
    for (const slotId of declaredSlots.keys()) {
        if (!boundSlots.has(slotId)) return fail('PRESET_INTEGRITY_INPUT_INVALID', slotId, 'Todo slot declarado precisa de midia conferida antes do manifesto.')
    }

    const body: ManifestWithoutDigests = {
        schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION,
        kind: PRESET_MANIFEST_KIND,
        instanciator: { id: PRESET_INSTANCIATOR_ID, version: PRESET_INSTANCIATOR_VERSION },
        preset: {
            id: definition.id,
            version: definition.version,
            definitionSha256: sha256Hex(input.definitionCanonical ?? canonicalJsonText(definition)),
        },
        template: {
            tenant: definition.composition.tenant,
            project: templateProject,
            engine: PRESET_RENDERER,
            engineVersion: input.engineVersion ?? PRESET_PINNED_ENGINE_VERSION,
            rawSha256: templateInventory.rawSha256,
            contentSha256: templateInventory.contentSha256,
            files: templateInventory.files.length,
            totalBytes: templateInventory.totalBytes,
        },
        instance: {
            id: instance.id,
            campaignId: instance.campaignId,
            tenant: instance.tenant,
            profileIds: [...instance.profileIds].sort(),
        },
        paramsSha256: paramsCanonicalSha256(variables),
        media: sortedMedia(media),
        mediaSetSha256: mediaSetCanonicalSha256(media),
        derivedComposition: input.derivedInventory
            ? {
                rawSha256: input.derivedInventory.rawSha256,
                contentSha256: input.derivedInventory.contentSha256,
                files: input.derivedInventory.files.length,
            }
            : null,
        work: { jobId: input.jobId, generatedAt: input.generatedAt },
    }
    const integrityDigest = sha256Hex(integrityTextOf(body))
    const documentSha256 = sha256Hex(canonicalJsonText({ ...body, integrityDigest }))
    return { ok: true, value: { ...body, integrityDigest, documentSha256 } as PresetInstanceManifest }
}

/** Texto canonico da projecao de integridade (corpo sem bloco de trabalho e sem digests). */
function integrityTextOf(body: ManifestWithoutDigests): string {
    const { work: _work, ...rest } = body
    return canonicalJsonText(rest)
}

/* ---------------------------------------------------------------- I.1/I.4: o registro */

const HEX64_PATTERN = /^[0-9a-f]{64}$/
const KEBAB_PATTERN = /^[a-z0-9]+(-[a-z0-9]+)*$/

export interface PresetTemplateRegistryEntry {
    readonly presetId: string
    readonly presetVersion: string
    readonly tenant: string
    readonly project: string
    readonly engineVersion: string
    readonly contentSha256: string
    /** Presente so quando `.gitattributes` fixa os bytes: entao raw coincide com content. */
    readonly rawSha256: string | null
    readonly files: number
    readonly registeredIn: string
    readonly evidence: string
}

export interface PresetTemplateRegistry {
    readonly schemaVersion: 1
    readonly kind: typeof PRESET_REGISTRY_KIND
    readonly entries: readonly PresetTemplateRegistryEntry[]
}

export const PRESET_REGISTRY_ENTRY_FIELDS = [
    'presetId',
    'presetVersion',
    'tenant',
    'project',
    'engineVersion',
    'contentSha256',
    'rawSha256',
    'files',
    'registeredIn',
    'evidence',
] as const

/**
 * Le o registro de templates com regra fechada: campo desconhecido, hash fora da forma, id
 * fora do namespace do contrato, projeto fora do diretorio do tenant, entrada duplicada ou
 * sem prova reprovam. Registro malformado nunca vira "sem restricao", e nao existe aqui
 * funcao que escreva no arquivo — entrada nova e edicao revisada pelo titular.
 */
export function parsePresetTemplateRegistry(raw: unknown): PresetIntegrityResult<PresetTemplateRegistry> {
    if (raw === null || typeof raw !== 'object' || Array.isArray(raw)) {
        return fail('PRESET_INTEGRITY_INPUT_INVALID', null, 'O registro de templates precisa ser um objeto JSON.')
    }
    const record = raw as Record<string, unknown>
    if (record.schemaVersion !== PRESET_INTEGRITY_SCHEMA_VERSION) {
        return fail('PRESET_INTEGRITY_SCHEMA_VERSION_UNSUPPORTED', 'schemaVersion', `Registro com schemaVersion ${String(record.schemaVersion)}; suportado ${PRESET_INTEGRITY_SCHEMA_VERSION}.`)
    }
    if (record.kind !== PRESET_REGISTRY_KIND) {
        return fail('PRESET_INTEGRITY_KIND_INVALID', 'kind', `kind esperado ${PRESET_REGISTRY_KIND}.`)
    }
    const allowedTop = new Set(['schemaVersion', 'kind', 'entries'])
    for (const key of Object.keys(record)) {
        if (!allowedTop.has(key)) return fail('PRESET_INTEGRITY_UNKNOWN_FIELD', key, `Campo desconhecido no registro: ${key}.`)
    }
    if (!Array.isArray(record.entries)) return fail('PRESET_INTEGRITY_INPUT_INVALID', 'entries', 'entries precisa ser uma lista.')

    const entries: PresetTemplateRegistryEntry[] = []
    const seenContent = new Set<string>()
    const allowedEntry = new Set<string>(PRESET_REGISTRY_ENTRY_FIELDS)
    for (const item of record.entries as unknown[]) {
        if (item === null || typeof item !== 'object' || Array.isArray(item)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', null, 'Cada entrada do registro precisa ser um objeto.')
        }
        const entry = item as Record<string, unknown>
        for (const key of Object.keys(entry)) {
            if (!allowedEntry.has(key)) return fail('PRESET_INTEGRITY_UNKNOWN_FIELD', key, `Campo desconhecido na entrada do registro: ${key}.`)
        }
        const { presetId, presetVersion, tenant, project, engineVersion, contentSha256, rawSha256, files, registeredIn, evidence } = entry
        if (typeof presetId !== 'string' || !PRESET_ID_PATTERN.test(presetId)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', String(presetId ?? ''), 'presetId precisa seguir o namespace do contrato de presets.')
        }
        if (typeof presetVersion !== 'string' || !PRESET_VERSION_PATTERN.test(presetVersion)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#version`, 'presetVersion precisa ser MAJOR.MINOR.PATCH.')
        }
        if (typeof tenant !== 'string' || !KEBAB_PATTERN.test(tenant)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#tenant`, 'tenant precisa ser kebab-case.')
        }
        const parts = typeof project === 'string' ? project.split('/') : []
        if (typeof project !== 'string' || project.startsWith('/') || parts.includes('..') || parts.length < 3 || parts[0] !== 'renderers' || !parts.includes(tenant)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#project`, 'project precisa ser caminho relativo sob renderers/ e dentro do diretorio do tenant.')
        }
        if (typeof engineVersion !== 'string' || engineVersion.trim() === '') {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#engineVersion`, 'engineVersion e obrigatoria no registro.')
        }
        if (typeof contentSha256 !== 'string' || !HEX64_PATTERN.test(contentSha256)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#contentSha256`, 'contentSha256 precisa ser sha256 hex de 64 digitos minusculos.')
        }
        if (!(rawSha256 === null || rawSha256 === undefined || (typeof rawSha256 === 'string' && HEX64_PATTERN.test(rawSha256)))) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#rawSha256`, 'rawSha256 ou e null ou e sha256 hex minusculo.')
        }
        if (typeof rawSha256 === 'string' && rawSha256 !== contentSha256) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#rawSha256`, 'rawSha256 so e registrada quando coincide com o conteudo (projeto com pin de linha).')
        }
        if (typeof files !== 'number' || !Number.isInteger(files) || files < 1) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#files`, 'files precisa ser inteiro positivo.')
        }
        if (typeof registeredIn !== 'string' || !/^[0-9a-f]{7,40}$/.test(registeredIn)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#registeredIn`, 'registeredIn precisa ser um commit curto do repositorio.')
        }
        if (typeof evidence !== 'string' || evidence.trim().length < 8) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#evidence`, 'evidence precisa dizer onde a prova da entrada foi registrada.')
        }
        if (seenContent.has(contentSha256)) {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `${presetId}#contentSha256`, 'Dois templates registrados com o mesmo conteudo: ambiguidade de procedencia.')
        }
        seenContent.add(contentSha256)
        entries.push({
            presetId,
            presetVersion,
            tenant,
            project,
            engineVersion,
            contentSha256,
            rawSha256: typeof rawSha256 === 'string' ? rawSha256 : null,
            files,
            registeredIn,
            evidence,
        })
    }
    return { ok: true, value: { schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION, kind: PRESET_REGISTRY_KIND, entries } }
}

/* --------------------------------------------------------- I.4: conferencia com bloqueio */

export interface PresetTenantNativePolicy {
    /** `nativeProjectScope` lido de `tenants/<tenant>/guardrails.json`. */
    readonly scope: string
    /** `nativeProjectSha256Allowlist` lida do mesmo arquivo, sempre sem alteracao. */
    readonly allowlist: readonly string[]
}

export interface VerifyPresetInstanceManifestContext {
    readonly registry: PresetTemplateRegistry
    /** Motor esperado: `PRESET_PINNED_ENGINE_VERSION` em producao. */
    readonly engineVersion?: string
    /** Politica do tenant; ausente => `unverified`, porque a conferencia nao e presumida. */
    readonly tenantPolicy?: PresetTenantNativePolicy
    /** Re-hash da arvore do template nesta estacao, quando o chamador leu o disco. */
    readonly templateInventory?: NativeProjectInventory
    /** Variaveis reais, para recomputar `paramsSha256` em vez de confiar no documento. */
    readonly variables?: Readonly<Record<string, PresetValue>>
    /** Re-hash das midias na raiz de staging: `slotId -> sha256`. */
    readonly mediaSha256BySlot?: Readonly<Record<string, string>>
    /** Re-hash da composicao materializada, quando ela ja existe. */
    readonly derivedInventory?: NativeProjectInventory
}

export interface PresetInstanceVerifyReport {
    readonly checked: readonly string[]
    readonly unverified: readonly PresetIntegrityUnverifiedCode[]
    /** `allowlisted` so quando a politica do tenant foi fornecida e cobre o template. */
    readonly templateAuthorization: 'allowlisted' | 'not-allowlisted' | 'not-checked'
}

/**
 * Confere um manifesto contra o registro de templates e contra o que o chamador reler em
 * disco. Ordem fixa de verificacoes (digest, registro, motor, tenant, parametros, midias,
 * template, deriva, allowlist) para que duas execucoes com os mesmos problemas apontem o
 * mesmo codigo. Nenhum caminho desta funcao escreve: aprovado e registrado e decisao do
 * titular, e a allowlist do tenant continua a unica fonte de autoridade do projeto.
 */
export function verifyPresetInstanceManifest(
    manifest: PresetInstanceManifest,
    context: VerifyPresetInstanceManifestContext,
): PresetIntegrityResult<PresetInstanceVerifyReport> {
    const allowed = new Set<string>(PRESET_MANIFEST_FIELDS)
    for (const key of Object.keys(manifest)) {
        if (!allowed.has(key)) return fail('PRESET_INTEGRITY_UNKNOWN_FIELD', key, `Campo desconhecido no manifesto: ${key}.`)
    }
    if (manifest.schemaVersion !== PRESET_INTEGRITY_SCHEMA_VERSION) {
        return fail('PRESET_INTEGRITY_SCHEMA_VERSION_UNSUPPORTED', 'schemaVersion', `Manifesto com schemaVersion ${String(manifest.schemaVersion)}; suportado ${PRESET_INTEGRITY_SCHEMA_VERSION}.`)
    }
    if (manifest.kind !== PRESET_MANIFEST_KIND) {
        return fail('PRESET_INTEGRITY_KIND_INVALID', 'kind', `kind esperado ${PRESET_MANIFEST_KIND}.`)
    }
    const workKeys = Object.keys(manifest.work).sort()
    const volatileKeys = [...PRESET_MANIFEST_VOLATILE_FIELDS].sort()
    if (workKeys.length !== volatileKeys.length || workKeys.some((key, index) => key !== volatileKeys[index])) {
        return fail('PRESET_INTEGRITY_UNKNOWN_FIELD', 'work', `Bloco de trabalho aceita somente ${volatileKeys.join(', ')}.`)
    }
    for (const key of PRESET_MANIFEST_VOLATILE_FIELDS) {
        if (typeof manifest.work[key] !== 'string' || manifest.work[key].trim() === '') {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', `work.${key}`, `Campo volatil ${key} precisa ser texto nao vazio.`)
        }
    }

    const { integrityDigest: _i, documentSha256: _d, ...body } = manifest
    const integrityText = integrityTextOf(body)
    for (const key of PRESET_MANIFEST_VOLATILE_FIELDS) {
        if (integrityText.includes(`"${key}"`)) {
            return fail('PRESET_INTEGRITY_VOLATILE_FIELD', key, `Metadado volatil ${key} infiltrado na projecao de integridade.`)
        }
    }

    const checked: string[] = ['integrityDigest']
    const unverified: PresetIntegrityUnverifiedCode[] = []
    if (sha256Hex(integrityText) !== manifest.integrityDigest) {
        return fail('PRESET_INTEGRITY_DIGEST_MISMATCH', 'integrityDigest', 'O digest de integridade nao bate com o conteudo do manifesto.')
    }
    if (sha256Hex(canonicalJsonText({ ...body, integrityDigest: manifest.integrityDigest })) !== manifest.documentSha256) {
        return fail('PRESET_INTEGRITY_DIGEST_MISMATCH', 'documentSha256', 'O digest do documento nao bate com os bytes registrados.')
    }
    checked.push('documentSha256')

    const entry = context.registry.entries.find((candidate) => candidate.contentSha256 === manifest.template.contentSha256)
    if (entry === undefined) {
        return fail('PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED', manifest.template.contentSha256, 'Template sem entrada no registro: a instancia nao tem procedencia comprovavel.')
    }
    if (entry.presetId !== manifest.preset.id || entry.presetVersion !== manifest.preset.version || entry.project !== manifest.template.project) {
        return fail('PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED', entry.project, `Registro aponta para outra preset ou projeto: ${entry.presetId}@${entry.presetVersion} em ${entry.project}.`)
    }
    if (entry.files !== manifest.template.files) {
        return fail('PRESET_INTEGRITY_TEMPLATE_DRIFT', entry.project, `Arquivos do template diferente do registro: ${manifest.template.files} contra ${entry.files}.`)
    }
    if (entry.rawSha256 !== null && entry.rawSha256 !== manifest.template.rawSha256) {
        return fail('PRESET_INTEGRITY_TEMPLATE_DRIFT', entry.project, 'Os bytes desta estacao diferem do raw registrado: falta pin de linha no projeto.')
    }
    checked.push('template-registry')

    const engineVersion = context.engineVersion ?? PRESET_PINNED_ENGINE_VERSION
    if (manifest.template.engine !== PRESET_RENDERER || manifest.template.engineVersion !== engineVersion) {
        return fail('PRESET_INTEGRITY_ENGINE_MISMATCH', manifest.template.engineVersion, `Motor ${manifest.template.engine}@${manifest.template.engineVersion} contra ${PRESET_RENDERER}@${engineVersion}.`)
    }
    if (entry.engineVersion !== engineVersion) return fail('PRESET_INTEGRITY_ENGINE_MISMATCH', entry.engineVersion, `Registro pinou outro motor: ${entry.engineVersion}.`)
    checked.push('engine')

    if (entry.tenant !== manifest.instance.tenant || entry.tenant !== manifest.template.tenant) {
        return fail('PRESET_INTEGRITY_TENANT_MISMATCH', entry.tenant, `Identidade de tenant divergente: registro ${entry.tenant}, instancia ${manifest.instance.tenant}, template ${manifest.template.tenant}.`)
    }
    checked.push('tenant-identity')

    if (mediaSetCanonicalSha256(manifest.media) !== manifest.mediaSetSha256) {
        return fail('PRESET_INTEGRITY_MEDIA_SET_MISMATCH', 'mediaSetSha256', 'A lista de midias nao reproduz o agregado registrado.')
    }
    checked.push('media-set')

    if (context.variables !== undefined) {
        if (paramsCanonicalSha256(context.variables) !== manifest.paramsSha256) {
            return fail('PRESET_INTEGRITY_PARAMS_MISMATCH', 'paramsSha256', 'Os parametros canonicos relidos nao produzem o hash registrado.')
        }
        checked.push('params')
    } else {
        unverified.push('PRESET_PARAMS_NOT_RECOMPUTED')
    }

    if (context.mediaSha256BySlot !== undefined) {
        for (const item of manifest.media) {
            const seen = context.mediaSha256BySlot[item.slotId]
            if (seen === undefined) return fail('PRESET_INTEGRITY_MEDIA_MISMATCH', item.slotId, 'Midia sem re-hash disponivel na conferencia.')
            if (seen !== item.sha256) return fail('PRESET_INTEGRITY_MEDIA_MISMATCH', item.slotId, `Midia do slot ${item.slotId} mudou de bytes desde o manifesto.`)
        }
        checked.push('media-bytes')
    } else {
        unverified.push('PRESET_MEDIA_BYTES_NOT_REHASHED')
    }

    if (context.templateInventory !== undefined) {
        if (context.templateInventory.contentSha256 !== manifest.template.contentSha256) {
            return fail('PRESET_INTEGRITY_TEMPLATE_DRIFT', manifest.template.project, 'O conteudo do template em disco difere do manifesto.')
        }
        if (context.templateInventory.rawSha256 !== manifest.template.rawSha256) {
            return fail('PRESET_INTEGRITY_TEMPLATE_DRIFT', manifest.template.project, 'Os bytes do template nesta estacao diferem do manifesto: o pin de linha do projeto precisa de revisao.')
        }
        checked.push('template-rehash')
    } else {
        unverified.push('PRESET_TEMPLATE_TREE_NOT_REHASHED')
    }

    if (manifest.derivedComposition === null) {
        unverified.push('PRESET_DERIVED_COMPOSITION_NOT_MATERIALIZED')
    } else if (context.derivedInventory !== undefined) {
        if (
            context.derivedInventory.rawSha256 !== manifest.derivedComposition.rawSha256
            || context.derivedInventory.contentSha256 !== manifest.derivedComposition.contentSha256
            || context.derivedInventory.files.length !== manifest.derivedComposition.files
        ) {
            return fail('PRESET_INTEGRITY_DERIVED_MISMATCH', manifest.instance.id, 'A composicao materializada nao reproduz o hash do manifesto.')
        }
        checked.push('derived-rehash')
    } else {
        unverified.push('PRESET_DERIVED_COMPOSITION_NOT_MATERIALIZED')
    }

    let templateAuthorization: PresetInstanceVerifyReport['templateAuthorization'] = 'not-checked'
    if (context.tenantPolicy !== undefined) {
        if (context.tenantPolicy.scope !== 'internal-draft') {
            return fail('PRESET_INTEGRITY_INPUT_INVALID', 'tenantPolicy.scope', `Escopo de projeto nativo nao reconhecido: ${context.tenantPolicy.scope}.`)
        }
        // A autoridade e a projecao de conteudo, nao qualquer das duas. O gate de producao
        // (`hf_adapter.mjs:359` sobre `native-project.mjs:212`) sempre recalcula a projecao de
        // conteudo ao comparar a allowlist; aceitar o raw desta estacao assinalaria
        // "allowlisted" um template que o proprio gate recusaria com
        // NATIVE_PROJECT_HASH_NOT_ALLOWED — falsa seguranca na camada que existe para dar
        // seguranca. O raw continua assinando o manifesto (prova de deriva de estacao) e o
        // registro so o grava quando coincide com o conteudo.
        const listed = context.tenantPolicy.allowlist.includes(manifest.template.contentSha256)
        templateAuthorization = listed ? 'allowlisted' : 'not-allowlisted'
        if (!listed) {
            const rawOnly = manifest.template.rawSha256 !== manifest.template.contentSha256
                && context.tenantPolicy.allowlist.includes(manifest.template.rawSha256)
            return fail(
                'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED',
                manifest.template.project,
                rawOnly
                    ? 'Somente o hash cru desta estacao esta na allowlist. A autoridade e a projecao de conteudo, que e a que o adaptador recalcula no render: este projeto seria recusado pelo gate.'
                    : 'O template nao esta na allowlist do tenant. Acrescentar hash e decisao do titular: a missao veta que esta camada o faca.',
            )
        }
        checked.push('tenant-allowlist')
    } else {
        unverified.push('PRESET_TENANT_ALLOWLIST_NOT_CHECKED')
    }

    return { ok: true, value: { checked, unverified: [...new Set(unverified)], templateAuthorization } }
}
