/**
 * Catalogo de presets comerciais (R4.2, Fase J — secao 14 da missao).
 *
 * Duas frentes, como nas fases F e I:
 *   - o checkout real deste repositorio, lido sem escrever, precisa listar exatamente o
 *     inventario aprovado de presets instaladas em `presets/`, com os nove aspectos da secao 14
 *     preenchidos a partir das fontes versionadas e nenhum nome futuro da secao 14.1 exposto;
 *   - definicoes sinteticas injetadas exercitam ordem, `latest`, cada codigo de falha e de aviso
 *     e a expansao prevista em 14.1 — acrescentar preset e acrescentar arquivo, sem tocar em
 *     uma linha de codigo.
 *
 * As arvoes de checkout falso vivem em `dist/.preset-catalog-tmp-*` (dentro da raiz, ignorado
 * pelo Git). O diretorio `presets/` real nunca e escrito.
 */
import assert from 'node:assert/strict'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { after, test } from 'node:test'

import { PRESET_PINNED_ENGINE_VERSION, type PresetDefinition } from '../src/preset-contract.js'
import {
    PRESET_CATALOG_DIRECTORY,
    PRESET_CATALOG_LIMITATION_CODES,
    PRESET_CATALOG_PATH_PATTERN,
    buildPresetCatalog,
    findPresetCatalogEntry,
    loadPresetCatalog,
    readPresetCatalogFiles,
    readPresetTemplateRegistry,
    type BuildPresetCatalogInput,
    type PresetCatalogEntry,
    type PresetCatalogFailureCode,
    type PresetCatalogLimitationCode,
    type PresetCatalogSourceFile,
    type PresetCatalogWarningCode,
} from '../src/preset-catalog.js'
import { PRESET_INTEGRITY_SCHEMA_VERSION, PRESET_REGISTRY_KIND } from '../src/preset-integrity.js'
import { validatePresetDefinition } from '../src/validate-preset.js'
import { APPROVED_INSTALLED_PRESETS } from './preset-audit-expectations.js'

const REPO_ROOT = path.resolve(process.cwd(), '..')
const TEMP_ROOT = mkdtempSync(path.join(process.cwd(), 'dist', '.preset-catalog-tmp-'))

const REAL_TENANT = 'marca-salao'

/** Nomes listados em 14.1 como expansao futura: nao podem aparecer no catalogo de hoje. */
const FUTURE_NAMES = [
    'motion typography',
    'beauty commercial',
    'app feature showcase',
    'feature comparison',
    'product launch',
    'tutorial de produto',
    'institucional animado',
    'apresentacao de servicos',
]

const HASH_A = 'ab'.repeat(32)
const HASH_B = 'cd'.repeat(32)
const POLICY_ALLOWING_A = { [REAL_TENANT]: { scope: 'internal-draft', allowlist: [HASH_A] } }

after(() => rmSync(TEMP_ROOT, { recursive: true, force: true }))

/* ---------------------------------------------------------------------------- fixtures */

function definitionRaw(id: string, version: string, overrides: Record<string, unknown> = {}): Record<string, unknown> {
    return {
        schemaVersion: 1,
        id,
        version,
        name: `Preset de catalogo ${id}`,
        category: 'demonstracao-sistema',
        description: 'Familia vertical usada para exercitar a projecao do catalogo da Fase J.',
        status: 'active',
        compatibility: {
            renderer: 'hyperframes',
            minEngineVersion: PRESET_PINNED_ENGINE_VERSION,
            outputProfiles: [
                { profileId: 'facebook-reels-video', revision: 2 },
                { profileId: 'instagram-reels-video', revision: 2 },
            ],
            capabilities: ['native-project-render', 'still-preview', 'variables-file'],
            duration: { minMs: 5000, maxMs: 15000 },
        },
        composition: { tenant: REAL_TENANT, project: `renderers/hyperframes/compositions/${REAL_TENANT}/${id}` },
        scenes: [
            { id: 'abertura', name: 'Abertura', narrativeFunction: 'hook', durationMs: 6000 },
            { id: 'demo', name: 'Demonstracao', narrativeFunction: 'explanation', durationMs: 9000 },
        ],
        parameters: [
            { id: 'titulo', label: 'Titulo', type: 'string', required: true, editable: true, maxLength: 60, scene: 'abertura', errorMessage: 'Informe um titulo.' },
            { id: 'destaque', label: 'Destaque', type: 'string', required: false, editable: true, maxLength: 90, scene: 'demo', errorMessage: 'Texto opcional.' },
        ],
        mediaSlots: [{
            id: 'captura',
            scene: 'abertura',
            purpose: 'Captura principal da campana',
            acceptedTypes: ['image'],
            recommended: { width: 1080, height: 1920 },
            aspectRatio: '9:16',
            allowedOrigins: ['screen-capture', 'tenant-asset-library'],
            crop: 'authored',
            onMissing: 'block',
            required: true,
        }],
        ...overrides,
    }
}

