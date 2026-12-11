import { createHash } from 'node:crypto'
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

import { isContained, realRoot } from './paths.mjs'

// O blob versionado usa LF (hash c3a03a...) e o checkout Windows usa CRLF
// (hash 4408f4...). Os dois representam o mesmo vendor e sao aceitos; nenhuma
// outra variacao de bytes passa.
const GSAP_SHA256 = new Set([
    '4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc',
    'c3a03a345e45bc954cd48c43f11572891f5dca7a5d99348d5bc14753a728618c',
])

function contained(root, target, label) {
    const rootReal = realRoot(root)
    const targetReal = realRoot(target)
    if (!isContained(rootReal, targetReal)) {
        throw new Error(`NATIVE_PATH_ESCAPE: ${label} fora do projeto: ${target}`)
    }
    return targetReal
}

function attributes(tag) {
    const result = {}
    const pattern = /([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))/g
    for (const match of tag.matchAll(pattern)) {
        result[match[1]] = match[2] ?? match[3] ?? match[4] ?? ''
    }
    return result
}

function compositionRoot(html, file) {
    const match = html.match(/<(?:div|main|section)\b(?=[^>]*\bdata-composition-id\s*=)[^>]*>/i)
    if (!match) throw new Error(`NATIVE_ROOT_MISSING: ${file}`)
    return attributes(match[0])
}

function numberAttr(attrs, name, file) {
    const value = Number(attrs[name])
    if (!Number.isFinite(value) || value <= 0) {
        throw new Error(`NATIVE_ATTRIBUTE_INVALID: ${name} em ${file}`)
    }
    return value
}

function listProjectFiles(root, dir = root, files = []) {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
        if (entry.name === '.hyperframes') continue
        const target = path.join(dir, entry.name)
        if (entry.isSymbolicLink()) {
            throw new Error(`NATIVE_SYMLINK_UNSUPPORTED: ${path.relative(root, target)}`)
        }
        if (entry.isDirectory()) listProjectFiles(root, target, files)
        else if (entry.isFile()) files.push(target)
    }
    return files
}

function projectFiles(root) {
    const files = listProjectFiles(root)
    for (const file of files) contained(root, file, 'arquivo do projeto')
    return files.sort((a, b) => {
        const left = path.relative(root, a).replaceAll('\\', '/')
        const right = path.relative(root, b).replaceAll('\\', '/')
        return left < right ? -1 : left > right ? 1 : 0
    })
}

// RIP-03: politica explicita por protocolo. Nao basta "nao ser http".
const DATA_MIME_ALLOWED = /^data:(?:image\/(?:png|jpe?g|webp|gif)|font\/(?:woff2?|ttf|otf));/i
const DATA_MAX_BYTES = 2 * 1024 * 1024
const EXECUTABLE_TAGS = new Set(['script', 'iframe', 'object', 'embed'])

/** Aceita data: so para midia/fonte embutida, com MIME allowlist e limite de tamanho. */
function dataUriAllowed(value) {
    if (!DATA_MIME_ALLOWED.test(value)) return false
    const payload = value.slice(value.indexOf(',') + 1)
    const bytes = value.includes(';base64,') ? Math.ceil(payload.length * 0.75) : payload.length
    if (bytes > DATA_MAX_BYTES) return false
    // SVG e documento ativo: recusa qualquer carga executavel no proprio conteudo.
    if (/^data:image\/svg\+xml/i.test(value)) {
        let decoded
        try {
            decoded = decodeURIComponent(payload)
        } catch {
            return false
        }
        if (/<script|javascript:|onload\s*=/i.test(decoded)) return false
    }
    return true
}

