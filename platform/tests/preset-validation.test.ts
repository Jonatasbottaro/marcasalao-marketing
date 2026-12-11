/**
 * Contrato de PresetDefinition v1 e PresetInstance v1 (R4.2, Fase F).
 *
 * O que e conferido aqui e a camada de dados pura: vocabulario exato, limites,
 * regras cruzadas (cena referenciada, proporcao reduzida, trava de edicao, teto
 * de duracao vindo do catalogo) e o pinamento da instancia contra a definicao.
 *
 * Duas coisas sao verificadas de proposito:
 *   - o teto de duracao **nao** e uma constante: muda com os perfis declarados;
 *   - o que esta camada nao prova sai em `unverified`/avisos, nunca como sucesso.
 *
 * Nenhuma leitura de disco, render ou rede: os documentos sao sinteticos.
 */
import assert from 'node:assert/strict'
import { test } from 'node:test'

import {
    PRESET_HOMOLOGATED_PROFILE_IDS,
    PRESET_PINNED_ENGINE_VERSION,
    type PresetDefinition,
    type PresetDefinitionFailureCode,
    type PresetInstanceFailureCode,
} from '../src/preset-contract.js'
import { validatePresetDefinition, validatePresetInstance } from '../src/validate-preset.js'

const NATIVE_PROJECT = 'renderers/hyperframes/compositions/marca-salao/pc-teste'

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
        maxLength: 60,
        scene: 'abertura',
        errorMessage: 'Informe um titulo de ate 60 caracteres.',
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
        composition: { tenant: 'marca-salao', project: NATIVE_PROJECT },
        scenes: [scene()],
        parameters: [textParameter()],
        mediaSlots: [imageSlot()],
        ...overrides,
    }
}

function compatibilityWith(overrides: Record<string, unknown>) {
    return { ...definitionWith().compatibility, ...overrides }
}

/** Retorna a definicao validada; falha o teste se o contrato recusar a base. */
function acceptedDefinition(overrides: Record<string, unknown> = {}): PresetDefinition {
    const result = validatePresetDefinition(definitionWith(overrides))
    assert.ok(result.ok, `base valida recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    return result.preset
}

function rejectedDefinition(document: unknown): PresetDefinitionFailureCode {
    const result = validatePresetDefinition(document)
    assert.ok(!result.ok, 'o contrato deveria recusar este documento')
    if (result.ok) throw new Error('unreachable')
    return result.failureCode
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

function rejectedInstance(definition: PresetDefinition, instance: unknown): PresetInstanceFailureCode {
    const result = validatePresetInstance(definition, instance)
    assert.ok(!result.ok, 'a instancia deveria ser recusada')
    if (result.ok) throw new Error('unreachable')
    return result.failureCode
}

function enumParameter(overrides: Record<string, unknown> = {}) {
    return textParameter({
        id: 'servico',
        type: 'enum',
        required: false,
        maxLength: undefined,
        options: [
            { value: 'corte', label: 'Corte' },
            { value: 'penteado', label: 'Penteado' },
        ],
        default: 'corte',
        ...overrides,
    })
}

test('F.1 a F.4: definicao minima valida e aceita com as camadas nao provadas nomeadas', () => {
    const result = validatePresetDefinition(definitionWith())
    assert.ok(result.ok, `recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    assert.equal(result.preset.id, 'pc-teste')
    assert.deepEqual([...result.unverified].sort(), [
        'NATIVE_PROJECT_HASH_NOT_CHECKED',
        'VARIABLES_NOT_DECLARED_IN_COMPOSITION',
    ])
    // facebook-reels-video carrega a pendencia nominal P-FB-03; instagram nao tem.
    assert.deepEqual(result.pendingRuleIds, ['P-FB-03'])
    assert.equal(result.durationCeilingMs, 90_000)
    assert.equal(result.preset.composition.project, NATIVE_PROJECT)
})

