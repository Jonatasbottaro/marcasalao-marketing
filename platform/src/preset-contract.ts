/**
 * Contrato interno PresetDefinition v1 e PresetInstance v1 (R4.2, Fase F).
 *
 * Preset comercial = camada de dados **versionada** sobre os subsistemas que ja
 * existem (arquitetura da Fase E, `docs/planejamento/R42-ARQUITETURA-PRESETS.md`).
 * Este arquivo so declara vocabulario, limites e tipos; a validacao fica em
 * `validate-preset.ts` e o espelho JSON Schema em `schemas/`.
 *
 * Nenhum campo aqui inventa capacidade: os tipos de parametro, as opcoes de
 * enum e a proporcao vertical vem de dados ja certificados no repositorio ou da
 * especificacao do motor HyperFrames 0.9.103; as ancoras estao na documentacao
 * da fase (`docs/planejamento/R42-CONTRATO-PRESET.md`).
 *
 * Nucleo estritamente puro e deterministico: sem I/O, sem rede, sem relogio,
 * sem aleatoriedade, sem mutacao da entrada.
 */

import { KEBAB_CASE_PATTERN } from './project-contract.js'

/** Unica versao de contrato suportada nesta fatia. */
export const PRESET_SCHEMA_VERSION = 1

/**
 * Namespace proprio da preset comercial (decisao D-E5 da Fase E). O enum legado
 * `defaultPreset` do brand-kit e a fabrica `tools/preset_runner.py` continuam
 * intactos: "preset" em outro lugar nao e esta preset.
 */
export const PRESET_ID_PATTERN = /^pc-[a-z0-9]+(-[a-z0-9]+)*$/

/** Versao semantica explicita, na forma MAJOR.MINOR.PATCH (F.5). */
export const PRESET_VERSION_PATTERN = /^\d+\.\d+\.\d+$/

/** Proporcao reduzida na forma "W:H" (mesma forma de `GeometryPreset.aspectRatio`). */
export const ASPECT_RATIO_PATTERN = /^\d{1,4}:\d{1,4}$/

/**
 * Estados do ciclo de vida da definicao (F.5). Os tres nomes sao os previstos
 * em `docs/planejamento/R42-MISSAO-presets-comerciais.md` (secao 10, F.5) e tem
 * efeito real no catalogo: `discontinued` nao entra em trabalho novo.
 */
export const PRESET_STATUSES = ['active', 'experimental', 'discontinued'] as const
export type PresetStatus = (typeof PRESET_STATUSES)[number]

/** Motor unico homologado (docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md). */
export const PRESET_RENDERER = 'hyperframes'

/**
 * Versao do motor declarada em `renderers/hyperframes/package.json`
 * (`dependencies.hyperframes`). Conferida contra o arquivo no build do repositorio;
 * a preset nao pode exigir motor mais novo que o pinado no checkout.
 */
export const PRESET_PINNED_ENGINE_VERSION = '0.9.103'

/**
 * Formatos realmente validados na v1: video vertical 9:16 dos perfis Reels e
 * Shorts. Feed quadrado, horizontal e Stories ficam fora porque nao ha render
 * homologado para eles nesta missao (secao 10 da missao), mesmo existindo no
 * catalogo de saida.
 */
export const PRESET_HOMOLOGATED_PROFILE_IDS = [
    'instagram-reels-video',
    'facebook-reels-video',
    'youtube-shorts',
] as const

/**
 * Capacidades do motor de que a preset depende. Cada item e uma flag ou um
 * atributo verificado na Fase E (secao 2 de `R42-ARQUITETURA-PRESETS.md`); lista
 * fechada para o operador nao anunciar capacidade inexistente.
 */
export const PRESET_CAPABILITIES = [
    'native-project-render',
    'composition-variables',
    'strict-variables',
    'variables-file',
    'still-preview',
] as const
export type PresetCapability = (typeof PRESET_CAPABILITIES)[number]