export function classifyReference(rawRef) {
    const value = String(rawRef ?? '').trim()
    if (!value) return { kind: 'empty' }
    if (value.startsWith('#')) return { kind: 'fragment' }
    if (value.startsWith('//')) return { kind: 'remote' }
    if (/^data:/i.test(value)) {
        return dataUriAllowed(value) ? { kind: 'data' } : { kind: 'unsupported-data' }
    }
    if (/^blob:/i.test(value)) return { kind: 'blob' }
    const schemeMatch = value.match(/^([a-z][a-z0-9+.-]*):/i)
    if (schemeMatch) {
        const scheme = schemeMatch[1].toLowerCase()
        if (scheme === 'http' || scheme === 'https') return { kind: 'remote' }
        if (scheme === 'file') {
            try {
                return { kind: 'file', path: fileURLToPath(value) }
            } catch {
                return { kind: 'unsupported-protocol', scheme }
            }
        }
        return { kind: 'unsupported-protocol', scheme }
    }
    return { kind: 'local' }
}

/**
 * Valida uma referencia declarada. `executable` marca contextos em que o recurso
 * vira codigo (script, iframe, import(), @import), onde blob: tambem e recusado.
 */
export function validateReference(root, baseDir, rawRef, file, context = {}) {
    const where = path.relative(root, file)
    const classified = classifyReference(rawRef)
    if (classified.kind === 'empty' || classified.kind === 'fragment') return
    if (classified.kind === 'data') return
    if (classified.kind === 'blob') {
        if (context.executable) throw new Error(`NATIVE_BLOB_EXECUTABLE_CONTEXT: ${rawRef} em ${where}`)
        return
    }
    if (classified.kind === 'remote') {
        throw new Error(`NATIVE_REMOTE_DEPENDENCY: ${rawRef} em ${where}`)
    }
    if (classified.kind === 'unsupported-data') {
        throw new Error(`NATIVE_DATA_URI_REFUSED: ${where}`)
    }
    if (classified.kind === 'unsupported-protocol') {
        throw new Error(`NATIVE_PROTOCOL_UNSUPPORTED: ${classified.scheme} em ${where}`)
    }
    const target = classified.kind === 'file'
        ? classified.path
        : path.resolve(baseDir, String(rawRef).trim().split(/[?#]/, 1)[0])
    if (!existsSync(target) || !statSync(target).isFile()) {
        throw new Error(`NATIVE_ASSET_MISSING: ${rawRef} em ${where}`)
    }
    contained(root, target, 'asset')
}

function validateLocalReferences(root, files) {
    const htmlFiles = files.filter((file) => file.toLowerCase().endsWith('.html'))
    const cssFiles = files.filter((file) => file.toLowerCase().endsWith('.css'))
    for (const file of htmlFiles) {
        const html = readFileSync(file, 'utf8')
        for (const tag of html.matchAll(/<[^>]+>/g)) {
            const attrs = attributes(tag[0])
            const tagName = (tag[0].match(/^<\s*([a-zA-Z0-9-]+)/)?.[1] ?? '').toLowerCase()
            const executable = EXECUTABLE_TAGS.has(tagName)
                || (tagName === 'link' && String(attrs.rel ?? '').toLowerCase().includes('stylesheet'))
            for (const name of ['src', 'href', 'poster', 'data-composition-src']) {
                if (attrs[name]) validateReference(root, root, attrs[name], file, { executable })
            }
            for (const candidate of (attrs.srcset || '').split(',')) {
                const ref = candidate.trim().split(/\s+/, 1)[0]
                if (ref) validateReference(root, root, ref, file)
            }
        }
        for (const match of html.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
            validateReference(root, root, match[1], file)
        }
        for (const match of html.matchAll(/@import\s+(?:url\()?\s*["']?([^"')\s;]+)/gi)) {
            validateReference(root, root, match[1], file, { executable: true })
        }
    }
    for (const file of cssFiles) {
        const css = readFileSync(file, 'utf8')
        for (const match of css.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
            validateReference(root, path.dirname(file), match[1], file)
        }
        for (const match of css.matchAll(/@import\s+(?:url\()?\s*["']?([^"')\s;]+)/gi)) {
            validateReference(root, path.dirname(file), match[1], file, { executable: true })
        }
    }
    for (const file of files.filter((item) => /\.(?:mjs|js)$/i.test(item) && !item.includes(`${path.sep}vendor${path.sep}`))) {
        const source = readFileSync(file, 'utf8')
        const patterns = [
            { regex: /\bfetch\s*\(\s*["'`]([^"'`]+)["'`]/g, executable: false },
            { regex: /\bimport\s*\(\s*["'`]([^"'`]+)["'`]/g, executable: true },
            { regex: /\bimport\s+["'`]([^"'`]+)["'`]/g, executable: true },
        ]
        for (const { regex, executable } of patterns) {
            for (const match of source.matchAll(regex)) {
                validateReference(root, path.dirname(file), match[1], file, { executable })
            }
        }
    }
}

// Hash precisa ser igual em checkout LF e CRLF (Linux/CI x Windows autocrlf=true).
// Sem normalizacao, o mesmo commit gera hashes diferentes e a allowlist do tenant
// rejeita um projeto intacto — ou aceita hashes especificos de uma estacao.
// JS fica de fora: o gsap vendorizado tem CRLF proprio, revisado no hash historico.
const TEXT_FILE = /\.(?:html?|css|json|txt|md|svg|xml|webmanifest)$/i

function hashPayload(file) {
    const buffer = readFileSync(file)
    if (!TEXT_FILE.test(file) || !buffer.includes(13)) return buffer
    return Buffer.from(buffer.toString('utf8').replaceAll('\r\n', '\n'), 'utf8')
}

export function hashNativeProject(projectDir) {
    const root = realRoot(projectDir)
    const hash = createHash('sha256')
    let fileCount = 0
    for (const file of projectFiles(root)) {
        const relative = path.relative(root, file).replaceAll('\\', '/')
        hash.update(relative)
        hash.update('\0')
        hash.update(hashPayload(file))
        hash.update('\0')
        fileCount += 1
    }
    return { sha256: hash.digest('hex'), fileCount }
}

export function prepareNativeProject({ projectDir, profilePlan }) {
    const root = realRoot(projectDir)
    const indexFile = path.join(root, 'index.html')
    if (!existsSync(indexFile)) throw new Error('NATIVE_INDEX_MISSING')
    const indexHtml = readFileSync(indexFile, 'utf8')
    const host = compositionRoot(indexHtml, 'index.html')
    if (host['data-start'] !== undefined && Number(host['data-start']) !== 0) {
        throw new Error('NATIVE_HOST_START_INVALID')
    }
    const geometry = {
        width: numberAttr(host, 'data-width', 'index.html'),
        height: numberAttr(host, 'data-height', 'index.html'),
    }
    const totalSeconds = numberAttr(host, 'data-duration', 'index.html')
    if (profilePlan?.geometry) {
        if (profilePlan.geometry.width !== geometry.width || profilePlan.geometry.height !== geometry.height) {
            throw new Error('NATIVE_PROFILE_GEOMETRY_MISMATCH')
        }
    }
    // A duracao autoral e a do host: a consistencia interna (slots somando o
    // total) e validada abaixo. O durationMs do plano externo deriva do
    // VideoRequest generico da instancia e nao pode recusar a composicao
    // nativa — para presets comerciais ele divergia sempre (8s vs 25s do host).
    void profilePlan

    const projectFileList = projectFiles(root)
    const htmlFiles = projectFileList.filter((file) => file.toLowerCase().endsWith('.html'))
    validateLocalReferences(root, projectFileList)

    const gsapFile = path.join(root, 'vendor', 'gsap.min.js')
    if (!existsSync(gsapFile)) throw new Error('NATIVE_GSAP_MISSING')
    contained(root, gsapFile, 'GSAP vendor')
    const gsapHash = createHash('sha256').update(readFileSync(gsapFile)).digest('hex')
    if (!GSAP_SHA256.has(gsapHash)) throw new Error('NATIVE_GSAP_HASH_MISMATCH')

    const slotTags = [...indexHtml.matchAll(/<(?:div|main|section)\b(?=[^>]*\bdata-composition-src\s*=)[^>]*>/gi)]
    if (slotTags.length === 0) throw new Error('NATIVE_SLOTS_MISSING')
    const indexSidecar = path.join(root, 'index.motion.json')
    if (!existsSync(indexSidecar)) throw new Error('NATIVE_HOST_MOTION_SIDECAR_MISSING')
    JSON.parse(readFileSync(indexSidecar, 'utf8'))
    const slots = slotTags.map((match) => attributes(match[0])).sort((a, b) => Number(a['data-start']) - Number(b['data-start']))
    const slotIds = new Set()
    const compositionIds = new Set()
    let expectedStart = 0
    const motionSidecars = ['index.motion.json']
    for (const slot of slots) {
        const id = slot['data-composition-id']
        if (!id || slotIds.has(id) || compositionIds.has(id)) throw new Error('NATIVE_SLOT_ID_DUPLICATE')
        if (!Number.isInteger(Number(slot['data-track-index'])) || Number(slot['data-track-index']) < 0) {
            throw new Error(`NATIVE_SLOT_TRACK_INVALID: ${id}`)
        }
        slotIds.add(id)
        compositionIds.add(id)
        const start = Number(slot['data-start'])
        const duration = numberAttr(slot, 'data-duration', id)
        if (Math.abs(start - expectedStart) > 0.001) throw new Error(`NATIVE_SLOT_GAP_OR_OVERLAP: ${id}`)
        if (numberAttr(slot, 'data-width', id) !== geometry.width || numberAttr(slot, 'data-height', id) !== geometry.height) {
            throw new Error(`NATIVE_SLOT_GEOMETRY_MISMATCH: ${id}`)
        }
        const sourceRef = slot['data-composition-src']
        const sourceClass = classifyReference(sourceRef)
        if (sourceClass.kind !== 'local' && sourceClass.kind !== 'file') {
            throw new Error(`NATIVE_SUBCOMPOSITION_REFERENCE_INVALID: ${sourceRef}`)
        }
        const source = sourceClass.kind === 'file' ? sourceClass.path : path.resolve(root, sourceRef)
        if (!existsSync(source)) throw new Error(`NATIVE_SUBCOMPOSITION_MISSING: ${id}`)
        contained(root, source, `subcomposição ${id}`)
        const subHtml = readFileSync(source, 'utf8')
        const subRoot = compositionRoot(subHtml, slot['data-composition-src'])
        if (subRoot['data-composition-id'] !== id) throw new Error(`NATIVE_SUBCOMPOSITION_ID_MISMATCH: ${id}`)
        if (Math.abs(numberAttr(subRoot, 'data-duration', id) - duration) > 0.001) {
            throw new Error(`NATIVE_SUBCOMPOSITION_DURATION_MISMATCH: ${id}`)
        }
        const sidecar = source.replace(/\.html$/i, '.motion.json')
        if (!existsSync(sidecar)) throw new Error(`NATIVE_MOTION_SIDECAR_MISSING: ${id}`)
        JSON.parse(readFileSync(sidecar, 'utf8'))
        motionSidecars.push(path.relative(root, sidecar).replaceAll('\\', '/'))
        expectedStart = start + duration
    }
    if (Math.abs(expectedStart - totalSeconds) > 0.001) throw new Error('NATIVE_HOST_DURATION_MISMATCH')

    const narrationCandidates = ['narration-pt-br.txt', 'narracao.txt']
        .map((name) => path.join(root, name))
        .filter((file) => existsSync(file))
    if (narrationCandidates.length === 0) throw new Error('NATIVE_NARRATION_MISSING')
    const narrationFile = narrationCandidates[0]
    if (!readFileSync(narrationFile, 'utf8').trim()) throw new Error('NATIVE_NARRATION_EMPTY')

    const frozen = hashNativeProject(root)
    return {
        nativeProject: true,
        projectDir: root,
        geometry,
        totalSeconds,
        beats: slots.length,
        nativeSlots: slots.map((slot) => ({
            id: slot['data-composition-id'],
            source: slot['data-composition-src'],
            start: Number(slot['data-start']),
            duration: Number(slot['data-duration']),
        })),
        narrationFile,
        motionSidecars,
        projectHash: frozen.sha256,
        projectFileCount: frozen.fileCount,
        stillAtSeconds: Math.min(totalSeconds * 0.75, totalSeconds - 0.25),
    }
}
