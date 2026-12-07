/**
 * Catalogo de presets comerciais (secao 14 da missao R4.2; bloco E.4 do desenho da Fase E).
 *
 * O catalogo projeta, nao declara. Cada campo sai de uma fonte que ja existe no repositorio:
 *   - `presets/<id>/<versao>.json`: a definicao versionada, unica fonte de categoria, formatos
 *     exigidos, campos configuraveis, slots de midia, cenas, motor e status;
 *   - `platform/registry/preset-templates.json`: o registro de integridade da Fase I, unica
 *     fonte de identidade por estacao, hashes, contagem de arquivos e commit de origem;
 *   - `platform/src/output-profiles/catalog.ts`: geometria, revisao, pendencias e estado de
 *     exportacao de cada formato;
 *   - `tenants/<tenant>/guardrails.json`: a autoridade sobre o projeto nativo, lida sem edicao.
 *
 * Reescrever qualquer desses valores aqui criaria a segunda fonte de verdade que a secao 14
 * probe. Instalado e o que tem arquivo em `presets/`: nao ha lista paralela de nomes, card de
 * vitrine nem placeholder de preset futuro. A expansao prevista em 14.1 acontece acrescentando
 * arquivo de definicao e, depois, entrada no registro — nunca antes disso, e por isso nada aqui
 * conhece os nomes que a missao lista para o futuro.
 *
 * Nenhum caminho desta camada escreve, acessa rede, abre midia ou renderiza.
 */

import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import path from 'node:path'

import { findOutputProfile } from './output-profiles/catalog.js'
import {
    PRESET_ID_PATTERN,
    PRESET_PINNED_ENGINE_VERSION,
    PRESET_VERSION_PATTERN,
    type PresetCapability,
    type PresetCropStrategy,
    type PresetDefinition,
    type PresetMediaType,
    type PresetOnMissing,
    type PresetParameterType,
    type PresetStatus,
} from './preset-contract.js'
import { parsePresetTemplateRegistry, type PresetTemplateRegistry, type PresetTenantNativePolicy } from './preset-integrity.js'
import { validatePresetDefinition } from './validate-preset.js'

/** Diretorio rastreado onde vive uma definicao instalada (decisao D-E4 da Fase E). */
export const PRESET_CATALOG_DIRECTORY = 'presets'

/** Caminho logico do registro de integridade lido pela Fase I. */
export const PRESET_CATALOG_REGISTRY_PATH = 'platform/registry/preset-templates.json'

/** Nome de arquivo de uma versao: o semver do contrato mais a extensao `.json`. */
export const PRESET_CATALOG_VERSION_FILE_PATTERN = /^\d+\.\d+\.\d+\.json$/

/** Forma do caminho logico de uma definicao instalada: `presets/<id>/<v>.json`. */
export const PRESET_CATALOG_PATH_PATTERN = /^presets\/(pc-[a-z0-9]+(?:-[a-z0-9]+)*)\/(\d+\.\d+\.\d+)\.json$/

export type PresetCatalogFailureCode =
    | 'PRESET_CATALOG_INPUT_INVALID'
    | 'PRESET_CATALOG_DIRECTORY_MISSING'
    | 'PRESET_CATALOG_PATH_UNSAFE'
    | 'PRESET_CATALOG_FILE_UNREADABLE'
    | 'PRESET_CATALOG_IDENTITY_MISMATCH'
    | 'PRESET_CATALOG_VERSION_DUPLICATE'
    | 'PRESET_CATALOG_DEFINITION_INVALID'
    | 'PRESET_CATALOG_REGISTRY_INVALID'
    | 'PRESET_CATALOG_REGISTRY_MISMATCH'

/** Observacoes que nao impedem a listagem, mas que o operador precisa ver. */
export type PresetCatalogWarningCode =
    | 'PRESET_CATALOG_UNRECOGNIZED_FILE'
    | 'PRESET_CATALOG_REGISTRY_WITHOUT_DEFINITION'
    | 'PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY'

/**
 * Limitacoes derivadas, sempre de um valor lido. A lista e fechada para que o Studio da
 * Fase K possa rotular sem inventar texto.
 */