/** Substitui apenas parte de `compatibility`, mantendo o resto do bloco base. */
function withCompatibility(id: string, version: string, compatibility: Record<string, unknown>): Record<string, unknown> {
    const base = definitionRaw(id, version)
    return { ...base, compatibility: { ...(base.compatibility as Record<string, unknown>), ...compatibility } }
}

function catalogFile(definition: Record<string, unknown>): PresetCatalogSourceFile {
    return { path: `${PRESET_CATALOG_DIRECTORY}/${String(definition.id)}/${String(definition.version)}.json`, raw: definition }
}

function registryEntryRaw(presetId: string, presetVersion: string, overrides: Record<string, unknown> = {}) {
    return {
        presetId,
        presetVersion,
        tenant: REAL_TENANT,
        project: `renderers/hyperframes/compositions/${REAL_TENANT}/${presetId}`,
        engineVersion: PRESET_PINNED_ENGINE_VERSION,
        contentSha256: HASH_A,
        rawSha256: HASH_A,
        files: 19,
        registeredIn: 'a29bbf4b1f673e8a3820909a95374c54344f51f2',
        evidence: 'docs/planejamento/R42-FASE-I.md',
        ...overrides,
    }
}

function registryRaw(entries: readonly unknown[]) {
    return { schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION, kind: PRESET_REGISTRY_KIND, entries }
}

/** Sonda de arvore: so conhece os caminhos relativos listados. */
function probeFor(...existingRelativePaths: string[]): (relative: string) => boolean {
    const known = new Set(existingRelativePaths)
    return (relative: string) => known.has(relative)
}

function catalogProjectOf(id: string): string {
    return `renderers/hyperframes/compositions/${REAL_TENANT}/${id}`
}

function entryOf(result: { entries: readonly PresetCatalogEntry[] }, index = 0): PresetCatalogEntry {
    const entry = result.entries[index]
    assert.ok(entry, 'a entrada esperada nao esta no catalogo')
    return entry
}

function buildValue(files: readonly PresetCatalogSourceFile[], extra: Omit<BuildPresetCatalogInput, 'files'> = {}) {
    const result = buildPresetCatalog({ files, ...extra })
    assert.ok(result.ok, `catalogo recusado: ${result.ok ? '' : `${result.failureCode} ${result.subject ?? ''} ${result.message}`}`)
    if (!result.ok) throw new Error('unreachable')
    return result.value
}

function buildFailure(files: readonly PresetCatalogSourceFile[], extra: Omit<BuildPresetCatalogInput, 'files'> = {}): {
    failureCode: PresetCatalogFailureCode
    subject: string | null
    message: string
} {
    const result = buildPresetCatalog({ files, ...extra })
    assert.ok(!result.ok, 'a entrada deveria ser recusada')
    if (result.ok) throw new Error('unreachable')
    return { failureCode: result.failureCode, subject: result.subject, message: result.message }
}

function codesOf(entry: PresetCatalogEntry): readonly PresetCatalogLimitationCode[] {
    return entry.limitations.map((limitation) => limitation.code)
}

function warningCodes(catalog: { readonly warnings: readonly { code: PresetCatalogWarningCode }[] }): PresetCatalogWarningCode[] {
    return catalog.warnings.map((warning) => warning.code)
}

function realCatalog() {
    const loaded = loadPresetCatalog(REPO_ROOT)
    assert.ok(loaded.ok, `catalogo real recusado: ${loaded.ok ? '' : `${loaded.failureCode} ${loaded.subject ?? ''} ${loaded.message}`}`)
    if (!loaded.ok) throw new Error('unreachable')
    return loaded.value
}

/* ---------------------------------------------------------------- checkout real (secao 14) */

