/**
 * Verificacao fisica das midias da instancia (R4.2, Fase H — H.3).
 *
 * O que e conferido aqui, com arquivos REAIS em disco (fixtures sinteticas sob
 * `dist/.preset-media-tmp-*`, dentro da arvore do projeto): tipo real por bytes,
 * extensao aceita, tamanho, dimensoes de imagem pelo cabecalho, integridade de
 * leitura, contencao fisica na raiz de staging (path traversal, symlink, junction),
 * origem autorizada e o que fica declarado como nao verificado (dimensoes de video).
 */
import assert from 'node:assert/strict'
import { mkdtempSync, mkdirSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { test, after } from 'node:test'

import { PRESET_PINNED_ENGINE_VERSION, type PresetDefinition, type PresetInstance } from '../src/preset-contract.js'
import { verifyPresetMediaFiles, type PresetMediaVerifyFailureCode } from '../src/preset-media-verify.js'
import { validatePresetDefinition } from '../src/validate-preset.js'

const TEMP_BASE = path.join(process.cwd(), 'dist', '.preset-media-tmp-')
const TEMP_ROOT = mkdtempSync(TEMP_BASE)

after(() => {
    rmSync(TEMP_ROOT, { recursive: true, force: true })
})

function staging(name: string): string {
    const dir = path.join(TEMP_ROOT, name)
    mkdirSync(dir, { recursive: true })
    return dir
}

function pngBytes(width: number, height: number): Buffer {
    const buffer = Buffer.alloc(8 + 25)
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]).copy(buffer, 0)
    buffer.writeUInt32BE(13, 8)
    buffer.write('IHDR', 12, 'latin1')
    buffer.writeUInt32BE(width, 16)
    buffer.writeUInt32BE(height, 20)
    buffer.set([8, 6, 0, 0, 0], 24)
    return buffer
}

function jpegBytes(width: number, height: number): Buffer {
    const soiAndApp0 = Buffer.from([
        0xff, 0xd8, 0xff, 0xe0, 0x00, 0x10, 0x4a, 0x46, 0x49, 0x46, 0x00, 0x01, 0x01, 0x00, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00,
    ])
    const sof = Buffer.alloc(2 + 17)
    sof.set([0xff, 0xc0], 0)
    sof.writeUInt16BE(17, 2)
    sof.set([8], 4)
    sof.writeUInt16BE(height, 5)
    sof.writeUInt16BE(width, 7)
    sof.set([3, 0x01, 0x22, 0x00, 0x02, 0x11, 0x01, 0x03, 0x11, 0x01], 9)
    return Buffer.concat([soiAndApp0, sof])
}

function webpBytes(width: number, height: number): Buffer {
    const buffer = Buffer.alloc(30)
    buffer.write('RIFF', 0, 'latin1')
    buffer.writeUInt32LE(22, 4)
    buffer.write('WEBP', 8, 'latin1')
    buffer.write('VP8X', 12, 'latin1')
    buffer.writeUInt32LE(10, 16)
    buffer.set([0x10, 0, 0, 0], 20)
    const canvasWidth = width - 1
    const canvasHeight = height - 1
    buffer.set([canvasWidth & 0xff, (canvasWidth >> 8) & 0xff, (canvasWidth >> 16) & 0xff], 24)
    buffer.set([canvasHeight & 0xff, (canvasHeight >> 8) & 0xff, (canvasHeight >> 16) & 0xff], 27)
    return buffer
}

function mp4Bytes(): Buffer {
    const buffer = Buffer.alloc(64)
    buffer.writeUInt32BE(32, 0)
    buffer.write('ftyp', 4, 'latin1')
    buffer.write('isom', 8, 'latin1')
    return buffer
}

function imageSlot(overrides: Record<string, unknown> = {}) {
    return {
        id: 'captura',
        scene: 'abertura',
        purpose: 'Captura principal da campanha',
        acceptedTypes: ['image'],
        recommended: { width: 1080, height: 1080 },
        aspectRatio: '1:1',
        allowedOrigins: ['screen-capture', 'tenant-asset-library'],
        crop: 'authored',
        onMissing: 'block',
        required: true,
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
        scenes: [{ id: 'abertura', name: 'Abertura', narrativeFunction: 'hook', durationMs: 6000 }],
        parameters: [
            { id: 'titulo', label: 'Titulo', type: 'string', required: true, editable: true, maxLength: 60, scene: 'abertura', errorMessage: 'Informe um titulo.' },
        ],
        mediaSlots: [imageSlot()],
        ...overrides,
    }
}