test('F.2: o teto de duracao vem do catalogo e muda com os perfis declarados', () => {
    const reels = validatePresetDefinition(definitionWith())
    assert.ok(reels.ok)
    // Facebook Reels carrega R-FB-06 (90 s): e o teto do par declarado.
    assert.equal(reels.durationCeilingMs, 90_000)
    assert.deepEqual(reels.durationCeilingRuleIds, ['R-FB-06'])

    const shortsOnly = validatePresetDefinition(definitionWith({
        compatibility: compatibilityWith({
            outputProfiles: [{ profileId: 'youtube-shorts', revision: 3 }],
            duration: { minMs: 5000, maxMs: 170_000 },
        }),
        scenes: [scene({ durationMs: 60_000 }), scene({ id: 'segunda', durationMs: 60_000 })],
    }))
    assert.ok(shortsOnly.ok, `Shorts ate 170 s deveria caber em R-YT-01 (180 s): ${shortsOnly.ok ? '' : shortsOnly.failureCode}`)
    assert.equal(shortsOnly.durationCeilingMs, 180_000)
    assert.deepEqual(shortsOnly.durationCeilingRuleIds, ['R-YT-01'])

    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({
            outputProfiles: [{ profileId: 'youtube-shorts', revision: 3 }],
            duration: { minMs: 5000, maxMs: 200_000 },
        }),
        scenes: [scene({ durationMs: 60_000 }), scene({ id: 'segunda', durationMs: 60_000 })],
    })), 'PRESET_DURATION_ABOVE_CEILING')
})

test('F.2: pendencias nominais de fonte dos perfis sao devolvidas, nunca viram erro', () => {
    const result = validatePresetDefinition(definitionWith({
        compatibility: compatibilityWith({
            outputProfiles: [
                { profileId: 'facebook-reels-video', revision: 2 },
                { profileId: 'youtube-shorts', revision: 3 },
            ],
        }),
    }))
    assert.ok(result.ok, `recusada: ${result.ok ? '' : result.failureCode}`)
    assert.deepEqual(result.pendingRuleIds, ['P-FB-03', 'P-YT-03'])
})

test('F.5: namespace, versao e vocabulario de topo sao exatos', () => {
    assert.equal(rejectedDefinition(definitionWith({ id: 'agenda-por-profissional' })), 'PRESET_ID_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ id: 'pc-Teste' })), 'PRESET_ID_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ version: '1.0' })), 'PRESET_VERSION_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ schemaVersion: 2 })), 'PRESET_SCHEMA_VERSION_UNSUPPORTED')
    assert.equal(rejectedDefinition(definitionWith({ status: 'rascunho' })), 'PRESET_STATUS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ nome: 'extra' })), 'PRESET_UNKNOWN_FIELD')
    assert.equal(rejectedDefinition(definitionWith({ name: 'a'.repeat(121) })), 'PRESET_NAME_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ category: 'Demonstracao' })), 'PRESET_CATEGORY_INVALID')
    assert.equal(rejectedDefinition('nada'), 'PRESET_INVALID')
})

test('F.2: motor, pino do runtime e perfis fora da v1 sao recusados com codigo proprio', () => {
    assert.equal(rejectedDefinition(definitionWith({ compatibility: compatibilityWith({ renderer: 'remotion' }) })), 'PRESET_RENDERER_UNSUPPORTED')
    assert.equal(rejectedDefinition(definitionWith({ compatibility: compatibilityWith({ minEngineVersion: '0.9.104' }) })), 'PRESET_ENGINE_VERSION_ABOVE_PIN')
    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({
            outputProfiles: [
                { profileId: 'facebook-reels-video', revision: 2 },
                { profileId: 'instagram-feed-image-square', revision: 1 },
            ],
        }),
    })), 'PRESET_PROFILE_NOT_VIDEO')
    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({ outputProfiles: [{ profileId: 'tiktok-reels-video', revision: 1 }] }),
    })), 'PRESET_PROFILE_UNKNOWN')
    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({ outputProfiles: [{ profileId: 'youtube-shorts', revision: 2 }] }),
    })), 'PRESET_PROFILE_REVISION_INVALID')
    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({ capabilities: ['motion-blur', 'native-project-render'] }),
    })), 'PRESET_CAPABILITY_UNKNOWN')
})

test('F.2: feed quadrado, horizontal e Stories seguem fora da v1', () => {
    const excluded = [
        ['instagram-feed-image-square', 'PRESET_PROFILE_NOT_VIDEO'],
        ['facebook-feed-image-square', 'PRESET_PROFILE_NOT_VIDEO'],
        ['instagram-stories-video', 'PRESET_PROFILE_NOT_HOMOLOGATED'],
        ['facebook-stories-video', 'PRESET_PROFILE_NOT_HOMOLOGATED'],
        ['youtube-video-horizontal', 'PRESET_PROFILE_NOT_HOMOLOGATED'],
        ['tiktok-reels-video', 'PRESET_PROFILE_UNKNOWN'],
    ] as const
    for (const [profileId, expected] of excluded) {
        const code = rejectedDefinition(definitionWith({
            compatibility: compatibilityWith({ outputProfiles: [{ profileId, revision: 1 }] }),
        }))
        assert.equal(code, expected, `${profileId} deveria ser recusado fora da v1`)
    }
    assert.deepEqual([...PRESET_HOMOLOGATED_PROFILE_IDS], ['instagram-reels-video', 'facebook-reels-video', 'youtube-shorts'])
})

