/**
 * CLI do catalogo de presets comerciais (`content:presets`).
 *
 * Uso:
 *   node dist/src/preset-catalog-cli.js [--preset <id>] [--version <semver>] [--root <dir>] [--json]
 *
 * Exit codes:
 *   0 — catalogo montado; avisos, se houver, aparecem na saida;
 *   1 — conteudo do catalogo recusado (definicao fora do contrato, caminho que contradiz a
 *       definicao, versao duplicada, registro divergente ou registro malformado);
 *   2 — erro de uso, diretorio `presets/` ausente, arquivo ilegivel ou preset inexistente.
 *
 * Flags, leitura de JSON e exit codes vem de `cli-input.js`; a projecao vem de
 * `preset-catalog.js`, a mesma funcao usada pelos testes. A CLI le somente a arvore rastreada
 * do checkout informado: nao acessa rede, nao abre midia, nao grava nada, nao renderiza e nao
 * le `.env`. A saida humana mostra uma unica coluna de hash (a identidade estavel entre
 * estacoes); a derivacao local sai apenas em `--json` (pendencia 1 da Fase I). Caminho absoluto
 * de maquina nunca aparece no relatorio: os caminhos sao sempre relativos a raiz.
 */

import path from 'node:path'
import { fileURLToPath } from 'node:url'

import { EXIT_INVALID, EXIT_USAGE, EXIT_VALID, parseFlags } from './cli-input.js'
import {
    findPresetCatalogEntry,
    loadPresetCatalog,
    type PresetCatalog,
    type PresetCatalogEntry,
    type PresetCatalogResult,
} from './preset-catalog.js'

const VALUE_FLAGS = ['--preset', '--version', '--root'] as const

const USAGE = 'Uso: node dist/src/preset-catalog-cli.js [--preset <id>] [--version <semver>] [--root <dir>] [--json]'

/** Raiz do checkout a partir do arquivo compilado: `dist/src/` fica dois niveis abaixo dela. */
function defaultRepoRoot(): string {
    return path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..', '..')
}

function usageError(reason: string): void {
    console.error(`Erro de uso: ${reason}`)
    console.error(USAGE)
}

function formatDuration(ms: number): string {
    return ms % 1000 === 0 ? `${ms / 1000}s` : `${ms}ms`
}

function renderEntry(entry: PresetCatalogEntry): string[] {
    const lines: string[] = []
    lines.push(`${entry.presetId}@${entry.version} — ${entry.name}${entry.latest ? '' : ' (versao antiga)'}`)
    lines.push(`  definicao: ${entry.definitionPath}`)
    lines.push(`  categoria: ${entry.category}`)
    lines.push(`  estado: ${entry.status}`)
    lines.push(`  motor: ${entry.engine.renderer}, min ${entry.engine.minEngineVersion}, pin ${entry.engine.pinnedEngineVersion}`
        + `${entry.engine.registryEngineVersion === null ? '' : `, registro ${entry.engine.registryEngineVersion}`}`)
    lines.push(`  cenas: ${entry.structure.sceneCount} somando ${formatDuration(entry.structure.totalDurationMs)}`
        + ` (janela declarada ${formatDuration(entry.structure.durationMinMs)}-${formatDuration(entry.structure.durationMaxMs)}`
        + `, teto do catalogo ${formatDuration(entry.structure.durationCeilingMs)})`)

    const formats = entry.formats.map((format) => format.resolved
        ? `${format.profileId}@r${format.revision} ${format.aspectRatio} ${format.width}x${format.height} (${format.exportState})`
        : `${format.profileId}@r${format.revision} nao resolvido no catalogo de saida`)
    lines.push(`  formatos: ${formats.length === 0 ? '-' : formats.join(' | ')}`)

    const editable = entry.fields.filter((field) => field.editable)
    lines.push(`  campos configuraveis: ${editable.length} de ${entry.fields.length}`)
    for (const field of editable) {
        const limits: string[] = []
        if (field.maxLength !== null) limits.push(`ate ${field.maxLength} caracteres`)
        if (field.minValue !== null || field.maxValue !== null) limits.push(`entre ${String(field.minValue ?? '-inf')} e ${String(field.maxValue ?? '+inf')}`)
        if (field.enumValues.length > 0) limits.push(`valores: ${field.enumValues.join('|')}`)
        const requiredMark = field.required ? 'obrigatorio' : 'opcional'
        const defaultValue = field.defaultValue === null ? 'sem default' : `default ${JSON.stringify(field.defaultValue)}`
        lines.push(`    - ${field.id} (${field.type}, ${requiredMark}, cena ${field.scene}): ${field.label}; ${limits.length === 0 ? defaultValue : `${defaultValue}, ${limits.join(', ')}`}`)
    }

    const requiredMedia = entry.media.filter((slot) => slot.required)
    lines.push(`  midias necessarias: ${requiredMedia.length} obrigatoria(s) de ${entry.media.length}`)
    for (const slot of entry.media) {
        lines.push(`    - ${slot.slotId} (${slot.acceptedTypes.join('/')}, ${slot.aspectRatio}, cena ${slot.scene}, `
            + `${slot.required ? 'obrigatoria' : 'opcional'}, ausente => ${slot.onMissing}, corte ${slot.crop})`)
    }

    lines.push(`  preview: still ${entry.preview.stillCapabilityDeclared ? 'declarado' : 'indisponivel'}`
        + `, entrada ${entry.preview.compositionEntryPath} ${entry.preview.compositionEntryPresent === true ? 'presente' : entry.preview.compositionEntryPresent === false ? 'ausente' : 'nao sondada'}`
        + `, still pronto: ${entry.preview.pregeneratedStillPath === null ? 'nenhum versionado' : entry.preview.pregeneratedStillPath}`)
    lines.push(`  integridade: ${entry.integrity.registered ? 'registrada' : 'sem registro'}; identidade ${entry.integrity.templateSha256 ?? '-'}`
        + `; projeto nativo ${entry.integrity.authorization}; escopo ${entry.integrity.nativeProjectScope ?? '-'}`
        + `${entry.integrity.registeredIn === null ? '' : `; registrado em ${entry.integrity.registeredIn}`}`)

    lines.push(`  limitacoes: ${entry.limitations.length === 0 ? 'nenhuma registrada' : ''}`)
    for (const limitation of entry.limitations) {
        lines.push(`    - [${limitation.code}] ${limitation.detail}`)
    }
    return lines
}