test('J.1: o checkout lista exatamente o inventario aprovado de presets', () => {
    const catalog = realCatalog()

    assert.equal(catalog.summary.directory, PRESET_CATALOG_DIRECTORY)
    assert.deepEqual(
        catalog.entries.map((entry) => `${entry.presetId}@${entry.version}`),
        APPROVED_INSTALLED_PRESETS.map((preset) => `${preset.presetId}@${preset.version}`),
        'o catalogo real precisa listar exatamente o inventario aprovado, na ordem de id/semver',
    )
    assert.equal(catalog.summary.installedDefinitions, APPROVED_INSTALLED_PRESETS.length)
    assert.equal(catalog.summary.distinctPresetIds, APPROVED_INSTALLED_PRESETS.length)
    assert.equal(catalog.summary.registryEntries, APPROVED_INSTALLED_PRESETS.length)

    for (const [index, expected] of APPROVED_INSTALLED_PRESETS.entries()) {
        const entry = entryOf(catalog, index)
        assert.equal(entry.presetId, expected.presetId)
        assert.equal(entry.version, expected.version)
        assert.equal(entry.latest, true)
        assert.equal(entry.definitionPath, expected.definitionPath)
        assert.equal(entry.status, expected.status)
        assert.equal(entry.category, expected.category)
        assert.ok(entry.name.trim().length > 0)
        assert.ok(entry.description.trim().length > 0)

        // Os nove aspectos da secao 14, cada um vindo da sua fonte.
        assert.equal(entry.engine.renderer, 'hyperframes')
        assert.equal(entry.engine.pinnedEngineVersion, PRESET_PINNED_ENGINE_VERSION)
        assert.ok(entry.engine.capabilities.length > 0, 'motor: capacidades declaradas')
        assert.equal(entry.structure.sceneCount, expected.sceneCount)
        assert.equal(entry.structure.totalDurationMs, expected.totalDurationMs)
        assert.deepEqual(entry.formats.map((format) => format.profileId), expected.profileIds)
        assert.ok(entry.formats.every((format) => format.resolved), 'todo formato do checkout resolve no catalogo de saida')
        assert.ok(entry.formats.every((format) => format.width !== null && format.height !== null))
        assert.equal(entry.fields.length, expected.parameterCount)
        assert.equal(entry.media.length, expected.mediaSlotCount)
        assert.equal(entry.preview.stillCapabilityDeclared, true, 'preview: capacidade declarada pela definicao')
        assert.equal(entry.preview.projectDirectoryPresent, true)
        assert.equal(entry.preview.compositionEntryPresent, true)
        assert.equal(entry.preview.compositionEntryPath, `${expected.project}/index.html`)
        assert.equal(entry.integrity.templateSha256, expected.contentSha256)
        assert.equal(entry.integrity.localDerivationSha256, expected.rawSha256)
        assert.equal(entry.integrity.nativeProjectFileCount, expected.files)
        assert.equal(entry.integrity.registeredIn, expected.registeredIn)
        assert.equal(entry.integrity.evidence, expected.evidence)
        assert.equal(entry.integrity.authorization, 'allowlisted')
        assert.ok(!codesOf(entry).includes('TEMPLATE_NOT_ALLOWLISTED'))
        assert.ok(codesOf(entry).length > 0, 'limitacoes: derivadas, nunca vazias no estado atual')
    }
})

test('J.1: cada campo projeta a definicao, o registro e o guardrails, sem valor inventado', () => {
    const registryEntries = (JSON.parse(readFileSync(path.join(REPO_ROOT, 'platform', 'registry', 'preset-templates.json'), 'utf8')) as {
        entries: {
            presetId: string
            presetVersion: string
            tenant: string
            project: string
            contentSha256: string
            rawSha256: string | null
            files: number
            registeredIn: string
            evidence: string
            engineVersion: string
        }[]
    }).entries

    const guardrails = JSON.parse(readFileSync(path.join(REPO_ROOT, 'tenants', REAL_TENANT, 'guardrails.json'), 'utf8')) as {
        hyperframes: { nativeProjectScope: string; nativeProjectSha256Allowlist: string[] }
    }

    const catalog = realCatalog()
    for (const [index, expected] of APPROVED_INSTALLED_PRESETS.entries()) {
        const parsed = validatePresetDefinition(JSON.parse(readFileSync(path.join(REPO_ROOT, ...expected.definitionPath.split('/')), 'utf8')))
        assert.ok(parsed.ok, `${expected.definitionPath}: a definicao versionada precisa continuar valida`)
        if (!parsed.ok) throw new Error('unreachable')
        const definition: PresetDefinition = parsed.preset

        const registryEntry = registryEntries.find((candidate) => candidate.presetId === expected.presetId && candidate.presetVersion === expected.version)
        assert.ok(registryEntry, `o registro precisa ter a entrada de ${expected.presetId}@${expected.version}`)

        const entry = entryOf(catalog, index)
        assert.equal(entry.presetId, definition.id)
        assert.equal(entry.version, definition.version)
        assert.equal(entry.name, definition.name)
        assert.equal(entry.category, definition.category)
        assert.equal(entry.status, definition.status)
        assert.equal(entry.structure.sceneCount, definition.scenes.length)
        assert.deepEqual(entry.structure.scenes.map((scene) => scene.id), definition.scenes.map((scene) => scene.id))
        assert.equal(entry.structure.totalDurationMs, definition.scenes.reduce((total, scene) => total + scene.durationMs, 0))
        assert.deepEqual(entry.structure.scenes.map((scene) => scene.durationMs), definition.scenes.map((scene) => scene.durationMs))
        assert.equal(entry.fields.length, definition.parameters.length)
        assert.deepEqual(entry.fields.map((field) => field.id), definition.parameters.map((parameter) => parameter.id))
        assert.deepEqual(entry.media.map((slot) => slot.slotId), definition.mediaSlots.map((slot) => slot.id))
        assert.deepEqual(entry.formats.map((format) => format.profileId), definition.compatibility.outputProfiles.map((profile) => profile.profileId))

        assert.equal(entry.integrity.templateSha256, registryEntry.contentSha256)
        assert.equal(entry.integrity.templateSha256, expected.contentSha256)
        assert.equal(entry.integrity.localDerivationSha256, registryEntry.rawSha256)
        assert.equal(entry.integrity.nativeProjectFileCount, registryEntry.files)
        assert.equal(entry.integrity.registeredIn, registryEntry.registeredIn)
        assert.equal(entry.integrity.evidence, registryEntry.evidence)
        assert.equal(entry.engine.registryEngineVersion, registryEntry.engineVersion)
        assert.equal(registryEntry.tenant, REAL_TENANT)
        assert.equal(registryEntry.project, expected.project)

        assert.equal(entry.integrity.tenant, REAL_TENANT)
        assert.equal(entry.integrity.project, expected.project)
        assert.equal(entry.integrity.nativeProjectScope, guardrails.hyperframes.nativeProjectScope)
        assert.equal(
            guardrails.hyperframes.nativeProjectSha256Allowlist.includes(expected.contentSha256),
            true,
            `${expected.presetId}: hash registrado precisa estar no snapshot da allowlist do tenant`,
        )
        assert.equal(entry.integrity.authorization, 'allowlisted', 'o catalogo reporta a autorizacao vigente')
        assert.ok(!codesOf(entry).includes('TEMPLATE_NOT_ALLOWLISTED'))
        assert.equal(entry.preview.pregeneratedStillPath, null, 'nenhum still de vitrine fica versionado no catalogo')
    }

    // Fase I pendencia 1: uma coluna de hash na saida humana, a derivacao so em maquina.
    const cliSource = readFileSync(path.join(process.cwd(), 'src', 'preset-catalog-cli.ts'), 'utf8')
    assert.match(cliSource, /integrity\.templateSha256/, 'a saida humana mostra a identidade estavel')
    assert.ok(!/console\.log\([^)]*localDerivationSha256/.test(cliSource), 'a derivacao local nao vira segunda coluna humana')
    const json = JSON.stringify(catalog)
    assert.ok(json.includes('"localDerivationSha256"'), 'em --json a derivacao continua disponivel')
})