export const PRESET_CATALOG_LIMITATION_CODES = [
    'DURATION_FIXED',
    'STATUS_EXPERIMENTAL',
    'STATUS_DISCONTINUED',
    'TEMPLATE_NOT_REGISTERED',
    'TEMPLATE_NOT_ALLOWLISTED',
    'TEMPLATE_AUTHORIZATION_UNCHECKED',
    'NATIVE_PROJECT_ABSENT',
    'TREE_NOT_PROBED',
    'FORMAT_SOURCE_PENDING',
    'FORMAT_EXPORT_UNVERIFIED',
    'PREVIEW_UNAVAILABLE',
] as const
export type PresetCatalogLimitationCode = (typeof PRESET_CATALOG_LIMITATION_CODES)[number]

export type PresetCatalogResult<T> =
    | { readonly ok: true; readonly value: T }
    | {
        readonly ok: false
        readonly failureCode: PresetCatalogFailureCode
        readonly subject: string | null
        readonly message: string
    }

function fail(
    failureCode: PresetCatalogFailureCode,
    subject: string | null,
    message: string,
): PresetCatalogResult<never> {
    return { ok: false, failureCode, subject, message }
}

/* ------------------------------------------------------------------ projecao: os blocos */

export interface PresetCatalogFormat {
    readonly profileId: string
    readonly revision: number
    /** `false` quando o catalogo de saida nao tem o pino; vira aviso, nunca silencia. */
    readonly resolved: boolean
    readonly name: string | null
    readonly network: string | null
    readonly publication: string | null
    readonly mediaKind: string | null
    readonly width: number | null
    readonly height: number | null
    readonly aspectRatio: string | null
    readonly exportState: string | null
    readonly pendingRuleIds: readonly string[]
}

export interface PresetCatalogField {
    readonly id: string
    readonly label: string
    readonly type: PresetParameterType
    readonly required: boolean
    readonly editable: boolean
    readonly scene: string
    readonly defaultValue: string | number | boolean | null
    readonly maxLength: number | null
    readonly minValue: number | null
    readonly maxValue: number | null
    readonly enumValues: readonly string[]
    readonly showForProfileIds: readonly string[]
    readonly limitMessage: string
}

export interface PresetCatalogMedia {
    readonly slotId: string
    readonly scene: string
    readonly purpose: string
    readonly required: boolean
    readonly acceptedTypes: readonly PresetMediaType[]
    readonly aspectRatio: string
    readonly recommendedWidth: number
    readonly recommendedHeight: number
    readonly allowedOrigins: readonly string[]
    readonly crop: PresetCropStrategy
    readonly onMissing: PresetOnMissing
    readonly durationMinMs: number | null
    readonly durationMaxMs: number | null
}

export interface PresetCatalogLimitation {
    readonly code: PresetCatalogLimitationCode
    readonly detail: string
}

export interface PresetCatalogPreview {
    readonly stillCapabilityDeclared: boolean
    /** `null` quando a chamada nao sondou a arvore: ausencia so se afirma com leitura real. */
    readonly projectDirectoryPresent: boolean | null
    readonly compositionEntryPresent: boolean | null
    readonly compositionEntryPath: string
    /** Nenhum still fica versionado no repositorio; o catalogo nao aponta arquivo inexistente. */
    readonly pregeneratedStillPath: null
    readonly note: string
}

export interface PresetCatalogIntegrity {
    readonly registered: boolean
    /** Identidade estavel entre estacoes: `contentSha256` do registro da Fase I. */
    readonly templateSha256: string | null
    /** Derivacao local (`rawSha256`); sai so na saida de maquina para nao virar segunda coluna. */
    readonly localDerivationSha256: string | null
    readonly nativeProjectFileCount: number | null
    readonly registeredIn: string | null
    readonly evidence: string | null
    readonly authorization: 'allowlisted' | 'not-allowlisted' | 'not-checked'
    readonly tenant: string
    readonly project: string
    readonly nativeProjectScope: string | null
}