function acceptedDefinition(overrides: Record<string, unknown> = {}): PresetDefinition {
    const result = validatePresetDefinition(definitionWith(overrides))
    assert.ok(result.ok, `base valida recusada: ${result.ok ? '' : `${result.failureCode} @ ${result.subject}`}`)
    return result.preset
}

function instanceWith(media: Record<string, unknown>[]): PresetInstance {
    return {
        schemaVersion: 1,
        id: 'pc-teste-c001',
        campaignId: 'c-2026-12-teste',
        presetId: 'pc-teste',
        presetVersion: '1.0.0',
        tenant: 'marca-salao',
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        values: { titulo: 'Agenda do dia' },
        media: media as unknown as PresetInstance['media'],
    }
}

function rejectedCode(definition: PresetDefinition, instance: PresetInstance, stagingRoot: string, overrides?: Record<string, unknown>): { code: PresetMediaVerifyFailureCode; subject: string | null; message: string } {
    const result = verifyPresetMediaFiles(definition, instance, { stagingRoot, ...overrides })
    assert.ok(!result.ok, 'a verificacao deveria recusar esta midia')
    if (result.ok) throw new Error('unreachable')
    return { code: result.failureCode, subject: result.subject, message: result.message }
}

function acceptedMediaPath(root: string, relative: string, bytes: Buffer): void {
    const absolute = path.join(root, ...relative.split('/'))
    mkdirSync(path.dirname(absolute), { recursive: true })
    writeFileSync(absolute, bytes)
}

test('H.3: imagem PNG/JPEG/WebP real dentro da raiz passa, com dimensoes conferidas', () => {
    const root = staging('ok')
    acceptedMediaPath(root, 'midia/captura.png', pngBytes(1920, 1080))
    acceptedMediaPath(root, 'midia/retrato.jpg', jpegBytes(1080, 1920))
    acceptedMediaPath(root, 'midia/marca.webp', webpBytes(800, 600))
    const definition = acceptedDefinition({ mediaSlots: [imageSlot(), imageSlot({ id: 'retrato', scene: 'abertura', purpose: 'Retrato', onMissing: 'authored-fallback', required: false }), imageSlot({ id: 'marca', scene: 'abertura', purpose: 'Marca', onMissing: 'authored-fallback', required: false })] })
    const instance = instanceWith([
        { slotId: 'captura', type: 'image', path: 'midia/captura.png', origin: 'screen-capture' },
        { slotId: 'retrato', type: 'image', path: 'midia/retrato.jpg', origin: 'tenant-asset-library' },
        { slotId: 'marca', type: 'image', path: 'midia/marca.webp', origin: 'tenant-asset-library' },
    ])
    const result = verifyPresetMediaFiles(definition, instance, { stagingRoot: root })
    assert.ok(result.ok)
    if (!result.ok) throw new Error('unreachable')
    assert.deepEqual(result.verified, ['captura', 'retrato', 'marca'])
    assert.deepEqual(result.unverified, [])
})

test('H.3: video real passa com dimensoes declaradas como nao verificadas', () => {
    const root = staging('video')
    acceptedMediaPath(root, 'midia/clip.mp4', mp4Bytes())
    const definition = acceptedDefinition({ mediaSlots: [imageSlot({ acceptedTypes: ['image', 'video'], purpose: 'Midia principal' })] })
    const instance = instanceWith([{ slotId: 'captura', type: 'video', path: 'midia/clip.mp4', origin: 'screen-capture' }])
    const result = verifyPresetMediaFiles(definition, instance, { stagingRoot: root })
    assert.ok(result.ok)
    if (!result.ok) throw new Error('unreachable')
    assert.deepEqual(result.verified, ['captura'])
    assert.deepEqual(result.unverified, ['MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED'])
})