test('J.1: nenhuma preset futura da secao 14.1 nem material de contrato de outra fase aparece', () => {
    const catalog = realCatalog()
    const text = JSON.stringify(catalog).toLowerCase()

    for (const name of FUTURE_NAMES) {
        assert.ok(!text.includes(name), `o catalogo expoe a preset futura "${name}", que ainda nao existe`)
    }
    assert.ok(!text.includes('pc-agenda-por-profissional'), 'a fixture do contrato da Fase F nao e preset instalada')
    for (const entry of catalog.entries) {
        assert.match(entry.definitionPath, PRESET_CATALOG_PATH_PATTERN, 'tudo que e listado tem arquivo')
    }
})

test('J.1: a fonte de verdade e a arvore rastreada, nao uma lista no codigo', () => {
    const source = readFileSync(path.join(process.cwd(), 'src', 'preset-catalog.ts'), 'utf8').toLowerCase()
    for (const preset of APPROVED_INSTALLED_PRESETS) {
        assert.ok(!source.includes(preset.presetId.toLowerCase()), `o modulo nao pode citar o id de preset instalada: ${preset.presetId}`)
    }
    assert.ok(!source.includes('pc-agenda'), 'idem para a fixture de contrato')
    for (const name of FUTURE_NAMES) {
        assert.ok(!source.includes(name), `nome futuro fixado no codigo: ${name}`)
    }

    const cliSource = readFileSync(path.join(process.cwd(), 'src', 'preset-catalog-cli.ts'), 'utf8').toLowerCase()
    assert.match(cliSource, /from '\.\/cli-input\.js'/, 'a CLI precisa reutilizar o helper compartilhado de entrada')
    for (const symbol of ['exit_valid', 'exit_invalid', 'exit_usage', 'parseflags']) {
        assert.ok(cliSource.includes(symbol), `a CLI precisa usar ${symbol} do helper compartilhado`)
    }
    assert.ok(!cliSource.includes('json.parse(readfile'), 'a leitura de arquivo vem do helper, nao de um parser proprio')
})

/* ----------------------------------------------------------------- ordem, latest e busca */

test('J.2: a listagem ordena por id e semver e o latest sai do semver, nao de apelido', () => {
    const files = [
        catalogFile(definitionRaw('pc-zeta', '1.10.0')),
        catalogFile(definitionRaw('pc-zeta', '1.2.0')),
        catalogFile(definitionRaw('pc-zeta', '1.9.0')),
        catalogFile(definitionRaw('pc-alpha', '2.0.0')),
    ]
    const catalog = buildValue(files, { registryRaw: registryRaw([]) })

    assert.deepEqual(
        catalog.entries.map((entry) => `${entry.presetId}@${entry.version}`),
        ['pc-alpha@2.0.0', 'pc-zeta@1.2.0', 'pc-zeta@1.9.0', 'pc-zeta@1.10.0'],
    )
    assert.deepEqual(catalog.entries.map((entry) => entry.latest), [true, false, false, true])
    assert.equal(catalog.summary.distinctPresetIds, 2)

    assert.equal(findPresetCatalogEntry(catalog, 'pc-zeta')?.version, '1.10.0', 'sem versao pedida, a busca devolve a maior')
    assert.equal(findPresetCatalogEntry(catalog, 'pc-zeta', '1.9.0')?.version, '1.9.0')
    assert.equal(findPresetCatalogEntry(catalog, 'pc-zeta', '1.3.0'), null, 'sem fallback de versao parecida')
    assert.equal(findPresetCatalogEntry(catalog, 'pc-inexistente'), null)
})

