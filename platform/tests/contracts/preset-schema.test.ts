/**
 * Paridade schema <-> validador da camada de presets (R4.2, Fase F).
 *
 * O espelho draft-07 cobre a **forma** do documento; o core TypeScript cobre a
 * **conformidade** — o que depende do catalogo de saida, do pino do runtime, de
 * aritmetica de duracao, de unicidade/ordem de ids, de referencia entre campos ou
 * da definicao pinada pela instancia. As duas fronteiras sao afirmadas aqui de
 * proposito: os grupos "estrutural" exigem veredito igual dos dois motores, e o
 * grupo de fronteira registra que o **aceita e o core recusa**, para que a
 * ausencia de regra no espelho fique documentada em vez de parecer bug.
 */
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import path from 'node:path'
import { test } from 'node:test'

import AjvModule, { type AnySchemaObject } from 'ajv'

import {
    KEBAB_CASE_PATTERN,
    PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS,
    PRESET_CAPABILITIES,
    PRESET_COMPATIBILITY_FIELDS,
    PRESET_COMPOSITION_FIELDS,
    PRESET_CROP_STRATEGIES,
    PRESET_DEFINITION_TOP_LEVEL_FIELDS,
    PRESET_DURATION_FIELDS,
    PRESET_FORBIDDEN_PARAMETER_TYPES,
    PRESET_HOMOLOGATED_PROFILE_IDS,
    PRESET_ID_PATTERN,
    PRESET_INSTANCE_MEDIA_FIELDS,
    PRESET_INSTANCE_TOP_LEVEL_FIELDS,
    PRESET_MEDIA_SLOT_FIELDS,
    PRESET_MEDIA_SLOT_REQUIRED_FIELDS,
    PRESET_MEDIA_TYPES,
    PRESET_NARRATIVE_FUNCTIONS,
    PRESET_ON_MISSING,
    PRESET_PARAMETER_FIELDS,
    PRESET_PARAMETER_REQUIRED_FIELDS,
    PRESET_PARAMETER_TYPES,
    PRESET_PINNED_ENGINE_VERSION,
    PRESET_PROFILE_REFERENCE_FIELDS,
    PRESET_RECOMMENDED_FIELDS,
    PRESET_RENDERER,
    PRESET_SCHEMA_VERSION,
    PRESET_SCENE_FIELDS,
    PRESET_STATUSES,
    PRESET_VERSION_PATTERN,
    type PresetDefinition,
} from '../../src/preset-contract.js'
import { findOutputProfile } from '../../src/output-profiles/catalog.js'
import { validatePresetDefinition, validatePresetInstance } from '../../src/validate-preset.js'
import { moduleRoot } from '../contract-harness.js'

const definitionFile = 'preset-definition.schema.json'
const instanceFile = 'preset-instance.schema.json'
const definitionSchema = JSON.parse(readFileSync(path.join(moduleRoot, 'schemas', definitionFile), 'utf8')) as AnySchemaObject
const instanceSchema = JSON.parse(readFileSync(path.join(moduleRoot, 'schemas', instanceFile), 'utf8')) as AnySchemaObject

const ajv = new AjvModule.default({ allErrors: true, strict: false })

function motor(schema: AnySchemaObject, document: unknown): { valid: boolean; detail: string } {
    const compile = ajv.compile(schema)
    const valid = compile(document) === true
    const failures = (compile.errors ?? []).map(
        (error) => `${error.instancePath || '#'} ${error.keyword}: ${error.message ?? ''}`.trim(),
    )
    return { valid, detail: failures.join(' | ') }
}

/** Le um no do espelho pelo caminho; falha claro se a chave tiver sumido. */
function pick(schema: AnySchemaObject, ...trail: string[]): AnySchemaObject {
    let current: unknown = schema
    for (const key of trail) {
        current = (current as Record<string, unknown> | undefined)?.[key]
    }
    assert.ok(current !== null && typeof current === 'object', `o espelho nao tem o no ${trail.join('.') || 'raiz'}`)
    return current as AnySchemaObject
}

function fieldNames(schema: AnySchemaObject): string[] {
    return Object.keys(pick(schema, 'properties')).sort()
}

function requiredNames(schema: AnySchemaObject): string[] {
    const list = schema.required
    assert.ok(Array.isArray(list), `o espelho nao declara required em ${Object.keys(schema).join(',')}`)
    return [...(list as string[])].sort()
}