/**
 * Tipos de campo configuravel. A especificacao do motor suporta `string`,
 * `number`, `color`, `boolean` e `enum`; `color` fica de fora da v1 por decisao
 * D-E7 (identidade visual vem do brand-kit do tenant, nunca de permissao por
 * campanha). A restricao e registrada, nao silenciada: o validador responde com
 * codigo proprio para `color`.
 */
export const PRESET_PARAMETER_TYPES = ['string', 'number', 'boolean', 'enum'] as const
export type PresetParameterType = (typeof PRESET_PARAMETER_TYPES)[number]

/** Tipo que existe no motor mas e vedado na v1 (ver `PRESET_PARAMETER_TYPES`). */
export const PRESET_FORBIDDEN_PARAMETER_TYPES = ['color'] as const

/** Tipos de midia aceitos por slot; mesma uniao de `VIDEO_REQUEST_MEDIA_TYPES`. */
export const PRESET_MEDIA_TYPES = ['image', 'video'] as const
export type PresetMediaType = (typeof PRESET_MEDIA_TYPES)[number]

/**
 * Extensoes coerentes com cada tipo de midia, restritas as extensoes de asset
 * ja aceitas pelo adaptador local (`LOCAL_RENDER_ASSET_EXTENSIONS`).
 */
export const PRESET_MEDIA_EXTENSIONS: Record<PresetMediaType, readonly string[]> = {
    image: ['.png', '.jpg', '.jpeg', '.webp'],
    video: ['.mp4', '.mov'],
}

/**
 * Estrategia de recorte do slot. `source-framing` e o mecanismo real do
 * VideoRequest (`framingByProfile`: centerX, centerY, zoomPercent);
 * `authored` significa que o recorte esta no HTML da composicao e a instancia
 * nao o altera. Nenhum outro modo e anunciado.
 */
export const PRESET_CROP_STRATEGIES = ['source-framing', 'authored'] as const
export type PresetCropStrategy = (typeof PRESET_CROP_STRATEGIES)[number]

/**
 * Comportamento do slot quando a campanha nao fornece midia (F.4).
 * `block` interrompe a instancia; `authored-fallback` usa o `src` autoral do
 * HTML, que e o fallback declarado do binding `data-var-src`.
 */
export const PRESET_ON_MISSING = ['block', 'authored-fallback'] as const
export type PresetOnMissing = (typeof PRESET_ON_MISSING)[number]

/** Funcao narrativa do cena; mesma enum certificada em `video-request.schema.json`. */
export const PRESET_NARRATIVE_FUNCTIONS = [
    'hook',
    'context',
    'problem',
    'demonstration',
    'explanation',
    'proof',
    'transition',
    'cta',
    'closing',
] as const
export type PresetNarrativeFunction = (typeof PRESET_NARRATIVE_FUNCTIONS)[number]

/**
 * Raiz onde os projetos nativos HyperFrames vivem no repositorio. A preset
 * referencia o projeto por **caminho relativo** exatamente como o adaptador o
 * recebe (`--native-project`), entao nao existe segunda nomenclatura a manter:
 * `renderers/hyperframes/adapter/hf_adapter.mjs` e `native-project.mjs`.
 */
export const PRESET_NATIVE_PROJECT_ROOT = 'renderers/hyperframes/compositions'

/**
 * Tenants com secao `hyperframes` em `tenants/<tenant>/guardrails.json`
 * (constatacao R-E5 da Fase E). Fora dessa lista a preset e aceita, mas o
 * validador registra a capacidade nao comprovada em `unverified`.
 */
export const PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS = ['marca-salao'] as const

/** Limites estruturais do contrato (F.1, F.3, F.4). */
export const PRESET_LIMITS = {
    name: { minLength: 2, maxLength: 120 },
    description: { minLength: 10, maxLength: 600 },
    categoryLength: { minLength: 2, maxLength: 60 },
    label: { minLength: 2, maxLength: 80 },
    purpose: { minLength: 4, maxLength: 160 },
    errorMessage: { minLength: 8, maxLength: 240 },
    textValue: { minLength: 1, maxLength: 500 },
    scenes: { min: 1, max: 12 },
    parameters: { min: 1, max: 60 },
    mediaSlots: { min: 0, max: 24 },
    profiles: { min: 1, max: 3 },
    capabilities: { min: 1, max: 5 },
    options: { min: 2, max: 12 },
    origins: { min: 1, max: 12 },
    /** Milissegundos: teto absoluto do contrato; o teto real sai do catalogo. */
    sceneDurationMs: { min: 500, max: 60_000 },
    totalDurationMs: { min: 1000, max: 900_000 },
    mediaDimension: { min: 64, max: 7680 },
    maxLength: { min: 1, max: 500 },
} as const