test('J.2: versoes do mesmo preset saem separadas e o estado descontinuado se anuncia', () => {
    const catalog = buildValue([
        catalogFile(definitionRaw('pc-duas', '1.0.0', { status: 'discontinued' })),
        catalogFile(definitionRaw('pc-duas', '1.1.0')),
    ], { registryRaw: registryRaw([]) })

    assert.deepEqual(catalog.entries.map((entry) => `${entry.version}@${entry.latest}`), ['1.0.0@false', '1.1.0@true'])
    assert.ok(codesOf(entryOf(catalog, 0)).includes('STATUS_DISCONTINUED'), 'versao descontinuada se anuncia (F.5)')
    assert.ok(!codesOf(entryOf(catalog, 1)).includes('STATUS_DISCONTINUED'))
})

/* ------------------------------------------------------------------------ falhas de forma */

test('J.3: caminho que nao e definicao instalada recusa sem meio-termo', () => {
    const base = definitionRaw('pc-forma', '1.0.0')
    const cases: readonly string[] = [
        'platform/examples/presets/pc-forma.json',
        `${PRESET_CATALOG_DIRECTORY}/pc-forma/1.0.0`,
        `${PRESET_CATALOG_DIRECTORY}/pc-forma/1.0.json`,
        `${PRESET_CATALOG_DIRECTORY}/pc-forma/sub/1.0.0.json`,
        `${PRESET_CATALOG_DIRECTORY}/PC-Forma/1.0.0.json`,
        `${PRESET_CATALOG_DIRECTORY}/../etc/1.0.0.json`,
        `${PRESET_CATALOG_DIRECTORY}\\pc-forma\\1.0.0.json`,
    ]
    for (const filePath of cases) {
        assert.equal(buildFailure([{ path: filePath, raw: base }]).failureCode, 'PRESET_CATALOG_PATH_UNSAFE', filePath)
    }
    assert.equal(buildFailure([{ path: `${REPO_ROOT}/${PRESET_CATALOG_DIRECTORY}/pc-forma/1.0.0.json`, raw: base }]).failureCode, 'PRESET_CATALOG_PATH_UNSAFE', 'caminho absoluto')
    assert.equal(buildFailure([{ path: '', raw: base }]).failureCode, 'PRESET_CATALOG_INPUT_INVALID', 'caminho vazio')
    assert.equal(buildFailure(undefined as unknown as readonly PresetCatalogSourceFile[]).failureCode, 'PRESET_CATALOG_INPUT_INVALID', 'lista ausente')

    const vazio = buildValue([], {})
    assert.deepEqual(vazio.entries, [])
    assert.equal(vazio.summary.installedDefinitions, 0, 'nenhum arquivo e catalogo vazio, nao falha')
})

test('J.3: caminho e definicao precisam anunciar o mesmo preset e a mesma versao', () => {
    const wrongId = buildFailure([{ path: `${PRESET_CATALOG_DIRECTORY}/pc-outro/1.0.0.json`, raw: definitionRaw('pc-forma', '1.0.0') }])
    assert.equal(wrongId.failureCode, 'PRESET_CATALOG_IDENTITY_MISMATCH')
    assert.equal(wrongId.subject, `${PRESET_CATALOG_DIRECTORY}/pc-outro/1.0.0.json`)
    assert.match(wrongId.message, /pc-outro@1\.0\.0/)

    const wrongVersion = buildFailure([{ path: `${PRESET_CATALOG_DIRECTORY}/pc-forma/2.0.0.json`, raw: definitionRaw('pc-forma', '1.0.0') }])
    assert.equal(wrongVersion.failureCode, 'PRESET_CATALOG_IDENTITY_MISMATCH')
})

test('J.3: a mesma preset e versao em dois arquivos recusa por duplicidade', () => {
    const failure = buildFailure([
        catalogFile(definitionRaw('pc-dup', '1.0.0')),
        catalogFile(definitionRaw('pc-dup', '1.0.0', { name: 'Copia do mesmo par' })),
    ])
    assert.equal(failure.failureCode, 'PRESET_CATALOG_VERSION_DUPLICATE')
    assert.equal(failure.subject, 'pc-dup@1.0.0')
})

test('J.3: definicao fora do contrato bloqueia o catalogo, nao vira item parcial', () => {
    const semNome = definitionRaw('pc-quebrada', '1.0.0')
    delete semNome.name
    const failure = buildFailure([catalogFile(semNome)])
    assert.equal(failure.failureCode, 'PRESET_CATALOG_DEFINITION_INVALID')
    assert.equal(failure.subject, `${PRESET_CATALOG_DIRECTORY}/pc-quebrada/1.0.0.json`)
    assert.match(failure.message, /PRESET_/, 'o motivo do contrato aparece no diagnostico')

    const outroMotor = buildFailure([catalogFile(withCompatibility('pc-render', '1.0.0', { renderer: 'outro-motor' }))])
    assert.equal(outroMotor.failureCode, 'PRESET_CATALOG_DEFINITION_INVALID')

    const perfilNaoHomologado = buildFailure([catalogFile(withCompatibility('pc-perfil', '1.0.0', {
        outputProfiles: [{ profileId: 'facebook-feed-image', revision: 1 }],
    }))])
    assert.equal(perfilNaoHomologado.failureCode, 'PRESET_CATALOG_DEFINITION_INVALID')
})

