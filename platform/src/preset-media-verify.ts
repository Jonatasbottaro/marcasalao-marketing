/**
 * Verificacao fisica das midias da instancia (R4.2, Fase H — parametrizacao segura, H.3).
 *
 * O contrato de dados (`validate-preset.ts`) nao abre arquivo: o que ele nao prova sai
 * em `MEDIA_FILE_NOT_CHECKED` (R-E1 da Fase E). Esta camada fecha essa lacuna por cima
 * do mesmo documento validado:
 *
 *   - tipo real do arquivo por bytes de assinatura (magic bytes), nao pela extensao;
 *   - dimensao real das imagens decodificada do cabecalho, dentro dos limites do contrato;
 *   - tamanho dentro do teto por tipo (`PRESET_MEDIA_MAX_BYTES`);
 *   - integridade: arquivo inteiro legivel para imagem e cabecalho completo para video;
 *   - localizacao autorizada: arquivo fisico contido na raiz de staging da tentativa,
 *     sem path traversal, sem symlink e sem junction em nenhum componente do caminho
 *     (mesma semantica de `renderers/hyperframes/adapter/paths.mjs` e de
 *     `native-project.mjs`, que rejeita symlink no projeto nativo);
 *   - procedencia: `origin` conferido de novo contra `allowedOrigins` do slot.
 *
 * Dimensoes de video ficam fora desta camada: saida em `unverified`, nunca como sucesso
 * silencioso (o probe real de video e estagio do adaptador de render).
 */
import { existsSync, lstatSync, readFileSync, openSync, readSync, closeSync, realpathSync, type Stats } from 'node:fs'
import path from 'node:path'

import {
    PRESET_LIMITS,
    PRESET_MEDIA_EXTENSIONS,
    PRESET_MEDIA_MAX_BYTES,
    type PresetDefinition,
    type PresetInstance,
    type PresetMediaType,
} from './preset-contract.js'
import { isStagingMediaPath } from './validate-preset.js'

/** Codigo estavel de cada falha da verificacao fisica de midia. */
export type PresetMediaVerifyFailureCode =
    | 'PRESET_MEDIA_STAGING_ROOT_INVALID'
    | 'PRESET_MEDIA_PATH_INVALID'
    | 'PRESET_MEDIA_PATH_ESCAPE'
    | 'PRESET_MEDIA_FILE_MISSING'
    | 'PRESET_MEDIA_NOT_REGULAR_FILE'
    | 'PRESET_MEDIA_EXTENSION_MISMATCH'
    | 'PRESET_MEDIA_SUBTYPE_MISMATCH'
    | 'PRESET_MEDIA_TYPE_MISMATCH'
    | 'PRESET_MEDIA_TOO_LARGE'
    | 'PRESET_MEDIA_DIMENSIONS_UNREADABLE'
    | 'PRESET_MEDIA_DIMENSIONS_OUT_OF_RANGE'
    | 'PRESET_MEDIA_SLOT_TYPE_MISMATCH'
    | 'PRESET_MEDIA_ORIGIN_NOT_ALLOWED'

/** O que esta camada nao consegue provar sobre o arquivo. */
export type PresetMediaUnverifiedCode = 'MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED'

export type PresetMediaVerifyResult =
    | {
        readonly ok: true
        /** SlotIds cujo arquivo fisico foi verificado, em ordem da instancia. */
        readonly verified: readonly string[]
        readonly unverified: readonly PresetMediaUnverifiedCode[]
    }
    | {
        readonly ok: false
        readonly failureCode: PresetMediaVerifyFailureCode
        readonly subject: string | null
        readonly message: string
    }

export interface PresetMediaVerifyContext {
    /** Raiz autorizada (staging da tentativa): todo caminho de midia e relativo a ela. */
    readonly stagingRoot: string
    /** Substituto do teto por tipo, apenas para testes; producao usa o contrato. */
    readonly maxBytes?: Partial<Record<PresetMediaType, number>>
    /** Substituto da faixa de dimensoes, apenas para testes; producao usa o contrato. */
    readonly dimensionBounds?: { readonly min: number; readonly max: number }
}

function fail(failureCode: PresetMediaVerifyFailureCode, subject: string | null, message: string): PresetMediaVerifyResult {
    return { ok: false, failureCode, subject, message }
}