/**
 * Teto de bytes por tipo de midia (H.3 da missao R4.2), aplicado pela camada de
 * verificacao fisica (`preset-media-verify.ts`). O contrato de dados nao abre
 * arquivo; o teto vive aqui para nao haver segunda fonte de verdade.
 */
export const PRESET_MEDIA_MAX_BYTES: Record<PresetMediaType, number> = {
    image: 20_000_000,
    video: 200_000_000,
}

/** Campos de topo da definicao, em ordem fixa. */
export const PRESET_DEFINITION_TOP_LEVEL_FIELDS = [
    'schemaVersion',
    'id',
    'version',
    'name',
    'category',
    'description',
    'status',
    'compatibility',
    'composition',
    'scenes',
    'parameters',
    'mediaSlots',
] as const

/** Campos de `compatibility`, em ordem fixa (F.2). */
export const PRESET_COMPATIBILITY_FIELDS = [
    'renderer',
    'minEngineVersion',
    'outputProfiles',
    'capabilities',
    'duration',
] as const

/** Campos de um item de `compatibility.outputProfiles`. */
export const PRESET_PROFILE_REFERENCE_FIELDS = ['profileId', 'revision'] as const

/** Campos de `compatibility.duration`. */
export const PRESET_DURATION_FIELDS = ['minMs', 'maxMs'] as const

/** Campos de `composition` (a dependencia real da preset, F.2 "dependencias"). */
export const PRESET_COMPOSITION_FIELDS = ['tenant', 'project'] as const

/** Campos da cena declarada (F.3 da preset no tempo). */
export const PRESET_SCENE_FIELDS = ['id', 'name', 'narrativeFunction', 'durationMs'] as const

/** Campos conhecidos de um campo configuravel (F.3). */
export const PRESET_PARAMETER_FIELDS = [
    'id',
    'label',
    'type',
    'required',
    'default',
    'maxLength',
    'min',
    'max',
    'options',
    'errorMessage',
    'scene',
    'showForProfileIds',
    'editable',
] as const

/** Campos obrigatorios em todo campo configuravel; os demais dependem do tipo. */
export const PRESET_PARAMETER_REQUIRED_FIELDS = [
    'id',
    'label',
    'type',
    'required',
    'errorMessage',
    'scene',
    'editable',
] as const

/** Campos de uma opcao de `enum`, na forma exata do motor (`{value,label}`). */
export const PRESET_OPTION_FIELDS = ['value', 'label'] as const

/** Campos de um slot de midia (F.4). */
export const PRESET_MEDIA_SLOT_FIELDS = [
    'id',
    'scene',
    'purpose',
    'acceptedTypes',
    'recommended',
    'aspectRatio',
    'durationMs',
    'allowedOrigins',
    'crop',
    'onMissing',
    'required',
] as const

/** Campos obrigatorios em todo slot; `durationMs` so vale para video. */
export const PRESET_MEDIA_SLOT_REQUIRED_FIELDS = [
    'id',
    'scene',
    'purpose',
    'acceptedTypes',
    'recommended',
    'aspectRatio',
    'allowedOrigins',
    'crop',
    'onMissing',
    'required',
] as const

/** Campos de `recommended` (dimensoes recomendadas da fonte, em px). */
export const PRESET_RECOMMENDED_FIELDS = ['width', 'height'] as const

/** Campos de `durationMs` de um slot. */
export const PRESET_SLOT_DURATION_FIELDS = ['minMs', 'maxMs'] as const

/** Campos de topo da instancia (F.5). */
export const PRESET_INSTANCE_TOP_LEVEL_FIELDS = [
    'schemaVersion',
    'id',
    'campaignId',
    'presetId',
    'presetVersion',
    'tenant',
    'profileIds',
    'values',
    'media',
] as const

