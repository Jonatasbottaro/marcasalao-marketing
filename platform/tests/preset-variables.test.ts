/**
 * Parametrizacao segura da instancia (R4.2, Fase H — H.1/H.2/H.4).
 *
 * O que e conferido aqui: valores do operador atravessam o produtor de variaveis
 * como DADOS — sem transformacao, sem interpolacao em HTML/JS/CSS/shell e sem
 * superficie que aceite marcação — com erro legivel nos limites de texto e recusa
 * de esquemas executaveis em URLs.
 *
 * Nenhuma leitura de disco, render ou rede: os documentos sao sinteticos.
 */
import assert from 'node:assert/strict'
import { test } from 'node:test'

import { PRESET_PINNED_ENGINE_VERSION, type PresetDefinition, type PresetInstance } from '../src/preset-contract.js'
import { buildPresetVariables, type PresetVariablesFailureCode, type PresetVariablesFailureDetail } from '../src/preset-variables.js'
import { validatePresetInstance, validatePresetDefinition } from '../src/validate-preset.js'

function scene(overrides: Record<string, unknown> = {}) {
    return {
        id: 'abertura',
        name: 'Abertura',
        narrativeFunction: 'hook',
        durationMs: 6000,
        ...overrides,
    }
}

function textParameter(overrides: Record<string, unknown> = {}) {
    return {
        id: 'titulo',
        label: 'Titulo da abertura',
        type: 'string',
        required: true,
        editable: true,
        maxLength: 500,
        scene: 'abertura',
        errorMessage: 'Informe um titulo de ate 500 caracteres.',
        ...overrides,
    }
}

function imageSlot(overrides: Record<string, unknown> = {}) {
    return {
        id: 'selo',
        scene: 'abertura',
        purpose: 'Selo visual do tenant',
        acceptedTypes: ['image'],
        recommended: { width: 1080, height: 1080 },
        aspectRatio: '1:1',
        allowedOrigins: ['tenant-asset-library'],
        crop: 'authored',
        onMissing: 'authored-fallback',
        required: false,
        ...overrides,
    }
}

function definitionWith(overrides: Record<string, unknown> = {}) {
    return {
        schemaVersion: 1,
        id: 'pc-teste',
        version: '1.0.0',
        name: 'Preset de teste',
        category: 'demonstracao-sistema',
        description: 'Familia de pecas vertical usada para exercitar o contrato.',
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
        scenes: [scene()],
        parameters: [textParameter()],
        mediaSlots: [imageSlot()],
        ...overrides,
    }
}

