/**
 * Integridade e procedencia da instancia de preset (R4.2, Fase I).
 *
 * O arquivo fixa o que a missao pede em §13: a ordem dos campos nao muda o hash, o final
 * de linha da estacao nao muda a identidade de conteudo, o projeto nativo e inventariado
 * com o MESMO algoritmo do gate (`tools/video_studio.py: native_project_inventory`), os
 * metadados de trabalho ficam fora do digest de integridade, e a conferencia recusa
 * instancia sem procedencia comprovada sem tocar na allowlist do tenant.
 *
 * Fixtures sinteticas vivem em `dist/.preset-integrity-tmp-*` (dentro da arvore do
 * projeto). As arvoes reais sao lidas, nunca escritas.
 */
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { mkdtempSync, mkdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { test, after } from 'node:test'

import {
    NATIVE_EXCLUDED_DIRECTORY,
    NATIVE_TEXT_EXTENSIONS,
    PRESET_INSTANCIATOR_ID,
    PRESET_INTEGRITY_SCHEMA_VERSION,
    PRESET_MANIFEST_KIND,
    PRESET_REGISTRY_KIND,
    buildPresetInstanceManifest,
    canonicalJsonText,
    hashNativeProjectDirectory,
    mediaSetCanonicalSha256,
    nativeProjectDigest,
    normalizeLineEndings,
    paramsCanonicalSha256,
    parsePresetTemplateRegistry,
    sha256Hex,
    verifyPresetInstanceManifest,
    type NativeProjectInventory,
    type PresetInstanceManifest,
    type PresetInstanceMediaDigest,
    type PresetIntegrityFailureCode,
    type PresetTemplateRegistry,
} from '../src/preset-integrity.js'
import { PRESET_PINNED_ENGINE_VERSION, type PresetDefinition, type PresetInstance } from '../src/preset-contract.js'
import { validatePresetDefinition } from '../src/validate-preset.js'
import {
    APPROVED_INSTALLED_PRESETS,
    TENANT_ALLOWLIST_AUDIT,
    TENANT_ALLOWLIST_SHA256,
} from './preset-audit-expectations.js'

const TEMP_ROOT = mkdtempSync(path.join(process.cwd(), 'dist', '.preset-integrity-tmp-'))
const REPO_ROOT = path.resolve(process.cwd(), '..')
const NATIVE_BASE = path.join(REPO_ROOT, 'renderers', 'hyperframes', 'compositions', 'marca-salao')
const TENANT_GUARDRAILS = path.join(REPO_ROOT, 'tenants', 'marca-salao', 'guardrails.json')
const REGISTRY_FILE = path.join(process.cwd(), 'registry', 'preset-templates.json')
const VERIFIED_PRESETS = APPROVED_INSTALLED_PRESETS.filter((preset) => preset.integrityState === 'verified')
const BLOCKED_PRESETS = APPROVED_INSTALLED_PRESETS.filter((preset) => preset.integrityState !== 'verified')

after(() => {
    rmSync(TEMP_ROOT, { recursive: true, force: true })
})

function projectDir(name: string): string {
    const dir = path.join(TEMP_ROOT, name)
    mkdirSync(dir, { recursive: true })
    return dir
}

function writeAt(dir: string, relative: string, content: string | Buffer): void {
    const abs = path.join(dir, ...relative.split('/'))
    mkdirSync(path.dirname(abs), { recursive: true })
    writeFileSync(abs, content)
}

function digestOf(entries: readonly { path: string; bytes: Buffer }[]): string {
    const hash = createHash('sha256')
    for (const entry of [...entries].sort((left, right) => (left.path < right.path ? -1 : left.path > right.path ? 1 : 0))) {
        hash.update(entry.path, 'utf8')
        hash.update(Buffer.from([0]))
        hash.update(entry.bytes)
        hash.update(Buffer.from([0]))
    }
    return hash.digest('hex')
}

function imageSlot(overrides: Record<string, unknown> = {}) {
    return {
        id: 'captura',
        scene: 'abertura',
        purpose: 'Captura principal da campana',
        acceptedTypes: ['image'],
        recommended: { width: 1080, height: 1080 },
        aspectRatio: '1:1',
        allowedOrigins: ['screen-capture', 'tenant-asset-library'],
        crop: 'authored',
        onMissing: 'block',
        required: true,
        ...overrides,
    }
}

function definitionWith(overrides: Record<string, unknown> = {}): Record<string, unknown> {
    return {
        schemaVersion: 1,
        id: 'pc-teste',
        version: '1.0.0',
        name: 'Preset de teste',
        category: 'demonstracao-sistema',
        description: 'Familia de pecas vertical usada para exercitar o contrato de integridade.',
        status: 'active',
        compatibility: {
            renderer: 'hyperframes',
            minEngineVersion: PRESET_PINNED_ENGINE_VERSION,
            outputProfiles: [
                { profileId: 'facebook-reels-video', revision: 2 },
                { profileId: 'instagram-reels-video', revision: 2 },
            ],
            capabilities: ['native-project-render', 'variables-file'],
            duration: { minMs: 5000, maxMs: 8000 },
        },
        composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/marca-salao/pc-teste' },
        scenes: [{ id: 'abertura', name: 'Abertura', narrativeFunction: 'hook', durationMs: 6000 }],
        parameters: [
            { id: 'titulo', label: 'Titulo', type: 'string', required: true, editable: true, maxLength: 60, scene: 'abertura', errorMessage: 'Informe um titulo.' },
        ],
        mediaSlots: [imageSlot()],
        ...overrides,
    }
}

function acceptedDefinition(overrides: Record<string, unknown> = {}): PresetDefinition {
    const result = validatePresetDefinition(definitionWith(overrides))
    assert.ok(result.ok, `def base recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    return result.preset
}

function instanceWith(overrides: Record<string, unknown> = {}): PresetInstance {
    return {
        schemaVersion: 1,
        id: 'pc-teste-c001',
        campaignId: 'c-2026-12-teste',
        presetId: 'pc-teste',
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        values: { titulo: 'Agenda do dia' },
        media: [{ slotId: 'captura', type: 'image', path: 'midia/captura.png', origin: 'screen-capture' }],
        ...overrides,
    } as unknown as PresetInstance
}

function mediaDigest(overrides: Record<string, unknown> = {}): PresetInstanceMediaDigest {
    return {
        slotId: 'captura',
        type: 'image',
        path: 'midia/captura.png',
        origin: 'screen-capture',
        bytes: 2048,
        sha256: sha256Hex('bytes-da-captura'),
        ...overrides,
    }
}

/** Projeto sintetico pinado: texto em LF, entao raw == content em qualquer estacao.
 * `lineEndings: 'crlf'` simula uma estacao com checkout CRLF: so os arquivos que o Git trata
 * como texto ganham CR, porque `.gitattributes` marca o JS vendorizado e as imagens como
 * `-text` e a estacao nao os reescreve. O nome do projeto nao entra no agregado: o inventario
 * e relativo a raiz do projeto, igual ao gate de producao. */
function syntheticProject(name: string, options: { lineEndings?: 'lf' | 'crlf' } = {}): NativeProjectInventory {
    const dir = projectDir(name)
    const eol = options.lineEndings === 'crlf' ? '\r\n' : '\n'
    writeAt(dir, 'index.html', `<!doctype html>${eol}<html>${eol}</html>${eol}`)
    writeAt(dir, 'compositions/s1.html', `<div>${eol}</div>${eol}`)
    writeAt(dir, 'assets/provenance.json', `{${eol}  "ok": true${eol}}${eol}`)
    writeAt(dir, 'vendor/lib.js', 'var x = 1;\n')
    writeAt(dir, 'vendor/logo.png', Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))
    const result = hashNativeProjectDirectory(dir)
    assert.ok(result.ok, `projeto sintetico recusado: ${result.ok ? '' : result.message}`)
    if (!result.ok) throw new Error('unreachable')
    return result.value
}

function registryWith(inventory: NativeProjectInventory, overrides: Record<string, unknown> = {}): PresetTemplateRegistry {
    const raw = {
        schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION,
        kind: PRESET_REGISTRY_KIND,
        entries: [
            {
                presetId: 'pc-teste',
                presetVersion: '1.0.0',
                tenant: 'marca-salao',
                project: 'renderers/hyperframes/compositions/marca-salao/pc-teste',
                engineVersion: PRESET_PINNED_ENGINE_VERSION,
                contentSha256: inventory.contentSha256,
                rawSha256: inventory.rawSha256 === inventory.contentSha256 ? inventory.rawSha256 : null,
                files: inventory.files.length,
                registeredIn: 'a29bbf4b1f673e8a3820909a95374c54344f51f2',
                evidence: 'docs/planejamento/R42-FASE-I.md',
                ...overrides,
            },
        ],
    }
    const parsed = parsePresetTemplateRegistry(raw)
    assert.ok(parsed.ok, `registro valido recusado: ${parsed.ok ? '' : `${parsed.failureCode} ${parsed.message}`}`)
    if (!parsed.ok) throw new Error('unreachable')
    return parsed.value
}

function manifestOf(
    inventory: NativeProjectInventory,
    overrides: { definition?: PresetDefinition; instance?: PresetInstance; variables?: Record<string, unknown>; media?: PresetInstanceMediaDigest[]; jobId?: string; generatedAt?: string; derived?: NativeProjectInventory | null } = {},
): PresetInstanceManifest {
    const result = buildPresetInstanceManifest({
        definition: overrides.definition ?? acceptedDefinition(),
        instance: overrides.instance ?? instanceWith(),
        variables: (overrides.variables ?? { titulo: 'Agenda do dia', captura: 'midia/captura.png' }) as Record<string, never>,
        templateInventory: inventory,
        media: overrides.media ?? [mediaDigest()],
        jobId: overrides.jobId ?? 'job-0001',
        generatedAt: overrides.generatedAt ?? '2026-12-07T00:00:00.000Z',
    })
    assert.ok(result.ok, `manifesto valido recusado: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}: ${result.message}`}`)
    if (!result.ok) throw new Error('unreachable')
    return result.value
}

