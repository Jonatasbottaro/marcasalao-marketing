/**
 * Testes de processo da CLI do contrato de presets (`content:validate-preset`).
 *
 * Superficie conferida: os tres exit codes (0 contrato aceito, 1 JSON legivel com
 * contrato invalido, 2 uso/arquivo/JSON), o contrato de saida (stdout somente o
 * relatorio; stderr somente a operacao), a paridade com `reportPresetContract` em
 * memoria e — exigencia da reconciliacao — o uso do helper compartilhado
 * `cli-input.ts`, sem parser, exit code ou leitura de arquivo reimplementados.
 *
 * Os artefatos temporarios vivem sob `dist/` (ignorado pelo Git e dentro da raiz do
 * projeto), entao o teste nao escreve fora do checkout.
 */
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { after, test } from 'node:test'

import type { PresetValidationReport } from '../src/validation-report.js'
import { reportPresetContract } from '../src/validate-preset.js'
import { moduleRoot } from './contract-harness.js'

const cliPath = path.join(moduleRoot, 'dist', 'src', 'validate-preset-cli.js')
const cliSourcePath = path.join(moduleRoot, 'src', 'validate-preset-cli.ts')
const examplesDir = path.join(moduleRoot, 'examples', 'presets')
const tempRoot = path.join(moduleRoot, 'dist', '.preset-cli-tmp')
mkdirSync(tempRoot, { recursive: true })

const officialDefinition = JSON.parse(readFileSync(path.join(examplesDir, 'pc-agenda-por-profissional.json'), 'utf8')) as Record<string, unknown>
const officialInstance = JSON.parse(readFileSync(path.join(examplesDir, 'pc-agenda-por-profissional.c001.instance.json'), 'utf8')) as Record<string, unknown>

interface CliResult {
    status: number | null
    stdout: string
    stderr: string
}

function run(args: string[]): CliResult {
    const result = spawnSync(process.execPath, [cliPath, ...args], { encoding: 'utf8' })
    return { status: result.status, stdout: result.stdout ?? '', stderr: result.stderr ?? '' }
}

let stageCount = 0

/** Escreve um documento novo: cada execucao ve exatamente o JSON daquele caso. */
function stage(label: string, document: unknown): string {
    const safe = label.replace(/[^a-z0-9-]/gi, '-').slice(0, 40)
    const filePath = path.join(tempRoot, `${safe}-${stageCount++}.json`)
    writeFileSync(filePath, `${JSON.stringify(document, null, 2)}\n`, 'utf8')
    return filePath
}

function section(document: Record<string, unknown>, key: string): Record<string, unknown> {
    return document[key] as Record<string, unknown>
}

function firstSlot(document: Record<string, unknown>): unknown {
    return (document.mediaSlots as unknown[])[0]
}

function firstParameter(document: Record<string, unknown>): unknown {
    return (document.parameters as unknown[])[0]
}

function runPreset(document: unknown, instance?: unknown, extra: string[] = ['--json']): CliResult {
    const args = ['--preset', stage('preset', document)]
    if (instance !== undefined) args.push('--instance', stage('instancia', instance))
    return run([...args, ...extra])
}

after(() => rmSync(tempRoot, { recursive: true, force: true }))

test('a CLI do preset reutiliza o helper compartilhado sem reimplementar a entrada', () => {
    const source = readFileSync(cliSourcePath, 'utf8')

    assert.match(source, /from '\.\/cli-input\.js'/, 'a CLI precisa importar cli-input.ts')
    for (const symbol of ['EXIT_VALID', 'EXIT_INVALID', 'EXIT_USAGE', 'parseFlags', 'readJsonFile', 'formatIssue']) {
        assert.ok(source.includes(symbol), `a CLI precisa usar ${symbol} do helper compartilhado`)
    }

    for (const forbidden of [
        'function parseArgs',
        'function parseFlags',
        'function readJsonFile',
        'function formatIssue',
        'const EXIT_VALID',
        'const EXIT_INVALID',
        'const EXIT_USAGE',
        'process.exit(',
        '#!',
    ]) {
        assert.ok(!source.includes(forbidden), `a CLI nao pode reimplementar "${forbidden}"`)
    }

    // Leitura de disco so pelo helper: nenhum outro acesso a fs entra na CLI.
    assert.ok(!/require\('node:fs'\)|from 'node:fs'/.test(source), 'a CLI nao pode ler arquivos por conta propria')
    assert.ok(!source.includes('.writeFileSync'), 'a CLI nao pode gravar arquivos')
})