/** realpathSync nativo resolve symlink, junction e reparse point no Windows. */
function physicalPath(target: string): string {
    return typeof realpathSync.native === 'function' ? realpathSync.native(target) : realpathSync(target)
}

/**
 * Resolve o caminho fisico mesmo quando o destino ainda nao existe: desce ate o
 * ancestral existente mais proximo, resolve por realpath e reanexa os componentes
 * ausentes. Um ancestral com junction para fora da raiz reprova na contencao.
 */
function realTarget(target: string): string {
    let current = path.resolve(target)
    const missing: string[] = []
    while (!existsSync(current)) {
        const parent = path.dirname(current)
        if (parent === current) break
        missing.unshift(path.basename(current))
        current = parent
    }
    return path.resolve(physicalPath(current), ...missing)
}

/** Contencao por componentes de caminho, sem prefixo textual frouxo. */
function isContained(rootReal: string, targetReal: string): boolean {
    const relative = path.relative(rootReal, targetReal)
    return relative === '' || (relative !== '..' && !relative.startsWith('..' + path.sep) && !path.isAbsolute(relative))
}

function extensionOf(value: string): string {
    const base = value.slice(value.lastIndexOf('/') + 1)
    const dot = base.lastIndexOf('.')
    return dot <= 0 ? '' : base.slice(dot).toLowerCase()
}

const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a] as const
const WEBP_RIFF = 'RIFF'
const WEBP_FORMAT = 'WEBP'
const MP4_BOX_TYPE = 'ftyp'

/** Subtipo farejado ↔ extensões que o declaram; sem isto um JPEG nomeado `.png` passava (A-04). */
const PRESET_MEDIA_SUBTYPE_EXTENSIONS: Record<'png' | 'jpeg' | 'webp', readonly string[]> = {
    png: ['.png'],
    jpeg: ['.jpg', '.jpeg'],
    webp: ['.webp'],
}

function startsWithBytes(header: Buffer, signature: readonly number[]): boolean {
    if (header.length < signature.length) return false
    return signature.every((byte, index) => header[index] === byte)
}

/** Dimensoes de PNG: largura e altura big-endian no IHDR, sempre no mesmo deslocamento. */
function pngDimensions(header: Buffer): { width: number; height: number } | null {
    if (header.length < 24 || !startsWithBytes(header, PNG_SIGNATURE)) return null
    return { width: header.readUInt32BE(16), height: header.readUInt32BE(20) }
}

/** Dimensoes de JPEG: primeira marcacao SOF valida na sequencia de segmentos. */
function jpegDimensions(header: Buffer): { width: number; height: number } | null {
    if (header.length < 4 || header[0] !== 0xff || header[1] !== 0xd8 || header[2] !== 0xff) return null
    let offset = 2
    while (offset + 4 <= header.length) {
        if (header[offset] !== 0xff) {
            offset += 1
            continue
        }
        const marker = header[offset + 1]
        if (marker === undefined || marker === 0x00 || marker === 0xff || marker === 0xd8 || (marker >= 0xd0 && marker <= 0xd7)) {
            offset += 2
            continue
        }
        const length = header.readUInt16BE(offset + 2)
        if (length < 2) return null
        const isStartOfFrame = marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc
        if (isStartOfFrame) {
            if (offset + 9 > header.length) return null
            return { height: header.readUInt16BE(offset + 5), width: header.readUInt16BE(offset + 7) }
        }
        offset += 2 + length
    }
    return null
}

/** Dimensoes de WebP nos tres formatos de chunk (VP8, VP8L, VP8X). */
function webpDimensions(header: Buffer): { width: number; height: number } | null {
    if (header.length < 30) return null
    if (header.toString('latin1', 0, 4) !== WEBP_RIFF || header.toString('latin1', 8, 12) !== WEBP_FORMAT) return null
    const format = header.toString('latin1', 12, 16)
    if (format === 'VP8 ') {
        return { width: header.readUInt16LE(26) & 0x3fff, height: header.readUInt16LE(28) & 0x3fff }
    }
    if (format === 'VP8L') {
        const bits = header.readUInt32LE(21)
        return { width: (bits & 0x3fff) + 1, height: ((bits >> 14) & 0x3fff) + 1 }
    }
    if (format === 'VP8X') {
        const width = 1 + (header[24] as number) + (header[25] as number) * 256 + (header[26] as number) * 65_536
        const height = 1 + (header[27] as number) + (header[28] as number) * 256 + (header[29] as number) * 65_536
        return { width, height }
    }
    return null
}

