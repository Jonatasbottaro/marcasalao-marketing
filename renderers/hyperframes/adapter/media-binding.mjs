/**
 * media-binding.mjs — binding seguro de slots de midia em staging efemero
 * para projetos nativos HyperFrames (RIP-01 / RIP-03 / R4.2).
 *
 * Nunca muta o projeto nativo original versionado. Valida todos os caminhos
 * contra a raiz oficial, bloqueia URLs remotas, esquemas inseguros, traversal,
 * symlinks externos e extensoes fora da allowlist de imagem.
 */

import {
    copyFileSync,
    existsSync,
    mkdirSync,
    readdirSync,
    readFileSync,
    rmSync,
    statSync,
    writeFileSync,
} from 'node:fs'
import { randomBytes } from 'node:crypto'
import path from 'node:path'

import { assertInsideRealRoot, realRoot } from './paths.mjs'

const SLOT_ID_RE = /^[a-z0-9][a-z0-9-]{0,63}$/
const ALLOWED_IMAGE_EXTS = new Set(['.png', '.jpg', '.jpeg', '.webp'])
const FORBIDDEN_URI_RE = /^(?:[a-z][a-z0-9+.-]*:|\/\/)/i

function copyTree(srcDir, dstDir) {
    mkdirSync(dstDir, { recursive: true })
    for (const entry of readdirSync(srcDir, { withFileTypes: true })) {
        if (entry.name === '.hyperframes') continue
        const src = path.join(srcDir, entry.name)
        const dst = path.join(dstDir, entry.name)
        if (entry.isDirectory()) {
            copyTree(src, dst)
        } else if (entry.isFile()) {
            copyFileSync(src, dst)
        }
    }
}