test('F.2: composicao referencia projeto nativo por caminho relativo dentro do tenant', () => {
    assert.equal(rejectedDefinition(definitionWith({ composition: { tenant: 'marca-salao', project: 'outro/lugar' } })), 'PRESET_COMPOSITION_PROJECT_SCOPE_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/multitrack-hub/pc-teste' } })), 'PRESET_COMPOSITION_PROJECT_SCOPE_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/marca-salao/../pc-teste' } })), 'PRESET_COMPOSITION_PROJECT_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ composition: { tenant: 'Marca Salao', project: NATIVE_PROJECT } })), 'PRESET_COMPOSITION_TENANT_INVALID')
})

test('F.3: cenas sao unicas, kebab, com funcao prevista e soma dentro da janela', () => {
    assert.equal(rejectedDefinition(definitionWith({ scenes: [scene(), scene()] })), 'PRESET_SCENE_ID_DUPLICATE')
    assert.equal(rejectedDefinition(definitionWith({ scenes: [scene({ narrativeFunction: 'venda-garantida' })] })), 'PRESET_SCENE_FUNCTION_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ scenes: [scene({ durationMs: 300 })] })), 'PRESET_SCENE_DURATION_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ scenes: [] })), 'PRESET_SCENE_COUNT_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ scenes: [scene(), scene({ id: 'meio', durationMs: 9000 })] })), 'PRESET_TOTAL_DURATION_INVALID')

    const result = validatePresetDefinition(definitionWith({ scenes: [scene(), scene({ id: 'meio', durationMs: 1000 })] }))
    assert.ok(result.ok, '6000 + 1000 = 7000 cai na janela [5000, 8000]')
})

test('F.3: campo configuravel declara tipo, limites, padrao, mensagem, cena e edicao', () => {
    const parameters = (parameter: Record<string, unknown>) => [textParameter(parameter)]
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ type: 'color' }) })), 'PRESET_PARAMETER_TYPE_FORBIDDEN_V1')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ type: 'currency' }) })), 'PRESET_PARAMETER_TYPE_UNSUPPORTED')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ required: true, editable: false }) })), 'PRESET_PARAMETER_LOCK_CONFLICT')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ required: false, editable: false }) })), 'PRESET_PARAMETER_LOCK_CONFLICT')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ scene: 'inexistente' }) })), 'PRESET_PARAMETER_SCENE_UNKNOWN')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ showForProfileIds: ['youtube-shorts'] }) })), 'PRESET_PARAMETER_PROFILE_UNKNOWN')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ label: 'x' }) })), 'PRESET_PARAMETER_LABEL_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ errorMessage: 'curta' }) })), 'PRESET_PARAMETER_MESSAGE_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [textParameter(), textParameter()] })), 'PRESET_PARAMETER_ID_DUPLICATE')
    assert.equal(rejectedDefinition(definitionWith({ parameters: parameters({ cor: '#FFF' }) })), 'PRESET_UNKNOWN_FIELD')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [] })), 'PRESET_PARAMETER_COUNT_INVALID')
})

test('F.3: constraint e default so existem quando o tipo os prev', () => {
    assert.equal(rejectedDefinition(definitionWith({ parameters: [textParameter({ min: 1 })] })), 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [textParameter({ type: 'number', maxLength: undefined, min: 10, max: 5 })] })), 'PRESET_PARAMETER_CONSTRAINT_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [textParameter({ default: 12 })] })), 'PRESET_PARAMETER_DEFAULT_TYPE_MISMATCH')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [textParameter({ default: 'x'.repeat(80) })] })), 'PRESET_PARAMETER_DEFAULT_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [enumParameter({ options: undefined })] })), 'PRESET_PARAMETER_OPTIONS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [enumParameter({ options: [{ value: 'corte', label: 'Corte' }, { value: 'corte', label: 'Repetido' }] })] })), 'PRESET_PARAMETER_OPTION_DUPLICATE')
    assert.equal(rejectedDefinition(definitionWith({ parameters: [enumParameter({ default: 'escova' })] })), 'PRESET_PARAMETER_DEFAULT_NOT_IN_OPTIONS')

    const ok = validatePresetDefinition(definitionWith({
        parameters: [
            textParameter({ default: 'Abertura' }),
            enumParameter(),
            textParameter({ id: 'assinatura', required: false, editable: false, default: 'Marca Salao' }),
            textParameter({ id: 'total', type: 'number', maxLength: undefined, min: 1, max: 99, default: 24 }),
            textParameter({ id: 'com-audio', type: 'boolean', maxLength: undefined, default: false }),
        ],
    }))
    assert.ok(ok.ok, `combinacao valida recusada: ${ok.ok ? '' : `${ok.failureCode} @ ${ok.subject}`}`)
})