const VIDEO_PROBE_BYTES = 64

/**
 * Le o que cada formato exige: imagem inteira (teto de bytes do contrato limita a
 * leitura) e video apenas o inicio, onde vive a caixa `ftyp`. A leitura completa
 * da imagem e a prova de integridade desta camada; hash canonicos sao trabalho da
 * Fase I, nao daqui.
 */
function readProbeBytes(absolutePath: string, type: PresetMediaType): Buffer {
    if (type !== 'video') return readFileSync(absolutePath)
    const handle = openSync(absolutePath, 'r')
    try {
        const buffer = Buffer.alloc(VIDEO_PROBE_BYTES)
        const bytes = readSync(handle, buffer, 0, VIDEO_PROBE_BYTES, 0)
        return buffer.subarray(0, bytes)
    } finally {
        closeSync(handle)
    }
}

function inspectImageDimensions(header: Buffer): { width: number; height: number } | null {
    return pngDimensions(header) ?? jpegDimensions(header) ?? webpDimensions(header)
}

/**
 * H.3: verifica fisicamente cada midia da instancia contra a raiz de staging.
 * A entrada e a instancia ja validada pelo contrato; as reconferencias lexicas
 * (caminho, extensao, origem, tipo) sao defesa em profundidade, nao substituto.
 */