function rejected(
    manifest: PresetInstanceManifest,
    context: Parameters<typeof verifyPresetInstanceManifest>[1],
): { code: PresetIntegrityFailureCode; subject: string | null; message: string } {
    const result = verifyPresetInstanceManifest(manifest, context)
    assert.ok(!result.ok, 'a conferencia deveria recusar este manifesto')
    if (result.ok) throw new Error('unreachable')
    return { code: result.failureCode, subject: result.subject, message: result.message }
}

/** Codigo de recusa de uma leitura que deveria ser aceita; `null` quando o caso e valido. */
type AnyResult = { ok: true } | { ok: false; failureCode: string }
function codeOf(result: AnyResult): string | null {
    return result.ok ? null : result.failureCode
}
const dirCode = (target: string): string | null => codeOf(hashNativeProjectDirectory(target))
const registryCode = (raw: unknown): string | null => codeOf(parsePresetTemplateRegistry(raw))
const verifyCode = (manifest: PresetInstanceManifest, context: Parameters<typeof verifyPresetInstanceManifest>[1]): string | null => codeOf(verifyPresetInstanceManifest(manifest, context))

/* ---------------------------------------------------------------------------- I.3: ordem */

test('I.3: serializacao canonica ignora a ordem dos campos e preserva a ordem dos arrays', () => {
    assert.equal(canonicalJsonText({ b: 1, a: 2 }), '{"a":2,"b":1}')
    assert.equal(canonicalJsonText({ b: { y: 1, x: 2 }, a: [3, 1, 2] }), '{"a":[3,1,2],"b":{"x":2,"y":1}}')
    assert.equal(canonicalJsonText([1, 2]), canonicalJsonText([2, 1].reverse()))
    assert.notEqual(canonicalJsonText([1, 2]), canonicalJsonText([2, 1]), 'trocar ordem de array e trocar conteudo')
    assert.equal(canonicalJsonText({ z: 'ação ✓', a: 'b' }), '{"a":"b","z":"ação ✓"}')
    assert.equal(canonicalJsonText({ n: null, b: false, s: '', z: 0 }), '{"b":false,"n":null,"s":"","z":0}')
})

test('I.3: serializacao canonica recusa o que nao tem forma JSON estavel', () => {
    assert.throws(() => canonicalJsonText({ a: undefined }), /valor ausente/)
    assert.throws(() => canonicalJsonText(Number.NaN), /nao finito/)
    assert.throws(() => canonicalJsonText(Number.POSITIVE_INFINITY), /nao finito/)
    assert.throws(() => canonicalJsonText(10n), /bigint/)
    assert.throws(() => canonicalJsonText(() => 1), /function/)
    assert.throws(() => canonicalJsonText(Symbol('x')), /symbol/)
    assert.throws(() => canonicalJsonText(new Date()), /relogio/)
    assert.throws(() => canonicalJsonText(new Map()), /colecao nativa/)
    const circular: Record<string, unknown> = {}
    circular.self = circular
    assert.throws(() => canonicalJsonText(circular), /circular/)
})

test('I.3: o hash dos parametros nao depende da ordem nem da serializacao do chamador', () => {
    const primeiro = paramsCanonicalSha256({ titulo: 'Agenda do dia', captura: 'midia/captura.png' })
    const segundo = paramsCanonicalSha256({ captura: 'midia/captura.png', titulo: 'Agenda do dia' })
    assert.equal(primeiro, segundo)
    assert.notEqual(primeiro, paramsCanonicalSha256({ titulo: 'Agenda de amanha', captura: 'midia/captura.png' }))
    assert.match(primeiro, /^[0-9a-f]{64}$/)
})

/* ------------------------------------------------------------------ I.3: LF, CRLF, bins */

test('I.3: o agregado nao depende da ordem em que as entradas chegam', () => {
    const entries = [
        { path: 'b.html', bytes: Buffer.from('<b>\n', 'utf8') },
        { path: 'a.html', bytes: Buffer.from('<a>\n', 'utf8') },
        { path: 'c.html', bytes: Buffer.from('<c>\n', 'utf8') },
    ]
    const forward = nativeProjectDigest(entries, 'raw')
    const backward = nativeProjectDigest([...entries].reverse(), 'raw')
    assert.equal(forward, backward)
    assert.equal(forward, digestOf(entries))
})

test('I.3: paridade byte a byte com o algoritmo do gate em Python', () => {
    const entries = [
        { path: 'index.html', bytes: Buffer.from('<!doctype html>\n', 'utf8') },
        { path: 'assets/provenance.json', bytes: Buffer.from('{"a":1}\n', 'utf8') },
        { path: 'vendor/lib.js', bytes: Buffer.from('var x = 1;\n', 'utf8') },
        { path: 'vendor/logo.png', bytes: Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0x00]) },
    ]
    assert.equal(nativeProjectDigest(entries, 'raw'), digestOf(entries))
})