test('F.4: slots de midia declaram proporcao reduzida, tipos, origem e ausencia', () => {
    const slots = (slot: Record<string, unknown>) => [imageSlot(slot)]
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ aspectRatio: '1080:1080' }) })), 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ aspectRatio: '1:2' }) })), 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ acceptedTypes: ['audio'] }) })), 'PRESET_MEDIA_SLOT_TYPE_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ acceptedTypes: ['image'], durationMs: { minMs: 1000, maxMs: 2000 } }) })), 'PRESET_MEDIA_SLOT_DURATION_NOT_APPLICABLE')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ required: true, onMissing: 'authored-fallback' }) })), 'PRESET_MEDIA_SLOT_REQUIRED_CONFLICT')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ allowedOrigins: ['Tenant Asset Library'] }) })), 'PRESET_MEDIA_SLOT_ORIGINS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ allowedOrigins: [] }) })), 'PRESET_MEDIA_SLOT_ORIGINS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ allowedOrigins: ['comfyui-export', 'comfyui-export'] }) })), 'PRESET_MEDIA_SLOT_ORIGINS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ allowedOrigins: ['tenant-asset-library', 'comfyui-export'] }) })), 'PRESET_MEDIA_SLOT_ORIGINS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ crop: 'smart' }) })), 'PRESET_MEDIA_SLOT_CROP_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ onMissing: 'ignorar' }) })), 'PRESET_MEDIA_SLOT_ON_MISSING_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ scene: 'inexistente' }) })), 'PRESET_MEDIA_SLOT_SCENE_UNKNOWN')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: [imageSlot(), imageSlot()] })), 'PRESET_MEDIA_SLOT_ID_DUPLICATE')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ recomendado: {} }) })), 'PRESET_UNKNOWN_FIELD')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ recommended: { width: 32, height: 32 } }) })), 'PRESET_MEDIA_SLOT_DIMENSIONS_INVALID')
    assert.equal(rejectedDefinition(definitionWith({ mediaSlots: slots({ purpose: 'ab' }) })), 'PRESET_MEDIA_SLOT_PURPOSE_INVALID')

    // Proveniencia e rotulo kebab aberto (quem busca o arquivo e outra camada); a
    // instancia nunca expressa URL: o caminho sempre e relativo de staging.
    const openOrigin = validatePresetDefinition(definitionWith({
        mediaSlots: [imageSlot({ allowedOrigins: ['comfyui-export', 'screen-capture', 'tenant-asset-library'] })],
    }))
    assert.ok(openOrigin.ok, `rotulo de proveniencia valido recusado: ${openOrigin.ok ? '' : openOrigin.failureCode}`)

    const videoSlot = validatePresetDefinition(definitionWith({
        mediaSlots: [imageSlot({
            acceptedTypes: ['video'],
            recommended: { width: 1920, height: 1080 },
            aspectRatio: '16:9',
            durationMs: { minMs: 5000, maxMs: 6000 },
            required: true,
            onMissing: 'block',
        })],
    }))
    assert.ok(videoSlot.ok, `slot de video valido recusado: ${videoSlot.ok ? '' : `${videoSlot.failureCode} @ ${videoSlot.subject}`}`)
})