test('exit 0: os exemplos oficiais devolvem exatamente o relatorio em memoria', () => {
    const definitionPath = stage('oficial-preset', officialDefinition)
    const instancePath = stage('oficial-instancia', officialInstance)

    const result = run(['--preset', definitionPath, '--instance', instancePath, '--json'])
    assert.equal(result.status, 0, `${result.stdout}${result.stderr}`)
    assert.equal(result.stderr, '', 'sucesso nao escreve nada em stderr')

    const report = JSON.parse(result.stdout) as PresetValidationReport
    assert.deepEqual(report, reportPresetContract(officialDefinition, officialInstance))
    assert.equal(report.valid, true, JSON.stringify(report.errors))
    assert.equal(report.summary, 'Preset contract is valid.')
    assert.equal(report.presetId, 'pc-agenda-por-profissional')
    assert.equal(report.instanceId, 'pc-agenda-por-profissional-c001')
    // Teto vem do catalogo: R-FB-06 limita o par declarado a 90 s.
    assert.equal(report.durationCeilingMs, 90_000)
    assert.deepEqual(report.durationCeilingRuleIds, ['R-FB-06'])
    assert.deepEqual(report.errors, [])
    assert.ok(report.warnings.length > 0, 'camadas nao provadas precisam aparecer como aviso')

    assert.equal(result.stdout, `${JSON.stringify(report, null, 2)}\n`)
    assert.ok(!result.stdout.includes('\r'), 'stdout nao pode conter CR')
})

test('exit 0 sem --json: stdout traz somente o relatorio em texto', () => {
    const result = run(['--preset', stage('texto', officialDefinition)])
    assert.equal(result.status, 0, `${result.stdout}${result.stderr}`)
    const firstLine = result.stdout.split('\n')[0]
    assert.equal(firstLine, 'Preset contract is valid.')
    assert.ok(result.stdout.includes('pc-agenda-por-profissional@'), 'o texto ecoa preset e versao')
    assert.ok(result.stdout.includes('90000 ms (R-FB-06)'), 'o texto ecoa o teto do catalogo')
    assert.ok(!result.stdout.includes('{'), 'modo texto nao imprime JSON')
    assert.equal(result.stderr, '')
})