export interface PresetCatalogEntry {
    readonly presetId: string
    readonly version: string
    readonly name: string
    readonly category: string
    readonly description: string
    readonly status: PresetStatus
    /** `true` na maior versao do preset; nao ha alias "mais recente" fora do semver. */
    readonly latest: boolean
    readonly definitionPath: string
    readonly engine: {
        readonly renderer: string
        readonly minEngineVersion: string
        readonly pinnedEngineVersion: string
        readonly registryEngineVersion: string | null
        readonly capabilities: readonly PresetCapability[]
    }
    readonly structure: {
        readonly sceneCount: number
        readonly scenes: readonly { readonly id: string; readonly name: string; readonly durationMs: number }[]
        readonly totalDurationMs: number
        readonly durationMinMs: number
        readonly durationMaxMs: number
        readonly durationCeilingMs: number
        readonly durationCeilingRuleIds: readonly string[]
    }
    readonly formats: readonly PresetCatalogFormat[]
    readonly fields: readonly PresetCatalogField[]
    readonly media: readonly PresetCatalogMedia[]
    readonly preview: PresetCatalogPreview
    readonly integrity: PresetCatalogIntegrity
    readonly limitations: readonly PresetCatalogLimitation[]
}

export interface PresetCatalogWarning {
    readonly code: PresetCatalogWarningCode
    readonly subject: string
    readonly message: string
}

export interface PresetCatalog {
    readonly entries: readonly PresetCatalogEntry[]
    readonly warnings: readonly PresetCatalogWarning[]
    readonly summary: {
        readonly installedDefinitions: number
        readonly distinctPresetIds: number
        readonly registryEntries: number
        readonly directory: string
    }
}

/** Um arquivo de definicao ja lido; a leitura de disco fica fora da projecao pura. */
export interface PresetCatalogSourceFile {
    readonly path: string
    readonly raw: unknown
}

export interface BuildPresetCatalogInput {
    readonly files: readonly PresetCatalogSourceFile[]
    readonly registryRaw?: unknown
    readonly tenantPolicies?: Readonly<Record<string, PresetTenantNativePolicy>>
    /** Sonda de arvore: recebe caminho relativo ao repo e devolve se o caminho existe. */
    readonly pathExists?: (relativePath: string) => boolean
    readonly pinnedEngineVersion?: string
}

/* --------------------------------------------------------------------- helpers de ordem */

function compareSemver(left: string, right: string): number {
    const a = left.split('.').map((part) => Number(part))
    const b = right.split('.').map((part) => Number(part))
    for (let index = 0; index < 3; index += 1) {
        const delta = (a[index] ?? 0) - (b[index] ?? 0)
        if (delta !== 0) return delta
    }
    return 0
}

function byPath(left: { readonly path: string }, right: { readonly path: string }): number {
    if (left.path < right.path) return -1
    if (left.path > right.path) return 1
    return 0
}

/* ------------------------------------------------------------------------------ projection */

function projectFormats(definition: PresetDefinition): PresetCatalogFormat[] {
    const formats: PresetCatalogFormat[] = []
    for (const reference of definition.compatibility.outputProfiles) {
        const profile = findOutputProfile(reference.profileId)
        if (profile === null) {
            // `findOutputProfile` e uma funcao total: o validador ja recusaria a definicao
            // inteira, mas a projecao nao pode fingir geometria que nao leu.
            formats.push({
                profileId: reference.profileId,
                revision: reference.revision,
                resolved: false,
                name: null,
                network: null,
                publication: null,
                mediaKind: null,
                width: null,
                height: null,
                aspectRatio: null,
                exportState: null,
                pendingRuleIds: [],
            })
            continue
        }
        formats.push({
            profileId: profile.id,
            revision: profile.revision,
            resolved: true,
            name: profile.name,
            network: profile.network,
            publication: profile.publication,
            mediaKind: profile.mediaKind,
            width: profile.geometry.width,
            height: profile.geometry.height,
            aspectRatio: profile.geometry.aspectRatio,
            exportState: profile.exportState,
            pendingRuleIds: profile.pendingIds.slice(),
        })
    }
    return formats
}

function projectFields(definition: PresetDefinition): PresetCatalogField[] {
    return definition.parameters.map((parameter) => ({
        id: parameter.id,
        label: parameter.label,
        type: parameter.type,
        required: parameter.required,
        editable: parameter.editable,
        scene: parameter.scene,
        defaultValue: parameter.default ?? null,
        maxLength: parameter.maxLength ?? null,
        minValue: parameter.min ?? null,
        maxValue: parameter.max ?? null,
        enumValues: (parameter.options ?? []).map((option) => option.value),
        showForProfileIds: parameter.showForProfileIds ?? [],
        limitMessage: parameter.errorMessage,
    }))
}

