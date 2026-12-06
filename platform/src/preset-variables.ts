/**
 * Produtor de variaveis da instancia (R4.2, Fase H — parametrizacao segura, H.1/H.2/H.4).
 *
 * O unico produto desta camada e um objeto JSON simples `{id: valor}` consumido pelo
 * motor HyperFrames via `--variables-file` (declaracoes em `data-composition-variables`,
 * bindings `data-var-text` / `data-var-src`). Nada aqui constroi HTML, CSS, seletor,
 * expressao JavaScript ou comando: o valor sai exatamente como entrou, como dado.
 *
 * Garantias implementadas:
 *   H.1 - valor nunca e interpretado como codigo: saida apenas com primitivos
 *         (string/number/boolean), chaves limitadas aos ids declarados na definicao
 *         e aos slots de midia da instancia; nenhuma API recebe marcacao. Texto com
 *         quebras de linha, aspas, acentos ou unicode atravessa como dados.
 *   H.2 - texto acima do limite do campo (declaracao da definicao; padrao do contrato)
 *         e recusado com erro legivel (mensagem do campo + limite + recebido); nao
 *         existe reducao automatica de tipografia.
 *   H.4 - esquemas executaveis (javascript:, data:, blob:, filesystem:, file:,
 *         vbscript:) sao recusados; URL http(s) precisa estar na forma canonica
 *         scheme://host. Texto que o parser nao reconhece como URL, e texto com
 *         esquema inofensivo, atravessam como dados inertes.
 *
 * A camada e pura: nao le disco, nao executa processo e nao emite rede. A verificacao
 * fisica de midia vive em `preset-media-verify.ts`; a conferencia das declaracoes do
 * projeto nativo vive em `preset-composition-verify.ts`.
 */
import {
    PRESET_LIMITS,
    type PresetDefinition,
    type PresetInstance,
    type PresetValue,
} from './preset-contract.js'

/** Codigo estavel de cada falha do produtor de variaveis. */
export type PresetVariablesFailureCode =
    | 'PRESET_VARIABLES_INPUT_INVALID'
    | 'PRESET_VARIABLES_VALUE_OVERFLOW'
    | 'PRESET_VARIABLES_URL_SCHEME_FORBIDDEN'

/** Detalhe legivel da falha, para o operador corrigir o campo indicado. */
export interface PresetVariablesFailureDetail {
    readonly parameterId: string
    readonly label: string
    readonly received: number
    readonly limit: number | null
    readonly hint: string | null
}

export type PresetVariablesResult =
    | {
        readonly ok: true
        /** Objeto `{id: valor}` exatamente na forma consumida por `--variables-file`. */
        readonly variables: Readonly<Record<string, PresetValue>>
    }
    | {
        readonly ok: false
        readonly failureCode: PresetVariablesFailureCode
        readonly subject: string | null
        readonly message: string
        readonly detail: PresetVariablesFailureDetail | null
    }

/** Esquema canonico exigido quando um valor-string forma URL http(s) (H.4). */
const CANONICAL_HTTP_PREFIX = /^https?:\/\//i

/** Esquemas que o navegador executa ou que abrem recurso local — sempre recusados (H.4). */
const EXECUTABLE_SCHEMES = new Set(['javascript:', 'data:', 'blob:', 'filesystem:', 'file:', 'vbscript:'])

function fail(
    failureCode: PresetVariablesFailureCode,
    subject: string | null,
    message: string,
    detail: PresetVariablesFailureDetail | null,
): PresetVariablesResult {
    return { ok: false, failureCode, subject, message, detail }
}

function detailOf(parameter: { readonly id: string; readonly label: string }, received: number, limit: number | null): PresetVariablesFailureDetail {
    return { parameterId: parameter.id, label: parameter.label, received, limit, hint: null }
}

/**
 * H.4: analise sintatica de string, sem DNS e sem conexao, como no contrato de
 * composicao (`validate-composition.ts`). O parser WHATWG remove tab/quebra antes
 * de ler o esquema, entao `javascript\u0009:` e variantes com quebra sao pegos aqui.
 * Texto comum ("Atendimento das 8h") nao forma URL e nao passa por aqui.
 */
