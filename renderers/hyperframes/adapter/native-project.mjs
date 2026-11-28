import { createHash } from 'node:crypto'
import { existsSync, readFileSync, readdirSync, realpathSync, statSync } from 'node:fs'
import path from 'node:path'

const GSAP_SHA256 = '4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc'

function contained(root, target, label) {
    const rootReal = realpathSync(root)
    const targetReal = realpathSync(target)
    if (targetReal !== rootReal && !targetReal.startsWith(rootReal + path.sep)) {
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

function isRemoteReference(ref) {
    return /^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(ref) && !/^(?:data|blob):/i.test(ref)
}

function validateReference(root, baseDir, rawRef, file) {
    const ref = rawRef.trim().split(/[?#]/, 1)[0]
    if (!ref || ref.startsWith('#')) return
    if (isRemoteReference(ref)) {
        throw new Error(`NATIVE_REMOTE_DEPENDENCY: ${rawRef} em ${path.relative(root, file)}`)
    }
    const target = path.resolve(baseDir, ref)
    if (!existsSync(target) || !statSync(target).isFile()) {
        throw new Error(`NATIVE_ASSET_MISSING: ${rawRef} em ${path.relative(root, file)}`)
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
            for (const name of ['src', 'href', 'poster', 'data-composition-src']) {
                if (attrs[name]) validateReference(root, root, attrs[name], file)
            }
            for (const candidate of (attrs.srcset || '').split(',')) {
                const ref = candidate.trim().split(/\s+/, 1)[0]
                if (ref && !/^(?:data|blob):/i.test(ref)) validateReference(root, root, ref, file)
            }
        }
        for (const match of html.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
            validateReference(root, root, match[1], file)
        }
        for (const match of html.matchAll(/@import\s+(?:url\()?\s*["']?([^"')\s;]+)/gi)) {
            validateReference(root, root, match[1], file)
        }
    }
    for (const file of cssFiles) {
        const css = readFileSync(file, 'utf8')
        for (const match of css.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) {
            validateReference(root, path.dirname(file), match[1], file)
        }
        for (const match of css.matchAll(/@import\s+(?:url\()?\s*["']?([^"')\s;]+)/gi)) {
            validateReference(root, path.dirname(file), match[1], file)
        }
    }
    for (const file of files.filter((item) => /\.(?:mjs|js)$/i.test(item) && !item.includes(`${path.sep}vendor${path.sep}`))) {
        const source = readFileSync(file, 'utf8')
        const patterns = [
            /\bfetch\s*\(\s*["'`]([^"'`]+)["'`]/g,
            /\bimport\s*\(\s*["'`]([^"'`]+)["'`]/g,
            /\bimport\s+["'`]([^"'`]+)["'`]/g,
        ]
        for (const pattern of patterns) {
            for (const match of source.matchAll(pattern)) validateReference(root, path.dirname(file), match[1], file)
        }
    }
}

export function hashNativeProject(projectDir) {
    const root = realpathSync(projectDir)
    const hash = createHash('sha256')
    let fileCount = 0
    for (const file of projectFiles(root)) {
        const relative = path.relative(root, file).replaceAll('\\', '/')
        hash.update(relative)
        hash.update('\0')
        hash.update(readFileSync(file))
        hash.update('\0')
        fileCount += 1
    }
    return { sha256: hash.digest('hex'), fileCount }
}

export function prepareNativeProject({ projectDir, profilePlan }) {
    const root = realpathSync(projectDir)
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
    if (profilePlan?.durationMs && Math.abs(profilePlan.durationMs / 1000 - totalSeconds) > 0.001) {
        throw new Error('NATIVE_PROFILE_DURATION_MISMATCH')
    }

    const projectFileList = projectFiles(root)
    const htmlFiles = projectFileList.filter((file) => file.toLowerCase().endsWith('.html'))
    validateLocalReferences(root, projectFileList)

    const gsapFile = path.join(root, 'vendor', 'gsap.min.js')
    if (!existsSync(gsapFile)) throw new Error('NATIVE_GSAP_MISSING')
    contained(root, gsapFile, 'GSAP vendor')
    const gsapHash = createHash('sha256').update(readFileSync(gsapFile)).digest('hex')
    if (gsapHash !== GSAP_SHA256) throw new Error('NATIVE_GSAP_HASH_MISMATCH')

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
        if (isRemoteReference(sourceRef)) throw new Error(`NATIVE_REMOTE_DEPENDENCY: ${sourceRef}`)
        const source = path.resolve(root, sourceRef)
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