function renderHuman(catalog: PresetCatalog, entries: readonly PresetCatalogEntry[]): string {
    const lines: string[] = [
        `Catalogo de presets (${catalog.summary.directory}): ${catalog.summary.installedDefinitions} definicao(oes), `
        + `${catalog.summary.distinctPresetIds} preset(s), ${catalog.summary.registryEntries} entrada(s) no registro.`,
    ]
    if (entries.length === 0) {
        lines.push('Nenhuma preset instalada corresponde ao filtro.')
    }
    for (const entry of entries) {
        lines.push(...renderEntry(entry))
    }
    for (const warning of catalog.warnings) {
        lines.push(`aviso [${warning.code}] ${warning.subject}: ${warning.message}`)
    }
    lines.push('A biblioteca lista somente presets com definicao versionada; nomes futuros da missao nao aparecem aqui antes de existirem.')
    return lines.join('\n')
}

function isUsageFailure(result: PresetCatalogResult<unknown>): boolean {
    return result.ok === false
        && (result.failureCode === 'PRESET_CATALOG_DIRECTORY_MISSING' || result.failureCode === 'PRESET_CATALOG_FILE_UNREADABLE')
}

function main(argv: string[]): number {
    const parsed = parseFlags(argv, VALUE_FLAGS)
    if (parsed.error !== null) {
        usageError(parsed.error)
        return EXIT_USAGE
    }

    const repoRoot = parsed.values.root ?? defaultRepoRoot()
    const loaded = loadPresetCatalog(repoRoot)
    if (!loaded.ok) {
        if (isUsageFailure(loaded)) {
            console.error(`Erro de uso: ${loaded.message}`)
            console.error(USAGE)
            return EXIT_USAGE
        }
        console.error(`Catalogo recusado [${loaded.failureCode}]${loaded.subject === null ? '' : ` em ${loaded.subject}`}: ${loaded.message}`)
        return EXIT_INVALID
    }
    const catalog = loaded.value

    const presetId = parsed.values.preset
    if (presetId === undefined) {
        console.log(parsed.json ? JSON.stringify(catalog, null, 2) : renderHuman(catalog, catalog.entries))
        return EXIT_VALID
    }

    const requestedVersion = parsed.values.version
    if (requestedVersion !== undefined && !/^\d+\.\d+\.\d+$/.test(requestedVersion)) {
        usageError('--version precisa ser MAJOR.MINOR.PATCH')
        return EXIT_USAGE
    }
    const entry = findPresetCatalogEntry(catalog, presetId, requestedVersion)
    if (entry === null) {
        const installed = catalog.entries.filter((candidate) => candidate.presetId === presetId)
        console.error(`Erro de uso: preset ${presetId}${requestedVersion === undefined ? '' : `@${requestedVersion}`} nao esta instalada no catalogo.`)
        console.error(installed.length === 0
            ? `Presets instaladas: ${catalog.summary.distinctPresetIds === 0 ? '-' : [...new Set(catalog.entries.map((candidate) => candidate.presetId))].join(', ')}.`
            : `Versoes instaladas para ${presetId}: ${installed.map((candidate) => candidate.version).join(', ')}.`)
        return EXIT_USAGE
    }
    console.log(parsed.json ? JSON.stringify(entry, null, 2) : renderHuman(catalog, [entry]))
    return EXIT_VALID
}

try {
    process.exitCode = main(process.argv.slice(2))
} catch (error: unknown) {
    // Sanitizado: nenhuma stack trace por padrao.
    const message = error instanceof Error ? error.message : String(error)
    console.error(`Erro inesperado: ${message}`)
    process.exitCode = EXIT_USAGE
}
