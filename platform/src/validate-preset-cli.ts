/**
 * CLI de validacao do contrato de preset comercial (`content:validate-preset`).
 *
 * Uso:
 *   node dist/src/validate-preset-cli.js --preset <caminho> [--instance <caminho>] [--json]
 *
 * Exit codes:
 *   0 — definicao aceita (e instancia, quando informada, aceita contra a definicao);
 *   1 — JSON legivel com contrato invalido (relatorio emitido);
 *   2 — erro de uso, arquivo ausente ou JSON malformado.
 *
 * Flags, leitura de JSON, exit codes e formato de diagnostico vem de `cli-input.js`;
 * o relatorio vem de `validate-preset.js`, a mesma funcao usada pelos testes. A CLI
 * le somente os arquivos informados: nao acessa rede, nao abre midia, nao grava
 * nada, nao renderiza e nao le `.env`. O caminho do arquivo de entrada jamais entra
 * no relatorio, que so ecoa IDs e codigos estaveis.
 */

import {
    EXIT_INVALID,
    EXIT_USAGE,
    EXIT_VALID,
    formatIssue,
    parseFlags,
    readJsonFile,
} from './cli-input.js'
import { reportPresetContract } from './validate-preset.js'
import type { PresetValidationReport } from './validation-report.js'

const VALUE_FLAGS = ['--preset', '--instance'] as const

const USAGE = 'Uso: node dist/src/validate-preset-cli.js --preset <caminho> [--instance <caminho>] [--json]'

function usageError(reason: string): void {
    console.error(`Erro de uso: ${reason}`)
    console.error(USAGE)
}

function renderHuman(report: PresetValidationReport): string {
    const lines: string[] = [report.summary]
    lines.push(`preset: ${report.presetId ?? '-'}@${report.presetVersion ?? '-'}`)
    lines.push(`profiles: ${report.profileIds.length === 0 ? '-' : report.profileIds.join(', ')}`)
    lines.push(`cenas/parametros/slots: ${report.sceneCount}/${report.parameterCount}/${report.mediaSlotCount}`)
    lines.push(`teto de duracao: ${report.durationCeilingMs ?? '-'} ms (${report.durationCeilingRuleIds.join(', ') || 'teto interno do contrato'})`)
    if (report.instanceId !== null) {
        lines.push(`instancia: ${report.instanceId} com ${report.valueCount} valor(es)`)
    }
    for (const error of report.errors) {
        lines.push(formatIssue(error))
    }
    for (const warning of report.warnings) {
        lines.push(formatIssue(warning))
    }
    return lines.join('\n')
}

function main(argv: string[]): number {
    const parsed = parseFlags(argv, VALUE_FLAGS)
    if (parsed.error !== null) {
        usageError(parsed.error)
        return EXIT_USAGE
    }

    const presetPath = parsed.values.preset
    if (presetPath === undefined) {
        usageError('a flag --preset e obrigatoria')
        return EXIT_USAGE
    }

    const presetFile = readJsonFile(presetPath)
    if ('error' in presetFile) {
        console.error(presetFile.error)
        return EXIT_USAGE
    }

    let instanceInput: unknown
    const instancePath = parsed.values.instance
    if (instancePath !== undefined) {
        const instanceFile = readJsonFile(instancePath)
        if ('error' in instanceFile) {
            console.error(instanceFile.error)
            return EXIT_USAGE
        }
        instanceInput = instanceFile.value
    }

    const report = instancePath !== undefined
        ? reportPresetContract(presetFile.value, instanceInput)
        : reportPresetContract(presetFile.value)
    console.log(parsed.json ? JSON.stringify(report, null, 2) : renderHuman(report))

    return report.valid ? EXIT_VALID : EXIT_INVALID
}

try {
    process.exitCode = main(process.argv.slice(2))
} catch (error: unknown) {
    // Sanitizado: nenhuma stack trace por padrao.
    const message = error instanceof Error ? error.message : String(error)
    console.error(`Erro inesperado: ${message}`)
    process.exitCode = EXIT_USAGE
}