export function verifyPresetMediaFiles(definition: PresetDefinition, instance: PresetInstance, context: PresetMediaVerifyContext): PresetMediaVerifyResult {
    const stagingResolved = path.resolve(context.stagingRoot)
    let stagingReal: string
    try {
        stagingReal = path.resolve(physicalPath(stagingResolved))
    } catch {
        return fail('PRESET_MEDIA_STAGING_ROOT_INVALID', context.stagingRoot, `Raiz de staging inexistente ou inacessivel: ${context.stagingRoot}.`)
    }
    let stagingStat: Stats
    try {
        stagingStat = lstatSync(stagingResolved)
    } catch {
        return fail('PRESET_MEDIA_STAGING_ROOT_INVALID', context.stagingRoot, `Raiz de staging inexistente ou inacessivel: ${context.stagingRoot}.`)
    }
    if (!stagingStat.isDirectory()) {
        return fail('PRESET_MEDIA_STAGING_ROOT_INVALID', context.stagingRoot, `Raiz de staging precisa ser diretorio: ${context.stagingRoot}.`)
    }

    const slotsById = new Map(definition.mediaSlots.map((slot) => [slot.id, slot]))
    const verified: string[] = []
    const unverified: PresetMediaUnverifiedCode[] = []
    const dimensionBounds = context.dimensionBounds ?? PRESET_LIMITS.mediaDimension

    for (const entry of instance.media) {
        const slot = slotsById.get(entry.slotId)
        if (slot === undefined || !slot.acceptedTypes.includes(entry.type)) {
            return fail('PRESET_MEDIA_SLOT_TYPE_MISMATCH', entry.slotId, `Tipo ${entry.type} nao aceito pelo slot ${entry.slotId}.`)
        }
        if (!slot.allowedOrigins.includes(entry.origin)) {
            return fail('PRESET_MEDIA_ORIGIN_NOT_ALLOWED', entry.slotId, `Origem "${entry.origin}" fora das origens autorizadas do slot ${entry.slotId}.`)
        }
        if (!isStagingMediaPath(entry.path)) {
            return fail('PRESET_MEDIA_PATH_INVALID', entry.slotId, `Caminho de midia fora da forma relativa autorizada: ${entry.path}.`)
        }

        const lexicalTarget = path.resolve(stagingResolved, ...entry.path.split('/'))
        const physicalTarget = realTarget(lexicalTarget)
        if (!isContained(stagingReal, physicalTarget)) {
            return fail('PRESET_MEDIA_PATH_ESCAPE', entry.slotId, `Midia de ${entry.slotId} escapa da raiz de staging: ${entry.path}.`)
        }
        let current = stagingResolved
        const relativeComponents = path.relative(stagingResolved, lexicalTarget).split(path.sep)
        for (const component of relativeComponents) {
            current = path.resolve(current, component)
            let componentStat: Stats
            try {
                componentStat = lstatSync(current)
            } catch {
                return fail('PRESET_MEDIA_FILE_MISSING', entry.slotId, `Arquivo da midia ${entry.slotId} nao existe: ${entry.path}.`)
            }
            if (componentStat.isSymbolicLink()) {
                return fail('PRESET_MEDIA_PATH_ESCAPE', entry.slotId, `Midia de ${entry.slotId} atravessa symlink ou junction: ${entry.path}.`)
            }
        }
        const targetStat = lstatSync(lexicalTarget)
        if (!targetStat.isFile()) {
            return fail('PRESET_MEDIA_NOT_REGULAR_FILE', entry.slotId, `Midia de ${entry.slotId} nao e arquivo regular: ${entry.path}.`)
        }

        const extension = extensionOf(entry.path)
        if (!(PRESET_MEDIA_EXTENSIONS[entry.type] as readonly string[]).includes(extension)) {
            return fail('PRESET_MEDIA_EXTENSION_MISMATCH', entry.slotId, `Extensao "${extension}" nao e aceita para ${entry.type} no slot ${entry.slotId}.`)
        }

        const byteCeiling = context.maxBytes?.[entry.type] ?? PRESET_MEDIA_MAX_BYTES[entry.type]
        if (targetStat.size > byteCeiling) {
            return fail('PRESET_MEDIA_TOO_LARGE', entry.slotId, `Arquivo da midia ${entry.slotId} tem ${targetStat.size} bytes; teto para ${entry.type} e ${byteCeiling}.`)
        }

        const header: Buffer = readProbeBytes(physicalTarget, entry.type)
        if (entry.type === 'image') {
            const realType = startsWithBytes(header, PNG_SIGNATURE)
                ? 'png'
                : header[0] === 0xff && header[1] === 0xd8 && header[2] === 0xff
                    ? 'jpeg'
                    : header.toString('latin1', 0, 4) === WEBP_RIFF && header.toString('latin1', 8, 12) === WEBP_FORMAT
                        ? 'webp'
                        : null
            if (realType === null) {
                return fail('PRESET_MEDIA_TYPE_MISMATCH', entry.slotId, `Bytes de ${entry.path} nao sao de imagem PNG, JPEG ou WebP: tipo real diverge da extensao.`)
            }
            if (!PRESET_MEDIA_SUBTYPE_EXTENSIONS[realType].includes(extension)) {
                return fail('PRESET_MEDIA_SUBTYPE_MISMATCH', entry.slotId, `Bytes de ${entry.path} sao ${realType}; a extensao "${extension}" nao declara esse subtipo.`)
            }
            const dimensions = inspectImageDimensions(header)
            if (dimensions === null || !Number.isFinite(dimensions.width) || !Number.isFinite(dimensions.height) || dimensions.width <= 0 || dimensions.height <= 0) {
                return fail('PRESET_MEDIA_DIMENSIONS_UNREADABLE', entry.slotId, `Dimensoes de ${entry.path} (${realType}) nao puderam ser lidas do cabecalho.`)
            }
            if (dimensions.width < dimensionBounds.min || dimensions.height < dimensionBounds.min || dimensions.width > dimensionBounds.max || dimensions.height > dimensionBounds.max) {
                return fail('PRESET_MEDIA_DIMENSIONS_OUT_OF_RANGE', entry.slotId, `Dimensoes ${dimensions.width}x${dimensions.height} de ${entry.path} estao fora da faixa ${dimensionBounds.min}..${dimensionBounds.max} px.`)
            }
        } else if (header.toString('latin1', 4, 8) !== MP4_BOX_TYPE) {
            return fail('PRESET_MEDIA_TYPE_MISMATCH', entry.slotId, `Bytes de ${entry.path} nao comecam com a caixa ftyp: tipo real diverge de ${entry.type}.`)
        } else {
            unverified.push('MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED')
        }

        verified.push(entry.slotId)
    }

    return { ok: true, verified, unverified: [...new Set(unverified)] }
}