test('I.3: texto CRLF e texto LF tem o mesmo digest de conteudo e digests crus diferentes', () => {
    const lf = syntheticProject('gemeo-lf')
    const crlf = syntheticProject('gemeo-crlf', { lineEndings: 'crlf' })
    assert.equal(lf.rawSha256, lf.contentSha256, 'projeto com pin de linha: cru == conteudo')
    assert.notEqual(crlf.rawSha256, crlf.contentSha256, 'checkout CRLF: o digest cru da estacao difere do conteudo')
    assert.equal(crlf.contentSha256, lf.contentSha256, 'a identidade de conteudo atravessa o final de linha')
    assert.deepEqual(crlf.files.map((file) => file.path), lf.files.map((file) => file.path), 'o inventario lista os mesmos caminhos na mesma ordem')
    assert.deepEqual(lf.files.map((file) => file.path), [
        'assets/provenance.json',
        'compositions/s1.html',
        'index.html',
        'vendor/lib.js',
        'vendor/logo.png',
    ], 'o inventario e relativo a raiz do projeto, como no gate de producao')
    for (let index = 0; index < crlf.files.length; index += 1) {
        const left = crlf.files[index]
        const right = lf.files[index]
        assert.ok(left && right)
        const convertedByCheckout = /\.html$|\.json$/.test(left.path)
        assert.equal(left.contentSha256, right.contentSha256, left.path)
        if (convertedByCheckout) assert.notEqual(left.rawSha256, right.rawSha256, `${left.path}: cru depende da estacao`)
        else assert.equal(left.rawSha256, right.rawSha256, `${left.path}: -text no checkout, entao byte a byte nas duas estacoes`)
    }

    const outraCopiao = syntheticProject('gemeo-copia-crlf', { lineEndings: 'crlf' })
    assert.equal(outraCopiao.contentSha256, crlf.contentSha256, 'o nome do diretorio nao entra no agregado: conteudo igual e o mesmo template')
})

test('I.3: binario e JS vendorizado nao sao reescritos pela projecao de conteudo', () => {
    const dir = projectDir('binarios')
    writeAt(dir, 'index.html', '<html></html>\n')
    const png = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0x0d, 0x0a])
    const js = Buffer.from('var x = 1;\r\nvar y = 2;\r\n', 'latin1')
    writeAt(dir, 'assets/logo.png', png)
    writeAt(dir, 'vendor/lib.js', js)
    const result = hashNativeProjectDirectory(dir)
    assert.ok(result.ok)
    if (!result.ok) throw new Error('unreachable')
    const byPath = new Map(result.value.files.map((file) => [file.path, file]))
    assert.equal(byPath.get('assets/logo.png')?.contentSha256, byPath.get('assets/logo.png')?.rawSha256)
    assert.equal(byPath.get('assets/logo.png')?.rawSha256, sha256Hex(png))
    assert.equal(byPath.get('vendor/lib.js')?.contentSha256, byPath.get('vendor/lib.js')?.rawSha256, '.js fica fora da projecao de texto')
    assert.equal(byPath.get('vendor/lib.js')?.rawSha256, sha256Hex(js))
})

test('I.3: normalizacao remove CR antes de LF e preserva CR isolado', () => {
    assert.equal(normalizeLineEndings(Buffer.from('a\r\nb\rc\r\n', 'latin1')).toString('latin1'), 'a\nb\rc\n')
    assert.equal(normalizeLineEndings(Buffer.from('sem CR', 'utf8')).toString('utf8'), 'sem CR')
    assert.equal(normalizeLineEndings(Buffer.from('', 'utf8')).length, 0, 'arquivo vazio atravessa')
    assert.equal(normalizeLineEndings(Buffer.from('\r\n', 'latin1')).toString('latin1'), '\n')
    // Paridade com o adaptador HyperFrames: `TEXT_FILE` e a formula do hash que a allowlist do
    // tenant confronta em runtime (`hashNativeProject` -> `validateNativeProjectHash`).
    const adapterSource = readFileSync(path.join(REPO_ROOT, 'renderers', 'hyperframes', 'adapter', 'native-project.mjs'), 'utf8')
    const line = adapterSource.split('\n').find((item) => item.trimStart().startsWith('const TEXT_FILE =')) ?? ''
    const declaration = /\(\?:([^)]*)\)/.exec(line)
    assert.ok(declaration, 'o adaptador mudou a forma de declarar TEXT_FILE: revalidar a projecao de conteudo')
    const adapterExtensions = [...new Set((declaration?.[1] ?? '')
        .split('|')
        .flatMap((token) => (token.endsWith('?') ? [token.slice(0, -1), token.slice(0, -2)] : [token]))
        .map((token) => `.${token.toLowerCase()}`))]
    assert.deepEqual([...NATIVE_TEXT_EXTENSIONS].sort(), adapterExtensions.sort(), 'a projecao de conteudo precisa cobrir as mesmas extensoes do adaptador')
    assert.ok(!(NATIVE_TEXT_EXTENSIONS as readonly string[]).includes('.srt'), 'o adaptador nao normaliza .srt: legenda VIDEO CLEAN vive fora do projeto nativo')
    assert.ok(!(NATIVE_TEXT_EXTENSIONS as readonly string[]).includes('.js'), 'JS vendorizado tem CRLF proprio revisado no hash historico')
})

test('I.3: o diretorio de trabalho do motor fica fora do inventario', () => {
    const dir = projectDir('com-work')
    writeAt(dir, 'index.html', '<html></html>\n')
    writeAt(dir, 'compositions/s1.html', '<div></div>\n')
    const limpo = hashNativeProjectDirectory(dir)
    assert.ok(limpo.ok)
    if (!limpo.ok) throw new Error('unreachable')
    writeAt(dir, `${NATIVE_EXCLUDED_DIRECTORY}/cache.json`, '{"state":"sujo"}\n')
    writeAt(dir, `${NATIVE_EXCLUDED_DIRECTORY}/frames/0001.png`, Buffer.from([0x89, 0x50, 0x4e, 0x47]))
    const sujo = hashNativeProjectDirectory(dir)
    assert.ok(sujo.ok)
    if (!sujo.ok) throw new Error('unreachable')
    assert.deepEqual(sujo.value.files.map((file) => file.path), limpo.value.files.map((file) => file.path))
    assert.equal(sujo.value.contentSha256, limpo.value.contentSha256)
    assert.equal(sujo.value.rawSha256, limpo.value.rawSha256)
})

/* -------------------------------------------------------------- inventario fisico real */

test('I.3: caminho relativo, arquivo ausente e indice faltando sao recusados', () => {
    assert.equal(dirCode('renderers/relativo'), 'PRESET_INTEGRITY_DIRECTORY_INVALID')
    assert.equal(dirCode(path.join(TEMP_ROOT, 'nao-existe')), 'PRESET_INTEGRITY_DIRECTORY_INVALID')
    const dir = projectDir('sem-indice')
    writeAt(dir, 'compositions/s1.html', '<div></div>\n')
    assert.equal(dirCode(dir), 'PRESET_INTEGRITY_INDEX_MISSING')
    assert.equal(dirCode(path.join(dir, 'compositions', 's1.html')), 'PRESET_INTEGRITY_DIRECTORY_INVALID', 'caminho que nao e diretorio')
    assert.equal(dirCode(''), 'PRESET_INTEGRITY_DIRECTORY_INVALID')
    assert.equal(dirCode('   '), 'PRESET_INTEGRITY_DIRECTORY_INVALID')
})