test('exit 1: definicao invalida devolve o mesmo relatorio do validador em memoria', () => {
    const cases: Array<{ name: string; document: unknown; code: string }> = [
        { name: 'schemaVersion desconhecido', document: { ...officialDefinition, schemaVersion: 9 }, code: 'PRESET_SCHEMA_VERSION_UNSUPPORTED' },
        { name: 'id fora do namespace', document: { ...officialDefinition, id: 'agenda-por-profissional' }, code: 'PRESET_ID_INVALID' },
        { name: 'perfil de imagem na v1', document: { ...officialDefinition, compatibility: { ...section(officialDefinition, 'compatibility'), outputProfiles: [{ profileId: 'instagram-feed-image-square', revision: 1 }] } }, code: 'PRESET_PROFILE_NOT_VIDEO' },
        { name: 'proporcao nao reduzida', document: { ...officialDefinition, mediaSlots: [{ ...(firstSlot(officialDefinition) as Record<string, unknown>), aspectRatio: '1080:1080' }] }, code: 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH' },
        { name: 'parametro color', document: { ...officialDefinition, parameters: [{ ...(firstParameter(officialDefinition) as Record<string, unknown>), type: 'color' }] }, code: 'PRESET_PARAMETER_TYPE_FORBIDDEN_V1' },
    ]

    for (const caseItem of cases) {
        const result = runPreset(caseItem.document)
        assert.equal(result.status, 1, `${caseItem.name}: stdout=${result.stdout} stderr=${result.stderr}`)
        const report = JSON.parse(result.stdout) as PresetValidationReport
        assert.equal(report.valid, false, caseItem.name)
        assert.deepEqual(report, reportPresetContract(caseItem.document), `CLI divergiu do validador em "${caseItem.name}"`)
        assert.ok(report.errors.some((error) => error.code === caseItem.code), `${caseItem.name}: faltou ${caseItem.code}`)
        assert.equal(result.stderr, '', 'diagnostico de dominio nao migra para stderr')
    }

    const human = runPreset({ ...officialDefinition, schemaVersion: 9 }, undefined, [])
    assert.equal(human.status, 1)
    assert.match(human.stdout, /PRESET_SCHEMA_VERSION_UNSUPPORTED/)
})

test('exit 1: instancia invalida contra a definicao pinada sai no relatorio', () => {
    const result = runPreset(officialDefinition, { ...officialInstance, presetVersion: '9.9.9' })
    assert.equal(result.status, 1, `${result.stdout}${result.stderr}`)
    const report = JSON.parse(result.stdout) as PresetValidationReport
    assert.deepEqual(report, reportPresetContract(officialDefinition, { ...officialInstance, presetVersion: '9.9.9' }))
    assert.ok(report.errors.some((error) => error.code === 'PRESET_INSTANCE_VERSION_MISMATCH'), result.stdout)
    assert.equal(report.instanceId, null, 'instancia recusada nao pode ser ecoada como aceita')

    // Slot opcional sem midia nao e erro: e o fallback autoral nomeado no relatorio.
    const shipped = runPreset(officialDefinition, officialInstance)
    assert.equal(shipped.status, 0, `${shipped.stdout}${shipped.stderr}`)
    assert.deepEqual((JSON.parse(shipped.stdout) as PresetValidationReport).fallbackSlotIds, ['selo-tenant'])

    const stripped = runPreset(officialDefinition, { ...officialInstance, media: [] })
    assert.equal(stripped.status, 1, `${stripped.stdout}${stripped.stderr}`)
    assert.ok((JSON.parse(stripped.stdout) as PresetValidationReport).errors.some((error) => error.code === 'PRESET_INSTANCE_MEDIA_SLOT_MISSING'), stripped.stdout)
})

test('exit 1: definicao recusada nomeia a instancia nao avaliada, sem cruza-la', () => {
    const result = runPreset({ ...officialDefinition, status: 'rascunho' }, officialInstance)
    assert.equal(result.status, 1, result.stdout)
    const report = JSON.parse(result.stdout) as PresetValidationReport
    assert.ok(report.errors.some((error) => error.code === 'PRESET_STATUS_INVALID'))
    assert.ok(report.warnings.some((warning) => warning.code === 'PRESET_INSTANCE_NOT_CHECKED'), result.stdout)
    assert.equal(report.instanceId, null)
})

test('exit 1: null lido do disco e documento invalido, nao erro de leitura', () => {
    const nullPath = path.join(tempRoot, 'nulo.json')
    writeFileSync(nullPath, 'null\n', 'utf8')
    const result = run(['--preset', nullPath, '--json'])
    assert.equal(result.status, 1, `${result.stdout}${result.stderr}`)
    const report = JSON.parse(result.stdout) as PresetValidationReport
    assert.deepEqual(report.errors.map((error) => error.code), ['PRESET_INVALID'])
    assert.equal(report.presetId, null)
})

test('exit 2: todo erro de uso devolve stdout vazio e diagnostico em stderr', () => {
    const goodPreset = stage('uso-preset', officialDefinition)
    const goodInstance = stage('uso-instancia', officialInstance)
    const malformed = path.join(tempRoot, 'malformado.json')
    writeFileSync(malformed, '{ nao e json', 'utf8')
    const missing = path.join(tempRoot, 'nao-existe.json')

    const usageCases: Array<{ name: string; args: string[] }> = [
        { name: 'nenhum argumento', args: [] },
        { name: 'faltando --preset', args: ['--instance', goodInstance] },
        { name: 'flag sem valor', args: ['--preset'] },
        { name: 'valor ausente antes de outra flag', args: ['--preset', '--instance', goodInstance] },
        { name: 'flag desconhecida', args: ['--definition', goodPreset] },
        { name: 'flag repetida', args: ['--preset', goodPreset, '--preset', goodPreset] },
        { name: '--instance repetido', args: ['--preset', goodPreset, '--instance', goodInstance, '--instance', goodInstance] },
        { name: '--json repetido', args: ['--preset', goodPreset, '--json', '--json'] },
        { name: 'argumento sem flag', args: [goodPreset] },
        { name: 'preset inexistente', args: ['--preset', missing] },
        { name: 'instancia inexistente', args: ['--preset', goodPreset, '--instance', missing] },
        { name: 'preset malformado', args: ['--preset', malformed] },
        { name: 'instancia malformada', args: ['--preset', goodPreset, '--instance', malformed] },
    ]

    for (const caseItem of usageCases) {
        const result = run(caseItem.args)
        assert.equal(result.status, 2, `${caseItem.name}: stdout=${result.stdout} stderr=${result.stderr}`)
        assert.equal(result.stdout, '', `${caseItem.name}: erro de uso nao pode imprimir relatorio`)
        assert.ok(result.stderr.length > 0, `${caseItem.name}: erro de uso precisa de diagnostico em stderr`)
        assert.ok(!result.stderr.includes(' at '), `${caseItem.name}: stderr com stack trace`)
        assert.ok(!result.stderr.includes('Error:'), `${caseItem.name}: stderr com classe de erro crua`)
    }

    for (const result of [run([]), run(['--preset'])]) {
        assert.equal(result.status, 2)
        assert.match(result.stderr, /^Erro de uso: /m)
        assert.match(result.stderr, /Uso: node dist\/src\/validate-preset-cli\.js --preset <caminho>/)
    }

    for (const [result, file] of [[run(['--preset', malformed]), malformed], [run(['--preset', missing]), missing]] as Array<[CliResult, string]>) {
        assert.equal(result.status, 2)
        assert.match(result.stderr, /^Erro: /m)
        assert.ok(result.stderr.includes(file), 'o canal de operacao precisa dizer qual arquivo falhou')
        // O caminho do arquivo so aparece no canal de operacao (stderr); o stdout fica vazio.
        assert.equal(result.stdout, '', 'erro de leitura nao pode imprimir relatorio')
    }
})

test('a saida de dominio e deterministica e nao expoe caminhos da maquina', () => {
    const args = ['--preset', stage('det-preset', { ...officialDefinition, schemaVersion: 9 }), '--json']
    const first = run(args)
    const second = run(args)
    assert.equal(first.status, 1)
    assert.equal(first.stdout, second.stdout, 'duas execucoes produziram JSON diferente')
    assert.equal(first.stderr, second.stderr)

    for (const output of [first.stdout, first.stderr]) {
        assert.ok(!output.includes(tempRoot), 'a saida contem o caminho absoluto do diretorio temporario')
        assert.ok(!output.includes(moduleRoot), 'a saida contem o caminho absoluto do modulo')
        assert.ok(!/\d{4}-\d{2}-\d{2}T[\d:.]+Z/.test(output), 'a saida contem um timestamp ISO')
    }

    const report = JSON.parse(first.stdout) as PresetValidationReport
    assert.deepEqual(Object.keys(report).sort(), [
        'durationCeilingMs',
        'durationCeilingRuleIds',
        'errors',
        'fallbackSlotIds',
        'instanceId',
        'mediaSlotCount',
        'parameterCount',
        'pendingRuleIds',
        'presetId',
        'presetVersion',
        'profileIds',
        'sceneCount',
        'status',
        'summary',
        'unverified',
        'valid',
        'valueCount',
        'warnings',
    ])
    for (const item of [...report.errors, ...report.warnings]) {
        assert.deepEqual(Object.keys(item).sort(), ['code', 'message', 'path'])
        assert.ok(!item.path.includes(path.sep), `caminho logico com separador de sistema: ${item.path}`)
        assert.ok(!/^[A-Za-z]:[\\/]/.test(item.path), `caminho absoluto no path: ${item.path}`)
        assert.ok(!item.message.includes('\\'), `message com separador de sistema: ${item.message}`)
    }
})

test('a CLI le somente os arquivos informados e nao cria outputs nem os muta', () => {
    const caseDir = path.join(tempRoot, 'somente-leitura')
    rmSync(caseDir, { recursive: true, force: true })
    mkdirSync(caseDir, { recursive: true })
    const presetPath = path.join(caseDir, 'preset.beat-plan.json')
    const instancePath = path.join(caseDir, 'preset.instance.json')
    writeFileSync(presetPath, `${JSON.stringify(officialDefinition, null, 2)}\n`, 'utf8')
    writeFileSync(instancePath, `${JSON.stringify(officialInstance, null, 2)}\n`, 'utf8')
    const before = [presetPath, instancePath].map((file) => readFileSync(file, 'utf8'))

    const result = run(['--preset', presetPath, '--instance', instancePath, '--json'])
    assert.equal(result.status, 0, result.stderr)
    assert.deepEqual(readdirSync(caseDir).sort(), ['preset.beat-plan.json', 'preset.instance.json'], 'a CLI nao pode criar arquivos alem dos informados')
    assert.deepEqual([presetPath, instancePath].map((file) => readFileSync(file, 'utf8')), before, 'a CLI nao pode mutar os arquivos validados')
})