/**
 * Campos de um vinculo de midia da instancia. Mesma forma de
 * `VIDEO_REQUEST_MEDIA_REQUIRED_FIELDS`, com `id` lido como `slotId` (a instancia apunta
 * para a vaga declarada, nao para o material) e sem `license`: licenca e fato do arquivo,
 * registrado no `provenance.json` do staging, nao nesta camada.
 */
export const PRESET_INSTANCE_MEDIA_FIELDS = ['slotId', 'type', 'path', 'origin'] as const

/** Campos de `values` nao sao fixos: as chaves sao os IDs declarados em `parameters`. */

/** Codigo estavel de cada falha do contrato da definicao. */
export type PresetDefinitionFailureCode =
    | 'PRESET_INVALID'
    | 'PRESET_UNKNOWN_FIELD'
    | 'PRESET_SCHEMA_VERSION_UNSUPPORTED'
    | 'PRESET_ID_INVALID'
    | 'PRESET_VERSION_INVALID'
    | 'PRESET_NAME_INVALID'
    | 'PRESET_CATEGORY_INVALID'
    | 'PRESET_DESCRIPTION_INVALID'
    | 'PRESET_STATUS_INVALID'
    | 'PRESET_RENDERER_UNSUPPORTED'
    | 'PRESET_ENGINE_VERSION_INVALID'
    | 'PRESET_ENGINE_VERSION_ABOVE_PIN'
    | 'PRESET_PROFILES_INVALID'
    | 'PRESET_PROFILE_UNKNOWN'
    | 'PRESET_PROFILE_REVISION_INVALID'
    | 'PRESET_PROFILE_NOT_HOMOLOGATED'
    | 'PRESET_PROFILE_NOT_VIDEO'
    | 'PRESET_CAPABILITIES_INVALID'
    | 'PRESET_CAPABILITY_UNKNOWN'
    | 'PRESET_DURATION_INVALID'
    | 'PRESET_DURATION_ABOVE_CEILING'
    | 'PRESET_COMPOSITION_INVALID'
    | 'PRESET_COMPOSITION_TENANT_INVALID'
    | 'PRESET_COMPOSITION_PROJECT_INVALID'
    | 'PRESET_COMPOSITION_PROJECT_SCOPE_INVALID'
    | 'PRESET_SCENES_INVALID'
    | 'PRESET_SCENE_INVALID'
    | 'PRESET_SCENE_ID_INVALID'
    | 'PRESET_SCENE_ID_DUPLICATE'
    | 'PRESET_SCENE_NAME_INVALID'
    | 'PRESET_SCENE_FUNCTION_INVALID'
    | 'PRESET_SCENE_DURATION_INVALID'
    | 'PRESET_SCENE_COUNT_INVALID'
    | 'PRESET_TOTAL_DURATION_INVALID'
    | 'PRESET_PARAMETERS_INVALID'
    | 'PRESET_PARAMETER_COUNT_INVALID'
    | 'PRESET_PARAMETER_INVALID'
    | 'PRESET_PARAMETER_ID_INVALID'
    | 'PRESET_PARAMETER_ID_DUPLICATE'
    | 'PRESET_PARAMETER_TYPE_UNSUPPORTED'
    | 'PRESET_PARAMETER_TYPE_FORBIDDEN_V1'
    | 'PRESET_PARAMETER_LABEL_INVALID'
    | 'PRESET_PARAMETER_MESSAGE_INVALID'
    | 'PRESET_PARAMETER_SCENE_UNKNOWN'
    | 'PRESET_PARAMETER_DEFAULT_INVALID'
    | 'PRESET_PARAMETER_DEFAULT_TYPE_MISMATCH'
    | 'PRESET_PARAMETER_DEFAULT_NOT_IN_OPTIONS'
    | 'PRESET_PARAMETER_CONSTRAINT_INVALID'
    | 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE'
    | 'PRESET_PARAMETER_OPTIONS_INVALID'
    | 'PRESET_PARAMETER_OPTION_DUPLICATE'
    | 'PRESET_PARAMETER_PROFILE_UNKNOWN'
    | 'PRESET_PARAMETER_LOCK_CONFLICT'
    | 'PRESET_MEDIA_SLOTS_INVALID'
    | 'PRESET_MEDIA_SLOT_INVALID'
    | 'PRESET_MEDIA_SLOT_ID_INVALID'
    | 'PRESET_MEDIA_SLOT_ID_DUPLICATE'
    | 'PRESET_MEDIA_SLOT_PURPOSE_INVALID'
    | 'PRESET_MEDIA_SLOT_TYPE_INVALID'
    | 'PRESET_MEDIA_SLOT_SCENE_UNKNOWN'
    | 'PRESET_MEDIA_SLOT_DIMENSIONS_INVALID'
    | 'PRESET_MEDIA_SLOT_ASPECT_RATIO_INVALID'
    | 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH'
    | 'PRESET_MEDIA_SLOT_DURATION_INVALID'
    | 'PRESET_MEDIA_SLOT_DURATION_NOT_APPLICABLE'
    | 'PRESET_MEDIA_SLOT_ORIGINS_INVALID'
    | 'PRESET_MEDIA_SLOT_CROP_INVALID'
    | 'PRESET_MEDIA_SLOT_ON_MISSING_INVALID'
    | 'PRESET_MEDIA_SLOT_REQUIRED_CONFLICT'