test('I.3: symlink ou junction dentro do projeto nativo reprova a conferencia', () => {
    const dir = projectDir('com-symlink')
    writeAt(dir, 'index.html', '<html></html>\n')
    writeAt(dir, 'assets/real.png', Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))
    try {
        if (process.platform === 'win32') {
            symlinkSync(path.join(dir, 'assets'), path.join(dir, 'atalho'), 'junction')
        } else {
            symlinkSync(path.join(dir, 'assets', 'real.png'), path.join(dir, 'atalho.png'))
        }
        assert.equal(dirCode(dir), 'PRESET_INTEGRITY_SYMLINK_FORBIDDEN')
    } catch (error) {
        assert.ok((error as NodeJS.ErrnoException).code === 'EPERM', `criacao de symlink sem a permissao prevista: ${String(error)}`)
    }
})

/* ------------------------------------------------------------------ arvoes reais da main */

test('I.3: os projetos verificados com pin de linha reproduzem o hash registrado em qualquer estacao', () => {
    // HF-FIRST-01A: a composicao r41-candidato-c e pacote de campanha das PRs
    // #58/#59 e nao integra esta branch; o pin dela permanece na branch de
    // origem. Aqui entram os templates do inventario aprovado cujo registro e
    // allowlist conferem com o conteudo versionado (base e V2).
    // O V2 3620f77806f9d88e54f2df51ffbe89acc98cf0bdf5ee1ffc8265cb116f1d3d72
    // depende de HTML em LF e vendor/gsap.min.js em CRLF, fixados no .gitattributes.
    assert.deepEqual(VERIFIED_PRESETS.map((preset) => preset.presetId), [
        'pc-saas-product-showcase',
        'pc-saas-product-showcase-v2',
    ])
    for (const expected of VERIFIED_PRESETS) {
        const result = hashNativeProjectDirectory(path.join(NATIVE_BASE, expected.presetId))
        assert.ok(result.ok, `${expected.presetId} recusado: ${result.ok ? '' : `${result.failureCode} ${result.message}`}`)
        if (!result.ok) continue
        assert.equal(result.value.files.length, expected.files, `${expected.presetId} mudou de quantidade de arquivos`)
        assert.equal(result.value.contentSha256, expected.contentSha256, `${expected.presetId}: digest de conteudo`)
        assert.equal(result.value.rawSha256, expected.rawSha256, `${expected.presetId}: o checkout desta estacao deve bater com o conteudo (pin de linha)`)
    }
})

test('AUD-01.2 BLOCKED: o preset V2 Compact tem registro defasado e exige decisao do titular', () => {
    const blocked = BLOCKED_PRESETS.find((preset) => preset.presetId === 'pc-saas-product-showcase-v2-compact')
    assert.ok(blocked, 'o inventario auditado precisa identificar o Compact como bloqueado')
    assert.equal(BLOCKED_PRESETS.length, 1, 'somente o Compact esta bloqueado neste snapshot')
    if (!blocked) throw new Error('unreachable')

    const registry = parsePresetTemplateRegistry(JSON.parse(readFileSync(REGISTRY_FILE, 'utf8')))
    assert.ok(registry.ok)
    if (!registry.ok) throw new Error('unreachable')
    const registryEntry = registry.value.entries.find(
        (entry) => entry.presetId === blocked.presetId && entry.presetVersion === blocked.version,
    )
    assert.ok(registryEntry, 'o registro ainda contem a entrada antiga do Compact')
    if (!registryEntry) throw new Error('unreachable')

    const real = hashNativeProjectDirectory(path.join(NATIVE_BASE, blocked.presetId))
    assert.ok(real.ok, `Compact recusado na leitura: ${real.ok ? '' : `${real.failureCode} ${real.message}`}`)
    if (!real.ok) throw new Error('unreachable')
    assert.equal(real.value.files.length, blocked.files)
    assert.equal(
        real.value.contentSha256,
        blocked.observedContentSha256,
        'hash de conteudo atual do Compact (pos-ae44bc21); qualquer mudanca exige nova auditoria',
    )
    assert.equal(real.value.rawSha256, blocked.observedContentSha256, 'pins de linha tornam raw e conteudo iguais')

    assert.equal(registryEntry.contentSha256, blocked.contentSha256, 'registro conserva o hash pre-ae44bc21')
    assert.equal(registryEntry.rawSha256, blocked.rawSha256)
    assert.notEqual(
        real.value.contentSha256,
        registryEntry.contentSha256,
        'registro e allowlist estao defasados: decisao do titular pendente',
    )

    const guardrails = JSON.parse(readFileSync(TENANT_GUARDRAILS, 'utf8')) as {
        hyperframes: { nativeProjectScope: string; nativeProjectSha256Allowlist: string[] }
    }
    const allowlist = guardrails.hyperframes.nativeProjectSha256Allowlist
    assert.equal(allowlist.includes(blocked.contentSha256), true, 'hash antigo continua allowlisted ate decisao explicita')
    assert.equal(allowlist.includes(real.value.contentSha256), false, 'o hash atual nao pode ser adicionado sem autorizacao registrada do titular')
    assert.deepEqual(allowlist, TENANT_ALLOWLIST_SHA256, 'a allowlist permanece exatamente no snapshot auditado')

    const definition = acceptedDefinition({
        id: blocked.presetId,
        composition: { tenant: 'marca-salao', project: blocked.project },
    })
    const manifest = manifestOf(real.value, {
        definition,
        instance: instanceWith({ presetId: blocked.presetId }),
    })
    assert.equal(manifest.template.contentSha256, real.value.contentSha256)
    const conferida = verifyPresetInstanceManifest(manifest, {
        registry: registry.value,
        templateInventory: real.value,
        tenantPolicy: { scope: guardrails.hyperframes.nativeProjectScope, allowlist },
    })
    assert.equal(
        codeOf(conferida),
        'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED',
        'o Compact atual nao confere contra o registro real; integracao fica BLOCKED',
    )
})

test('I.3/I.4: projetos antigos sem pin de linha seguem aceitos pela projecao de conteudo', () => {
    const guardrails = JSON.parse(readFileSync(TENANT_GUARDRAILS, 'utf8')) as {
        hyperframes: { nativeProjectSha256Allowlist: string[] }
    }
    const allowlist = guardrails.hyperframes.nativeProjectSha256Allowlist
    assert.deepEqual(
        allowlist,
        TENANT_ALLOWLIST_SHA256,
        'a allowlist e exatamente o snapshot auditado, com hashes historicos e pendencias preservados',
    )
    for (const name of ['ns001-hf-v1', 'ns001-hf-v11', 'reel-v4']) {
        const result = hashNativeProjectDirectory(path.join(NATIVE_BASE, name))
        assert.ok(result.ok, `${name} recusado: ${result.ok ? '' : result.message}`)
        if (!result.ok) continue
        assert.ok(allowlist.includes(result.value.contentSha256), `${name}: conteudo ${result.value.contentSha256} fora da allowlist`)
    }
})

