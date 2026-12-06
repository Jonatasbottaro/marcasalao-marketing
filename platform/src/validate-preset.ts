/**
 * Validador puro do PresetDefinition v1 e do PresetInstance v1 (R4.2, Fase F).
 *
 * Cobre a secao 10 da missao em cinco camadas:
 * - F.1 metadados: id no namespace `pc-`, versao semantica, nome, categoria,
 *   descricao e estado do ciclo de vida;
 * - F.2 compatibilidade: motor, versao minima do runtime, perfis de saida,
 *   capacidades e janela de duracao derivada do catalogo;
 * - F.3 campos configuraveis: tipo, obrigatoriedade, limites, padrao, mensagem,
 *   cena associada, regra de exibicao e possibilidade de edicao;
 * - F.4 slots de midia: finalidade, tipos, dimensoes, proporcao, duracao,
 *   proveniencia, recorte, comportamento na ausencia e obrigatoriedade;
 * - F.5 versionamento: a instancia pinna id + versao da definicao e nao pode
 *   mudar o que a definicao nao anunciou.
 *
 * O teto de duracao e a revisao de perfil vem do catalogo em codigo
 * (`findOutputProfile` / `findCatalogRule`), a mesma fonte do OutputPlan: a
 * preset nao declara resolucao nem FPS proprios (decisao D-E6 da Fase E) para
 * nao criar segunda fonte de verdade.
 *
 * Sem I/O, sem rede, sem relogio, sem aleatoriedade, sem mutacao da entrada.
 */

import {
    ASPECT_RATIO_PATTERN,
    KEBAB_CASE_PATTERN,
    PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS,
    PRESET_COMPATIBILITY_FIELDS,
    PRESET_COMPOSITION_FIELDS,
    PRESET_CAPABILITIES,
    PRESET_CROP_STRATEGIES,
    PRESET_DEFINITION_TOP_LEVEL_FIELDS,
    PRESET_DURATION_FIELDS,
    PRESET_FORBIDDEN_PARAMETER_TYPES,
    PRESET_HOMOLOGATED_PROFILE_IDS,
    PRESET_ID_PATTERN,
    PRESET_INSTANCE_MEDIA_FIELDS,
    PRESET_INSTANCE_TOP_LEVEL_FIELDS,
    PRESET_LIMITS,
    PRESET_MEDIA_EXTENSIONS,
    PRESET_MEDIA_SLOT_FIELDS,
    PRESET_MEDIA_SLOT_REQUIRED_FIELDS,
    PRESET_MEDIA_TYPES,
    PRESET_NATIVE_PROJECT_ROOT,
    PRESET_NARRATIVE_FUNCTIONS,
    PRESET_ON_MISSING,
    PRESET_OPTION_FIELDS,
    PRESET_PARAMETER_FIELDS,
    PRESET_PARAMETER_REQUIRED_FIELDS,
    PRESET_PARAMETER_TYPES,
    PRESET_PINNED_ENGINE_VERSION,
    PRESET_PROFILE_REFERENCE_FIELDS,
    PRESET_RECOMMENDED_FIELDS,
    PRESET_RENDERER,
    PRESET_SCENE_FIELDS,
    PRESET_SCHEMA_VERSION,
    PRESET_SLOT_DURATION_FIELDS,
    PRESET_STATUSES,
    PRESET_VERSION_PATTERN,
    type PresetCapability,
    type PresetCropStrategy,
    type PresetDefinition,
    type PresetDefinitionFailureCode,
    type PresetDefinitionValidationResult,
    type PresetDuration,
    type PresetInstance,
    type PresetInstanceFailureCode,
    type PresetInstanceMedia,
    type PresetInstanceValidationResult,
    type PresetMediaSlot,
    type PresetMediaType,
    type PresetNarrativeFunction,
    type PresetOnMissing,
    type PresetOption,
    type PresetParameter,
    type PresetParameterType,
    type PresetProfileReference,
    type PresetScene,
    type PresetStatus,
    type PresetUnverifiedCode,
    type PresetValue,
} from './preset-contract.js'
import { findOutputProfile } from './output-profiles/catalog.js'
import { findCatalogRule } from './output-profiles/rules.js'
import { inspectRelativePath, pathSegments } from './relative-path.js'
import { issue, PRESET_VALID_SUMMARY, presetInvalidSummary, type PresetValidationReport, type ValidationIssue } from './validation-report.js'

/** Ordena e deduplica IDs ecoados, para que a saida seja estavel. */
function sortedUnique(values: readonly string[]): readonly string[] {
    return [...new Set(values)].sort()
}

/**
 * Tipo de montagem: as interfaces do contrato sao somente leitura, e os campos
 * opcionais de `parameters` / `mediaSlots` dependem do tipo declarado, entao sao
 * preenchidos durante a analise antes de o objeto ser devolvido como contrato.
 */
type Mutable<T> = { -readonly [K in keyof T]: T[K] }