/** Codigo estavel de cada falha do contrato da instancia. */
export type PresetInstanceFailureCode =
    | 'PRESET_INSTANCE_INVALID'
    | 'PRESET_INSTANCE_UNKNOWN_FIELD'
    | 'PRESET_INSTANCE_SCHEMA_VERSION_UNSUPPORTED'
    | 'PRESET_INSTANCE_ID_INVALID'
    | 'PRESET_INSTANCE_CAMPAIGN_ID_INVALID'
    | 'PRESET_INSTANCE_PRESET_ID_INVALID'
    | 'PRESET_INSTANCE_VERSION_MISMATCH'
    | 'PRESET_INSTANCE_TENANT_MISMATCH'
    | 'PRESET_INSTANCE_PROFILES_INVALID'
    | 'PRESET_INSTANCE_PROFILE_NOT_DECLARED'
    | 'PRESET_INSTANCE_VALUES_INVALID'
    | 'PRESET_INSTANCE_VALUE_UNKNOWN_PARAMETER'
    | 'PRESET_INSTANCE_VALUE_TYPE_MISMATCH'
    | 'PRESET_INSTANCE_VALUE_TOO_LONG'
    | 'PRESET_INSTANCE_VALUE_OUT_OF_RANGE'
    | 'PRESET_INSTANCE_VALUE_NOT_IN_OPTIONS'
    | 'PRESET_INSTANCE_REQUIRED_VALUE_MISSING'
    | 'PRESET_INSTANCE_LOCKED_PARAMETER_OVERRIDDEN'
    | 'PRESET_INSTANCE_MEDIA_INVALID'
    | 'PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN'
    | 'PRESET_INSTANCE_MEDIA_SLOT_DUPLICATE'
    | 'PRESET_INSTANCE_MEDIA_SLOT_MISSING'
    | 'PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED'
    | 'PRESET_INSTANCE_MEDIA_PATH_INVALID'
    | 'PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH'
    | 'PRESET_INSTANCE_MEDIA_ORIGIN_INVALID'
    | 'PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED'

/** Codigo estavel do que o contrato **nao** consegue comprovar sozinho. */
export type PresetUnverifiedCode =
    | 'VARIABLES_NOT_DECLARED_IN_COMPOSITION'
    | 'NATIVE_PROJECT_HASH_NOT_CHECKED'
    | 'TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED'
    | 'MEDIA_FILE_NOT_CHECKED'