test('I.1: o registro carrega exatamente o inventario aprovado e seus metadados', () => {
    const parsed = parsePresetTemplateRegistry(JSON.parse(readFileSync(REGISTRY_FILE, 'utf8')))
    assert.ok(parsed.ok, `registro recusado: ${parsed.ok ? '' : `${parsed.failureCode} ${parsed.message}`}`)
    if (!parsed.ok) throw new Error('unreachable')
    assert.equal(parsed.value.entries.length, APPROVED_INSTALLED_PRESETS.length)
    for (const [index, expected] of APPROVED_INSTALLED_PRESETS.entries()) {
        const entry: PresetTemplateRegistry['entries'][number] | undefined = parsed.value.entries[index]
        assert.ok(entry, `o registro precisa ter a entrada de ${expected.presetId}@${expected.version}`)
        if (!entry) continue
        assert.equal(entry.presetId, expected.presetId)
        assert.equal(entry.presetVersion, expected.version)
        assert.equal(entry.tenant, 'marca-salao')
        assert.equal(entry.project, expected.project)
        assert.equal(entry.engineVersion, PRESET_PINNED_ENGINE_VERSION)
        assert.equal(entry.contentSha256, expected.contentSha256)
        assert.equal(entry.rawSha256, expected.rawSha256)
        assert.equal(entry.files, expected.files)
        assert.equal(entry.registeredIn, expected.registeredIn)
        assert.equal(entry.evidence, expected.evidence)
    }
})

test('I.4: a allowlist do tenant coincide com o snapshot auditado e preserva os hashes autorizados', () => {
    const guardrails = JSON.parse(readFileSync(TENANT_GUARDRAILS, 'utf8')) as {
        hyperframes: { nativeProjectScope: string; nativeProjectSha256Allowlist: string[] }
    }
    assert.equal(guardrails.hyperframes.nativeProjectScope, 'internal-draft')
    assert.deepEqual(
        guardrails.hyperframes.nativeProjectSha256Allowlist,
        TENANT_ALLOWLIST_SHA256,
        'allowlist exata: hash novo, removido ou trocado exige revisao explicita',
    )
    assert.deepEqual(
        TENANT_ALLOWLIST_AUDIT.map((entry) => entry.hash),
        TENANT_ALLOWLIST_SHA256,
        'o snapshot auditado mantem origem e veredito de cada um dos oito hashes',
    )
    // HF-FIRST-02 (autorizacao expressa do titular para o render sintetico):
    // a composicao base ganhou narration-pt-br.txt e entrou na allowlist; o
    // escopo segue internal-draft.
    assert.ok(
        guardrails.hyperframes.nativeProjectSha256Allowlist.includes('8bf0e9dcca176b21a37afea850c56e3c69d0c6bfc693f0595544dcab470c1080'),
        'hash revisado do preset pc-saas-product-showcase deve estar allowlisted',
    )
    // Identidade do V2: hash de conteudo 3620f778... (HTML LF + GSAP CRLF).
    assert.ok(
        guardrails.hyperframes.nativeProjectSha256Allowlist.includes('3620f77806f9d88e54f2df51ffbe89acc98cf0bdf5ee1ffc8265cb116f1d3d72'),
        'hash do preset pc-saas-product-showcase-v2 deve estar allowlisted',
    )
})

/* ------------------------------------------------------------------------ I.2: o registro */

