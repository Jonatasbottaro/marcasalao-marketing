/**
 * Testes de processo da CLI do catalogo de presets (`content:presets`).
 *
 * Superficie conferida: os tres exit codes (0 catalogo montado, 1 conteudo recusado,
 * 2 uso/diretorio/arquivo), a separacao stdout-relatorio e stderr-operacao, a paridade com
 * `loadPresetCatalog` em memoria, o filtro `--preset`/`--version` e — decisao da pendencia 1
 * da Fase I — uma unica coluna de hash na saida humana, com a derivacao local apenas em JSON.
 *
 * Os checkouts falsos vivem sob `dist/.preset-catalog-cli-tmp/` (dentro da raiz, ignorado
 * pelo Git). A arvore real do repositorio e somente lida.
 */
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { after, test } from 'node:test'

import { PRESET_PINNED_ENGINE_VERSION } from '../src/preset-contract.js'
import {
    PRESET_CATALOG_DIRECTORY,
    PRESET_CATALOG_REGISTRY_PATH,
    loadPresetCatalog,
    type PresetCatalog,
} from '../src/preset-catalog.js'
import { PRESET_INTEGRITY_SCHEMA_VERSION, PRESET_REGISTRY_KIND } from '../src/preset-integrity.js'
import { moduleRoot } from './contract-harness.js'
import { APPROVED_INSTALLED_PRESETS } from './preset-audit-expectations.js'

const cliPath = path.join(moduleRoot, 'dist', 'src', 'preset-catalog-cli.js')
const cliSourcePath = path.join(moduleRoot, 'src', 'preset-catalog-cli.ts')
const repoRoot = path.resolve(moduleRoot, '..')
const tempRoot = path.join(moduleRoot, 'dist', '.preset-catalog-cli-tmp')
rmSync(tempRoot, { recursive: true, force: true })
mkdirSync(tempRoot, { recursive: true })

const REAL_ID = 'pc-saas-product-showcase'
const REAL_SHA = '8bf0e9dcca176b21a37afea850c56e3c69d0c6bfc693f0595544dcab470c1080'

interface CliResult {
    status: number | null
    stdout: string
    stderr: string
}

function run(args: string[]): CliResult {
    const result = spawnSync(process.execPath, [cliPath, ...args], { encoding: 'utf8' })
    return { status: result.status, stdout: result.stdout ?? '', stderr: result.stderr ?? '' }
}

function definitionRaw(id: string, version: string): Record<string, unknown> {
    return {
        schemaVersion: 1,
        id,
        version,
        name: `Preset de teste ${id}`,
        category: 'demonstracao-sistema',
        description: 'Definicao usada pelos testes de processo da CLI do catalogo.',
        status: 'active',
        compatibility: {
            renderer: 'hyperframes',
            minEngineVersion: PRESET_PINNED_ENGINE_VERSION,
            outputProfiles: [{ profileId: 'facebook-reels-video', revision: 2 }],
            capabilities: ['native-project-render', 'still-preview', 'variables-file'],
            duration: { minMs: 6000, maxMs: 6000 },
        },
        composition: { tenant: 'marca-salao', project: `renderers/hyperframes/compositions/marca-salao/${id}` },
        scenes: [{ id: 'abertura', name: 'Abertura', narrativeFunction: 'hook', durationMs: 6000 }],
        parameters: [{ id: 'titulo', label: 'Titulo', type: 'string', required: true, editable: true, maxLength: 60, scene: 'abertura', errorMessage: 'Informe um titulo.' }],
        mediaSlots: [{
            id: 'captura',
            scene: 'abertura',
            purpose: 'Captura do produto',
            acceptedTypes: ['image'],
            recommended: { width: 1080, height: 1920 },
            aspectRatio: '9:16',
            allowedOrigins: ['screen-capture'],
            crop: 'authored',
            onMissing: 'block',
            required: true,
        }],
    }
}

let checkoutCount = 0