test('J.3: registro malformado ou divergente da definicao recusa o catalogo', () => {
    const files = [catalogFile(definitionRaw('pc-reg', '1.0.0'))]
    assert.equal(buildFailure(files, { registryRaw: { schemaVersion: 99, kind: PRESET_REGISTRY_KIND, entries: [] } }).failureCode, 'PRESET_CATALOG_REGISTRY_INVALID')
    assert.equal(buildFailure(files, { registryRaw: 'nao-e-objeto' }).failureCode, 'PRESET_CATALOG_REGISTRY_INVALID')
    assert.equal(buildFailure(files, { registryRaw: registryRaw([registryEntryRaw('pc-reg', '1.0.0', { contentSha256: 'zz' })]) }).failureCode, 'PRESET_CATALOG_REGISTRY_INVALID')

    const divergente = buildFailure(files, { registryRaw: registryRaw([registryEntryRaw('pc-reg', '1.0.0', { project: catalogProjectOf('pc-outro') })]) })
    assert.equal(divergente.failureCode, 'PRESET_CATALOG_REGISTRY_MISMATCH')
    assert.equal(divergente.subject, 'pc-reg@1.0.0')

    const outroTenant = buildFailure(files, { registryRaw: registryRaw([registryEntryRaw('pc-reg', '1.0.0', { tenant: 'outro-tenant', project: 'renderers/hyperframes/compositions/outro-tenant/pc-reg' })]) })
    assert.equal(outroTenant.failureCode, 'PRESET_CATALOG_REGISTRY_MISMATCH')
})

/* -------------------------------------------------------------------------------- avisos */

test('J.4: definicao sem registro e registro sem definicao viram aviso, nunca item inventado', () => {
    const semRegistro = buildValue([catalogFile(definitionRaw('pc-solta', '1.0.0'))], { registryRaw: registryRaw([]) })
    assert.deepEqual(warningCodes(semRegistro), ['PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY'])
    assert.equal(entryOf(semRegistro).integrity.registered, false)
    assert.equal(entryOf(semRegistro).integrity.templateSha256, null)
    assert.ok(codesOf(entryOf(semRegistro)).includes('TEMPLATE_NOT_REGISTERED'))

    const registroSemArquivo = buildValue([], { registryRaw: registryRaw([registryEntryRaw('pc-fantasma', '1.0.0')]) })
    assert.deepEqual(warningCodes(registroSemArquivo), ['PRESET_CATALOG_REGISTRY_WITHOUT_DEFINITION'])
    assert.deepEqual(registroSemArquivo.entries, [], 'entrada registrada sem definicao nao entra na lista')
    assert.equal(registroSemArquivo.summary.registryEntries, 1)
})

/* ------------------------------------------------------------------ derivacoes por fonte */

test('J.5: autorizacao, arvore e preview derivam do que foi lido ou sondado', () => {
    const files = [catalogFile(withCompatibility('pc-deriv', '1.0.0', { capabilities: ['native-project-render'] }))]

    const semPolitica = buildValue(files, { registryRaw: registryRaw([registryEntryRaw('pc-deriv', '1.0.0')]), pathExists: probeFor() })
    const entrySemPolitica = entryOf(semPolitica)
    assert.equal(entrySemPolitica.integrity.authorization, 'not-checked')
    assert.equal(entrySemPolitica.integrity.nativeProjectScope, null)
    assert.ok(codesOf(entrySemPolitica).includes('TEMPLATE_AUTHORIZATION_UNCHECKED'))
    assert.ok(codesOf(entrySemPolitica).includes('NATIVE_PROJECT_ABSENT'), 'a sonda leu a arvore e nao achou o projeto')
    assert.ok(codesOf(entrySemPolitica).includes('PREVIEW_UNAVAILABLE'), 'sem capacidade de still nao ha preview a prometer')

    const semSonda = buildValue(files, { registryRaw: registryRaw([registryEntryRaw('pc-deriv', '1.0.0')]) })
    const entrySemSonda = entryOf(semSonda)
    assert.equal(entrySemSonda.preview.projectDirectoryPresent, null, 'sem sonda nao se afirma ausencia')
    assert.equal(entrySemSonda.preview.compositionEntryPresent, null)
    assert.ok(codesOf(entrySemSonda).includes('TREE_NOT_PROBED'))
    assert.ok(!codesOf(entrySemSonda).includes('NATIVE_PROJECT_ABSENT'))

    const allowlisted = buildValue(files, {
        registryRaw: registryRaw([registryEntryRaw('pc-deriv', '1.0.0')]),
        tenantPolicies: POLICY_ALLOWING_A,
        pathExists: probeFor(catalogProjectOf('pc-deriv'), `${catalogProjectOf('pc-deriv')}/index.html`),
    })
    const entryAllowlisted = entryOf(allowlisted)
    assert.equal(entryAllowlisted.integrity.authorization, 'allowlisted')
    assert.equal(entryAllowlisted.integrity.nativeProjectScope, 'internal-draft')
    assert.ok(!codesOf(entryAllowlisted).includes('TEMPLATE_NOT_ALLOWLISTED'))
    assert.ok(!codesOf(entryAllowlisted).includes('NATIVE_PROJECT_ABSENT'))
    assert.ok(!codesOf(entryAllowlisted).includes('TREE_NOT_PROBED'))
    assert.equal(entryAllowlisted.preview.projectDirectoryPresent, true)

    const fora = buildValue(files, {
        registryRaw: registryRaw([registryEntryRaw('pc-deriv', '1.0.0', { contentSha256: HASH_B, rawSha256: HASH_B })]),
        tenantPolicies: POLICY_ALLOWING_A,
        pathExists: probeFor(),
    })
    assert.equal(entryOf(fora).integrity.authorization, 'not-allowlisted')
    assert.ok(codesOf(entryOf(fora)).includes('TEMPLATE_NOT_ALLOWLISTED'))
})