test('H.3: tipo real divergente da extensao e recusado por bytes, nao por nome', () => {
    const root = staging('tipo')
    acceptedMediaPath(root, 'midia/falso.png', Buffer.from('nao sou uma imagem png de verdade, sou texto puro', 'utf8'))
    acceptedMediaPath(root, 'midia/falso.mp4', Buffer.alloc(64, 0x41))
    const definition = acceptedDefinition({ mediaSlots: [imageSlot({ acceptedTypes: ['image', 'video'] })] })
    const imageInstance = instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/falso.png', origin: 'screen-capture' }])
    assert.equal(rejectedCode(definition, imageInstance, root).code, 'PRESET_MEDIA_TYPE_MISMATCH')
    const videoInstance = instanceWith([{ slotId: 'captura', type: 'video', path: 'midia/falso.mp4', origin: 'screen-capture' }])
    assert.equal(rejectedCode(definition, videoInstance, root).code, 'PRESET_MEDIA_TYPE_MISMATCH')
})

test('A-04: subtipo farejado e amarrado a extensao — JPEG nomeado .png e recusado', () => {
    const root = staging('subtype')
    acceptedMediaPath(root, 'midia/jpeg-disfarcado.png', jpegBytes(1080, 1920))
    acceptedMediaPath(root, 'midia/png-disfarcado.jpg', pngBytes(1080, 1920))
    acceptedMediaPath(root, 'midia/webp-disfarcado.png', webpBytes(800, 600))
    acceptedMediaPath(root, 'midia/jpeg-coerente.jpeg', jpegBytes(1080, 1920))
    const definition = acceptedDefinition({ mediaSlots: [imageSlot(), imageSlot({ id: 'coerente', scene: 'abertura', purpose: 'Midia coerente', required: false })] })
    for (const bad of ['jpeg-disfarcado.png', 'png-disfarcado.jpg', 'webp-disfarcado.png']) {
        const instance = instanceWith([{ slotId: 'captura', type: 'image', path: `midia/${bad}`, origin: 'screen-capture' }])
        const rejection = rejectedCode(definition, instance, root)
        assert.equal(rejection.code, 'PRESET_MEDIA_SUBTYPE_MISMATCH', `subtipo divergente deveria ser recusado: ${bad}`)
        assert.match(rejection.message, /nao declara esse subtipo/)
        assert.equal(rejection.subject, 'captura')
    }
    const passed = verifyPresetMediaFiles(definition, instanceWith([
        { slotId: 'coerente', type: 'image', path: 'midia/jpeg-coerente.jpeg', origin: 'screen-capture' },
    ]), { stagingRoot: root })
    assert.ok(passed.ok, `JPEG com extensao jpeg deveria passar: ${passed.ok ? '' : passed.failureCode}`)
})

test('H.3: path traversal, caminho absoluto e barra invertida sao recusados no lexico', () => {
    const root = staging('lexico')
    const definition = acceptedDefinition()
    for (const badPath of ['../fora.png', 'midia/../../fora.png', 'C:/fora.png', 'midia\\captura.png', 'midia//captura.png', './midia/captura.png', '/etc/passwd']) {
        const instance = instanceWith([{ slotId: 'captura', type: 'image', path: badPath, origin: 'screen-capture' }])
        const rejection = rejectedCode(definition, instance, root)
        assert.equal(rejection.code, 'PRESET_MEDIA_PATH_INVALID', `caminho deveria ser recusado no lexico: ${badPath}`)
    }
})

test('H.3: symlink e junction sao recusados mesmo quando apontam para dentro da raiz', () => {
    const root = staging('symlink')
    acceptedMediaPath(root, 'midia/real.png', pngBytes(640, 480))
    const definition = acceptedDefinition()
    const linkPath = path.join(root, 'atalho.png')
    try {
        if (process.platform === 'win32') {
            symlinkSync(path.join(root, 'midia'), path.join(root, 'midia-link'), 'junction')
            const instance = instanceWith([{ slotId: 'captura', type: 'image', path: 'midia-link/real.png', origin: 'screen-capture' }])
            assert.equal(rejectedCode(definition, instance, root).code, 'PRESET_MEDIA_PATH_ESCAPE')
        } else {
            symlinkSync(path.join(root, 'midia', 'real.png'), linkPath)
            const instance = instanceWith([{ slotId: 'captura', type: 'image', path: 'atalho.png', origin: 'screen-capture' }])
            assert.equal(rejectedCode(definition, instance, root).code, 'PRESET_MEDIA_PATH_ESCAPE')
        }
    } catch (error) {
        assert.ok((error as NodeJS.ErrnoException).code === 'EPERM', `criacao de symlink falhou sem permissao prevista: ${String(error)}`)
    }
})