/** Checkout sintetico com `presets/` e registro da Fase I; so leitura, nunca escrita na arvore real. */
function fakeCheckout(options: { definitions?: Record<string, unknown>[]; registryEntries?: unknown[] } = {}): string {
    const root = path.join(tempRoot, `checkout-${checkoutCount++}`)
    for (const definition of options.definitions ?? []) {
        const directory = path.join(root, PRESET_CATALOG_DIRECTORY, String(definition.id))
        mkdirSync(directory, { recursive: true })
        writeFileSync(path.join(directory, `${String(definition.version)}.json`), JSON.stringify(definition, null, 2), 'utf8')
    }
    const registryFile = path.join(root, ...PRESET_CATALOG_REGISTRY_PATH.split('/'))
    mkdirSync(path.dirname(registryFile), { recursive: true })
    writeFileSync(registryFile, JSON.stringify({ schemaVersion: PRESET_INTEGRITY_SCHEMA_VERSION, kind: PRESET_REGISTRY_KIND, entries: options.registryEntries ?? [] }, null, 2), 'utf8')
    return root
}

function registryEntryRaw(presetId: string, overrides: Record<string, unknown> = {}) {
    return {
        presetId,
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        project: `renderers/hyperframes/compositions/marca-salao/${presetId}`,
        engineVersion: PRESET_PINNED_ENGINE_VERSION,
        contentSha256: 'ab'.repeat(32),
        rawSha256: 'ab'.repeat(32),
        files: 3,
        registeredIn: 'a29bbf4b1f673e8a3820909a95374c54344f51f2',
        evidence: 'docs/planejamento/R42-FASE-J.md',
        ...overrides,
    }
}

function expectedCatalog(absoluteRoot: string): PresetCatalog {
    const loaded = loadPresetCatalog(absoluteRoot)
    assert.ok(loaded.ok, `catalogo em memoria recusado: ${loaded.ok ? '' : `${loaded.failureCode} ${loaded.message}`}`)
    if (!loaded.ok) throw new Error('unreachable')
    return loaded.value
}

after(() => rmSync(tempRoot, { recursive: true, force: true }))

test('a CLI do catalogo reutiliza o helper compartilhado sem reimplementar a entrada', () => {
    const source = readFileSync(cliSourcePath, 'utf8')
    assert.match(source, /from '\.\/cli-input\.js'/, 'a CLI precisa importar cli-input.ts')
    for (const symbol of ['EXIT_VALID', 'EXIT_INVALID', 'EXIT_USAGE', 'parseFlags']) {
        assert.ok(source.includes(symbol), `a CLI precisa usar ${symbol} do helper compartilhado`)
    }
    for (const forbidden of ['function parseFlags', 'const EXIT_VALID', 'const EXIT_INVALID', 'const EXIT_USAGE', 'process.exit(', '#!', '.writeFileSync', 'readdirSync']) {
        assert.ok(!source.includes(forbidden), `a CLI nao pode reimplementar ou escrever: "${forbidden}"`)
    }
    // A projecao vem do modulo, nao de uma segunda leitura de arquivos dentro da CLI.
    assert.match(source, /from '\.\/preset-catalog\.js'/, 'a CLI precisa chamar a projecao do catalogo')
})

test('exit 0: o catalogo do checkout real bate com a projecao em memoria', () => {
    const result = run(['--json'])
    assert.equal(result.status, 0, `${result.stdout}${result.stderr}`)
    assert.equal(result.stderr, '', 'sucesso nao escreve nada em stderr')
    assert.deepEqual(JSON.parse(result.stdout), expectedCatalog(repoRoot))
    assert.equal(result.stdout.split('\n').some((line) => line.includes('\r')), false, 'stdout nao pode conter CR')

    const catalog = JSON.parse(result.stdout) as PresetCatalog
    assert.equal(catalog.summary.installedDefinitions, APPROVED_INSTALLED_PRESETS.length)
    assert.equal(catalog.entries.length, APPROVED_INSTALLED_PRESETS.length)
    assert.deepEqual(
        catalog.entries.map((entry) => `${entry.presetId}@${entry.version}`),
        APPROVED_INSTALLED_PRESETS.map((preset) => `${preset.presetId}@${preset.version}`),
    )
    assert.equal(catalog.entries[0]?.presetId, REAL_ID)
})