function projectMedia(definition: PresetDefinition): PresetCatalogMedia[] {
    return definition.mediaSlots.map((slot) => ({
        slotId: slot.id,
        scene: slot.scene,
        purpose: slot.purpose,
        required: slot.required,
        acceptedTypes: slot.acceptedTypes.slice(),
        aspectRatio: slot.aspectRatio,
        recommendedWidth: slot.recommended.width,
        recommendedHeight: slot.recommended.height,
        allowedOrigins: slot.allowedOrigins.slice(),
        crop: slot.crop,
        onMissing: slot.onMissing,
        durationMinMs: slot.durationMs?.minMs ?? null,
        durationMaxMs: slot.durationMs?.maxMs ?? null,
    }))
}

function deriveLimitations(
    definition: PresetDefinition,
    formats: readonly PresetCatalogFormat[],
    integrity: PresetCatalogIntegrity,
    preview: PresetCatalogPreview,
    duration: { readonly minMs: number; readonly maxMs: number },
    sceneTotalMs: number,
): PresetCatalogLimitation[] {
    const limitations: PresetCatalogLimitation[] = []

    if (duration.minMs === duration.maxMs) {
        limitations.push({
            code: 'DURATION_FIXED',
            detail: `Duracao fixa de ${duration.minMs} ms (soma das cenas: ${sceneTotalMs} ms); a v1 nao ajusta timing por campanha.`,
        })
    }
    if (definition.status === 'experimental') {
        limitations.push({
            code: 'STATUS_EXPERIMENTAL',
            detail: 'Definicao experimental: aprovacao editorial e comercial continua sendo decisao do titular.',
        })
    }
    if (definition.status === 'discontinued') {
        limitations.push({
            code: 'STATUS_DISCONTINUED',
            detail: 'Definicao descontinuada: nao entra em trabalho novo (F.5).',
        })
    }
    if (!integrity.registered) {
        limitations.push({
            code: 'TEMPLATE_NOT_REGISTERED',
            detail: 'Sem entrada no registro de templates da Fase I: a identidade do projeto nativo nao esta provada.',
        })
    } else if (integrity.authorization === 'not-allowlisted') {
        limitations.push({
            code: 'TEMPLATE_NOT_ALLOWLISTED',
            detail: `O hash registrado nao esta na allowlist de tenants/${integrity.tenant}/guardrails.json; o guardrail do tenant bloqueia o render.`,
        })
    } else if (integrity.authorization === 'not-checked') {
        limitations.push({
            code: 'TEMPLATE_AUTHORIZATION_UNCHECKED',
            detail: 'A politica do tenant nao foi lida nesta execucao: a autorizacao do projeto nativo segue sem prova.',
        })
    }
    if (preview.projectDirectoryPresent === false) {
        limitations.push({
            code: 'NATIVE_PROJECT_ABSENT',
            detail: `O projeto nativo ${integrity.project} nao existe nesta estacao; nada pode ser renderizado a partir dele.`,
        })
    } else if (preview.projectDirectoryPresent === null) {
        limitations.push({
            code: 'TREE_NOT_PROBED',
            detail: 'A arvore nao foi sondada nesta execucao: existencia do projeto nativo e do preview ficam sem prova declarada.',
        })
    }
    if (!preview.stillCapabilityDeclared) {
        limitations.push({
            code: 'PREVIEW_UNAVAILABLE',
            detail: 'A definicao nao declara a capacidade de still; nao ha preview para oferecer.',
        })
    } else if (preview.compositionEntryPresent === false) {
        limitations.push({
            code: 'PREVIEW_UNAVAILABLE',
            detail: 'A capacidade de still esta declarada, mas o arquivo de entrada da composicao nao existe nesta estacao.',
        })
    }

    const withPending = formats.filter((format) => format.pendingRuleIds.length > 0)
    if (withPending.length > 0) {
        limitations.push({
            code: 'FORMAT_SOURCE_PENDING',
            detail: `Perfis com pendencia de fonte no catalogo de saida: ${withPending.map((format) => `${format.profileId} (${format.pendingRuleIds.join(', ')})`).join('; ')}.`,
        })
    }

    const notObserved = formats.filter((format) => format.exportState !== 'tool-export-observed')
    if (notObserved.length > 0) {
        limitations.push({
            code: 'FORMAT_EXPORT_UNVERIFIED',
            detail: `Exportacao nao observada para: ${notObserved.map((format) => `${format.profileId} (${format.exportState ?? 'sem resolucao'})`).join(', ')}. Estar no catalogo nao significa existir exportador pronto.`,
        })
    }

    return limitations
}