test('I.1: o registro recusa entrada malformada em vez de virar cheque em branco', () => {
    const inventory = syntheticProject('registro')
    const entryBase = (): Record<string, unknown> => ({
        presetId: 'pc-teste',
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        project: 'renderers/hyperframes/compositions/marca-salao/pc-teste',
        engineVersion: PRESET_PINNED_ENGINE_VERSION,
        contentSha256: inventory.contentSha256,
        rawSha256: inventory.rawSha256,
        files: inventory.files.length,
        registeredIn: 'a29bbf4b1f673e8a3820909a95374c54344f51f2',
        evidence: 'docs/planejamento/R42-FASE-I.md',
    })
    const base = (entries: unknown[]) => ({
        schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION,
        kind: PRESET_REGISTRY_KIND,
        entries,
    })
    const one = (overrides: Record<string, unknown> = {}) => [Object.assign(entryBase(), overrides)]
    const entryWith = (overrides: Record<string, unknown> = {}) => registryCode(base(one(overrides)))

    assert.equal(registryCode(null), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(registryCode([]), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(parsePresetTemplateRegistry(Object.assign(base(one()), { extra: 1 }))), 'PRESET_INTEGRITY_UNKNOWN_FIELD')
    assert.equal(registryCode(Object.assign(base(one()), { kind: 'outra-coisa' })), 'PRESET_INTEGRITY_KIND_INVALID')
    assert.equal(registryCode(Object.assign(base(one()), { schemaVersion: 2 })), 'PRESET_INTEGRITY_SCHEMA_VERSION_UNSUPPORTED')
    assert.equal(registryCode(base([{ ...entryBase(), extra: 1 }])), 'PRESET_INTEGRITY_UNKNOWN_FIELD')
    assert.equal(entryWith({ presetId: 'PcTeste' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ presetVersion: '1.0' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ tenant: 'Marca Salao' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ project: 'renderers/hyperframes/compositions/other/pc-teste' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ project: '/etc/passwd' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ project: 'index.html' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ engineVersion: '' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ contentSha256: inventory.contentSha256.toUpperCase() }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ rawSha256: sha256Hex('outro') }), 'PRESET_INTEGRITY_INPUT_INVALID', 'raw divergente do conteudo so vale em projeto com pin de linha')
    assert.equal(entryWith({ rawSha256: null }), null, 'estacao sem pin de linha registra somente o conteudo')
    assert.equal(entryWith({ files: 0 }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ registeredIn: 'ontem' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith({ evidence: '' }), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(entryWith(), null, 'caso base valido')
    assert.equal(
        registryCode(base([entryBase(), Object.assign(entryBase(), { presetId: 'pc-outra-teste' })])),
        'PRESET_INTEGRITY_INPUT_INVALID',
        'dois templates com o mesmo conteudo criam ambiguidade de procedencia',
    )
})

/* --------------------------------------------------------------------- I.1/I.2: manifesto */

test('I.2: o manifesto traz as nove origens e e canonico por construcao', () => {
    const inventory = syntheticProject('manifesto')
    const manifest = manifestOf(inventory)
    assert.equal(manifest.schemaVersion, PRESET_INTEGRITY_SCHEMA_VERSION)
    assert.equal(manifest.kind, PRESET_MANIFEST_KIND)
    assert.equal(manifest.instanciator.id, PRESET_INSTANCIATOR_ID)
    assert.match(manifest.preset.definitionSha256, /^[0-9a-f]{64}$/)
    assert.equal(manifest.template.engine, 'hyperframes')
    assert.equal(manifest.template.engineVersion, PRESET_PINNED_ENGINE_VERSION)
    assert.equal(manifest.template.contentSha256, inventory.contentSha256)
    assert.equal(manifest.template.files, inventory.files.length)
    assert.equal(manifest.instance.tenant, 'marca-salao')
    assert.deepEqual(manifest.instance.profileIds, ['facebook-reels-video', 'instagram-reels-video'])
    assert.match(manifest.paramsSha256, /^[0-9a-f]{64}$/)
    assert.deepEqual(manifest.media.map((item) => item.slotId), ['captura'])
    assert.equal(manifest.derivedComposition, null)
    assert.equal(manifest.work.jobId, 'job-0001')
    assert.match(manifest.integrityDigest, /^[0-9a-f]{64}$/)
    assert.match(manifest.documentSha256, /^[0-9a-f]{64}$/)
})

test('I.3: dois jobs da mesma instancia tem o mesmo digest de integridade', () => {
    const inventory = syntheticProject('volatil')
    const primeiro = manifestOf(inventory, { jobId: 'job-1111', generatedAt: '2026-12-07T00:00:00.000Z' })
    const segundo = manifestOf(inventory, { jobId: 'job-2222', generatedAt: '2026-12-07T09:30:00.000Z' })
    assert.equal(primeiro.integrityDigest, segundo.integrityDigest, 'trabalho nao faz parte do conteudo')
    assert.notEqual(primeiro.documentSha256, segundo.documentSha256, 'o documento completo continua identificavel')

    const outroTitulo = manifestOf(inventory, { variables: { titulo: 'Outro titulo', captura: 'midia/captura.png' } })
    assert.notEqual(primeiro.integrityDigest, outroTitulo.integrityDigest, 'parametro e conteudo')

    const outraMidia = manifestOf(inventory, { media: [mediaDigest({ sha256: sha256Hex('bytes-diferentes') })] })
    assert.notEqual(primeiro.integrityDigest, outraMidia.integrityDigest, 'trocar os bytes da midia troca o manifesto')

    const trocada = manifestOf(inventory, { media: [mediaDigest({ slotId: 'captura', path: 'midia/outra.png' })] })
    assert.notEqual(primeiro.mediaSetSha256, trocada.mediaSetSha256)
})

test('I.2: a ordem das midias nao muda o agregado e o campo extra e recusado', () => {
    const inventory = syntheticProject('midias')
    const definition = acceptedDefinition({
        mediaSlots: [
            imageSlot({ id: 'captura' }),
            imageSlot({ id: 'retrato', purpose: 'Retrato da equipe', onMissing: 'authored-fallback', required: false }),
        ],
    })
    const instance = instanceWith({
        media: [
            { slotId: 'captura', type: 'image', path: 'midia/captura.png', origin: 'screen-capture' },
            { slotId: 'retrato', type: 'image', path: 'midia/retrato.png', origin: 'tenant-asset-library' },
        ],
    })
    const primeiro = mediaDigest()
    const segundo = mediaDigest({ slotId: 'retrato', path: 'midia/retrato.png', origin: 'tenant-asset-library', sha256: sha256Hex('retrato') })
    const a = manifestOf(inventory, { definition, instance, variables: { titulo: 'Agenda do dia', captura: primeiro.path, retrato: segundo.path }, media: [primeiro, segundo] })
    const b = manifestOf(inventory, { definition, instance, variables: { titulo: 'Agenda do dia', retrato: segundo.path, captura: primeiro.path }, media: [segundo, primeiro] })
    assert.equal(a.integrityDigest, b.integrityDigest, 'midia em ordem diferente e a mesma instancia')
    assert.deepEqual(a.media.map((item) => item.slotId), ['captura', 'retrato'])
    assert.equal(a.mediaSetSha256, mediaSetCanonicalSha256([segundo, primeiro]))

    const injetado = { ...a, estranho: 1 } as PresetInstanceManifest
    assert.equal(codeOf(verifyPresetInstanceManifest(injetado, { registry: registryWith(inventory) })), 'PRESET_INTEGRITY_UNKNOWN_FIELD')
    const blocoSujo = { ...a, work: { ...a.work, jobId: 'job-1111', extra: 'x' } } as PresetInstanceManifest
    assert.equal(codeOf(verifyPresetInstanceManifest(blocoSujo, { registry: registryWith(inventory) })), 'PRESET_INTEGRITY_UNKNOWN_FIELD')
})

test('I.1: a construcao recusa instancia que nao fecha com a definicao', () => {
    const inventory = syntheticProject('construir')
    const attempt = (overrides: Record<string, unknown>) => buildPresetInstanceManifest({
        definition: acceptedDefinition(),
        instance: instanceWith(),
        variables: { titulo: 'Agenda do dia', captura: 'midia/captura.png' },
        templateInventory: inventory,
        media: [mediaDigest()],
        jobId: 'job-0001',
        generatedAt: '2026-12-07T00:00:00.000Z',
        ...overrides,
    })
    assert.equal(codeOf(attempt({ instance: instanceWith({ presetId: 'pc-outra' }) })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ instance: instanceWith({ tenant: 'other-tenant' }) })), 'PRESET_INTEGRITY_TENANT_MISMATCH')
    assert.equal(codeOf(attempt({ templateProject: 'renderers/hyperframes/compositions/marca-salao/pc-outra' })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ jobId: '   ' })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ generatedAt: 'ontem' })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ media: [mediaDigest({ slotId: 'inexistente' })] })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ media: [mediaDigest({ type: 'video' })] })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ media: [mediaDigest({ sha256: 'NAO-HEX' })] })), 'PRESET_INTEGRITY_INPUT_INVALID')
    assert.equal(codeOf(attempt({ media: [] })), 'PRESET_INTEGRITY_INPUT_INVALID')
    const semIndice = { ...inventory, files: inventory.files.filter((file) => file.path !== 'index.html') }
    assert.equal(codeOf(attempt({ templateInventory: semIndice })), 'PRESET_INTEGRITY_INDEX_MISSING')
})

/* ---------------------------------------------------------------- I.4: conferencia e trava */

test('I.4: o caminho feliz declara o que foi conferido e o que ficou de fora', () => {
    const inventory = syntheticProject('feliz')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    const variables = { titulo: 'Agenda do dia', captura: 'midia/captura.png' }
    const result = verifyPresetInstanceManifest(manifest, {
        registry,
        variables,
        templateInventory: inventory,
        mediaSha256BySlot: { captura: (manifest.media[0] ?? { sha256: "" }).sha256 },
        tenantPolicy: { scope: 'internal-draft', allowlist: [inventory.contentSha256] },
    })
    assert.ok(result.ok, `conferencia recusada: ${result.ok ? '' : `${result.failureCode} ${result.message}`}`)
    if (!result.ok) throw new Error('unreachable')
    assert.deepEqual(result.value.checked, [
        'integrityDigest',
        'documentSha256',
        'template-registry',
        'engine',
        'tenant-identity',
        'media-set',
        'params',
        'media-bytes',
        'template-rehash',
        'tenant-allowlist',
    ])
    assert.deepEqual(result.value.unverified, ['PRESET_DERIVED_COMPOSITION_NOT_MATERIALIZED'])
    assert.equal(result.value.templateAuthorization, 'allowlisted')

    const minima = verifyPresetInstanceManifest(manifest, { registry })
    assert.ok(minima.ok)
    if (!minima.ok) throw new Error('unreachable')
    assert.deepEqual(minima.value.checked, ['integrityDigest', 'documentSha256', 'template-registry', 'engine', 'tenant-identity', 'media-set'])
    assert.deepEqual(minima.value.unverified, [
        'PRESET_PARAMS_NOT_RECOMPUTED',
        'PRESET_MEDIA_BYTES_NOT_REHASHED',
        'PRESET_TEMPLATE_TREE_NOT_REHASHED',
        'PRESET_DERIVED_COMPOSITION_NOT_MATERIALIZED',
        'PRESET_TENANT_ALLOWLIST_NOT_CHECKED',
    ])
    assert.equal(minima.value.templateAuthorization, 'not-checked')
})