test('H.3: tamanho acima do teto por tipo e recusado', () => {
    const root = staging('tamanho')
    acceptedMediaPath(root, 'midia/grande.png', pngBytes(1920, 1080))
    const definition = acceptedDefinition()
    const instance = instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/grande.png', origin: 'screen-capture' }])
    const rejection = rejectedCode(definition, instance, root, { maxBytes: { image: 10 } })
    assert.equal(rejection.code, 'PRESET_MEDIA_TOO_LARGE')
    assert.match(rejection.message, /teto/)
})

test('H.3: dimensoes fora da faixa do contrato e cabecalho ilegivel sao recusados', () => {
    const root = staging('dimensoes')
    acceptedMediaPath(root, 'midia/pequena.png', pngBytes(32, 32))
    acceptedMediaPath(root, 'midia/gigante.png', pngBytes(9000, 100))
    acceptedMediaPath(root, 'midia/truncada.png', Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0x00, 0x00, 0x00, 0x0d]))
    const definition = acceptedDefinition()
    const small = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/pequena.png', origin: 'screen-capture' }]), root)
    assert.equal(small.code, 'PRESET_MEDIA_DIMENSIONS_OUT_OF_RANGE')
    const large = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/gigante.png', origin: 'screen-capture' }]), root)
    assert.equal(large.code, 'PRESET_MEDIA_DIMENSIONS_OUT_OF_RANGE')
    const truncated = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/truncada.png', origin: 'screen-capture' }]), root)
    assert.equal(truncated.code, 'PRESET_MEDIA_DIMENSIONS_UNREADABLE')
})

test('H.3: arquivo ausente, diretorio no lugar de arquivo e origem fora da lista são recusados', () => {
    const root = staging('ausente')
    mkdirSync(path.join(root, 'midia'), { recursive: true })
    const definition = acceptedDefinition()
    const missing = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/captura.png', origin: 'screen-capture' }]), root)
    assert.equal(missing.code, 'PRESET_MEDIA_FILE_MISSING')
    mkdirSync(path.join(root, 'midia', 'pasta.png'))
    const directory = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/pasta.png', origin: 'screen-capture' }]), root)
    assert.equal(directory.code, 'PRESET_MEDIA_NOT_REGULAR_FILE')
    const origin = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/captura.png', origin: 'origem-estranha' }]), root)
    assert.equal(origin.code, 'PRESET_MEDIA_ORIGIN_NOT_ALLOWED')
})

test('H.3: extensao fora da lista do tipo e tipo fora do slot sao recusados', () => {
    const root = staging('extensao')
    acceptedMediaPath(root, 'midia/captura.gif', Buffer.from('GIF89a', 'utf8'))
    acceptedMediaPath(root, 'midia/video.mp4', mp4Bytes())
    const definition = acceptedDefinition()
    const extension = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'image', path: 'midia/captura.gif', origin: 'screen-capture' }]), root)
    assert.equal(extension.code, 'PRESET_MEDIA_EXTENSION_MISMATCH')
    const wrongType = rejectedCode(definition, instanceWith([{ slotId: 'captura', type: 'video', path: 'midia/video.mp4', origin: 'screen-capture' }]), root)
    assert.equal(wrongType.code, 'PRESET_MEDIA_SLOT_TYPE_MISMATCH')
})

test('H.3: raiz de staging invalida e lista de midias vazia', () => {
    const definition = acceptedDefinition()
    const missingRoot = verifyPresetMediaFiles(definition, instanceWith([]), { stagingRoot: path.join(TEMP_ROOT, 'nao-existe') })
    assert.ok(!missingRoot.ok)
    if (!missingRoot.ok) assert.equal(missingRoot.failureCode, 'PRESET_MEDIA_STAGING_ROOT_INVALID')
    const root = staging('vazio')
    const empty = verifyPresetMediaFiles(definition, instanceWith([]), { stagingRoot: root })
    assert.ok(empty.ok)
    if (!empty.ok) throw new Error('unreachable')
    assert.deepEqual(empty.verified, [])
    assert.deepEqual(empty.unverified, [])
})