function isPlainObject(value: unknown): value is Record<string, unknown> {
    return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function hasOnlyFields(value: Record<string, unknown>, allowed: readonly string[]): boolean {
    const keys = Object.keys(value)
    return keys.length === allowed.length && allowed.every((field) => keys.includes(field))
}

/**
 * Subconjunto dos campos conhecidos: `parameters` e `mediaSlots` tem campos que
 * so existem para certo tipo (default, maxLength, min/max, options, durationMs),
 * entao a lista exata nao se aplica. Campos fora do vocabulario continuam erro.
 */
function hasOnlyKnownFields(value: Record<string, unknown>, allowed: readonly string[]): string | null {
    const unknown = Object.keys(value).find((key) => !allowed.includes(key))
    return unknown ?? null
}

function hasRequiredFields(value: Record<string, unknown>, required: readonly string[]): boolean {
    return required.every((field) => value[field] !== undefined)
}

function isKebab(value: unknown): value is string {
    return typeof value === 'string' && KEBAB_CASE_PATTERN.test(value)
}

/**
 * Caminho relativo lexicalmente seguro, na verificacao compartilhada do
 * repositorio (`relative-path.ts`): mesma fonte do ProjectManifest e da
 * Composition, para que um caminho invalido produza uma regra so.
 */
function isRelativePath(value: unknown): value is string {
    return typeof value === 'string' && value.length > 0 && inspectRelativePath(value).length === 0
}

/**
 * Caminho de midia da instancia: relativo ao staging da tentativa, com barras
 * normalizadas e sem segmento `.` ou `..`. A existencia do arquivo e a
 * procedencia real continuam fora desta camada (`MEDIA_FILE_NOT_CHECKED`) — a
 * verificacao fisica vive em `preset-media-verify.ts`, que reutiliza esta regra.
 */
export function isStagingMediaPath(value: unknown): value is string {
    if (!isRelativePath(value) || value.includes('\\')) return false
    return value.split('/').every((segment) => segment.length > 0 && segment !== '.' && segment !== '..')
}

function isVersion(value: unknown): value is string {
    return typeof value === 'string' && PRESET_VERSION_PATTERN.test(value)
}

/** Compara duas versoes semanticas validas: negativo, zero ou positivo. */
function compareVersions(left: string, right: string): number {
    const a = left.split('.').map(Number)
    const b = right.split('.').map(Number)
    for (let index = 0; index < 3; index += 1) {
        const delta = (a[index] ?? 0) - (b[index] ?? 0)
        if (delta !== 0) return delta
    }
    return 0
}

function isSafeInteger(value: unknown): value is number {
    return typeof value === 'number' && Number.isSafeInteger(value)
}

function isFiniteNumber(value: unknown): value is number {
    return typeof value === 'number' && Number.isFinite(value)
}

/** Texto dentro da faixa do contrato; sem espacos de borda, sem string vazia. */
function isBoundedText(value: unknown, min: number, max: number): value is string {
    return typeof value === 'string' && value === value.trim() && value.length >= min && value.length <= max
}

function inRange(value: number, limit: { min: number; max: number }): boolean {
    return value >= limit.min && value <= limit.max
}

function hasUniqueKebabIds(items: readonly { id: string }[]): boolean {
    return new Set(items.map((item) => item.id)).size === items.length
}

/** Proporcao reduzida pelo maximo divisor comum, na forma "W:H" do catalogo. */
function reduceRatio(width: number, height: number): string {
    const gcd = (a: number, b: number): number => (b === 0 ? a : gcd(b, a % b))
    const divisor = gcd(width, height) || 1
    return `${width / divisor}:${height / divisor}`
}

function failDefinition(failureCode: PresetDefinitionFailureCode, subject: string | null): PresetDefinitionValidationResult {
    return { ok: false, failureCode, subject }
}

function failInstance(failureCode: PresetInstanceFailureCode, subject: string | null): PresetInstanceValidationResult {
    return { ok: false, failureCode, subject }
}

/**
 * F.2: teto de duracao certificado pelas regras oficiais dos perfis declarados.
 * So entra regra `requirement` com estado `applies` e `value` de duracao maxima;
 * recomendacao e pendencia de fonte nunca viram erro (mesma disciplina do
 * OutputPlan). Sem regra aplicavel, vale o teto interno do contrato.
 */
function durationCeilingOf(profileIds: readonly string[]): { ceilingMs: number; ruleIds: readonly string[] } {
    let ceilingSeconds = Number.POSITIVE_INFINITY
    const ruleIds: string[] = []

    for (const profileId of profileIds) {
        const profile = findOutputProfile(profileId)
        if (profile === null) continue
        for (const reference of profile.rules) {
            if (reference.state !== 'applies') continue
            const rule = findCatalogRule(reference.ruleId)
            if (rule === null || rule.kind !== 'requirement' || rule.value === undefined) continue
            if (rule.value.kind !== 'max-duration-seconds') continue
            const seconds = rule.value.seconds
            if (seconds < ceilingSeconds) {
                ceilingSeconds = seconds
                ruleIds.length = 0
                ruleIds.push(rule.id)
            } else if (seconds === ceilingSeconds) {
                ruleIds.push(rule.id)
            }
        }
    }

    if (!Number.isFinite(ceilingSeconds)) {
        return { ceilingMs: PRESET_LIMITS.totalDurationMs.max, ruleIds: [] }
    }
    return { ceilingMs: ceilingSeconds * 1000, ruleIds: sortedUnique(ruleIds) }
}

/** F.1 + F.2: bloco de compatibilidade. */
function validateCompatibility(input: unknown):
    | { readonly ok: true; readonly compatibility: PresetDefinition['compatibility']; readonly profileIds: readonly string[]; readonly pendingRuleIds: readonly string[]; readonly durationCeilingMs: number; readonly durationCeilingRuleIds: readonly string[] }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    if (!isPlainObject(input) || !hasOnlyFields(input, PRESET_COMPATIBILITY_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_COMPATIBILITY_INVALID' as PresetDefinitionFailureCode, subject: 'compatibility' }
    }

    if (input.renderer !== PRESET_RENDERER) {
        return { ok: false, failureCode: 'PRESET_RENDERER_UNSUPPORTED', subject: 'compatibility.renderer' }
    }

    if (!isVersion(input.minEngineVersion)) {
        return { ok: false, failureCode: 'PRESET_ENGINE_VERSION_INVALID', subject: 'compatibility.minEngineVersion' }
    }
    if (compareVersions(input.minEngineVersion, PRESET_PINNED_ENGINE_VERSION) > 0) {
        return { ok: false, failureCode: 'PRESET_ENGINE_VERSION_ABOVE_PIN', subject: 'compatibility.minEngineVersion' }
    }

    if (!Array.isArray(input.outputProfiles) || input.outputProfiles.length < PRESET_LIMITS.profiles.min || input.outputProfiles.length > PRESET_LIMITS.profiles.max) {
        return { ok: false, failureCode: 'PRESET_PROFILES_INVALID', subject: 'compatibility.outputProfiles' }
    }

    const profileRefs: PresetProfileReference[] = []
    const pendingRuleIds: string[] = []
    for (const rawRef of input.outputProfiles) {
        if (!isPlainObject(rawRef) || !hasOnlyFields(rawRef, PRESET_PROFILE_REFERENCE_FIELDS)) {
            return { ok: false, failureCode: 'PRESET_PROFILES_INVALID', subject: 'compatibility.outputProfiles' }
        }
        if (!isKebab(rawRef.profileId)) {
            return { ok: false, failureCode: 'PRESET_PROFILE_UNKNOWN', subject: String(rawRef.profileId) }
        }
        const profile = findOutputProfile(rawRef.profileId)
        if (profile === null) {
            return { ok: false, failureCode: 'PRESET_PROFILE_UNKNOWN', subject: rawRef.profileId }
        }
        if (profile.mediaKind !== 'video') {
            return { ok: false, failureCode: 'PRESET_PROFILE_NOT_VIDEO', subject: rawRef.profileId }
        }
        if (!(PRESET_HOMOLOGATED_PROFILE_IDS as readonly string[]).includes(rawRef.profileId)) {
            return { ok: false, failureCode: 'PRESET_PROFILE_NOT_HOMOLOGATED', subject: rawRef.profileId }
        }
        if (!isSafeInteger(rawRef.revision) || rawRef.revision !== profile.revision) {
            return { ok: false, failureCode: 'PRESET_PROFILE_REVISION_INVALID', subject: rawRef.profileId }
        }
        profileRefs.push({ profileId: rawRef.profileId, revision: profile.revision })
        pendingRuleIds.push(...profile.pendingIds)
    }

    const profileIds = profileRefs.map((ref) => ref.profileId)
    if (new Set(profileIds).size !== profileIds.length) {
        return { ok: false, failureCode: 'PRESET_PROFILES_INVALID', subject: 'compatibility.outputProfiles' }
    }
    if (profileIds.join('\n') !== sortedUnique(profileIds).join('\n')) {
        return { ok: false, failureCode: 'PRESET_PROFILES_INVALID', subject: 'compatibility.outputProfiles' }
    }

    if (!Array.isArray(input.capabilities) || input.capabilities.length < PRESET_LIMITS.capabilities.min || input.capabilities.length > PRESET_LIMITS.capabilities.max) {
        return { ok: false, failureCode: 'PRESET_CAPABILITIES_INVALID', subject: 'compatibility.capabilities' }
    }
    const capabilities: PresetCapability[] = []
    for (const rawCapability of input.capabilities) {
        if (typeof rawCapability !== 'string' || !(PRESET_CAPABILITIES as readonly string[]).includes(rawCapability)) {
            return { ok: false, failureCode: 'PRESET_CAPABILITY_UNKNOWN', subject: String(rawCapability) }
        }
        capabilities.push(rawCapability as PresetCapability)
    }
    if (new Set(capabilities).size !== capabilities.length) {
        return { ok: false, failureCode: 'PRESET_CAPABILITIES_INVALID', subject: 'compatibility.capabilities' }
    }
    if (capabilities.join('\n') !== sortedUnique(capabilities).join('\n')) {
        return { ok: false, failureCode: 'PRESET_CAPABILITIES_INVALID', subject: 'compatibility.capabilities' }
    }

    if (!isPlainObject(input.duration) || !hasOnlyFields(input.duration, PRESET_DURATION_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_DURATION_INVALID', subject: 'compatibility.duration' }
    }
    const { minMs, maxMs } = input.duration
    if (!isSafeInteger(minMs) || !isSafeInteger(maxMs) || !inRange(minMs, PRESET_LIMITS.totalDurationMs) || !inRange(maxMs, PRESET_LIMITS.totalDurationMs) || minMs > maxMs) {
        return { ok: false, failureCode: 'PRESET_DURATION_INVALID', subject: 'compatibility.duration' }
    }
    const duration: PresetDuration = { minMs, maxMs }

    const ceiling = durationCeilingOf(profileIds)
    if (maxMs > ceiling.ceilingMs) {
        return { ok: false, failureCode: 'PRESET_DURATION_ABOVE_CEILING', subject: 'compatibility.duration.maxMs' }
    }

    return {
        ok: true,
        compatibility: {
            renderer: PRESET_RENDERER,
            minEngineVersion: input.minEngineVersion,
            outputProfiles: profileRefs,
            capabilities,
            duration,
        },
        profileIds,
        pendingRuleIds: sortedUnique(pendingRuleIds),
        durationCeilingMs: ceiling.ceilingMs,
        durationCeilingRuleIds: ceiling.ruleIds,
    }
}

/**
 * `composition` (F.2, dependencia real): tenant + caminho do projeto nativo.
 *
 * O projeto e referenciado pelo mesmo caminho relativo que o adaptador recebe em
 * `--native-project` (`renderers/hyperframes/adapter/hf_adapter.mjs`), dentro da
 * raiz `renderers/hyperframes/compositions/<tenant>/`. A preset nunca contem HTML
 * nem copia asset: ela so aponta o projeto revisado e parametriza suas variaveis.
 */
function validateCompositionBinding(input: unknown):
    | { readonly ok: true; readonly tenant: string; readonly project: string }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    if (!isPlainObject(input) || !hasOnlyFields(input, PRESET_COMPOSITION_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_COMPOSITION_INVALID', subject: 'composition' }
    }
    if (!isKebab(input.tenant)) {
        return { ok: false, failureCode: 'PRESET_COMPOSITION_TENANT_INVALID', subject: 'composition.tenant' }
    }
    if (typeof input.project !== 'string' || !isRelativePath(input.project)) {
        return { ok: false, failureCode: 'PRESET_COMPOSITION_PROJECT_INVALID', subject: 'composition.project' }
    }
    const expectedRoot = `${PRESET_NATIVE_PROJECT_ROOT}/${input.tenant}/`
    if (!input.project.startsWith(expectedRoot)) {
        return { ok: false, failureCode: 'PRESET_COMPOSITION_PROJECT_SCOPE_INVALID', subject: 'composition.project' }
    }
    const segments = pathSegments(input.project)
    if (segments.length < 4 || segments.some((segment) => segment.length === 0 || !KEBAB_CASE_PATTERN.test(segment))) {
        return { ok: false, failureCode: 'PRESET_COMPOSITION_PROJECT_INVALID', subject: 'composition.project' }
    }
    return { ok: true, tenant: input.tenant, project: input.project }
}

/** Secoes F.3 e F.4 declaram a cena por ID: a lista de cenas precisa conter o ID. */
function sceneIdsOf(scenes: readonly PresetScene[]): Set<string> {
    return new Set(scenes.map((scene) => scene.id))
}

/** Estrutura basica de uma cena; as regras cruzadas rodam depois, com a lista completa. */
function parseScene(rawScene: unknown, index: number):
    | { readonly ok: true; readonly scene: PresetScene }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    const subject = `scenes[${index}]`
    if (!isPlainObject(rawScene) || !hasOnlyFields(rawScene, PRESET_SCENE_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_SCENE_INVALID', subject }
    }
    if (!isKebab(rawScene.id)) {
        return { ok: false, failureCode: 'PRESET_SCENE_ID_INVALID', subject: `${subject}.id` }
    }
    if (!isBoundedText(rawScene.name, 2, PRESET_LIMITS.label.maxLength)) {
        return { ok: false, failureCode: 'PRESET_SCENE_NAME_INVALID', subject: `${subject}.name` }
    }
    if (typeof rawScene.narrativeFunction !== 'string' || !(PRESET_NARRATIVE_FUNCTIONS as readonly string[]).includes(rawScene.narrativeFunction)) {
        return { ok: false, failureCode: 'PRESET_SCENE_FUNCTION_INVALID', subject: `${subject}.narrativeFunction` }
    }
    if (!isSafeInteger(rawScene.durationMs) || !inRange(rawScene.durationMs, PRESET_LIMITS.sceneDurationMs)) {
        return { ok: false, failureCode: 'PRESET_SCENE_DURATION_INVALID', subject: `${subject}.durationMs` }
    }
    return {
        ok: true,
        scene: {
            id: rawScene.id,
            name: rawScene.name,
            narrativeFunction: rawScene.narrativeFunction as PresetNarrativeFunction,
            durationMs: rawScene.durationMs,
        },
    }
}

/** Uma opcao de `enum` na forma exata do motor: `{value, label}`. */
function parseOption(rawOption: unknown, parameterId: string):
    | { readonly ok: true; readonly option: PresetOption }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    const subject = `parameters.${parameterId}.options`
    if (!isPlainObject(rawOption) || !hasOnlyFields(rawOption, PRESET_OPTION_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_OPTIONS_INVALID', subject }
    }
    if (typeof rawOption.value !== 'string' || rawOption.value.length === 0 || rawOption.value !== rawOption.value.trim()) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_OPTIONS_INVALID', subject }
    }
    if (!isBoundedText(rawOption.label, 1, PRESET_LIMITS.label.maxLength)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_OPTIONS_INVALID', subject }
    }
    return { ok: true, option: { value: rawOption.value, label: rawOption.label } }
}

/** Default coerente com o tipo declarado; tipo errado e erro, nunca ajuste implicito. */
function defaultMatchesType(value: unknown, type: PresetParameterType): boolean {
    if (type === 'string') return typeof value === 'string' && value.length > 0
    if (type === 'number') return isFiniteNumber(value)
    if (type === 'boolean') return typeof value === 'boolean'
    if (type === 'enum') return typeof value === 'string' && value.length > 0
    return false
}

/** Valor de `string` dentro do limite efetivo do campo (contrato ou default). */
function stringWithinLimits(value: string, maxLength: number | undefined): boolean {
    const max = maxLength ?? PRESET_LIMITS.textValue.maxLength
    return value.length >= PRESET_LIMITS.textValue.minLength && value.length <= max
}

/** Valor de `number` dentro das bordas declaradas (inclusive). */
function numberWithinLimits(value: number, min: number | undefined, max: number | undefined): boolean {
    if (min !== undefined && value < min) return false
    if (max !== undefined && value > max) return false
    return true
}

/** F.3: um campo configuravel, com limites, padrao, mensagem, cena e edicao. */
function parseParameter(rawParameter: unknown, index: number, profileIds: readonly string[]):
    | { readonly ok: true; readonly parameter: PresetParameter }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    const subject = `parameters[${index}]`
    if (!isPlainObject(rawParameter)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_INVALID', subject }
    }
    const unknownParameter = hasOnlyKnownFields(rawParameter, PRESET_PARAMETER_FIELDS)
    if (unknownParameter !== null) {
        return { ok: false, failureCode: 'PRESET_UNKNOWN_FIELD', subject: `${subject}.${unknownParameter}` }
    }
    if (!hasRequiredFields(rawParameter, PRESET_PARAMETER_REQUIRED_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_INVALID', subject }
    }
    if (!isKebab(rawParameter.id)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_ID_INVALID', subject: `${subject}.id` }
    }
    const parameterId = rawParameter.id

    if (rawParameter.type === 'color' || (PRESET_FORBIDDEN_PARAMETER_TYPES as readonly string[]).includes(String(rawParameter.type))) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_TYPE_FORBIDDEN_V1', subject: `${subject}.type` }
    }
    if (typeof rawParameter.type !== 'string' || !(PRESET_PARAMETER_TYPES as readonly string[]).includes(rawParameter.type)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_TYPE_UNSUPPORTED', subject: `${subject}.type` }
    }
    const type = rawParameter.type as PresetParameterType

    if (typeof rawParameter.required !== 'boolean' || typeof rawParameter.editable !== 'boolean') {
        return { ok: false, failureCode: 'PRESET_PARAMETER_INVALID', subject }
    }
    if (rawParameter.required === true && rawParameter.editable === false) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_LOCK_CONFLICT', subject }
    }
    if (rawParameter.editable === false && rawParameter.default === undefined) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_LOCK_CONFLICT', subject: `${subject}.default` }
    }

    if (!isBoundedText(rawParameter.label, PRESET_LIMITS.label.minLength, PRESET_LIMITS.label.maxLength)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_LABEL_INVALID', subject: `${subject}.label` }
    }
    if (!isBoundedText(rawParameter.errorMessage, PRESET_LIMITS.errorMessage.minLength, PRESET_LIMITS.errorMessage.maxLength)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_MESSAGE_INVALID', subject: `${subject}.errorMessage` }
    }
    if (!isKebab(rawParameter.scene)) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_SCENE_UNKNOWN', subject: `${subject}.scene` }
    }

    const parameter: Mutable<PresetParameter> = {
        id: parameterId,
        label: rawParameter.label,
        type,
        required: rawParameter.required,
        editable: rawParameter.editable,
        errorMessage: rawParameter.errorMessage,
        scene: rawParameter.scene,
    }

    if (type === 'enum') {
        if (!Array.isArray(rawParameter.options) || rawParameter.options.length < PRESET_LIMITS.options.min || rawParameter.options.length > PRESET_LIMITS.options.max) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_OPTIONS_INVALID', subject: `${subject}.options` }
        }
        const options: PresetOption[] = []
        for (const rawOption of rawParameter.options) {
            const parsed = parseOption(rawOption, parameterId)
            if (!parsed.ok) return { ok: false, failureCode: parsed.failureCode, subject: parsed.subject }
            options.push(parsed.option)
        }
        if (new Set(options.map((option) => option.value)).size !== options.length) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_OPTION_DUPLICATE', subject: `${subject}.options` }
        }
        parameter.options = options
        if (rawParameter.maxLength !== undefined || rawParameter.min !== undefined || rawParameter.max !== undefined) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE', subject }
        }
    } else if (rawParameter.options !== undefined) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE', subject: `${subject}.options` }
    }

    if (type === 'string') {
        if (rawParameter.maxLength !== undefined) {
            if (!isSafeInteger(rawParameter.maxLength) || !inRange(rawParameter.maxLength, PRESET_LIMITS.maxLength)) {
                return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.maxLength` }
            }
            parameter.maxLength = rawParameter.maxLength
        }
        if (rawParameter.min !== undefined || rawParameter.max !== undefined) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE', subject }
        }
    } else if (rawParameter.maxLength !== undefined) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE', subject: `${subject}.maxLength` }
    }

    if (type === 'number') {
        if (rawParameter.min !== undefined && !isFiniteNumber(rawParameter.min)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.min` }
        }
        if (rawParameter.max !== undefined && !isFiniteNumber(rawParameter.max)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.max` }
        }
        if (rawParameter.min !== undefined && rawParameter.max !== undefined && rawParameter.min > rawParameter.max) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.min` }
        }
        if (rawParameter.min !== undefined) parameter.min = rawParameter.min
        if (rawParameter.max !== undefined) parameter.max = rawParameter.max
    } else if (rawParameter.min !== undefined || rawParameter.max !== undefined) {
        return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_NOT_APPLICABLE', subject }
    }

    if (rawParameter.default !== undefined) {
        if (!defaultMatchesType(rawParameter.default, type)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_DEFAULT_TYPE_MISMATCH', subject: `${subject}.default` }
        }
        if (type === 'string' && !stringWithinLimits(rawParameter.default as string, rawParameter.maxLength)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_DEFAULT_INVALID', subject: `${subject}.default` }
        }
        if (type === 'number' && !numberWithinLimits(rawParameter.default as number, rawParameter.min, rawParameter.max)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_DEFAULT_INVALID', subject: `${subject}.default` }
        }
        if (type === 'enum' && !((parameter.options ?? []) as PresetOption[]).some((option) => option.value === rawParameter.default)) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_DEFAULT_NOT_IN_OPTIONS', subject: `${subject}.default` }
        }
        parameter.default = rawParameter.default as PresetValue
    }

    if (rawParameter.showForProfileIds !== undefined) {
        if (!Array.isArray(rawParameter.showForProfileIds) || rawParameter.showForProfileIds.length === 0) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.showForProfileIds` }
        }
        for (const rawProfileId of rawParameter.showForProfileIds) {
            if (typeof rawProfileId !== 'string' || !profileIds.includes(rawProfileId)) {
                return { ok: false, failureCode: 'PRESET_PARAMETER_PROFILE_UNKNOWN', subject: `${subject}.showForProfileIds` }
            }
        }
        if (new Set(rawParameter.showForProfileIds).size !== rawParameter.showForProfileIds.length) {
            return { ok: false, failureCode: 'PRESET_PARAMETER_CONSTRAINT_INVALID', subject: `${subject}.showForProfileIds` }
        }
        parameter.showForProfileIds = [...rawParameter.showForProfileIds].sort()
    }

    return { ok: true, parameter }
}

/** F.4: um slot de midia, com tipos, proporcao, proveniencia, recorte e ausencia. */
function parseMediaSlot(rawSlot: unknown, index: number):
    | { readonly ok: true; readonly slot: PresetMediaSlot }
    | { readonly ok: false; readonly failureCode: PresetDefinitionFailureCode; readonly subject: string | null } {
    const subject = `mediaSlots[${index}]`
    if (!isPlainObject(rawSlot)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_INVALID', subject }
    }
    const unknownSlot = hasOnlyKnownFields(rawSlot, PRESET_MEDIA_SLOT_FIELDS)
    if (unknownSlot !== null) {
        return { ok: false, failureCode: 'PRESET_UNKNOWN_FIELD', subject: `${subject}.${unknownSlot}` }
    }
    if (!hasRequiredFields(rawSlot, PRESET_MEDIA_SLOT_REQUIRED_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_INVALID', subject }
    }
    if (!isKebab(rawSlot.id)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ID_INVALID', subject: `${subject}.id` }
    }
    const slotId = rawSlot.id
    if (!isKebab(rawSlot.scene)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_SCENE_UNKNOWN', subject: `${subject}.scene` }
    }
    if (!isBoundedText(rawSlot.purpose, PRESET_LIMITS.purpose.minLength, PRESET_LIMITS.purpose.maxLength)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_PURPOSE_INVALID', subject: `${subject}.purpose` }
    }

    if (!Array.isArray(rawSlot.acceptedTypes) || rawSlot.acceptedTypes.length === 0) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_TYPE_INVALID', subject: `${subject}.acceptedTypes` }
    }
    const acceptedTypes: PresetMediaType[] = []
    for (const rawType of rawSlot.acceptedTypes) {
        if (typeof rawType !== 'string' || !(PRESET_MEDIA_TYPES as readonly string[]).includes(rawType)) {
            return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_TYPE_INVALID', subject: `${subject}.acceptedTypes` }
        }
        acceptedTypes.push(rawType as PresetMediaType)
    }
    if (new Set(acceptedTypes).size !== acceptedTypes.length) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_TYPE_INVALID', subject: `${subject}.acceptedTypes` }
    }
    if (acceptedTypes.join('\n') !== [...acceptedTypes].sort().join('\n')) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_TYPE_INVALID', subject: `${subject}.acceptedTypes` }
    }

    if (!isPlainObject(rawSlot.recommended) || !hasOnlyFields(rawSlot.recommended, PRESET_RECOMMENDED_FIELDS)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_DIMENSIONS_INVALID', subject: `${subject}.recommended` }
    }
    const { width, height } = rawSlot.recommended
    if (!isSafeInteger(width) || !isSafeInteger(height) || !inRange(width, PRESET_LIMITS.mediaDimension) || !inRange(height, PRESET_LIMITS.mediaDimension)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_DIMENSIONS_INVALID', subject: `${subject}.recommended` }
    }

    if (typeof rawSlot.aspectRatio !== 'string' || !ASPECT_RATIO_PATTERN.test(rawSlot.aspectRatio)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ASPECT_RATIO_INVALID', subject: `${subject}.aspectRatio` }
    }
    if (rawSlot.aspectRatio !== reduceRatio(width, height)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH', subject: `${subject}.aspectRatio` }
    }

    if (!Array.isArray(rawSlot.allowedOrigins) || rawSlot.allowedOrigins.length < PRESET_LIMITS.origins.min || rawSlot.allowedOrigins.length > PRESET_LIMITS.origins.max) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ORIGINS_INVALID', subject: `${subject}.allowedOrigins` }
    }
    const allowedOrigins: string[] = []
    for (const rawOrigin of rawSlot.allowedOrigins) {
        if (!isKebab(rawOrigin)) {
            return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ORIGINS_INVALID', subject: `${subject}.allowedOrigins` }
        }
        allowedOrigins.push(rawOrigin)
    }
    if (new Set(allowedOrigins).size !== allowedOrigins.length) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ORIGINS_INVALID', subject: `${subject}.allowedOrigins` }
    }
    if (allowedOrigins.join('\n') !== sortedUnique(allowedOrigins).join('\n')) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ORIGINS_INVALID', subject: `${subject}.allowedOrigins` }
    }

    if (typeof rawSlot.crop !== 'string' || !(PRESET_CROP_STRATEGIES as readonly string[]).includes(rawSlot.crop)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_CROP_INVALID', subject: `${subject}.crop` }
    }
    if (typeof rawSlot.onMissing !== 'string' || !(PRESET_ON_MISSING as readonly string[]).includes(rawSlot.onMissing)) {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_ON_MISSING_INVALID', subject: `${subject}.onMissing` }
    }
    if (typeof rawSlot.required !== 'boolean') {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_INVALID', subject }
    }
    if (rawSlot.required === true && rawSlot.onMissing !== 'block') {
        return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_REQUIRED_CONFLICT', subject: `${subject}.onMissing` }
    }

    const slot: Mutable<PresetMediaSlot> = {
        id: slotId,
        scene: rawSlot.scene,
        purpose: rawSlot.purpose,
        acceptedTypes,
        recommended: { width, height },
        aspectRatio: rawSlot.aspectRatio,
        allowedOrigins,
        crop: rawSlot.crop as PresetCropStrategy,
        onMissing: rawSlot.onMissing as PresetOnMissing,
        required: rawSlot.required,
    }

    if (rawSlot.durationMs !== undefined) {
        if (!acceptedTypes.includes('video')) {
            return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_DURATION_NOT_APPLICABLE', subject: `${subject}.durationMs` }
        }
        if (!isPlainObject(rawSlot.durationMs) || !hasOnlyFields(rawSlot.durationMs, PRESET_SLOT_DURATION_FIELDS)) {
            return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_DURATION_INVALID', subject: `${subject}.durationMs` }
        }
        const dMin = rawSlot.durationMs.minMs
        const dMax = rawSlot.durationMs.maxMs
        if (!isSafeInteger(dMin) || !isSafeInteger(dMax) || !inRange(dMin, PRESET_LIMITS.sceneDurationMs) || !inRange(dMax, PRESET_LIMITS.totalDurationMs) || dMin > dMax) {
            return { ok: false, failureCode: 'PRESET_MEDIA_SLOT_DURATION_INVALID', subject: `${subject}.durationMs` }
        }
        slot.durationMs = { minMs: dMin, maxMs: dMax }
    }

    return { ok: true, slot }
}

/** F.1 a F.5: validacao completa de uma definicao de preset. */
export function validatePresetDefinition(input: unknown): PresetDefinitionValidationResult {
    if (!isPlainObject(input)) {
        return failDefinition('PRESET_INVALID', null)
    }
    if (!hasOnlyFields(input, PRESET_DEFINITION_TOP_LEVEL_FIELDS)) {
        const unknown = Object.keys(input).find((key) => !(PRESET_DEFINITION_TOP_LEVEL_FIELDS as readonly string[]).includes(key))
        return failDefinition('PRESET_UNKNOWN_FIELD', unknown ?? null)
    }
    if (input.schemaVersion !== PRESET_SCHEMA_VERSION) {
        return failDefinition('PRESET_SCHEMA_VERSION_UNSUPPORTED', 'schemaVersion')
    }
    if (typeof input.id !== 'string' || !PRESET_ID_PATTERN.test(input.id)) {
        return failDefinition('PRESET_ID_INVALID', typeof input.id === 'string' ? input.id : null)
    }
    if (!isVersion(input.version)) {
        return failDefinition('PRESET_VERSION_INVALID', 'version')
    }
    if (!isBoundedText(input.name, PRESET_LIMITS.name.minLength, PRESET_LIMITS.name.maxLength)) {
        return failDefinition('PRESET_NAME_INVALID', 'name')
    }
    if (!isKebab(input.category)) {
        return failDefinition('PRESET_CATEGORY_INVALID', 'category')
    }
    if (!isBoundedText(input.description, PRESET_LIMITS.description.minLength, PRESET_LIMITS.description.maxLength)) {
        return failDefinition('PRESET_DESCRIPTION_INVALID', 'description')
    }
    if (typeof input.status !== 'string' || !(PRESET_STATUSES as readonly string[]).includes(input.status)) {
        return failDefinition('PRESET_STATUS_INVALID', 'status')
    }

    const compatibility = validateCompatibility(input.compatibility)
    if (!compatibility.ok) {
        return failDefinition(compatibility.failureCode, compatibility.subject)
    }

    const composition = validateCompositionBinding(input.composition)
    if (!composition.ok) {
        return failDefinition(composition.failureCode, composition.subject)
    }

    if (!Array.isArray(input.scenes)) {
        return failDefinition('PRESET_SCENES_INVALID', 'scenes')
    }
    if (input.scenes.length < PRESET_LIMITS.scenes.min || input.scenes.length > PRESET_LIMITS.scenes.max) {
        return failDefinition('PRESET_SCENE_COUNT_INVALID', 'scenes')
    }
    const scenes: PresetScene[] = []
    for (let index = 0; index < input.scenes.length; index += 1) {
        const parsed = parseScene(input.scenes[index], index)
        if (!parsed.ok) return failDefinition(parsed.failureCode, parsed.subject)
        scenes.push(parsed.scene)
    }
    if (!hasUniqueKebabIds(scenes)) {
        return failDefinition('PRESET_SCENE_ID_DUPLICATE', 'scenes')
    }
    const declaredScenes = sceneIdsOf(scenes)
    const totalSceneMs = scenes.reduce((sum, scene) => sum + scene.durationMs, 0)
    const { minMs, maxMs } = compatibility.compatibility.duration
    if (totalSceneMs < minMs || totalSceneMs > maxMs) {
        return failDefinition('PRESET_TOTAL_DURATION_INVALID', 'scenes')
    }

    if (!Array.isArray(input.parameters)) {
        return failDefinition('PRESET_PARAMETERS_INVALID', 'parameters')
    }
    if (input.parameters.length < PRESET_LIMITS.parameters.min || input.parameters.length > PRESET_LIMITS.parameters.max) {
        return failDefinition('PRESET_PARAMETER_COUNT_INVALID', 'parameters')
    }
    const parameters: PresetParameter[] = []
    for (let index = 0; index < input.parameters.length; index += 1) {
        const parsed = parseParameter(input.parameters[index], index, compatibility.profileIds)
        if (!parsed.ok) return failDefinition(parsed.failureCode, parsed.subject)
        parameters.push(parsed.parameter)
    }
    if (!hasUniqueKebabIds(parameters)) {
        return failDefinition('PRESET_PARAMETER_ID_DUPLICATE', 'parameters')
    }
    for (const parameter of parameters) {
        if (!declaredScenes.has(parameter.scene)) {
            return failDefinition('PRESET_PARAMETER_SCENE_UNKNOWN', `parameters.${parameter.id}.scene`)
        }
    }

    if (!Array.isArray(input.mediaSlots)) {
        return failDefinition('PRESET_MEDIA_SLOTS_INVALID', 'mediaSlots')
    }
    if (input.mediaSlots.length > PRESET_LIMITS.mediaSlots.max) {
        return failDefinition('PRESET_MEDIA_SLOTS_INVALID', 'mediaSlots')
    }
    const mediaSlots: PresetMediaSlot[] = []
    for (let index = 0; index < input.mediaSlots.length; index += 1) {
        const parsed = parseMediaSlot(input.mediaSlots[index], index)
        if (!parsed.ok) return failDefinition(parsed.failureCode, parsed.subject)
        mediaSlots.push(parsed.slot)
    }
    if (!hasUniqueKebabIds(mediaSlots)) {
        return failDefinition('PRESET_MEDIA_SLOT_ID_DUPLICATE', 'mediaSlots')
    }
    for (const slot of mediaSlots) {
        if (!declaredScenes.has(slot.scene)) {
            return failDefinition('PRESET_MEDIA_SLOT_SCENE_UNKNOWN', `mediaSlots.${slot.id}.scene`)
        }
    }

    const unverified: PresetUnverifiedCode[] = [
        'NATIVE_PROJECT_HASH_NOT_CHECKED',
        'VARIABLES_NOT_DECLARED_IN_COMPOSITION',
    ]
    if (!(PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS as readonly string[]).includes(composition.tenant)) {
        unverified.push('TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED')
    }

    const preset: PresetDefinition = {
        schemaVersion: PRESET_SCHEMA_VERSION,
        id: input.id,
        version: input.version,
        name: input.name,
        category: input.category,
        description: input.description,
        status: input.status as PresetStatus,
        compatibility: compatibility.compatibility,
        composition: { tenant: composition.tenant, project: composition.project },
        scenes,
        parameters,
        mediaSlots,
    }

    return {
        ok: true,
        preset,
        unverified,
        pendingRuleIds: compatibility.pendingRuleIds,
        durationCeilingMs: compatibility.durationCeilingMs,
        durationCeilingRuleIds: compatibility.durationCeilingRuleIds,
    }
}

/** Extencao final do caminho, em minusculas, com ponto. */
function extensionOf(value: string): string {
    const segments = value.split(/[\\/]/)
    const file = segments[segments.length - 1] ?? ''
    const dot = file.lastIndexOf('.')
    return dot > 0 ? file.slice(dot).toLowerCase() : ''
}

/** F.5: a instancia e validada **contra** a definicao pinada. */
export function validatePresetInstance(definition: PresetDefinition, input: unknown): PresetInstanceValidationResult {
    if (!isPlainObject(input)) {
        return failInstance('PRESET_INSTANCE_INVALID', null)
    }
    if (!hasOnlyFields(input, PRESET_INSTANCE_TOP_LEVEL_FIELDS)) {
        const unknown = Object.keys(input).find((key) => !(PRESET_INSTANCE_TOP_LEVEL_FIELDS as readonly string[]).includes(key))
        return failInstance('PRESET_INSTANCE_UNKNOWN_FIELD', unknown ?? null)
    }
    if (input.schemaVersion !== PRESET_SCHEMA_VERSION) {
        return failInstance('PRESET_INSTANCE_SCHEMA_VERSION_UNSUPPORTED', 'schemaVersion')
    }
    if (!isKebab(input.id)) {
        return failInstance('PRESET_INSTANCE_ID_INVALID', typeof input.id === 'string' ? input.id : null)
    }
    if (!isKebab(input.campaignId)) {
        return failInstance('PRESET_INSTANCE_CAMPAIGN_ID_INVALID', 'campaignId')
    }
    if (typeof input.presetId !== 'string' || input.presetId !== definition.id) {
        return failInstance('PRESET_INSTANCE_PRESET_ID_INVALID', 'presetId')
    }
    if (typeof input.presetVersion !== 'string' || input.presetVersion !== definition.version) {
        return failInstance('PRESET_INSTANCE_VERSION_MISMATCH', 'presetVersion')
    }
    if (input.tenant !== definition.composition.tenant) {
        return failInstance('PRESET_INSTANCE_TENANT_MISMATCH', 'tenant')
    }

    const declaredProfileIds = definition.compatibility.outputProfiles.map((ref) => ref.profileId)
    if (!Array.isArray(input.profileIds) || input.profileIds.length === 0) {
        return failInstance('PRESET_INSTANCE_PROFILES_INVALID', 'profileIds')
    }
    for (const rawProfileId of input.profileIds) {
        if (!isKebab(rawProfileId)) {
            return failInstance('PRESET_INSTANCE_PROFILES_INVALID', 'profileIds')
        }
        if (!declaredProfileIds.includes(rawProfileId)) {
            return failInstance('PRESET_INSTANCE_PROFILE_NOT_DECLARED', rawProfileId)
        }
    }
    if (new Set(input.profileIds).size !== input.profileIds.length) {
        return failInstance('PRESET_INSTANCE_PROFILES_INVALID', 'profileIds')
    }
    const profileIds: string[] = [...input.profileIds].sort()

    const parametersById = new Map(definition.parameters.map((parameter) => [parameter.id, parameter]))
    if (!isPlainObject(input.values)) {
        return failInstance('PRESET_INSTANCE_VALUES_INVALID', 'values')
    }
    const values: Record<string, PresetValue> = {}
    for (const [key, rawValue] of Object.entries(input.values)) {
        const parameter = parametersById.get(key)
        if (parameter === undefined) {
            return failInstance('PRESET_INSTANCE_VALUE_UNKNOWN_PARAMETER', key)
        }
        if (parameter.type === 'string') {
            if (typeof rawValue !== 'string' || rawValue.length === 0 || rawValue !== rawValue.trim()) {
                return failInstance('PRESET_INSTANCE_VALUE_TYPE_MISMATCH', key)
            }
            if (!stringWithinLimits(rawValue, parameter.maxLength)) {
                return failInstance('PRESET_INSTANCE_VALUE_TOO_LONG', key)
            }
        } else if (parameter.type === 'number') {
            if (!isFiniteNumber(rawValue)) {
                return failInstance('PRESET_INSTANCE_VALUE_TYPE_MISMATCH', key)
            }
            if (!numberWithinLimits(rawValue, parameter.min, parameter.max)) {
                return failInstance('PRESET_INSTANCE_VALUE_OUT_OF_RANGE', key)
            }
        } else if (parameter.type === 'boolean') {
            if (typeof rawValue !== 'boolean') {
                return failInstance('PRESET_INSTANCE_VALUE_TYPE_MISMATCH', key)
            }
        } else {
            if (typeof rawValue !== 'string') {
                return failInstance('PRESET_INSTANCE_VALUE_TYPE_MISMATCH', key)
            }
            const options = parameter.options
            if (options === undefined) {
                return failInstance('PRESET_INSTANCE_VALUES_INVALID', key)
            }
            if (!options.some((option) => option.value === rawValue)) {
                return failInstance('PRESET_INSTANCE_VALUE_NOT_IN_OPTIONS', key)
            }
        }
        if (parameter.editable === false) {
            if (parameter.default !== rawValue) {
                return failInstance('PRESET_INSTANCE_LOCKED_PARAMETER_OVERRIDDEN', key)
            }
            continue
        }
        values[key] = rawValue as PresetValue
    }
    for (const parameter of definition.parameters) {
        if (parameter.required === true && values[parameter.id] === undefined) {
            return failInstance('PRESET_INSTANCE_REQUIRED_VALUE_MISSING', parameter.id)
        }
        if (parameter.editable === false && values[parameter.id] === undefined) {
            values[parameter.id] = parameter.default as PresetValue
        }
    }
    /** Ordem de declaracao nao e semantica: o contrato canonico sai em ordem lexica. */
    const orderedValues: Record<string, PresetValue> = {}
    for (const key of Object.keys(values).sort()) {
        orderedValues[key] = values[key] as PresetValue
    }

    const slotsById = new Map(definition.mediaSlots.map((slot) => [slot.id, slot]))
    if (!Array.isArray(input.media)) {
        return failInstance('PRESET_INSTANCE_MEDIA_INVALID', 'media')
    }
    const media: PresetInstanceMedia[] = []
    const seenSlots = new Set<string>()
    for (let index = 0; index < input.media.length; index += 1) {
        const rawMedia = input.media[index]
        const subject = `media[${index}]`
        if (!isPlainObject(rawMedia) || !hasOnlyFields(rawMedia, PRESET_INSTANCE_MEDIA_FIELDS)) {
            return failInstance('PRESET_INSTANCE_MEDIA_INVALID', subject)
        }
        if (!isKebab(rawMedia.slotId)) {
            return failInstance('PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN', `${subject}.slotId`)
        }
        const slot = slotsById.get(rawMedia.slotId)
        if (slot === undefined) {
            return failInstance('PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN', rawMedia.slotId)
        }
        if (seenSlots.has(rawMedia.slotId)) {
            return failInstance('PRESET_INSTANCE_MEDIA_SLOT_DUPLICATE', rawMedia.slotId)
        }
        seenSlots.add(rawMedia.slotId)

        if (typeof rawMedia.type !== 'string' || !(PRESET_MEDIA_TYPES as readonly string[]).includes(rawMedia.type)) {
            return failInstance('PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED', `${subject}.type`)
        }
        const type = rawMedia.type as PresetMediaType
        if (!slot.acceptedTypes.includes(type)) {
            return failInstance('PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED', `${subject}.type`)
        }
        if (!isStagingMediaPath(rawMedia.path)) {
            return failInstance('PRESET_INSTANCE_MEDIA_PATH_INVALID', `${subject}.path`)
        }
        const extension = extensionOf(rawMedia.path)
        if (!(PRESET_MEDIA_EXTENSIONS[type] as readonly string[]).includes(extension)) {
            return failInstance('PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH', `${subject}.path`)
        }
        if (!isKebab(rawMedia.origin)) {
            return failInstance('PRESET_INSTANCE_MEDIA_ORIGIN_INVALID', `${subject}.origin`)
        }
        if (!slot.allowedOrigins.includes(rawMedia.origin)) {
            return failInstance('PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED', `${subject}.origin`)
        }
        media.push({ slotId: rawMedia.slotId, type, path: rawMedia.path, origin: rawMedia.origin })
    }

    const fallbackSlotIds: string[] = []
    for (const slot of definition.mediaSlots) {
        if (seenSlots.has(slot.id)) continue
        if (slot.required === true) {
            return failInstance('PRESET_INSTANCE_MEDIA_SLOT_MISSING', slot.id)
        }
        fallbackSlotIds.push(slot.id)
    }

    const instance: PresetInstance = {
        schemaVersion: PRESET_SCHEMA_VERSION,
        id: input.id,
        campaignId: input.campaignId,
        presetId: definition.id,
        presetVersion: definition.version,
        tenant: definition.composition.tenant,
        profileIds,
        values: orderedValues,
        media,
    }

    return {
        ok: true,
        instance,
        fallbackSlotIds,
        unverified: ['MEDIA_FILE_NOT_CHECKED'],
    }
}

/**
 * Report da camada de presets para CLI, testes e automacao. Reaproveita o
 * `ValidationIssue` compartilhado do repositorio: nenhuma estrutura de relatorio
 * nova e criada aqui. Quando a definicao nao passa, a instancia nao e avaliada
 * (o contrato da instancia so existe contra a definicao pinada), e o relatorio
 * traz apenas o erro da definicao.
 */
export function reportPresetContract(definitionInput: unknown, instanceInput?: unknown): PresetValidationReport {
    const definition = validatePresetDefinition(definitionInput)
    const raw = isPlainObject(definitionInput) ? definitionInput : {}
    const errors: ValidationIssue[] = []
    const warnings: ValidationIssue[] = []

    const echo = {
        presetId: typeof raw.id === 'string' ? raw.id : null,
        presetVersion: typeof raw.version === 'string' ? raw.version : null,
        status: typeof raw.status === 'string' ? raw.status : null,
    }

    if (!definition.ok) {
        errors.push(issue(definition.failureCode, definition.subject ?? 'preset', `Definicao de preset recusada em ${definition.subject ?? 'preset'}.`))
        if (instanceInput !== undefined) {
            warnings.push(issue('PRESET_INSTANCE_NOT_CHECKED', 'instance', 'A instancia nao foi avaliada: a definicao pinada nao passou.'))
        }
        return {
            valid: false,
            errors,
            warnings,
            summary: presetInvalidSummary(errors.length),
            ...echo,
            profileIds: [],
            sceneCount: 0,
            parameterCount: 0,
            mediaSlotCount: 0,
            durationCeilingMs: null,
            durationCeilingRuleIds: [],
            pendingRuleIds: [],
            instanceId: null,
            valueCount: 0,
            fallbackSlotIds: [],
            unverified: [],
        }
    }

    const preset = definition.preset
    for (const code of definition.unverified) {
        warnings.push(issue(code, 'composition', `${code}: a camada de contrato nao toca disco nem HTML.`))
    }
    for (const ruleId of definition.pendingRuleIds) {
        warnings.push(issue('PRESET_PENDING_SOURCE_RULE', ruleId, `${ruleId}: pendencia de fonte oficial do perfil declarado.`))
    }

    let instanceId: string | null = null
    let valueCount = 0
    let fallbackSlotIds: readonly string[] = []
    const instanceUnverified: string[] = []
    if (instanceInput !== undefined) {
        const instance = validatePresetInstance(preset, instanceInput)
        if (!instance.ok) {
            errors.push(issue(instance.failureCode, instance.subject ?? 'instance', `Instancia de preset recusada em ${instance.subject ?? 'instance'}.`))
        } else {
            instanceId = instance.instance.id
            valueCount = Object.keys(instance.instance.values).length
            fallbackSlotIds = instance.fallbackSlotIds
            instanceUnverified.push(...instance.unverified)
        }
    }

    const unverified = sortedUnique([...definition.unverified, ...instanceUnverified])
    for (const code of instanceUnverified) {
        warnings.push(issue(code, 'media', `${code}: existencia de arquivo e render ficam fora desta camada.`))
    }

    return {
        valid: errors.length === 0,
        errors,
        warnings,
        summary: errors.length === 0 ? PRESET_VALID_SUMMARY : presetInvalidSummary(errors.length),
        presetId: preset.id,
        presetVersion: preset.version,
        status: preset.status,
        profileIds: sortedUnique(preset.compatibility.outputProfiles.map((ref) => ref.profileId)),
        sceneCount: preset.scenes.length,
        parameterCount: preset.parameters.length,
        mediaSlotCount: preset.mediaSlots.length,
        durationCeilingMs: definition.durationCeilingMs,
        durationCeilingRuleIds: definition.durationCeilingRuleIds,
        pendingRuleIds: definition.pendingRuleIds,
        instanceId,
        valueCount,
        fallbackSlotIds,
        unverified,
    }
}