test('I.4: digest adulterado ou metadado volatil infiltrado reprova antes de qualquer liberasao', () => {
    const inventory = syntheticProject('digest')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    assert.equal(codeOf(verifyPresetInstanceManifest({ ...manifest, integrityDigest: sha256Hex('outro') }, { registry })), 'PRESET_INTEGRITY_DIGEST_MISMATCH')
    assert.equal(codeOf(verifyPresetInstanceManifest({ ...manifest, documentSha256: sha256Hex('outro') }, { registry })), 'PRESET_INTEGRITY_DIGEST_MISMATCH')
    const rehashSujo = { ...manifest, template: { ...manifest.template, contentSha256: sha256Hex('mudado') } }
    assert.equal(codeOf(verifyPresetInstanceManifest(rehashSujo as PresetInstanceManifest, { registry })), 'PRESET_INTEGRITY_DIGEST_MISMATCH')
    const jobIdTrocado = { ...manifest, work: { ...manifest.work, jobId: 'job-9999' } } as PresetInstanceManifest
    assert.equal(codeOf(verifyPresetInstanceManifest(jobIdTrocado, { registry })), 'PRESET_INTEGRITY_DIGEST_MISMATCH', 'o documento assinado nao aceita job diferente')
    const workVazio = { ...manifest, work: { ...manifest.work, jobId: '   ' } } as PresetInstanceManifest
    assert.equal(codeOf(verifyPresetInstanceManifest(workVazio, { registry })), 'PRESET_INTEGRITY_INPUT_INVALID')
    const infiltrado = { ...manifest, template: { ...manifest.template, jobId: 'job-9999' } } as PresetInstanceManifest
    assert.equal(codeOf(verifyPresetInstanceManifest(infiltrado, { registry })), 'PRESET_INTEGRITY_VOLATILE_FIELD', 'metadado de trabalho nao entra na projecao de integridade')
})

test('I.2: o agregado de midias e reconferido mesmo quando o documento e re-assinado', () => {
    // Ramo que a Fase I declarava inalcancavel. `integrityTextOf` e privado, mas as pecas da
    // projecao sao exportadas (`canonicalJsonText` + `sha256Hex`), entao um chamador externo
    // pode re-assinar os dois digests de um corpo adulterado: e exatamente o que um fluxo
    // compilado a partir do modulo faz. Aqui a adulteracao e a lista de midias, deixando o
    // `mediaSetSha256` original — os digests batem e o agregado tem de reprovar.
    const inventory = syntheticProject('agregado-midia')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    const captura = manifest.media[0]
    assert.ok(captura !== undefined, 'o manifesto da instancia sintetico tem a midia do slot captura')
    const { integrityDigest: _assinado, documentSha256: _documento, work, ...body } = manifest
    const mediaSuja = [{ ...captura, sha256: sha256Hex('outros-bytes-de-captura') }]
    const corpoAdulterado = { ...body, media: mediaSuja }
    const integrityDigest = sha256Hex(canonicalJsonText(corpoAdulterado))
    const documentSha256 = sha256Hex(canonicalJsonText({ ...corpoAdulterado, work, integrityDigest }))
    const tampered = { ...corpoAdulterado, work, integrityDigest, documentSha256 } as PresetInstanceManifest

    assert.equal(tampered.mediaSetSha256, manifest.mediaSetSha256, 'o agregado registrado ficou para tras, como num manifesto editsado')
    assert.notEqual(tampered.mediaSetSha256, mediaSetCanonicalSha256(mediaSuja), 'a lista adulterada nao reproduz o agregado')

    // Se a re-assinatura estivesse errada, o ramo alcançado seria DIGEST_MISMATCH; o codigo
    // abaixo e a prova de que os dois digests foram aceitos e o agregado reprovo depois.
    const recusado = rejected(tampered, { registry })
    assert.equal(recusado.code, 'PRESET_INTEGRITY_MEDIA_SET_MISMATCH')
    assert.equal(recusado.subject, 'mediaSetSha256')
    assert.match(recusado.message, /agregado/)

    // O controle positivo: a mesma instancia sem adulteracao passa e declara `media-set`.
    const limpo = verifyPresetInstanceManifest(manifest, { registry })
    assert.ok(limpo.ok, `manifesto integro recusado: ${limpo.ok ? '' : limpo.message}`)
    if (limpo.ok) assert.ok(limpo.value.checked.includes('media-set'))
})

test('I.4: template sem procedencia, com deriva ou de outro tenant reprova', () => {
    const inventory = syntheticProject('procedencia')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    const vazio: PresetTemplateRegistry = { schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION, kind: PRESET_REGISTRY_KIND, entries: [] }
    assert.equal(codeOf(verifyPresetInstanceManifest(manifest, { registry: vazio })), 'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED')

    const outraPreset = registryWith(inventory, { presetId: 'pc-outra-teste' })
    assert.equal(codeOf(verifyPresetInstanceManifest(manifest, { registry: outraPreset })), 'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED')

    assert.equal(codeOf(verifyPresetInstanceManifest(manifest, { registry: registryWith(inventory, { files: 40 }) })), 'PRESET_INTEGRITY_TEMPLATE_DRIFT')
    const crlf = syntheticProject('procedencia-crlf', { lineEndings: 'crlf' })
    const manifestoCrlf = manifestOf(crlf)
    const registroSemRaw = registryWith(crlf)
    assert.equal(manifestoCrlf.template.rawSha256, crlf.rawSha256)
    assert.equal(registroSemRaw.entries[0]?.rawSha256, null, 'estacao com CRLF nao pinou raw')
    assert.equal(manifestoCrlf.template.contentSha256, manifest.template.contentSha256, 'a estacao diferente nao muda a identidade do template')
    assert.equal(codeOf(verifyPresetInstanceManifest(manifestoCrlf, { registry: registryWith(inventory) })), 'PRESET_INTEGRITY_TEMPLATE_DRIFT')

    const projetoDeOutroTenant = registryWith(inventory, {
        tenant: 'outra-marca',
        project: 'renderers/hyperframes/compositions/outra-marca/pc-teste',
    })
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry: projetoDeOutroTenant })),
        'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED',
        'registro que descreve projeto de outra marca nao da procedencia a esta instancia',
    )
    const instanciaForaTentativa = buildPresetInstanceManifest({
        definition: acceptedDefinition(),
        instance: instanceWith({ tenant: 'outra-marca' }),
        variables: { titulo: 'Agenda do dia', captura: 'midia/captura.png' },
        templateInventory: inventory,
        media: [mediaDigest()],
        jobId: 'job-0001',
        generatedAt: '2026-12-07T00:00:00.000Z',
    })
    assert.equal(
        codeOf(instanciaForaTentativa),
        'PRESET_INTEGRITY_TENANT_MISMATCH',
        'a construcao nao deixa assinar instancia de outra marca sobre este template',
    )

    const outroCorpo = projectDir('procedencia-outra')
    writeAt(outroCorpo, 'index.html', '<!doctype html>\n<html data="diferente"></html>\n')
    const refeito = hashNativeProjectDirectory(outroCorpo)
    assert.ok(refeito.ok)
    if (!refeito.ok) throw new Error('unreachable')
    assert.notEqual(refeito.value.contentSha256, inventory.contentSha256, 'conteudo diferente e outro template')
    assert.equal(codeOf(verifyPresetInstanceManifest(manifest, { registry: registryWith(refeito.value) })), 'PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED')
})