test('J.5: duracao fixa, estado e pendencias de formato aparecem como limitacoes', () => {
    const catalog = buildValue([catalogFile(withCompatibility('pc-fixa', '1.0.0', { duration: { minMs: 15000, maxMs: 15000 } }))], { registryRaw: registryRaw([]) })
    const entry = entryOf(catalog)

    assert.equal(entry.structure.durationMinMs, 15000)
    assert.equal(entry.structure.durationMaxMs, 15000)
    assert.equal(entry.structure.totalDurationMs, 15000)
    assert.ok(codesOf(entry).includes('DURATION_FIXED'))
    assert.ok(entry.structure.durationCeilingMs >= entry.structure.totalDurationMs, 'o teto vem do catalogo de saida, nao do capricho')
    assert.ok(entry.structure.durationCeilingRuleIds.length > 0, 'o teto cita a regra que o define')
    for (const limitation of entry.limitations) {
        assert.ok((PRESET_CATALOG_LIMITATION_CODES as readonly string[]).includes(limitation.code), `codigo fora da lista fechada: ${limitation.code}`)
        assert.ok(limitation.detail.trim().length > 0, 'toda limitacao explica o motivo')
    }
    assert.ok(codesOf(entryOf(buildValue([catalogFile(definitionRaw('pc-exp', '1.0.0', { status: 'experimental' }))], { registryRaw: registryRaw([]) }))).includes('STATUS_EXPERIMENTAL'))
})

test('J.5: campos e midias projetam limites, obrigatoriedade e origens sem reinterpretar', () => {
    const catalog = buildValue([catalogFile(definitionRaw('pc-campos', '1.0.0'))], { registryRaw: registryRaw([]) })
    const entry = entryOf(catalog)

    assert.deepEqual(entry.fields.map((field) => [field.id, field.type, field.required, field.editable, field.scene]), [
        ['titulo', 'string', true, true, 'abertura'],
        ['destaque', 'string', false, true, 'demo'],
    ])
    assert.equal(entry.fields[0]?.maxLength, 60)
    assert.equal(entry.fields[0]?.limitMessage, 'Informe um titulo.')
    assert.equal(entry.fields[0]?.defaultValue, null, 'sem default declarado, sem default inventado')
    assert.deepEqual(entry.fields[1]?.enumValues, [])

    const slot = entry.media[0]
    assert.ok(slot)
    assert.equal(slot.slotId, 'captura')
    assert.equal(slot.required, true)
    assert.deepEqual(slot.acceptedTypes, ['image'])
    assert.equal(slot.aspectRatio, '9:16')
    assert.deepEqual(slot.allowedOrigins, ['screen-capture', 'tenant-asset-library'])
    assert.equal(slot.onMissing, 'block')
    assert.equal(slot.crop, 'authored')
    assert.equal(slot.durationMinMs, null)
    assert.equal(slot.durationMaxMs, null)
})

/* --------------------------------------------------------------------- leitura de disco */