test('exit 0 sem --json: uma unica coluna de hash e os nove aspectos em texto', () => {
    const result = run([])
    assert.equal(result.status, 0, `${result.stdout}${result.stderr}`)
    assert.equal(result.stderr, '')
    const text = result.stdout

    assert.ok(text.includes('Catalogo de presets'), 'abre com a linha de resumo')
    for (const preset of APPROVED_INSTALLED_PRESETS) {
        assert.ok(text.includes(`${preset.presetId}@${preset.version}`), `ecoa id e versao de ${preset.presetId}`)
    }
    assert.ok(text.includes('definicao:'), 'aponta o arquivo da definicao')
    assert.ok(text.includes('categoria:'), 'aspecto: categoria')
    assert.ok(text.includes('formatos:'), 'aspecto: formatos aceitos')
    assert.ok(text.includes('campos configuraveis:'), 'aspecto: campos')
    assert.ok(text.includes('midias necessarias:'), 'aspecto: midias')
    assert.ok(text.includes('motor:'), 'aspecto: motor')
    assert.ok(text.includes('limitacoes:'), 'aspecto: limitacoes')
    assert.ok(text.includes('preview:'), 'aspecto: preview')

    for (const preset of APPROVED_INSTALLED_PRESETS) {
        const hashLines = text.split('\n').filter((line) => line.includes(preset.contentSha256))
        assert.equal(hashLines.length, 1, `a saida humana mostra o hash de ${preset.presetId} uma unica vez, apareceu em ${hashLines.length} linhas`)
        assert.ok(hashLines[0]?.includes('identidade'), 'a coluna humana e a identidade estavel, nao a derivacao local')
    }
    assert.equal(REAL_SHA, APPROVED_INSTALLED_PRESETS[0]?.contentSha256, 'a constante historica do teste continua sendo o hash do preset base')
    assert.ok(!text.includes('localDerivation'), 'derivacao local nao e coluna humana')
    assert.ok(!text.includes('motion typography') && !text.includes('product launch'), 'nenhum nome futuro na vitrine')
    assert.ok(text.includes('A biblioteca lista somente presets com definicao versionada'), 'fecha com a regra da secao 14.1')
    assert.equal(text.includes('{'), false, 'modo texto nao imprime JSON')
})

test('exit 0: --preset filtra a entrada e --version escolhe a versao exata', () => {
    const filtered = run(['--preset', REAL_ID])
    assert.equal(filtered.status, 0, `${filtered.stdout}${filtered.stderr}`)
    assert.ok(filtered.stdout.includes(`${REAL_ID}@1.0.0`))

    const asJson = run(['--preset', REAL_ID, '--json'])
    assert.equal(asJson.status, 0)
    assert.deepEqual(JSON.parse(asJson.stdout), expectedCatalog(repoRoot).entries[0])

    const exact = run(['--preset', REAL_ID, '--version', '1.0.0', '--json'])
    assert.equal(exact.status, 0)
    assert.equal((JSON.parse(exact.stdout) as { version: string }).version, '1.0.0')

    const withVersion = run(['--root', fakeCheckout({
        definitions: [definitionRaw('pc-cli-duas', '1.0.0'), definitionRaw('pc-cli-duas', '1.1.0')],
    }), '--preset', 'pc-cli-duas', '--json'])
    assert.equal(withVersion.status, 0, `${withVersion.stdout}${withVersion.stderr}`)
    assert.equal((JSON.parse(withVersion.stdout) as { version: string }).version, '1.1.0', 'sem versao pedida, a busca pega a maior')
})

test('exit 2: preset inexistente, versao malformada e flags fora do contrato', () => {
    const unknownPreset = run(['--preset', 'pc-que-nao-existe'])
    assert.equal(unknownPreset.status, 2)
    assert.equal(unknownPreset.stdout, '', 'erro de uso nao imprime catalogo em stdout')
    assert.match(unknownPreset.stderr, /nao esta instalada/)
    assert.match(unknownPreset.stderr, new RegExp(REAL_ID), 'a saida diz o que existe instalado')

    const unknownVersion = run(['--preset', REAL_ID, '--version', '9.9.9'])
    assert.equal(unknownVersion.status, 2)
    assert.match(unknownVersion.stderr, /Versoes instaladas/)

    const badVersion = run(['--preset', REAL_ID, '--version', 'latest'])
    assert.equal(badVersion.status, 2)
    assert.match(badVersion.stderr, /MAJOR\.MINOR\.PATCH/, 'apelido "latest" nao e versao')

    for (const args of [['--desconhecida', 'x'], ['--preset'], ['--preset', 'a', '--preset', 'b']]) {
        const result = run(args)
        assert.equal(result.status, 2, `${args.join(' ')}: ${result.stderr}`)
        assert.match(result.stderr, /Uso:/, 'todo erro de uso reimprime a linha de uso')
    }
})