function enumOf(schema: AnySchemaObject): string[] {
    const values = schema.enum
    assert.ok(Array.isArray(values), `o espelho nao declara enum em ${Object.keys(schema).join(',')}`)
    return [...(values as string[])]
}

function definitionAcceptedByMotor(document: unknown, why: string): void {
    const result = motor(definitionSchema, document)
    assert.equal(result.valid, true, `${why} — motor rejeitou: ${result.detail}`)
}

function definitionRejectedByMotor(document: unknown, why: string): void {
    const result = motor(definitionSchema, document)
    assert.equal(result.valid, false, `${why} — motor aceitou o que o espelho descreve`)
}

function instanceAcceptedByMotor(document: unknown, why: string): void {
    const result = motor(instanceSchema, document)
    assert.equal(result.valid, true, `${why} — motor rejeitou: ${result.detail}`)
}

function instanceRejectedByMotor(document: unknown, why: string): void {
    const result = motor(instanceSchema, document)
    assert.equal(result.valid, false, `${why} — motor aceitou o que o espelho descreve`)
}

function coreAcceptsDefinition(document: unknown): boolean {
    return validatePresetDefinition(document).ok === true
}

function coreAcceptsInstance(definition: PresetDefinition, document: unknown): boolean {
    return validatePresetInstance(definition, document).ok === true
}

const NATIVE_PROJECT = 'renderers/hyperframes/compositions/marca-salao/pc-paridade'

function scene(overrides: Record<string, unknown> = {}) {
    return { id: 'abertura', name: 'Abertura', narrativeFunction: 'hook', durationMs: 6000, ...overrides }
}