test('J.6: a varredura so aceita arquivo de versao e avisa o resto', () => {
    const checkout = path.join(TEMP_ROOT, 'varredura')
    const presetDir = path.join(checkout, PRESET_CATALOG_DIRECTORY, 'pc-varrida')
    mkdirSync(presetDir, { recursive: true })
    writeFileSync(path.join(presetDir, '1.0.0.json'), `${JSON.stringify(definitionRaw('pc-varrida', '1.0.0'), null, 2)}\n`, 'utf8')
    writeFileSync(path.join(presetDir, 'NOTAS.md'), 'rascunho sem definicao\n', 'utf8')
    writeFileSync(path.join(checkout, PRESET_CATALOG_DIRECTORY, 'solt.json'), '{}\n', 'utf8')
    const registryDir = path.join(checkout, 'platform', 'registry')
    mkdirSync(registryDir, { recursive: true })
    writeFileSync(path.join(registryDir, 'preset-templates.json'), JSON.stringify(registryRaw([])), 'utf8')

    const listing = readPresetCatalogFiles(checkout)
    assert.ok(listing.ok, listing.ok ? '' : listing.message)
    if (!listing.ok) throw new Error('unreachable')
    assert.deepEqual(listing.value.files.map((file) => file.path), [`${PRESET_CATALOG_DIRECTORY}/pc-varrida/1.0.0.json`])
    assert.deepEqual(listing.value.unrecognized, [`${PRESET_CATALOG_DIRECTORY}/pc-varrida/NOTAS.md`, `${PRESET_CATALOG_DIRECTORY}/solt.json`])

    const catalog = loadPresetCatalog(checkout)
    assert.ok(catalog.ok, catalog.ok ? '' : `${catalog.failureCode} ${catalog.message}`)
    if (!catalog.ok) throw new Error('unreachable')
    assert.equal(catalog.value.entries.length, 1)
    assert.deepEqual(warningCodes(catalog.value), [
        'PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY',
        'PRESET_CATALOG_UNRECOGNIZED_FILE',
        'PRESET_CATALOG_UNRECOGNIZED_FILE',
    ])

    const semDiretorio = loadPresetCatalog(path.join(TEMP_ROOT, 'sem-presets'))
    assert.equal(semDiretorio.ok ? undefined : semDiretorio.failureCode, 'PRESET_CATALOG_DIRECTORY_MISSING')

    const quebrado = path.join(TEMP_ROOT, 'json-quebrado')
    mkdirSync(path.join(quebrado, PRESET_CATALOG_DIRECTORY, 'pc-ruim'), { recursive: true })
    writeFileSync(path.join(quebrado, PRESET_CATALOG_DIRECTORY, 'pc-ruim', '1.0.0.json'), '{ isto nao e json', 'utf8')
    const unreadable = readPresetCatalogFiles(quebrado)
    assert.equal(unreadable.ok ? undefined : unreadable.failureCode, 'PRESET_CATALOG_FILE_UNREADABLE')
    assert.equal(readPresetCatalogFiles(path.join(TEMP_ROOT, 'inexistente')).ok, false)

    const semRegistro = readPresetTemplateRegistry(quebrado)
    assert.equal(semRegistro.ok ? undefined : semRegistro.failureCode, 'PRESET_CATALOG_FILE_UNREADABLE', 'registro ausente e bloqueio, nao "sem restricao"')
    assert.equal(loadPresetCatalog(quebrado).ok, false)

    const caminhoSujo = loadPresetCatalog('   ')
    assert.equal(caminhoSujo.ok ? undefined : caminhoSujo.failureCode, 'PRESET_CATALOG_INPUT_INVALID')
})

test('J.6: acrescentar preset e acrescentar arquivo, sem tocar em codigo', () => {
    const checkout = path.join(TEMP_ROOT, 'expansao')
    const registryEntries: unknown[] = []
    for (const [index, id] of ['pc-camada-a', 'pc-camada-b'].entries()) {
        const hash = index === 0 ? HASH_A : HASH_B
        for (const version of ['1.0.0', '1.1.0']) {
            const directory = path.join(checkout, PRESET_CATALOG_DIRECTORY, id)
            mkdirSync(directory, { recursive: true })
            writeFileSync(path.join(directory, `${version}.json`), JSON.stringify(definitionRaw(id, version)), 'utf8')
        }
        registryEntries.push(registryEntryRaw(id, '1.1.0', { contentSha256: hash, rawSha256: hash }))
    }
    const registryDir = path.join(checkout, 'platform', 'registry')
    mkdirSync(registryDir, { recursive: true })
    writeFileSync(path.join(registryDir, 'preset-templates.json'), JSON.stringify(registryRaw(registryEntries)), 'utf8')
    const tenantDir = path.join(checkout, 'tenants', REAL_TENANT)
    mkdirSync(tenantDir, { recursive: true })
    writeFileSync(path.join(tenantDir, 'guardrails.json'), JSON.stringify({
        hyperframes: { nativeProjectScope: 'internal-draft', nativeProjectSha256Allowlist: [HASH_A] },
    }), 'utf8')

    const loaded = loadPresetCatalog(checkout)
    assert.ok(loaded.ok, loaded.ok ? '' : `${loaded.failureCode} ${loaded.message}`)
    if (!loaded.ok) throw new Error('unreachable')
    const catalog = loaded.value

    assert.equal(catalog.entries.length, 4, 'quatro arquivos = quatro entradas, sem lista paralela')
    assert.deepEqual(catalog.entries.map((entry) => `${entry.presetId}@${entry.version}@${entry.latest}`), [
        'pc-camada-a@1.0.0@false',
        'pc-camada-a@1.1.0@true',
        'pc-camada-b@1.0.0@false',
        'pc-camada-b@1.1.0@true',
    ])
    assert.equal(findPresetCatalogEntry(catalog, 'pc-camada-b')?.version, '1.1.0')
    assert.equal(entryOf(catalog, 1).integrity.authorization, 'allowlisted', 'a politica lida do checkout decide a autorizacao')
    assert.equal(entryOf(catalog, 3).integrity.authorization, 'not-allowlisted')
    assert.ok(warningCodes(catalog).includes('PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY'), 'as versoes antigas sem registro ficam avisadas')
})