/**
 * Projeta o catalogo a partir de definicoes ja lidas. A ordem e deterministica: preset por
 * id e, dentro do id, versao ascendente; `latest` marca somente a maior.
 */
export function buildPresetCatalog(input: BuildPresetCatalogInput): PresetCatalogResult<PresetCatalog> {
    if (!Array.isArray(input.files)) {
        return fail('PRESET_CATALOG_INPUT_INVALID', 'files', 'A listagem precisa receber uma lista de arquivos de definicao.')
    }

    const registryResult = input.registryRaw === undefined
        ? { ok: true as const, value: null as PresetTemplateRegistry | null }
        : parsePresetTemplateRegistry(input.registryRaw)
    if (!registryResult.ok) {
        return fail('PRESET_CATALOG_REGISTRY_INVALID', registryResult.subject, `Registro de templates recusado: ${registryResult.message}`)
    }
    const registry = registryResult.value

    const pathMatches: { readonly path: string; readonly presetId: string; readonly version: string }[] = []
    const seen = new Set<string>()
    for (const file of input.files) {
        if (typeof file.path !== 'string' || file.path === '') {
            return fail('PRESET_CATALOG_INPUT_INVALID', null, 'Cada arquivo de definicao precisa de um caminho logico nao vazio.')
        }
        const segments = file.path.split('/')
        if (file.path.startsWith('/') || segments.includes('..') || file.path.includes('\\')) {
            return fail('PRESET_CATALOG_PATH_UNSAFE', file.path, 'O caminho da definicao precisa ser relativo e dentro da arvore do repositorio.')
        }
        const match = PRESET_CATALOG_PATH_PATTERN.exec(file.path)
        if (match === null) {
            return fail('PRESET_CATALOG_PATH_UNSAFE', file.path, `Definicao fora da forma ${PRESET_CATALOG_DIRECTORY}/<pc-id>/<MAJOR.MINOR.PATCH>.json.`)
        }
        const presetId = match[1] as string
        const version = match[2] as string
        const key = `${presetId}@${version}`
        if (seen.has(key)) {
            return fail('PRESET_CATALOG_VERSION_DUPLICATE', key, `A versao ${key} aparece em mais de um arquivo do catalogo.`)
        }
        seen.add(key)
        pathMatches.push({ path: file.path, presetId, version })
    }

    const pinnedEngineVersion = input.pinnedEngineVersion ?? PRESET_PINNED_ENGINE_VERSION
    const probe = input.pathExists ?? null
    const warnings: PresetCatalogWarning[] = []
    const entries: PresetCatalogEntry[] = []

    for (let index = 0; index < input.files.length; index += 1) {
        const file = input.files[index] as PresetCatalogSourceFile
        const located = pathMatches[index] as { readonly path: string; readonly presetId: string; readonly version: string }

        const parsed = validatePresetDefinition(file.raw)
        if (!parsed.ok) {
            return fail(
                'PRESET_CATALOG_DEFINITION_INVALID',
                located.path,
                `A definicao do catalogo falhou no contrato de presets: ${parsed.failureCode}${parsed.subject === null ? '' : ` @ ${parsed.subject}`}.`,
            )
        }
        const definition = parsed.preset
        if (definition.id !== located.presetId || definition.version !== located.version) {
            return fail(
                'PRESET_CATALOG_IDENTITY_MISMATCH',
                located.path,
                `O caminho anuncia ${located.presetId}@${located.version}, a definicao declara ${definition.id}@${definition.version}.`,
            )
        }

        const registryEntry = registry?.entries.find(
            (candidate) => candidate.presetId === definition.id && candidate.presetVersion === definition.version,
        ) ?? null
        if (registryEntry !== null) {
            if (registryEntry.project !== definition.composition.project || registryEntry.tenant !== definition.composition.tenant) {
                return fail(
                    'PRESET_CATALOG_REGISTRY_MISMATCH',
                    `${definition.id}@${definition.version}`,
                    'O registro de templates aponta para projeto ou tenant diferente do declarado pela definicao.',
                )
            }
        } else {
            warnings.push({
                code: 'PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY',
                subject: `${definition.id}@${definition.version}`,
                message: 'Definicao instalada sem entrada no registro de templates: identidade do projeto nativo nao provada.',
            })
        }

        const tenant = definition.composition.tenant
        const policy = input.tenantPolicies?.[tenant] ?? null
        const projectDirectory = definition.composition.project
        const compositionEntryPath = `${projectDirectory}/index.html`
        const formats = projectFormats(definition)
        const sceneTotalMs = definition.scenes.reduce((total, scene) => total + scene.durationMs, 0)
        const integrity: PresetCatalogIntegrity = {
            registered: registryEntry !== null,
            templateSha256: registryEntry?.contentSha256 ?? null,
            localDerivationSha256: registryEntry?.rawSha256 ?? null,
            nativeProjectFileCount: registryEntry?.files ?? null,
            registeredIn: registryEntry?.registeredIn ?? null,
            evidence: registryEntry?.evidence ?? null,
            authorization: policy === null
                ? 'not-checked'
                : registryEntry !== null && policy.allowlist.includes(registryEntry.contentSha256)
                    ? 'allowlisted'
                    : 'not-allowlisted',
            tenant,
            project: projectDirectory,
            nativeProjectScope: policy?.scope ?? null,
        }
        const preview: PresetCatalogPreview = {
            stillCapabilityDeclared: definition.compatibility.capabilities.includes('still-preview'),
            projectDirectoryPresent: probe === null ? null : probe(projectDirectory),
            compositionEntryPresent: probe === null ? null : probe(compositionEntryPath),
            compositionEntryPath,
            pregeneratedStillPath: null,
            note: 'Preview e um still do projeto nativo gerado pelo motor declarado; nao ha imagem de preview versionada no catalogo.',
        }

        entries.push({
            presetId: definition.id,
            version: definition.version,
            name: definition.name,
            category: definition.category,
            description: definition.description,
            status: definition.status,
            latest: false,
            definitionPath: located.path,
            engine: {
                renderer: definition.compatibility.renderer,
                minEngineVersion: definition.compatibility.minEngineVersion,
                pinnedEngineVersion,
                registryEngineVersion: registryEntry?.engineVersion ?? null,
                capabilities: definition.compatibility.capabilities.slice(),
            },
            structure: {
                sceneCount: definition.scenes.length,
                scenes: definition.scenes.map((scene) => ({ id: scene.id, name: scene.name, durationMs: scene.durationMs })),
                totalDurationMs: sceneTotalMs,
                durationMinMs: definition.compatibility.duration.minMs,
                durationMaxMs: definition.compatibility.duration.maxMs,
                durationCeilingMs: parsed.durationCeilingMs,
                durationCeilingRuleIds: parsed.durationCeilingRuleIds.slice(),
            },
            formats,
            fields: projectFields(definition),
            media: projectMedia(definition),
            preview,
            integrity,
            limitations: deriveLimitations(definition, formats, integrity, preview, definition.compatibility.duration, sceneTotalMs),
        })
    }

    const ordered = entries.slice().sort((left, right) => {
        const byId = left.presetId < right.presetId ? -1 : left.presetId > right.presetId ? 1 : 0
        if (byId !== 0) return byId
        return compareSemver(left.version, right.version)
    })
    const listed = ordered.map((entry) => ({
        ...entry,
        latest: !ordered.some(
            (candidate) => candidate.presetId === entry.presetId && compareSemver(candidate.version, entry.version) > 0,
        ),
    }))

    if (registry !== null) {
        for (const registryEntry of registry.entries) {
            const key = `${registryEntry.presetId}@${registryEntry.presetVersion}`
            if (!seen.has(key)) {
                warnings.push({
                    code: 'PRESET_CATALOG_REGISTRY_WITHOUT_DEFINITION',
                    subject: key,
                    message: 'Entrada registrada na Fase I sem definicao instalada em presets/: nada e listado no lugar dela.',
                })
            }
        }
    }

    const distinctIds = new Set(listed.map((entry) => entry.presetId))
    return {
        ok: true,
        value: {
            entries: listed,
            warnings,
            summary: {
                installedDefinitions: listed.length,
                distinctPresetIds: distinctIds.size,
                registryEntries: registry?.entries.length ?? 0,
                directory: PRESET_CATALOG_DIRECTORY,
            },
        },
    }
}