function parameter(overrides: Record<string, unknown> = {}) {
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

function slot(overrides: Record<string, unknown> = {}) {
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

function definition(overrides: Record<string, unknown> = {}) {
    return {
        schemaVersion: 1,
        id: 'pc-paridade',
        version: '1.0.0',
        name: 'Preset de paridade',
        category: 'demonstracao-sistema',
        description: 'Familia vertical usada para comparar o espelho draft-07 com o core.',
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
        parameters: [parameter()],
        mediaSlots: [slot()],
        ...overrides,
    }
}

function instance(overrides: Record<string, unknown> = {}) {
    return {
        schemaVersion: 1,
        id: 'pc-paridade-c001',
        campaignId: 'c-2026-12-paridade',
        presetId: 'pc-paridade',
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        values: { titulo: 'Agenda do dia' },
        media: [],
        ...overrides,
    }
}

/** Documento que o **core** aceita; usado como base das mutacoes de fronteira. */
function coreValidDefinition(overrides: Record<string, unknown> = {}): Record<string, unknown> {
    const document = definition(overrides)
    assert.ok(coreAcceptsDefinition(document), `base valida recusada pelo core: ${JSON.stringify(document).slice(0, 160)}`)
    return document
}

function sameVerdictOnDefinition(document: unknown, name: string): void {
    assert.equal(
        motor(definitionSchema, document).valid,
        coreAcceptsDefinition(document),
        `vereditos divergem em "${name}": ${motor(definitionSchema, document).detail}`,
    )
}

function sameVerdictOnInstance(definitionDocument: PresetDefinition, document: unknown, name: string): void {
    assert.equal(
        motor(instanceSchema, document).valid,
        coreAcceptsInstance(definitionDocument, document),
        `vereditos divergem em "${name}": ${motor(instanceSchema, document).detail}`,
    )
}

test('o espelho e draft-07 e declara exatamente os campos do contrato', () => {
    for (const schema of [definitionSchema, instanceSchema]) {
        assert.equal(schema.$schema, 'http://json-schema.org/draft-07/schema#')
        assert.equal(schema.additionalProperties, false, 'o espelho nao pode admitir campo fora do contrato')
    }

    const defs = pick(definitionSchema, 'definitions')
    const compatibility = pick(defs, 'compatibility')
    const sceneNode = pick(defs, 'scene')
    const parameterNode = pick(defs, 'parameter')
    const slotNode = pick(defs, 'mediaSlot')
    const slotProps = pick(slotNode, 'properties')
    const profileRef = pick(compatibility, 'properties', 'outputProfiles', 'items')
    const mediaItem = pick(instanceSchema, 'properties', 'media', 'items')

    assert.deepEqual(fieldNames(definitionSchema), [...PRESET_DEFINITION_TOP_LEVEL_FIELDS].sort())
    assert.deepEqual(requiredNames(definitionSchema), [...PRESET_DEFINITION_TOP_LEVEL_FIELDS].sort())
    assert.deepEqual(fieldNames(pick(defs, 'composition')), [...PRESET_COMPOSITION_FIELDS].sort())
    assert.deepEqual(fieldNames(pick(defs, 'durationWindow')), [...PRESET_DURATION_FIELDS].sort())
    assert.deepEqual(fieldNames(compatibility), [...PRESET_COMPATIBILITY_FIELDS].sort())
    assert.deepEqual(fieldNames(sceneNode), [...PRESET_SCENE_FIELDS].sort())
    assert.deepEqual(requiredNames(sceneNode), [...PRESET_SCENE_FIELDS].sort())
    assert.deepEqual(fieldNames(parameterNode), [...PRESET_PARAMETER_FIELDS].sort())
    assert.deepEqual(requiredNames(parameterNode), [...PRESET_PARAMETER_REQUIRED_FIELDS].sort())
    assert.deepEqual(fieldNames(slotNode), [...PRESET_MEDIA_SLOT_FIELDS].sort())
    assert.deepEqual(requiredNames(slotNode), [...PRESET_MEDIA_SLOT_REQUIRED_FIELDS].sort())
    assert.deepEqual(fieldNames(pick(slotProps, 'recommended')), [...PRESET_RECOMMENDED_FIELDS].sort())
    assert.deepEqual(fieldNames(pick(slotProps, 'durationMs')), [...PRESET_DURATION_FIELDS].sort())
    assert.deepEqual(requiredNames(pick(slotProps, 'durationMs')), [...PRESET_DURATION_FIELDS].sort())
    assert.deepEqual(fieldNames(profileRef), [...PRESET_PROFILE_REFERENCE_FIELDS].sort())
    assert.deepEqual(requiredNames(profileRef), [...PRESET_PROFILE_REFERENCE_FIELDS].sort())

    assert.deepEqual(fieldNames(instanceSchema), [...PRESET_INSTANCE_TOP_LEVEL_FIELDS].sort())
    assert.deepEqual(requiredNames(instanceSchema), [...PRESET_INSTANCE_TOP_LEVEL_FIELDS].sort())
    assert.deepEqual(fieldNames(mediaItem), [...PRESET_INSTANCE_MEDIA_FIELDS].sort())
    assert.deepEqual(requiredNames(mediaItem), [...PRESET_INSTANCE_MEDIA_FIELDS].sort())
})

test('o espelho repete o vocabulario e os padroes do contrato, sem inventar valor', () => {
    const defs = pick(definitionSchema, 'definitions')
    const compatibilityProps = pick(defs, 'compatibility', 'properties')
    const parameterProps = pick(defs, 'parameter', 'properties')
    const slotProps = pick(defs, 'mediaSlot', 'properties')

    assert.deepEqual(enumOf(pick(compatibilityProps, 'capabilities', 'items')), [...PRESET_CAPABILITIES])
    assert.deepEqual(enumOf(pick(defs, 'scene', 'properties', 'narrativeFunction')), [...PRESET_NARRATIVE_FUNCTIONS])
    assert.deepEqual(enumOf(pick(definitionSchema, 'properties', 'status')), [...PRESET_STATUSES])
    assert.deepEqual(enumOf(pick(slotProps, 'acceptedTypes', 'items')), [...PRESET_MEDIA_TYPES])
    assert.deepEqual(enumOf(pick(slotProps, 'crop')), [...PRESET_CROP_STRATEGIES])
    assert.deepEqual(enumOf(pick(slotProps, 'onMissing')), [...PRESET_ON_MISSING])

    const parameterTypes = enumOf(pick(parameterProps, 'type'))
    assert.deepEqual(parameterTypes, [...PRESET_PARAMETER_TYPES])
    for (const forbidden of PRESET_FORBIDDEN_PARAMETER_TYPES) {
        assert.ok(!(parameterTypes as string[]).includes(forbidden), `${forbidden} nao pode voltar ao espelho da v1`)
    }

    assert.equal(compatibilityProps.renderer.const, PRESET_RENDERER)
    assert.equal(pick(definitionSchema, 'properties', 'schemaVersion').const, PRESET_SCHEMA_VERSION)
    assert.equal(pick(instanceSchema, 'properties', 'schemaVersion').const, PRESET_SCHEMA_VERSION)
    assert.equal(pick(definitionSchema, 'properties', 'id').pattern, PRESET_ID_PATTERN.source)
    assert.equal(pick(definitionSchema, 'properties', 'version').pattern, PRESET_VERSION_PATTERN.source)
    assert.equal(pick(instanceSchema, 'properties', 'presetId').pattern, PRESET_ID_PATTERN.source)
    assert.equal(pick(instanceSchema, 'properties', 'presetVersion').pattern, PRESET_VERSION_PATTERN.source)
    assert.equal(pick(defs, 'kebabId').pattern, KEBAB_CASE_PATTERN.source)
})

test('o pino do contrato e a versao do hyperframes instalada no checkout', () => {
    const manifest = JSON.parse(readFileSync(path.join(moduleRoot, '..', 'renderers', 'hyperframes', 'package.json'), 'utf8')) as {
        dependencies?: Record<string, string>
    }
    assert.equal(manifest.dependencies?.hyperframes, PRESET_PINNED_ENGINE_VERSION)
})

test('a v1 so homologa vertical 9:16: os tres perfis sao 1080x1920 a 30 fps', () => {
    assert.deepEqual([...PRESET_HOMOLOGATED_PROFILE_IDS].sort(), ['facebook-reels-video', 'instagram-reels-video', 'youtube-shorts'])
    for (const profileId of PRESET_HOMOLOGATED_PROFILE_IDS) {
        const profile = findOutputProfile(profileId)
        assert.ok(profile, `${profileId} sumiu do catalogo de saida`)
        if (!profile) continue
        assert.equal(profile.mediaKind, 'video', `${profileId} nao e mais perfil de video`)
        assert.equal(profile.geometry.width, 1080)
        assert.equal(profile.geometry.height, 1920)
        assert.equal(profile.geometry.aspectRatio, '9:16')
        assert.equal(profile.fps, 30)
    }
})

test('estrutural: os dois motores aceitam a mesma forma basica', () => {
    const document = coreValidDefinition()
    definitionAcceptedByMotor(document, 'definicao basica')
    assert.ok(coreAcceptsDefinition(document))

    sameVerdictOnDefinition(coreValidDefinition({
        scenes: [scene(), scene({ id: 'meio', narrativeFunction: 'demonstration', durationMs: 1000 })],
        parameters: [parameter(), parameter({ id: 'numero', type: 'number', maxLength: undefined, min: 1, max: 9, default: 4 })],
        mediaSlots: [],
    }), 'multi-cena com slot vazio')

    sameVerdictOnDefinition(coreValidDefinition({
        status: 'experimental',
        compatibility: {
            ...definition().compatibility,
            capabilities: [...PRESET_CAPABILITIES].sort(),
        },
    }), 'cinco capacidades em ordem')

    sameVerdictOnDefinition(coreValidDefinition({
        parameters: [parameter({ type: 'boolean', maxLength: undefined, required: false, default: true })],
    }), 'booleano com padrao')

    sameVerdictOnDefinition(coreValidDefinition({
        parameters: [parameter({
            id: 'servico',
            type: 'enum',
            maxLength: undefined,
            required: false,
            options: [{ value: 'corte', label: 'Corte' }, { value: 'penteado', label: 'Penteado' }],
            default: 'corte',
        })],
    }), 'enum com opcoes')

    sameVerdictOnDefinition(coreValidDefinition({
        mediaSlots: [slot({
            acceptedTypes: ['image', 'video'],
            recommended: { width: 1920, height: 1080 },
            aspectRatio: '16:9',
            durationMs: { minMs: 5000, maxMs: 6000 },
            allowedOrigins: ['screen-capture', 'tenant-asset-library'],
            crop: 'source-framing',
            onMissing: 'block',
            required: true,
        })],
    }), 'slot de video obrigatorio')
})

test('estrutural: os dois motores recusam a mesma forma invalida', () => {
    const cases: Array<[string, unknown]> = [
        ['nao e objeto', 'preset'],
        ['null', null],
        ['schemaVersion 2', definition({ schemaVersion: 2 })],
        ['id fora do namespace', definition({ id: 'agenda-por-profissional' })],
        ['id com maiuscula', definition({ id: 'pc-Paridade' })],
        ['version 1.0', definition({ version: '1.0' })],
        ['name curto', definition({ name: 'a' })],
        ['name longo', definition({ name: 'a'.repeat(121) })],
        ['category sem kebab', definition({ category: 'Demonstracao' })],
        ['description curta', definition({ description: 'pouco' })],
        ['status inexistente', definition({ status: 'rascunho' })],
        ['campo de topo desconhecido', definition({ autor: 'designer' })],
        ['compatibility ausente', definition({ compatibility: undefined })],
        ['renderer outro', definition({ compatibility: { ...definition().compatibility, renderer: 'remotion' } })],
        ['minEngineVersion sem MAJOR.MINOR.PATCH', definition({ compatibility: { ...definition().compatibility, minEngineVersion: '0.9' } })],
        ['outputProfiles vazio', definition({ compatibility: { ...definition().compatibility, outputProfiles: [] } })],
        ['outputProfiles com 4', definition({ compatibility: { ...definition().compatibility, outputProfiles: [1, 2, 3, 4].map(() => ({ profileId: 'instagram-reels-video', revision: 2 })) } })],
        ['capability inexistente', definition({ compatibility: { ...definition().compatibility, capabilities: ['native-project-render', 'motion-blur'] } })],
        ['duration sem maxMs', definition({ compatibility: { ...definition().compatibility, duration: { minMs: 5000 } } })],
        ['duration acima do teto absoluto', definition({ compatibility: { ...definition().compatibility, duration: { minMs: 1000, maxMs: 900_001 } } })],
        ['composition com campo extra', definition({ composition: { tenant: 'marca-salao', project: NATIVE_PROJECT, hash: 'x' } })],
        ['tenant sem kebab', definition({ composition: { tenant: 'Marca Salao', project: NATIVE_PROJECT } })],
        ['project com barra inicial', definition({ composition: { tenant: 'marca-salao', project: '/etc/x' } })],
        ['project com protocolo', definition({ composition: { tenant: 'marca-salao', project: 'https://example.com/x' } })],
        ['scenes vazio', definition({ scenes: [] })],
        ['scene sem funcao narrativa', definition({ scenes: [{ id: 'abertura', name: 'Abertura', durationMs: 6000 }] })],
        ['scene durationMs 400', definition({ scenes: [scene({ durationMs: 400 })], compatibility: { ...definition().compatibility, duration: { minMs: 5000, maxMs: 8000 } } })],
        ['scene com campo desconhecido', definition({ scenes: [scene({ ordem: 1 })] })],
        ['parameter type color', definition({ parameters: [parameter({ type: 'color' })] })],
        ['parameter type currency', definition({ parameters: [parameter({ type: 'currency' })] })],
        ['parameter sem errorMessage', definition({ parameters: [{ id: 'titulo', label: 'Titulo', type: 'string', required: true, editable: true, scene: 'abertura' }] })],
        ['parameter options com 1 opcao', definition({ parameters: [parameter({ type: 'enum', maxLength: undefined, options: [{ value: 'corte', label: 'Corte' }] })] })],
        ['parameter option sem label', definition({ parameters: [parameter({ type: 'enum', maxLength: undefined, options: [{ value: 'corte' }, { value: 'penteado' }] })] })],
        ['slot acceptedTypes audio', definition({ mediaSlots: [slot({ acceptedTypes: ['audio'] })] })],
        ['slot recommended width 32', definition({ mediaSlots: [slot({ recommended: { width: 32, height: 32 } })] })],
        ['slot aspectRatio sem dois pontos', definition({ mediaSlots: [slot({ aspectRatio: '1x1' })] })],
        ['slot allowedOrigins vazio', definition({ mediaSlots: [slot({ allowedOrigins: [] })] })],
        ['slot crop inventado', definition({ mediaSlots: [slot({ crop: 'smart' })] })],
        ['slot onMissing inventado', definition({ mediaSlots: [slot({ onMissing: 'ignorar' })] })],
        ['slot durationMs sem maxMs', definition({ mediaSlots: [slot({ acceptedTypes: ['video'], durationMs: { minMs: 5000 } })] })],
    ]

    for (const [name, document] of cases) {
        sameVerdictOnDefinition(document, name)
        definitionRejectedByMotor(document, `caso "${name}"`)
        assert.equal(coreAcceptsDefinition(document), false, `o core tambem deveria recusar "${name}"`)
    }
})

test('fronteira: regras cruzadas pertencem ao core e o espelho as aceita', () => {
    const crossDocumentCases: Array<[string, unknown, string]> = [
        ['perfis fora da ordem lexica', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'instagram-reels-video', revision: 2 }, { profileId: 'facebook-reels-video', revision: 2 }] } }), 'PRESET_PROFILES_INVALID'],
        ['perfil inexistente no catalogo', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'tiktok-reels-video', revision: 1 }] } }), 'PRESET_PROFILE_UNKNOWN'],
        ['perfil de imagem homologado por engano', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'instagram-feed-image-square', revision: 1 }] } }), 'PRESET_PROFILE_NOT_VIDEO'],
        ['Stories fora da v1', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'instagram-stories-video', revision: 1 }] } }), 'PRESET_PROFILE_NOT_HOMOLOGATED'],
        ['revisao divergente do catalogo', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'youtube-shorts', revision: 99 }] } }), 'PRESET_PROFILE_REVISION_INVALID'],
        ['motor acima do pino', definition({ compatibility: { ...definition().compatibility, minEngineVersion: '99.0.0' } }), 'PRESET_ENGINE_VERSION_ABOVE_PIN'],
        ['duracao acima do teto das regras oficiais', definition({ compatibility: { ...definition().compatibility, outputProfiles: [{ profileId: 'youtube-shorts', revision: 3 }], duration: { minMs: 5000, maxMs: 200_000 } }, scenes: [scene({ durationMs: 60_000 }), scene({ id: 'meio', durationMs: 60_000 })] }), 'PRESET_DURATION_ABOVE_CEILING'],
        ['project fora do tenant', definition({ composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/multitrack-hub/pc-paridade' } }), 'PRESET_COMPOSITION_PROJECT_SCOPE_INVALID'],
        ['project com traversal', definition({ composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/marca-salao/../../segredo' } }), 'PRESET_COMPOSITION_PROJECT_INVALID'],
        ['project com nome sensivel', definition({ composition: { tenant: 'marca-salao', project: 'renderers/hyperframes/compositions/marca-salao/secrets/pc' } }), 'PRESET_COMPOSITION_PROJECT_INVALID'],
        ['cena duplicada', definition({ scenes: [scene(), scene()] }), 'PRESET_SCENE_ID_DUPLICATE'],
        ['soma das cenas fora da janela', definition({ scenes: [scene({ durationMs: 30_000 })] }), 'PRESET_TOTAL_DURATION_INVALID'],
        ['parametro obrigatorio travado', definition({ parameters: [parameter({ required: true, editable: false, default: 'Marca Salao' })] }), 'PRESET_PARAMETER_LOCK_CONFLICT'],
        ['parametro travado sem padrao', definition({ parameters: [parameter({ editable: false })] }), 'PRESET_PARAMETER_LOCK_CONFLICT'],
        ['padrao de tipo errado', definition({ parameters: [parameter({ default: 12 })] }), 'PRESET_PARAMETER_DEFAULT_TYPE_MISMATCH'],
        ['padrao maior que maxLength', definition({ parameters: [parameter({ default: 'x'.repeat(80) })] }), 'PRESET_PARAMETER_DEFAULT_INVALID'],
        ['maxLength em parametro numerico', definition({ parameters: [parameter({ type: 'number', min: 1, max: 5 })] }), 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE'],
        ['min maior que max', definition({ parameters: [parameter({ type: 'number', maxLength: undefined, min: 9, max: 1 })] }), 'PRESET_PARAMETER_CONSTRAINT_INVALID'],
        ['enum sem opcoes', definition({ parameters: [parameter({ type: 'enum', maxLength: undefined })] }), 'PRESET_PARAMETER_OPTIONS_INVALID'],
        ['padrao fora das opcoes', definition({ parameters: [parameter({ type: 'enum', maxLength: undefined, options: [{ value: 'corte', label: 'Corte' }, { value: 'penteado', label: 'Penteado' }], default: 'escova' })] }), 'PRESET_PARAMETER_DEFAULT_NOT_IN_OPTIONS'],
        ['parametro aponta cena inexistente', definition({ parameters: [parameter({ scene: 'sem-cena' })] }), 'PRESET_PARAMETER_SCENE_UNKNOWN'],
        ['slot aponta cena inexistente', definition({ mediaSlots: [slot({ scene: 'sem-cena' })] }), 'PRESET_MEDIA_SLOT_SCENE_UNKNOWN'],
        ['proporcao nao reduzida', definition({ mediaSlots: [slot({ aspectRatio: '1080:1080' })] }), 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH'],
        ['proporcao errada para a resolucao', definition({ mediaSlots: [slot({ aspectRatio: '4:3' })] }), 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH'],
        ['slot obrigatorio com fallback', definition({ mediaSlots: [slot({ required: true, onMissing: 'authored-fallback' })] }), 'PRESET_MEDIA_SLOT_REQUIRED_CONFLICT'],
        ['origens duplicadas', definition({ mediaSlots: [slot({ allowedOrigins: ['tenant-asset-library', 'tenant-asset-library'] })] }), 'PRESET_MEDIA_SLOT_ORIGINS_INVALID'],
    ]

    for (const [name, document, expectedCode] of crossDocumentCases) {
        definitionAcceptedByMotor(document, `fronteira "${name}" deve ser invisivel ao espelho`)
        const result = validatePresetDefinition(document)
        assert.equal(result.ok, false, `o core deveria recusar "${name}"`)
        if (!result.ok) assert.equal(result.failureCode, expectedCode, `codigo inesperado em "${name}"`)
    }
})

test('estrutural: a instancia tem a mesma forma nos dois motores', () => {
    const definitionValue = coreValidDefinition()
    const parsed = validatePresetDefinition(definitionValue)
    assert.ok(parsed.ok)
    const definitionDocument = parsed.preset

    instanceAcceptedByMotor(instance(), 'instancia basica')
    assert.ok(coreAcceptsInstance(definitionDocument, instance()))

    for (const [name, document] of [
        ['null', null],
        ['nao e objeto', 42],
        ['schemaVersion 2', instance({ schemaVersion: 2 })],
        ['presetVersion 1.0', instance({ presetVersion: '1.0' })],
        ['presetId fora do namespace', instance({ presetId: 'agenda' })],
        ['campaignId com espaco', instance({ campaignId: 'C 2026' })],
        ['tenant sem kebab', instance({ tenant: 'Marca Salao' })],
        ['campo desconhecido', instance({ canal: 'postiz' })],
        ['profileIds vazio', instance({ profileIds: [] })],
        ['profileIds com 4', instance({ profileIds: ['a', 'b', 'c', 'd'] })],
        ['values sem nenhuma chave', instance({ values: {} })],
        ['values nao objeto', instance({ values: 'titulo=x' })],
        ['valor de tipo nao previsto', instance({ values: { titulo: ['a'] } })],
        ['media sem slotId', instance({ media: [{ type: 'image', path: 'midia/selo.png', origin: 'tenant-asset-library' }] })],
        ['media com tipo inexistente', instance({ media: [{ slotId: 'selo', type: 'audio', path: 'midia/selo.mp3', origin: 'tenant-asset-library' }] })],
        ['media com path absoluto', instance({ media: [{ slotId: 'selo', type: 'image', path: '/etc/selo.png', origin: 'tenant-asset-library' }] })],
        ['media com path de barra invertida', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia\\selo.png', origin: 'tenant-asset-library' }] })],
        ['media com protocolo', instance({ media: [{ slotId: 'selo', type: 'image', path: 'https://cdn/x.png', origin: 'tenant-asset-library' }] })],
        ['media com campo extra', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/selo.png', origin: 'tenant-asset-library', hash: 'x' }] })],
        ['media com origin sem kebab', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/selo.png', origin: 'Biblioteca do Tenant' }] })],
    ] as Array<[string, unknown]>) {
        sameVerdictOnInstance(definitionDocument, document, name)
        instanceRejectedByMotor(document, `caso de instancia "${name}"`)
        assert.equal(coreAcceptsInstance(definitionDocument, document), false, `o core tambem deveria recusar "${name}"`)
    }
})

test('fronteira: conformidade da instancia com a definicao pinada e do core', () => {
    const parsed = validatePresetDefinition(coreValidDefinition({
        mediaSlots: [slot({ allowedOrigins: ['tenant-asset-library'] })],
    }))
    assert.ok(parsed.ok)
    const definitionDocument = parsed.preset

    const cases: Array<[string, unknown, string]> = [
        ['presetId de outra familia', instance({ presetId: 'pc-outra' }), 'PRESET_INSTANCE_PRESET_ID_INVALID'],
        ['versao divergente', instance({ presetVersion: '2.0.0' }), 'PRESET_INSTANCE_VERSION_MISMATCH'],
        ['tenant divergente', instance({ tenant: 'multitrack-hub' }), 'PRESET_INSTANCE_TENANT_MISMATCH'],
        ['perfil nao declarado', instance({ profileIds: ['youtube-shorts'] }), 'PRESET_INSTANCE_PROFILE_NOT_DECLARED'],
        ['parametro desconhecido', instance({ values: { inexistente: 'x' } }), 'PRESET_INSTANCE_VALUE_UNKNOWN_PARAMETER'],
        ['string acima do maxLength', instance({ values: { titulo: 'x'.repeat(61) } }), 'PRESET_INSTANCE_VALUE_TOO_LONG'],
        ['slot nao declarado', instance({ media: [{ slotId: 'avulsa', type: 'image', path: 'midia/x.png', origin: 'tenant-asset-library' }] }), 'PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN'],
        ['origem nao admitida', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/x.png', origin: 'url-externa' }] }), 'PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED'],
        ['extensao fora do tipo', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/x.mp4', origin: 'tenant-asset-library' }] }), 'PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH'],
        ['path com traversal', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/../../x.png', origin: 'tenant-asset-library' }] }), 'PRESET_INSTANCE_MEDIA_PATH_INVALID'],
        ['path com nome sensivel', instance({ media: [{ slotId: 'selo', type: 'image', path: 'midia/.env.png', origin: 'tenant-asset-library' }] }), 'PRESET_INSTANCE_MEDIA_PATH_INVALID'],
    ]

    for (const [name, document, expectedCode] of cases) {
        instanceAcceptedByMotor(document, `fronteira "${name}" deve ser invisivel ao espelho`)
        const result = validatePresetInstance(definitionDocument, document)
        assert.equal(result.ok, false, `o core deveria recusar "${name}"`)
        if (!result.ok) assert.equal(result.failureCode, expectedCode, `codigo inesperado em "${name}"`)
    }
})

test('os exemplos oficiais passam no espelho e no core, nas duas camadas', () => {
    const definitionExample = JSON.parse(readFileSync(path.join(moduleRoot, 'examples', 'presets', 'pc-agenda-por-profissional.json'), 'utf8')) as Record<string, unknown>
    const instanceExample = JSON.parse(readFileSync(path.join(moduleRoot, 'examples', 'presets', 'pc-agenda-por-profissional.c001.instance.json'), 'utf8')) as Record<string, unknown>

    definitionAcceptedByMotor(definitionExample, 'exemplo oficial de definicao')
    instanceAcceptedByMotor(instanceExample, 'exemplo oficial de instancia')

    const parsed = validatePresetDefinition(definitionExample)
    assert.ok(parsed.ok, `core recusou a definicao oficial: ${parsed.ok ? '' : `${parsed.failureCode} @ ${parsed.subject}`}`)
    const bound = validatePresetInstance(parsed.preset, instanceExample)
    assert.ok(bound.ok, `core recusou a instancia oficial: ${bound.ok ? '' : `${bound.failureCode} @ ${bound.subject}`}`)
    assert.equal(bound.instance.presetVersion, definitionExample.version)
})

/**
 * Fronteira de pureza da camada de presets (R4.2, Fase F).
 *
 * Os varredores "o nucleo ... nao contem referencia a projetos nem a fornecedores"
 * (tests/beat-plan-validation.test.ts, tests/composition-validation.test.ts) liberam
 * os arquivos desta camada a citar o motor homologado e o tenant dono do projeto nativo:
 * sem isso o contrato de compatibilidade (F.2) nao poderia ser escrito em src/. A
 * liberacao e por arquivo e por agulha, entao o que ela abre e conferido aqui — as
 * ferramentas de fornecedor continuam de fora da camada, e o identificador de tenant
 * tem uma unica casa no nucleo (as schemas seguem agnosticas de tenant).
 */
test('a excecao de pureza da camada de presets nao virou cheque em branco', () => {
    const layerFiles = [
        'src/preset-contract.ts',
        'src/validate-preset.ts',
        'src/validate-preset-cli.ts',
        'src/preset-variables.ts',
        'src/preset-media-verify.ts',
        'src/preset-composition-verify.ts',
        'src/preset-integrity.ts',
        'src/preset-catalog.ts',
        'src/preset-catalog-cli.ts',
        'schemas/preset-definition.schema.json',
        'schemas/preset-instance.schema.json',
    ]
    const toolAndCampaignNeedles = [
        'ffmpeg',
        'elevenlabs',
        'capcut',
        'google flow',
        'after effects',
        'adobe',
        'salao02',
        'ns-001',
        'multitrack',
        'marcasalao.com.br',
    ]
    const tenantCitations: string[] = []

    for (const relative of layerFiles) {
        const content = readFileSync(path.join(moduleRoot, relative), 'utf8').toLowerCase()
        for (const needle of toolAndCampaignNeedles) {
            assert.ok(!content.includes(needle), `${relative} cita ferramenta ou dado de projeto: "${needle}"`)
        }
        if (content.includes('marca-salao')) tenantCitations.push(relative)
    }

    assert.deepEqual(tenantCitations, ['src/preset-contract.ts'], 'o tenant so pode aparecer na allowlist do contrato')
    assert.deepEqual([...PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS], ['marca-salao'])
})