function forbiddenUrlScheme(value: string): string | null {
    let parsed: URL
    try {
        parsed = new URL(value)
    } catch {
        return null
    }
    if (EXECUTABLE_SCHEMES.has(parsed.protocol)) {
        return `esquema executavel nao autorizado: ${parsed.protocol}`
    }
    if (parsed.protocol === 'http:' || parsed.protocol === 'https:') {
        return CANONICAL_HTTP_PREFIX.test(value) ? null : 'URL http(s) fora da forma canonica scheme://host'
    }
    return null
}

/**
 * H.1/H.2/H.4: produz o objeto de variaveis da instancia validada. Valores e vinculos
 * de midia entram como dados; cada verificacao recusada cita o campo, o limite e a
 * correcao pedida ao operador, sem transformar o valor.
 */
export function buildPresetVariables(definition: PresetDefinition, instance: PresetInstance): PresetVariablesResult {
    const parametersById = new Map(definition.parameters.map((parameter) => [parameter.id, parameter]))
    const slotsById = new Map(definition.mediaSlots.map((slot) => [slot.id, slot]))

    const merged: Record<string, PresetValue> = {}

    for (const [key, rawValue] of Object.entries(instance.values)) {
        const parameter = parametersById.get(key)
        if (parameter === undefined) {
            return fail('PRESET_VARIABLES_INPUT_INVALID', key, `Valor para parametro nao declarado na definicao: ${key}.`, null)
        }
        if (parameter.type === 'string') {
            if (typeof rawValue !== 'string' || rawValue.length === 0 || rawValue !== rawValue.trim()) {
                return fail('PRESET_VARIABLES_INPUT_INVALID', key, `Valor do campo ${key} precisa ser texto sem bordas de espaco.`, null)
            }
            const limit = parameter.maxLength ?? PRESET_LIMITS.textValue.maxLength
            if (rawValue.length > limit) {
                return fail(
                    'PRESET_VARIABLES_VALUE_OVERFLOW',
                    key,
                    `${parameter.errorMessage} Reduza o texto do campo "${parameter.label}" (${parameter.id}): limite ${limit} caracteres, recebido ${rawValue.length}.`,
                    { ...detailOf(parameter, rawValue.length, limit), hint: parameter.errorMessage },
                )
            }
            const schemeViolation = forbiddenUrlScheme(rawValue)
            if (schemeViolation !== null) {
                return fail(
                    'PRESET_VARIABLES_URL_SCHEME_FORBIDDEN',
                    key,
                    `Campo "${parameter.label}" (${parameter.id}) contem ${schemeViolation}. Use um endereco http(s) canonico ou texto simples.`,
                    detailOf(parameter, rawValue.length, null),
                )
            }
            merged[key] = rawValue
        } else if (parameter.type === 'number') {
            if (typeof rawValue !== 'number' || !Number.isFinite(rawValue)) {
                return fail('PRESET_VARIABLES_INPUT_INVALID', key, `Valor do campo ${key} precisa ser numero finito.`, null)
            }
            merged[key] = rawValue
        } else if (parameter.type === 'boolean') {
            if (typeof rawValue !== 'boolean') {
                return fail('PRESET_VARIABLES_INPUT_INVALID', key, `Valor do campo ${key} precisa ser booleano.`, null)
            }
            merged[key] = rawValue
        } else {
            const options = parameter.options
            if (typeof rawValue !== 'string' || options === undefined || !options.some((option) => option.value === rawValue)) {
                return fail('PRESET_VARIABLES_INPUT_INVALID', key, `Valor do campo ${key} precisa ser uma das opcoes declaradas.`, null)
            }
            merged[key] = rawValue
        }
    }

    for (const entry of instance.media) {
        const slot = slotsById.get(entry.slotId)
        if (slot === undefined) {
            return fail('PRESET_VARIABLES_INPUT_INVALID', entry.slotId, `Midia vinculada a slot nao declarado: ${entry.slotId}.`, null)
        }
        if (!slot.acceptedTypes.includes(entry.type)) {
            return fail('PRESET_VARIABLES_INPUT_INVALID', entry.slotId, `Tipo ${entry.type} nao aceito pelo slot ${entry.slotId}.`, null)
        }
        merged[entry.slotId] = entry.path
    }

    const variables: Record<string, PresetValue> = {}
    for (const key of Object.keys(merged).sort()) {
        variables[key] = merged[key] as PresetValue
    }
    return { ok: true, variables }
}