/** Busca exata por id e, quando informada, por versao; sem fallback de nome parecido. */
export function findPresetCatalogEntry(
    catalog: PresetCatalog,
    presetId: string,
    version?: string,
): PresetCatalogEntry | null {
    const matches = catalog.entries.filter((entry) => entry.presetId === presetId)
    if (matches.length === 0) return null
    if (version === undefined) return matches.reduce((newer, candidate) => (compareSemver(candidate.version, newer.version) > 0 ? candidate : newer))
    return matches.find((entry) => entry.version === version) ?? null
}

/* ------------------------------------------------------------------------- leitura de disco */

function toPosix(relative: string): string {
    return relative.split(path.sep).join('/')
}

/**
 * Le `presets/<id>/<v>.json` na arvore rastreada. A varredura e ordenada, recusa symlink e
 * caminho fora do diretorio; arquivo com nome que nao e versao vira aviso, nunca silencio.
 */
export function readPresetCatalogFiles(repoRoot: string): PresetCatalogResult<{ readonly files: PresetCatalogSourceFile[]; readonly unrecognized: string[] }> {
    if (typeof repoRoot !== 'string' || repoRoot.trim() === '') {
        return fail('PRESET_CATALOG_INPUT_INVALID', 'repoRoot', 'A raiz do repositorio precisa ser um caminho absoluto.')
    }
    const directory = path.join(repoRoot, PRESET_CATALOG_DIRECTORY)
    if (!existsSync(directory)) {
        return fail('PRESET_CATALOG_DIRECTORY_MISSING', PRESET_CATALOG_DIRECTORY, `O diretorio ${PRESET_CATALOG_DIRECTORY}/ nao existe neste checkout.`)
    }
    if (statSync(directory).isSymbolicLink()) {
        return fail('PRESET_CATALOG_PATH_UNSAFE', PRESET_CATALOG_DIRECTORY, 'O diretorio do catalogo nao pode ser um symlink.')
    }

    const files: PresetCatalogSourceFile[] = []
    const unrecognized: string[] = []
    const presetDirectories = readdirSync(directory, { withFileTypes: true })
        .filter((entry) => entry.isDirectory() && !entry.isSymbolicLink())
        .map((entry) => entry.name)
        .filter((name) => PRESET_ID_PATTERN.test(name))
        .sort()

    const skippedEntries = readdirSync(directory, { withFileTypes: true })
        .filter((entry) => !(entry.isDirectory() && !entry.isSymbolicLink() && PRESET_ID_PATTERN.test(entry.name)))
        .map((entry) => `${PRESET_CATALOG_DIRECTORY}/${entry.name}`)
        .sort()
    unrecognized.push(...skippedEntries)

    for (const presetId of presetDirectories) {
        const presetDirectory = path.join(directory, presetId)
        const entries = readdirSync(presetDirectory, { withFileTypes: true }).sort((left, right) => (left.name < right.name ? -1 : left.name > right.name ? 1 : 0))
        for (const entry of entries) {
            const relative = toPosix(path.relative(repoRoot, path.join(presetDirectory, entry.name)))
            if (!entry.isFile() || entry.isSymbolicLink()) {
                unrecognized.push(relative)
                continue
            }
            if (!PRESET_CATALOG_VERSION_FILE_PATTERN.test(entry.name)) {
                unrecognized.push(relative)
                continue
            }
            let text: string
            try {
                text = readFileSync(path.join(presetDirectory, entry.name), 'utf8')
            } catch {
                return fail('PRESET_CATALOG_FILE_UNREADABLE', relative, 'O arquivo de definicao nao pode ser lido.')
            }
            try {
                files.push({ path: relative, raw: JSON.parse(text) })
            } catch {
                return fail('PRESET_CATALOG_FILE_UNREADABLE', relative, 'O arquivo de definicao nao e JSON valido.')
            }
        }
    }

    files.sort(byPath)
    unrecognized.sort()
    return { ok: true, value: { files, unrecognized } }
}