function escapeRegExp(value) {
    return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function rewriteSlotImgSrc(html, slotId, stagedRel) {
    const escapedSlot = escapeRegExp(slotId)
    // Match <img ...> tags containing data-var-src="<slotId>" and update their src="..."
    const imgRe = new RegExp(
        `<img\\b([^>]*\\bdata-var-src=(["'])${escapedSlot}\\2[^>]*)>`,
        'gi',
    )
    return html.replace(imgRe, (fullMatch, attrs) => {
        if (/\bsrc=(["'])[^"']*\1/i.test(attrs)) {
            return `<img${attrs.replace(/\bsrc=(["'])[^"']*\1/i, `src="${stagedRel}"`)}>`
        }
        return `<img src="${stagedRel}"${attrs}>`
    })
}

function rewriteSlotDefaultInVariables(html, slotId, stagedRel) {
    return html.replace(
        /data-composition-variables=(['"])([\s\S]*?)\1/gi,
        (fullMatch, quote, rawJson) => {
            try {
                const parsed = JSON.parse(rawJson)
                if (!Array.isArray(parsed)) return fullMatch
                let changed = false
                for (const entry of parsed) {
                    if (entry && typeof entry === 'object' && entry.id === slotId) {
                        entry.default = stagedRel
                        changed = true
                    }
                }
                if (!changed) return fullMatch
                return `data-composition-variables=${quote}${JSON.stringify(parsed)}${quote}`
            } catch {
                return fullMatch
            }
        },
    )
}

export function validateMediaBindings({ bindings, root }) {
    if (!Array.isArray(bindings)) {
        throw new Error('MEDIA_BINDING_INVALID: lista de bindings de midia deve ser um array JSON')
    }
    const baseRoot = realRoot(root)
    const resolved = []
    const seenSlots = new Set()

    for (const item of bindings) {
        if (!item || typeof item !== 'object') {
            throw new Error('MEDIA_BINDING_INVALID: entrada de binding de midia invalida')
        }
        const slotId = typeof item.slotId === 'string' ? item.slotId.trim() : ''
        const rawPath = typeof item.path === 'string' ? item.path.trim() : ''
        const required = item.required !== false

        if (!slotId || !SLOT_ID_RE.test(slotId)) {
            throw new Error(`MEDIA_BINDING_INVALID_SLOT: slotId invalido (${slotId || 'vazio'})`)
        }
        if (seenSlots.has(slotId)) {
            throw new Error(`MEDIA_BINDING_DUPLICATE_SLOT: slotId duplicado (${slotId})`)
        }
        seenSlots.add(slotId)

        if (!rawPath) {
            if (!required) continue
            throw new Error(`MEDIA_BINDING_MISSING: caminho vazio para slot obrigatorio (${slotId})`)
        }
        if (FORBIDDEN_URI_RE.test(rawPath) && !/^[A-Za-z]:[\\/]/.test(rawPath)) {
            throw new Error(`MEDIA_BINDING_FORBIDDEN_URI: esquema/URL proibido no slot ${slotId}`)
        }
        if (rawPath.includes('\0')) {
            throw new Error(`MEDIA_BINDING_INVALID: byte nulo no caminho do slot ${slotId}`)
        }
        const normalizedParts = rawPath.replace(/\\/g, '/').split('/')
        if (normalizedParts.includes('..')) {
            throw new Error(`MEDIA_BINDING_TRAVERSAL: path traversal bloqueado no slot ${slotId}`)
        }

        const candidate = path.isAbsolute(rawPath) ? rawPath : path.join(baseRoot, rawPath)
        let absPath
        try {
            absPath = assertInsideRealRoot(baseRoot, candidate, `slot ${slotId}`)
        } catch (error) {
            throw new Error(`MEDIA_BINDING_OUTSIDE_ROOT: ${error.message}`)
        }

        const ext = path.extname(absPath).toLowerCase()
        if (!ALLOWED_IMAGE_EXTS.has(ext)) {
            throw new Error(`MEDIA_BINDING_FORBIDDEN_EXT: extensao nao permitida (${ext || 'sem extensao'}) no slot ${slotId}`)
        }

        if (!existsSync(absPath) || !statSync(absPath).isFile()) {
            if (!required) continue
            throw new Error(`MEDIA_BINDING_MISSING: arquivo ausente para slot obrigatorio (${slotId})`)
        }

        resolved.push({ slotId, absPath, ext })
    }

    return resolved
}

export function stageNativeProjectWithMedia({ nativeProjectDir, root, bindings, variablesFile = null }) {
    const baseRoot = realRoot(root)
    const validated = validateMediaBindings({ bindings, root: baseRoot })
    if (validated.length === 0) {
        return {
            stageDir: nativeProjectDir,
            variablesFile,
            boundSlots: [],
            staged: false,
            cleanup: () => {},
        }
    }

    const tmpRoot = assertInsideRealRoot(baseRoot, path.join(baseRoot, '.workspace', 'tmp'), 'staging tmp')
    const suffix = `${process.pid}-${randomBytes(4).toString('hex')}`
    const stageContainer = path.join(tmpRoot, `hf-media-stage-${suffix}`)
    const stageDir = path.join(stageContainer, 'project')
    const cleanup = () => {
        try {
            rmSync(stageContainer, { recursive: true, force: true })
        } catch { /* limpeza best-effort */ }
    }

    try {
        copyTree(nativeProjectDir, stageDir)
        const assetsDir = path.join(stageDir, 'assets')
        mkdirSync(assetsDir, { recursive: true })

        let mergedVars = {}
        if (variablesFile) {
            const varsAbs = assertInsideRealRoot(baseRoot, variablesFile, 'variables file')
            const parsed = JSON.parse(readFileSync(varsAbs, 'utf8'))
            if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
                mergedVars = { ...parsed }
            }
        }

        const boundSlots = []
        const slotRelMap = new Map()
        for (const item of validated) {
            const fileName = `slot-${item.slotId}${item.ext}`
            const dstFile = path.join(assetsDir, fileName)
            copyFileSync(item.absPath, dstFile)
            const stagedRel = `assets/${fileName}`
            mergedVars[item.slotId] = stagedRel
            slotRelMap.set(item.slotId, stagedRel)
            boundSlots.push({ slotId: item.slotId, stagedAsset: stagedRel })
        }

        const htmlTargets = []
        const rootIndex = path.join(stageDir, 'index.html')
        if (existsSync(rootIndex)) htmlTargets.push(rootIndex)
        const compsDir = path.join(stageDir, 'compositions')
        if (existsSync(compsDir)) {
            for (const entry of readdirSync(compsDir, { withFileTypes: true })) {
                if (entry.isFile() && entry.name.toLowerCase().endsWith('.html')) {
                    htmlTargets.push(path.join(compsDir, entry.name))
                }
            }
        }

        for (const htmlPath of htmlTargets) {
            let content = readFileSync(htmlPath, 'utf8')
            let updated = content
            for (const [slotId, stagedRel] of slotRelMap.entries()) {
                updated = rewriteSlotImgSrc(updated, slotId, stagedRel)
                updated = rewriteSlotDefaultInVariables(updated, slotId, stagedRel)
            }
            if (updated !== content) {
                writeFileSync(htmlPath, updated, 'utf8')
            }
        }

        const boundVarsPath = path.join(stageContainer, 'bound-vars.json')
        writeFileSync(boundVarsPath, JSON.stringify(mergedVars, null, 2) + '\n', 'utf8')

        return {
            stageDir,
            variablesFile: boundVarsPath,
            boundSlots,
            staged: true,
            cleanup,
        }
    } catch (error) {
        cleanup()
        throw error
    }
}