test('I.4: motor errado, escopo de desconhecido e allowlist fora do tenant reprova', () => {
    const inventory = syntheticProject('motor')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    assert.equal(codeOf(verifyPresetInstanceManifest(manifest, { registry, engineVersion: '0.0.1' })), 'PRESET_INTEGRITY_ENGINE_MISMATCH')
    const outroMotor = manifestOf(inventory)
    const comOutroMotor = { ...outroMotor, template: { ...outroMotor.template, engine: 'other-renderer' } }
    assert.equal(codeOf(verifyPresetInstanceManifest(comOutroMotor as PresetInstanceManifest, { registry })), 'PRESET_INTEGRITY_DIGEST_MISMATCH')
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, tenantPolicy: { scope: 'production', allowlist: [] } })),
        'PRESET_INTEGRITY_INPUT_INVALID',
    )
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, tenantPolicy: { scope: 'internal-draft', allowlist: [] } })),
        'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED',
    )
    const blocked = rejected(manifest, { registry, tenantPolicy: { scope: 'internal-draft', allowlist: ['0'.repeat(64)] } })
    assert.match(blocked.message, /decisao do titular/)

    // Projecao que autoriza: o gate de producao compara a projecao de CONTEUDO
    // (`native-project.mjs:212` -> `hf_adapter.mjs:359`). Numa estacao sem pin de linha o raw
    // difere; se ele bastasse, esta camada diria "allowlisted" a um template que o gate
    // recusaria. Entao: so o conteudo autoriza, e o cru sozinho reprova com mensagem propria.
    const crlf = syntheticProject('autoridade-conteudo', { lineEndings: 'crlf' })
    const manifestoCrlf = manifestOf(crlf)
    assert.notEqual(manifestoCrlf.template.rawSha256, manifestoCrlf.template.contentSha256, 'estacao CRLF: as duas projecoes diferem')
    const soComConteudo = verifyPresetInstanceManifest(manifestoCrlf, {
        registry: registryWith(crlf),
        tenantPolicy: { scope: 'internal-draft', allowlist: [crlf.contentSha256] },
    })
    assert.ok(soComConteudo.ok, `conteudo na allowlist deveria autorizar: ${soComConteudo.ok ? '' : soComConteudo.message}`)
    if (soComConteudo.ok) assert.equal(soComConteudo.value.templateAuthorization, 'allowlisted')
    const soComRaw = rejected(manifestoCrlf, {
        registry: registryWith(crlf),
        tenantPolicy: { scope: 'internal-draft', allowlist: [crlf.rawSha256] },
    })
    assert.equal(soComRaw.code, 'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED')
    assert.match(soComRaw.message, /projecao de conteudo/, 'a recusa diz qual projeao e a autoridade')
})

test('I.4: midia, parametros e deriva relidos que nao batem reprova', () => {
    const inventory = syntheticProject('releitura')
    const registry = registryWith(inventory)
    const manifest = manifestOf(inventory)
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, mediaSha256BySlot: { captura: sha256Hex('mudou') } })),
        'PRESET_INTEGRITY_MEDIA_MISMATCH',
    )
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, mediaSha256BySlot: {} })),
        'PRESET_INTEGRITY_MEDIA_MISMATCH',
    )
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, variables: { titulo: 'Outro titulo' } })),
        'PRESET_INTEGRITY_PARAMS_MISMATCH',
    )
    assert.equal(
        codeOf(verifyPresetInstanceManifest(manifest, { registry, templateInventory: { ...inventory, contentSha256: sha256Hex('novo') } })),
        'PRESET_INTEGRITY_TEMPLATE_DRIFT',
    )

    const derivedDir = projectDir('releitura-derivada')
    writeAt(derivedDir, 'index.html', '<!doctype html>\n<div>composicao materializada</div>\n')
    writeAt(derivedDir, 'variables.json', '{"titulo":"Agenda do dia"}\n')
    const derivedHash = hashNativeProjectDirectory(derivedDir)
    assert.ok(derivedHash.ok, `projeto derivado recusado: ${derivedHash.ok ? '' : derivedHash.message}`)
    if (!derivedHash.ok) throw new Error('unreachable')
    const derived = derivedHash.value
    assert.notEqual(derived.contentSha256, inventory.contentSha256, 'a composicao materializada e um projeto diferente do template')
    const withDerived = buildPresetInstanceManifest({
        definition: acceptedDefinition(),
        instance: instanceWith(),
        variables: { titulo: 'Agenda do dia', captura: 'midia/captura.png' },
        templateInventory: inventory,
        media: [mediaDigest()],
        jobId: 'job-0001',
        generatedAt: '2026-12-07T00:00:00.000Z',
        derivedInventory: derived,
    })
    assert.ok(withDerived.ok)
    if (!withDerived.ok) throw new Error('unreachable')
    const aprovado = verifyPresetInstanceManifest(withDerived.value, { registry, derivedInventory: derived })
    assert.ok(aprovado.ok, `deriva igual recusada: ${aprovado.ok ? '' : aprovado.message}`)
    if (aprovado.ok) assert.deepEqual(aprovado.value.checked.at(-1), 'derived-rehash')
    assert.equal(
        codeOf(verifyPresetInstanceManifest(withDerived.value, { registry, derivedInventory: inventory })),
        'PRESET_INTEGRITY_DERIVED_MISMATCH',
    )
})

test('I.4: manifestos dos templates verificados conferem contra a arvore real e a allowlist do tenant', () => {
    const registry = parsePresetTemplateRegistry(JSON.parse(readFileSync(REGISTRY_FILE, 'utf8')))
    assert.ok(registry.ok)
    if (!registry.ok) throw new Error('unreachable')
    const guardrails = JSON.parse(readFileSync(TENANT_GUARDRAILS, 'utf8')) as {
        hyperframes: { nativeProjectScope: string; nativeProjectSha256Allowlist: string[] }
    }
    for (const preset of VERIFIED_PRESETS) {
        const real = hashNativeProjectDirectory(path.join(NATIVE_BASE, preset.presetId))
        assert.ok(real.ok, `${preset.presetId} recusado: ${real.ok ? '' : real.message}`)
        if (!real.ok) throw new Error('unreachable')
        const registryEntry: PresetTemplateRegistry['entries'][number] | undefined = registry.value.entries.find(
            (entry) => entry.presetId === preset.presetId && entry.presetVersion === preset.version,
        )
        assert.ok(registryEntry, `registro sem a entrada de ${preset.presetId}@${preset.version}`)
        if (!registryEntry) throw new Error('unreachable')

        const definition = acceptedDefinition({
            id: preset.presetId,
            composition: { tenant: 'marca-salao', project: preset.project },
        })
        const instance = instanceWith({ presetId: preset.presetId })
        const manifest = manifestOf(real.value, { definition, instance })
        assert.equal(manifest.template.contentSha256, registryEntry.contentSha256, 'o registro descreve a arvore real desta estacao')
        assert.equal(manifest.template.contentSha256, preset.contentSha256)
        assert.equal(manifest.template.rawSha256, manifest.template.contentSha256, 'projeto com pin de linha: a estacao nao altera os bytes')
        // HF-FIRST-02 e V2: com os hashes na allowlist (escopo internal-draft),
        // a conferencia da instancia real passa; sem allowlist, recusaria.
        const conferida = verifyPresetInstanceManifest(manifest, {
            registry: registry.value,
            templateInventory: real.value,
            tenantPolicy: { scope: guardrails.hyperframes.nativeProjectScope, allowlist: guardrails.hyperframes.nativeProjectSha256Allowlist },
        })
        assert.ok(conferida.ok, `${preset.presetId}: instancia real allowlisted deve conferir: ${conferida.ok ? '' : `${conferida.failureCode} ${conferida.message}`}`)
        const barrada = rejected(manifest, {
            registry: registry.value,
            templateInventory: real.value,
            tenantPolicy: { scope: guardrails.hyperframes.nativeProjectScope, allowlist: [] },
        })
        assert.equal(barrada.code, 'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED', 'sem o hash na allowlist, a instancia continua bloqueada')
        assert.match(barrada.message, /allowlist/)
    }
})