/** Le o registro de templates da Fase I; ausencia e bloqueio, nao "sem restricao". */
export function readPresetTemplateRegistry(repoRoot: string): PresetCatalogResult<unknown> {
    const filePath = path.join(repoRoot, ...PRESET_CATALOG_REGISTRY_PATH.split('/'))
    if (!existsSync(filePath)) {
        return fail('PRESET_CATALOG_FILE_UNREADABLE', PRESET_CATALOG_REGISTRY_PATH, 'O registro de templates da Fase I nao foi encontrado.')
    }
    try {
        return { ok: true, value: JSON.parse(readFileSync(filePath, 'utf8')) as unknown }
    } catch {
        return fail('PRESET_CATALOG_FILE_UNREADABLE', PRESET_CATALOG_REGISTRY_PATH, 'O registro de templates nao e JSON valido.')
    }
}

/** Segmento de caminho aceito para um tenant; a leitura da politica acontece antes da validacao. */
const TENANT_PATH_SEGMENT_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/

function readTenantPolicy(repoRoot: string, tenant: string): PresetTenantNativePolicy | null {
    if (!TENANT_PATH_SEGMENT_PATTERN.test(tenant)) return null
    const filePath = path.join(repoRoot, 'tenants', tenant, 'guardrails.json')
    if (!existsSync(filePath)) return null
    try {
        const parsed = JSON.parse(readFileSync(filePath, 'utf8')) as { hyperframes?: { nativeProjectScope?: unknown; nativeProjectSha256Allowlist?: unknown } }
        const hyperframes = parsed.hyperframes
        if (!hyperframes || !Array.isArray(hyperframes.nativeProjectSha256Allowlist)) return null
        return {
            scope: typeof hyperframes.nativeProjectScope === 'string' ? hyperframes.nativeProjectScope : '',
            allowlist: hyperframes.nativeProjectSha256Allowlist.filter((item): item is string => typeof item === 'string'),
        }
    } catch {
        return null
    }
}