/** Resultado da validacao de uma definicao (PresetValidationResult da secao 10). */
export type PresetDefinitionValidationResult =
    | {
        readonly ok: true
        readonly preset: PresetDefinition
        /** Codigos do que ficou sem prova nesta camada, em ordem fixa. */
        readonly unverified: readonly PresetUnverifiedCode[]
        /** IDs de pendencia de fonte do catalogo que ainda alcanam os perfis. */
        readonly pendingRuleIds: readonly string[]
        /** Teto de duracao em ms derivado das regras oficiais dos perfis. */
        readonly durationCeilingMs: number
        /** IDs das regras oficiais que produzem o teto acima. */
        readonly durationCeilingRuleIds: readonly string[]
    }
    | {
        readonly ok: false
        readonly failureCode: PresetDefinitionFailureCode
        readonly subject: string | null
    }

/** Resultado da validacao de uma instancia contra a sua definicao. */
export type PresetInstanceValidationResult =
    | {
        readonly ok: true
        readonly instance: PresetInstance
        /** Slots opcionais sem midia: o render usara o fallback autoral. */
        readonly fallbackSlotIds: readonly string[]
        /** Camada do contrato que nao toca disco: existencia de arquivo e do render. */
        readonly unverified: readonly PresetUnverifiedCode[]
    }
    | {
        readonly ok: false
        readonly failureCode: PresetInstanceFailureCode
        readonly subject: string | null
    }

export interface PresetProfileReference {
    readonly profileId: string
    readonly revision: number
}

export interface PresetDuration {
    readonly minMs: number
    readonly maxMs: number
}

export interface PresetCompositionBinding {
    readonly tenant: string
    readonly project: string
}

export interface PresetScene {
    readonly id: string
    readonly name: string
    readonly narrativeFunction: PresetNarrativeFunction
    readonly durationMs: number
}

export interface PresetOption {
    readonly value: string
    readonly label: string
}

export interface PresetParameter {
    readonly id: string
    readonly label: string
    readonly type: PresetParameterType
    readonly required: boolean
    readonly editable: boolean
    readonly errorMessage: string
    readonly scene: string
    readonly default?: string | number | boolean
    readonly maxLength?: number
    readonly min?: number
    readonly max?: number
    readonly options?: readonly PresetOption[]
    readonly showForProfileIds?: readonly string[]
}

export interface PresetMediaSlot {
    readonly id: string
    readonly scene: string
    readonly purpose: string
    readonly acceptedTypes: readonly PresetMediaType[]
    readonly recommended: { readonly width: number; readonly height: number }
    readonly aspectRatio: string
    readonly allowedOrigins: readonly string[]
    readonly crop: PresetCropStrategy
    readonly onMissing: PresetOnMissing
    readonly required: boolean
    readonly durationMs?: { readonly minMs: number; readonly maxMs: number }
}

/** Secao 10, F.1 a F.5: a definicao versionada da familia de pecas. */
export interface PresetDefinition {
    readonly schemaVersion: 1
    readonly id: string
    readonly version: string
    readonly name: string
    readonly category: string
    readonly description: string
    readonly status: PresetStatus
    readonly compatibility: {
        readonly renderer: typeof PRESET_RENDERER
        readonly minEngineVersion: string
        readonly outputProfiles: readonly PresetProfileReference[]
        readonly capabilities: readonly PresetCapability[]
        readonly duration: PresetDuration
    }
    readonly composition: PresetCompositionBinding
    readonly scenes: readonly PresetScene[]
    readonly parameters: readonly PresetParameter[]
    readonly mediaSlots: readonly PresetMediaSlot[]
}

export type PresetValue = string | number | boolean

/** Vinculo de midia da campanha a um slot declarado. */
export interface PresetInstanceMedia {
    readonly slotId: string
    readonly type: PresetMediaType
    readonly path: string
    readonly origin: string
}

/** Secao 10, F.5: dados de **uma** campanha, pinados a uma versao da definicao. */
export interface PresetInstance {
    readonly schemaVersion: 1
    readonly id: string
    readonly campaignId: string
    readonly presetId: string
    readonly presetVersion: string
    readonly tenant: string
    readonly profileIds: readonly string[]
    readonly values: Readonly<Record<string, PresetValue>>
    readonly media: readonly PresetInstanceMedia[]
}

export { KEBAB_CASE_PATTERN }