test('exit 2: raiz sem presets/, registro ausente e arquivo ilegivel sao erro de uso', () => {
    const semDiretorio = run(['--root', path.join(tempRoot, 'nao-existe')])
    assert.equal(semDiretorio.status, 2, semDiretorio.stderr)
    assert.match(semDiretorio.stderr, /presets/)

    const semRegistro = fakeCheckout({ definitions: [definitionRaw('pc-cli-sozinha', '1.0.0')] })
    rmSync(path.join(semRegistro, ...PRESET_CATALOG_REGISTRY_PATH.split('/')))
    const registroAusente = run(['--root', semRegistro])
    assert.equal(registroAusente.status, 2, registroAusente.stderr)
    assert.match(registroAusente.stderr, /registro de templates/i, 'registro ausente e bloqueio de uso, nao catalogo vazio')

    const jsonRuim = fakeCheckout({ definitions: [definitionRaw('pc-cli-ruim', '1.0.0')] })
    writeFileSync(path.join(jsonRuim, PRESET_CATALOG_DIRECTORY, 'pc-cli-ruim', '1.0.0.json'), '{ quebrado', 'utf8')
    const ilegivel = run(['--root', jsonRuim])
    assert.equal(ilegivel.status, 2)
    assert.match(ilegivel.stderr, /JSON/i)
})

test('exit 1: conteudo recusado aparece em stderr com o codigo, e o stdout fica vazio', () => {
    const divergente = fakeCheckout({
        definitions: [definitionRaw('pc-cli-div', '1.0.0')],
        registryEntries: [registryEntryRaw('pc-cli-div', { project: 'renderers/hyperframes/compositions/marca-salao/pc-cli-outro' })],
    })
    const mismatch = run(['--root', divergente])
    assert.equal(mismatch.status, 1, `${mismatch.stdout}${mismatch.stderr}`)
    assert.equal(mismatch.stdout, '')
    assert.match(mismatch.stderr, /PRESET_CATALOG_REGISTRY_MISMATCH/)

    const definicaoRuim = fakeCheckout({ definitions: [{ ...definitionRaw('pc-cli-quebrada', '1.0.0'), name: undefined }] })
    const invalida = run(['--root', definicaoRuim])
    assert.equal(invalida.status, 1, `${invalida.stdout}${invalida.stderr}`)
    assert.match(invalida.stderr, /PRESET_CATALOG_DEFINITION_INVALID/)

    const registroRuim = fakeCheckout({ definitions: [definitionRaw('pc-cli-registro', '1.0.0')], registryEntries: [registryEntryRaw('pc-cli-registro', { contentSha256: 'zz' })] })
    const registroRecusado = run(['--root', registroRuim])
    assert.equal(registroRecusado.status, 1)
    assert.match(registroRecusado.stderr, /PRESET_CATALOG_REGISTRY_INVALID/)
})

test('exit 0 com aviso: arquivo solto no catalogo e entrada registrada sem definicao aparecem na saida', () => {
    const root = fakeCheckout({
        definitions: [definitionRaw('pc-cli-avisos', '1.0.0')],
        registryEntries: [registryEntryRaw('pc-cli-fantasma')],
    })
    writeFileSync(path.join(root, PRESET_CATALOG_DIRECTORY, 'LEIA-ME.md'), 'nota de vitrine\n', 'utf8')

    const result = run(['--root', root])
    assert.equal(result.status, 0, `${result.stdout}${result.stderr}`)
    assert.ok(result.stdout.includes('aviso [PRESET_CATALOG_UNRECOGNIZED_FILE]'), result.stdout)
    assert.ok(result.stdout.includes('aviso [PRESET_CATALOG_REGISTRY_WITHOUT_DEFINITION]'), result.stdout)
    assert.ok(result.stdout.includes('aviso [PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY]'), result.stdout)
    assert.equal(result.stdout.split('\n').filter((line) => line.startsWith('pc-cli-avisos@')).length, 1)
    assert.ok(!result.stdout.includes('pc-cli-fantasma@1.0.0 —'), 'entrada registrada sem arquivo nao vira item da lista')

    const json = run(['--root', root, '--json'])
    assert.equal(json.status, 0)
    assert.deepEqual(JSON.parse(json.stdout), expectedCatalog(root))
})