/**
 * Catalogo completo de um checkout: definicoes instaladas + registro de integridade +
 * politica do tenant, com a arvore sondada por caminho relativo. Leitura somente.
 */
export function loadPresetCatalog(repoRoot: string): PresetCatalogResult<PresetCatalog> {
    const listing = readPresetCatalogFiles(repoRoot)
    if (!listing.ok) return listing
    const registry = readPresetTemplateRegistry(repoRoot)
    if (!registry.ok) return registry

    const tenants = new Set<string>()
    for (const file of listing.value.files) {
        const raw = file.raw as { composition?: { tenant?: unknown } } | null
        if (raw && typeof raw.composition?.tenant === 'string') tenants.add(raw.composition.tenant)
    }
    const tenantPolicies: Record<string, PresetTenantNativePolicy> = {}
    for (const tenant of [...tenants].sort()) {
        const policy = readTenantPolicy(repoRoot, tenant)
        if (policy !== null) tenantPolicies[tenant] = policy
    }

    const built = buildPresetCatalog({
        files: listing.value.files,
        registryRaw: registry.value,
        tenantPolicies,
        pathExists: (relative) => existsSync(path.join(repoRoot, ...relative.split('/'))),
    })
    if (!built.ok) return built

    const warnings = built.value.warnings.slice()
    for (const relative of listing.value.unrecognized) {
        warnings.push({
            code: 'PRESET_CATALOG_UNRECOGNIZED_FILE',
            subject: relative,
            message: 'Arquivo dentro do diretorio do catalogo que nao e uma definicao versionada; ele nao entra na listagem.',
        })
    }
    return { ok: true, value: { ...built.value, warnings } }
}