test('F.5: instancia pinada aceita valores tipados e devolve os slots em fallback', () => {
    const definition = acceptedDefinition({
        parameters: [
            textParameter(),
            textParameter({ id: 'legenda', required: false, editable: true, default: 'Legenda padrao' }),
            textParameter({ id: 'assinatura', required: false, editable: false, default: 'Marca Salao' }),
        ],
        mediaSlots: [
            imageSlot(),
            imageSlot({
                id: 'captura',
                acceptedTypes: ['video'],
                recommended: { width: 1920, height: 1080 },
                aspectRatio: '16:9',
                durationMs: { minMs: 5000, maxMs: 6000 },
                allowedOrigins: ['screen-capture', 'tenant-asset-library'],
                crop: 'source-framing',
                onMissing: 'block',
                required: true,
            }),
        ],
    })

    const result = validatePresetInstance(definition, instanceWith({
        values: { legenda: 'Horarios livres', titulo: 'Agenda do dia' },
        media: [{ slotId: 'captura', type: 'video', path: 'midia/captura.mp4', origin: 'screen-capture' }],
    }))
    assert.ok(result.ok, `instancia valida recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    assert.deepEqual(Object.keys(result.instance.values), ['assinatura', 'legenda', 'titulo'])
    assert.equal(result.instance.values.assinatura, 'Marca Salao')
    assert.deepEqual(result.fallbackSlotIds, ['selo'])
    assert.deepEqual(result.unverified, ['MEDIA_FILE_NOT_CHECKED'])
    assert.equal(result.instance.presetId, definition.id)
    assert.equal(result.instance.presetVersion, definition.version)
})

test('F.5: trocar a versao, o tenant ou o perfil da campanha e recusado', () => {
    const definition = acceptedDefinition()
    assert.equal(rejectedInstance(definition, instanceWith({ presetVersion: '1.0.1' })), 'PRESET_INSTANCE_VERSION_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ presetId: 'pc-outra' })), 'PRESET_INSTANCE_PRESET_ID_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ tenant: 'multitrack-hub' })), 'PRESET_INSTANCE_TENANT_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ profileIds: ['youtube-shorts'] })), 'PRESET_INSTANCE_PROFILE_NOT_DECLARED')
    assert.equal(rejectedInstance(definition, instanceWith({ campaignId: 'C 2026' })), 'PRESET_INSTANCE_CAMPAIGN_ID_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ schemaVersion: 2 })), 'PRESET_INSTANCE_SCHEMA_VERSION_UNSUPPORTED')
    assert.equal(rejectedInstance(definition, instanceWith({ canal: 'postiz' })), 'PRESET_INSTANCE_UNKNOWN_FIELD')
    assert.equal(rejectedInstance(definition, 'nada'), 'PRESET_INSTANCE_INVALID')
})

test('F.5: valores fora do que a definicao anunciou sao recusados um a um', () => {
    const definition = acceptedDefinition({
        parameters: [
            textParameter(),
            textParameter({ id: 'numero', type: 'number', maxLength: undefined, min: 1, max: 10, required: false, default: 4 }),
            textParameter({ id: 'flag', type: 'boolean', maxLength: undefined, required: false, default: true }),
            enumParameter(),
        ],
    })

    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', desconhecido: 'x' } })), 'PRESET_INSTANCE_VALUE_UNKNOWN_PARAMETER')
    assert.equal(rejectedInstance(definition, instanceWith({ values: {} })), 'PRESET_INSTANCE_REQUIRED_VALUE_MISSING')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'x'.repeat(61) } })), 'PRESET_INSTANCE_VALUE_TOO_LONG')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: ' ok ' } })), 'PRESET_INSTANCE_VALUE_TYPE_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', numero: 99 } })), 'PRESET_INSTANCE_VALUE_OUT_OF_RANGE')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', numero: 'quatro' } })), 'PRESET_INSTANCE_VALUE_TYPE_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', numero: Number.NaN } })), 'PRESET_INSTANCE_VALUE_TYPE_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', flag: 'true' } })), 'PRESET_INSTANCE_VALUE_TYPE_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ values: { titulo: 'ok', servico: 'escova' } })), 'PRESET_INSTANCE_VALUE_NOT_IN_OPTIONS')
    assert.ok(validatePresetInstance(definition, instanceWith({ values: { titulo: 'ok', servico: 'penteado' } })).ok)
    // `number` e faixa finita do contrato, nao inteiro: 1.5 entre 1 e 10 e legitimo.
    assert.ok(validatePresetInstance(definition, instanceWith({ values: { titulo: 'ok', numero: 1.5 } })).ok)
})

test('F.4/F.5: midia da instancia so usa slot declarado, tipo aceito e origem admitida', () => {
    const definition = acceptedDefinition()
    const media = (slotId: string, type: string, filePath: string, origin: string) => [{ slotId, type, path: filePath, origin }]

    assert.ok(validatePresetInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/selo.png', 'tenant-asset-library') })).ok)
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('inexistente', 'image', 'midia/selo.png', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN')
    assert.equal(rejectedInstance(definition, instanceWith({ media: [...media('selo', 'image', 'midia/a.png', 'tenant-asset-library'), ...media('selo', 'image', 'midia/b.png', 'tenant-asset-library')] })), 'PRESET_INSTANCE_MEDIA_SLOT_DUPLICATE')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'video', 'midia/clip.mp4', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/clip.mp4', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', '/etc/passwd.png', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_PATH_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/../../seu.png', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_PATH_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia\\selo.png', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_PATH_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/.env.png', 'tenant-asset-library') })), 'PRESET_INSTANCE_MEDIA_PATH_INVALID')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/selo.png', 'url-externa') })), 'PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED')
    assert.equal(rejectedInstance(definition, instanceWith({ media: media('selo', 'image', 'midia/selo.png', 'URL Externa') })), 'PRESET_INSTANCE_MEDIA_ORIGIN_INVALID')
})

test('F.4: slot obrigatorio sem midia bloqueia a instancia e opcional vira fallback nomeado', () => {
    const definition = acceptedDefinition({
        mediaSlots: [imageSlot({ required: true, onMissing: 'block' }), imageSlot({ id: 'extra' })],
    })
    assert.equal(rejectedInstance(definition, instanceWith({ media: [] })), 'PRESET_INSTANCE_MEDIA_SLOT_MISSING')

    const filled = validatePresetInstance(definition, instanceWith({ media: [{ slotId: 'selo', type: 'image', path: 'midia/selo.png', origin: 'tenant-asset-library' }] }))
    assert.ok(filled.ok, `recusada: ${filled.ok ? '' : `${filled.failureCode} @ ${filled.subject}`}`)
    assert.deepEqual(filled.fallbackSlotIds, ['extra'])
})

test('F.5: parametro travado so aceita exatamente o padrao da definicao', () => {
    const definition = acceptedDefinition({
        parameters: [textParameter({ id: 'assinatura', required: false, editable: false, default: 'Marca Salao' })],
    })
    assert.equal(
        rejectedInstance(definition, instanceWith({ values: { assinatura: 'Outra Marca' } })),
        'PRESET_INSTANCE_LOCKED_PARAMETER_OVERRIDDEN',
    )
    const silent = validatePresetInstance(definition, instanceWith({ values: {} }))
    assert.ok(silent.ok, `recusada: ${silent.ok ? '' : silent.failureCode}`)
    assert.equal(silent.instance.values.assinatura, 'Marca Salao')
})

test('determinismo: mesma entrada produz mesma saida e nao muta o documento', () => {
    const document = definitionWith({
        parameters: [textParameter(), textParameter({ id: 'legenda', required: false, editable: true, default: 'Legenda' })],
        mediaSlots: [imageSlot(), imageSlot({ id: 'selo-2' })],
    })
    const snapshot = structuredClone(document)

    const first = validatePresetDefinition(document)
    const second = validatePresetDefinition(document)
    assert.equal(JSON.stringify(first), JSON.stringify(second))
    assert.deepEqual(document, snapshot, 'o validador nao pode mutar a entrada')

    const definition = acceptedDefinition()
    const instance = instanceWith()
    assert.equal(JSON.stringify(validatePresetInstance(definition, instance)), JSON.stringify(validatePresetInstance(definition, instance)))
})

test('F.1: ordem canonica e exigida na declaracao e a instancia sai ordenada', () => {
    assert.equal(rejectedDefinition(definitionWith({
        compatibility: compatibilityWith({
            outputProfiles: [
                { profileId: 'instagram-reels-video', revision: 2 },
                { profileId: 'facebook-reels-video', revision: 2 },
            ],
        }),
    })), 'PRESET_PROFILES_INVALID')

    const result = validatePresetDefinition(definitionWith({
        parameters: [textParameter(), textParameter({ id: 'legenda', required: false, editable: true, default: 'Legenda' })],
    }))
    assert.ok(result.ok)
    assert.deepEqual(Object.keys(result).sort(), ['durationCeilingMs', 'durationCeilingRuleIds', 'ok', 'pendingRuleIds', 'preset', 'unverified'])
    // A definicao e artefato revisado: a ordem declarada e preservada.
    assert.deepEqual(result.preset.parameters.map((parameter) => parameter.id), ['titulo', 'legenda'])
    // A instancia e dado de execucao: a saida sai em ordem lexica.
    const instance = validatePresetInstance(result.preset, instanceWith({
        values: { titulo: 'Z', legenda: 'A' },
    }))
    assert.ok(instance.ok)
    assert.deepEqual(Object.keys(instance.instance.values), ['legenda', 'titulo'])
})