function acceptedDefinition(overrides: Record<string, unknown> = {}): PresetDefinition {
    const result = validatePresetDefinition(definitionWith(overrides))
    assert.ok(result.ok, `base valida recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    return result.preset
}

function instanceWith(overrides: Record<string, unknown> = {}) {
    return {
        schemaVersion: 1,
        id: 'pc-teste-c001',
        campaignId: 'c-2026-12-teste',
        presetId: 'pc-teste',
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        values: { titulo: 'Agenda do dia por profissional' },
        media: [],
        ...overrides,
    }
}

/** Retorna a instancia validada pelo contrato, na forma consumida pelo produtor. */
function acceptedInstance(overrides: Record<string, unknown> = {}): PresetInstance {
    const definition = acceptedDefinition(overrides.definition as Record<string, unknown> | undefined)
    const result = validatePresetInstance(definition, instanceWith(overrides.instance as Record<string, unknown> | undefined))
    assert.ok(result.ok, `instancia base recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    return result.instance
}

function rejectedCode(definition: PresetDefinition, instance: PresetInstance): { code: PresetVariablesFailureCode; subject: string | null; message: string; detail: PresetVariablesFailureDetail | null } {
    const result = buildPresetVariables(definition, instance)
    assert.ok(!result.ok, 'o produtor deveria recusar esta entrada')
    if (result.ok) throw new Error('unreachable')
    return { code: result.failureCode, subject: result.subject, message: result.message, detail: result.detail }
}

/** H.1: o quadro de ataque da missao, valor a valor. */
const PAYLOADS: readonly string[] = [
    "aspas simples e apostrofo: salao d'agua, l'oreal, it's",
    'aspas duplas: um "painel" por pessoa',
    'acentos e cedilha: ação, coração, ççç, àéíóú, âêô, ãõ, ü',
    'caracteres especiais: ~ - _ = + [ ] { } | ; : ^ % $ # @ ! * & ( ) < > ? / \\',
    'quebras de linha\nsegunda linha\nterceira linha',
    'HTML-like: <script>alert(1)</script>',
    'HTML-like: <img src=x onerror=alert(1)>',
    'HTML-like: </div><!-- comentario -->&amp;',
    'JS-like: ${process.env.SECRET}',
    'JS-like: require("child_process")',
    'JS-like: "); alert(1); ("',
    'JS-like: `backtick ${template}`',
    'URL malformada: http://',
    'URL malformada: https:///x',
    'URL malformada: https:\\\\example.com',
    'URL malformada: ://sem-esquema',
    'URL malformada: http://[sem-closing',
    'unicode: emoji 📅, árabe مرحبا, hebraico שלום, japonês 日本語, zero-width \u200b',
]

test('H.1: valores hostis atravessam como dados, byte a byte, sem virar codigo', () => {
    const definition = acceptedDefinition()
    for (const payload of PAYLOADS) {
        const instance = acceptedInstance({ instance: { values: { titulo: payload } } })
        const result = buildPresetVariables(definition, instance)
        assert.ok(result.ok, `payload recusado: ${JSON.stringify(payload.slice(0, 40))}`)
        if (!result.ok) throw new Error('unreachable')
        assert.equal(result.variables['titulo'], payload, `valor alterado no caminho: ${JSON.stringify(payload.slice(0, 40))}`)
        const roundTrip = JSON.parse(JSON.stringify(result.variables)) as Record<string, unknown>
        assert.deepEqual(roundTrip, result.variables, 'saida nao e JSON pura')
        for (const value of Object.values(result.variables)) {
            assert.ok(['string', 'number', 'boolean'].includes(typeof value), `valor nao-primitivo na saida: ${typeof value}`)
        }
    }
})

test('H.1: string longa no limite do contrato atravessa; acima do limite, erro legivel', () => {
    const definition = acceptedDefinition()
    const noLimit = acceptedDefinition({ parameters: [textParameter({ maxLength: undefined })] })
    const noLimitInstance = acceptedInstance({ definition: { parameters: [textParameter({ maxLength: undefined })] }, instance: { values: { titulo: 'x'.repeat(500) } } })
    const noLimitResult = buildPresetVariables(noLimit, noLimitInstance)
    assert.ok(noLimitResult.ok)
    if (!noLimitResult.ok) throw new Error('unreachable')
    assert.equal(noLimitResult.variables['titulo'], 'x'.repeat(500))

    const forgedInstance = { ...acceptedInstance(), values: { titulo: 'x'.repeat(501) } } as unknown as PresetInstance
    const rejection = rejectedCode(definition, forgedInstance)
    assert.equal(rejection.code, 'PRESET_VARIABLES_VALUE_OVERFLOW')
    assert.equal(rejection.subject, 'titulo')
    const detail = rejection.detail as { limit: number; received: number; hint: string }
    assert.equal(detail.limit, 500)
    assert.equal(detail.received, 501)
    assert.equal(detail.hint, 'Informe um titulo de ate 500 caracteres.')
    assert.match(rejection.message, /Informe um titulo de ate 500 caracteres\./)
    assert.match(rejection.message, /limite 500 caracteres, recebido 501/)
    assert.match(rejection.message, /Reduza o texto/)
})

test('H.2: limite por campo vence o padrao do contrato, com erro legivel que cita o campo', () => {
    const definition = acceptedDefinition({ parameters: [textParameter({ maxLength: 20 })] })
    const forgedInstance = { ...acceptedInstance(), values: { titulo: 'uma linha de vinte e um' } } as unknown as PresetInstance
    const rejection = rejectedCode(definition, forgedInstance)
    assert.equal(rejection.code, 'PRESET_VARIABLES_VALUE_OVERFLOW')
    const detail = rejection.detail as { limit: number; received: number; parameterId: string; label: string }
    assert.equal(detail.limit, 20)
    assert.equal(detail.received, 23)
    assert.equal(detail.parameterId, 'titulo')
    assert.equal(detail.label, 'Titulo da abertura')
    assert.match(rejection.message, /Titulo da abertura/)
})

test('H.1: chave desconhecida, numero nao-finito e enum fora das opcoes sao recusados', () => {
    const enumParameter = { id: 'variante', label: 'Variante', type: 'enum', required: false, maxLength: undefined, errorMessage: 'Escolha uma variante.', options: [{ value: 'a', label: 'A' }, { value: 'b', label: 'B' }] }
    const definition = acceptedDefinition({ parameters: [textParameter(), textParameter(enumParameter)] })
    const forgedUnknown = { ...acceptedInstance(), values: { titulo: 'ok', intruso: '<script>' } } as unknown as PresetInstance
    assert.equal(rejectedCode(definition, forgedUnknown).code, 'PRESET_VARIABLES_INPUT_INVALID')
    const forgedEnum = { ...acceptedInstance(), values: { titulo: 'ok', variante: 'c' } } as unknown as PresetInstance
    assert.equal(rejectedCode(definition, forgedEnum).code, 'PRESET_VARIABLES_INPUT_INVALID')
    const numberParameter = { id: 'destaque-x', label: 'Destaque', type: 'number', required: false, maxLength: undefined, errorMessage: 'Informe um numero.' }
    const definitionNumber = acceptedDefinition({ parameters: [textParameter(numberParameter)] })
    const forgedNumber = { ...acceptedInstance({ definition: { parameters: [textParameter(numberParameter)] }, instance: { values: { 'destaque-x': 260 } } }), values: { 'destaque-x': Number.NaN } } as unknown as PresetInstance
    assert.equal(rejectedCode(definitionNumber, forgedNumber).code, 'PRESET_VARIABLES_INPUT_INVALID')
})

test('H.4: esquema executavel e recusado; URL http(s) fora da forma canonica tambem; texto comum e URL inofensiva atravessam', () => {
    const definition = acceptedDefinition()
    const forbidden = ['javascript:alert(1)', 'JaVaScRiPt:alert(1)', 'data:text/html;base64,PHNjcmlwdD4=', 'file:///C:/janela.html', 'vbscript:MsgBox(1)', 'blob:https://exemplo.com/uuid', 'https:\\\\example.com', 'javascript\u0009:alert(1)', 'java\nscript:alert(1)']
    for (const payload of forbidden) {
        const instance = acceptedInstance({ instance: { values: { titulo: payload } } })
        const rejection = rejectedCode(definition, instance)
        assert.equal(rejection.code, 'PRESET_VARIABLES_URL_SCHEME_FORBIDDEN', `esquema deveria ser recusado: ${payload}`)
        assert.match(rejection.message, /esquema executavel|forma canonica/)
    }
    const allowed = ['https://marcasalao.com.br', 'HTTP://EXEMPLO.COM.BR/rateios', 'Atendimento: das 8h as 18h', 'Veja mais em /rateios', 'destaque 3:1', 'https://multitrackhub.com.br/rateios?utm=campanha', 'https:///x', 'mailto:alguem@exemplo.com', 'HTML-like: <b>destaque</b>']
    for (const payload of allowed) {
        const instance = acceptedInstance({ instance: { values: { titulo: payload } } })
        const result = buildPresetVariables(definition, instance)
        assert.ok(result.ok, `texto comum recusado: ${payload}`)
    }
})

test('H.1: numeros e booleanos atravessam; midia entra como vinculo de slot; fallback nao entra', () => {
    const overrides = {
        parameters: [
            textParameter(),
            textParameter({ id: 'destaque-x', label: 'Destaque', type: 'number', required: false, maxLength: undefined, errorMessage: 'Informe um numero.' }),
            textParameter({ id: 'tem-selo', label: 'Tem selo', type: 'boolean', required: false, maxLength: undefined, errorMessage: 'Informe sim ou nao.' }),
        ],
        mediaSlots: [imageSlot(), imageSlot({ id: 'selo-extra', scene: 'abertura', purpose: 'Selo opcional extra' })],
    }
    const definition = acceptedDefinition(overrides)
    const instance = acceptedInstance({
        definition: overrides,
        instance: {
            values: { titulo: 'Agenda do dia', 'destaque-x': 260, 'tem-selo': true },
            media: [{ slotId: 'selo', type: 'image', path: 'midia/selo.png', origin: 'tenant-asset-library' }],
        },
    })
    const result = buildPresetVariables(definition, instance)
    assert.ok(result.ok)
    if (!result.ok) throw new Error('unreachable')
    assert.deepEqual(result.variables, { titulo: 'Agenda do dia', 'destaque-x': 260, 'tem-selo': true, selo: 'midia/selo.png' })
    assert.equal(Object.keys(result.variables).includes('selo-extra'), false, 'slot sem midia nao pode entrar como variavel')
})

test('H.1: vinculo de midia com slot incompativel e recusado em defesa em profundidade', () => {
    const definition = acceptedDefinition()
    const forged = { ...acceptedInstance(), media: [{ slotId: 'selo', type: 'video', path: 'midia/selo.mp4', origin: 'tenant-asset-library' }] } as unknown as PresetInstance
    const rejection = rejectedCode(definition, forged)
    assert.equal(rejection.code, 'PRESET_VARIABLES_INPUT_INVALID')
    assert.equal(rejection.subject, 'selo')
})
