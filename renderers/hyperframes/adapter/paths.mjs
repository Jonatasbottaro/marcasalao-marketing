// paths.mjs — confinamento fisico de caminhos do adaptador HyperFrames (HF-005, RIP-01/B17).
//
// path.resolve() apenas normaliza a forma textual: nao segue symlinks, junctions nem
// mount points. Este helper resolve a raiz fisica (realpathSync) e o destino pelo
// ancestral existente mais proximo, compara por componentes de caminho (path.relative)
// e devolve o caminho fisico ja validado. Use o valor devolvido nas operacoes de
// escrita/remocao, nunca a string original.

import { existsSync, realpathSync } from 'node:fs'
import path from 'node:path'

/**
 * realpathSync() NAO resolve junction no Windows (lstat tambem a reporta como diretorio).
 * A forma nativa usa a API do sistema e resolve symlink, junction e reparse point.
 */
export function physicalPath(target) {
    return typeof realpathSync.native === 'function' ? realpathSync.native(target) : realpathSync(target)
}

/** Uma raiz precisa existir e e sempre comparada pela forma fisica. */
export function realRoot(root) {
    const real = physicalPath(path.resolve(root))
    return path.resolve(real)
}

/**
 * Resolve o destino fisico mesmo quando ele ainda nao existe: desce ate o ancestral
 * existente mais proximo, resolve esse ancestral por realpath e reanexa os componentes
 * ausentes. Um destino cujo ancestral contenha symlink/junction apontando para fora
 * da raiz sera reprovado pela comparacao final.
 */
export function realTarget(target) {
    let current = path.resolve(target)
    const missing = []
    while (!existsSync(current)) {
        const parent = path.dirname(current)
        if (parent === current) break
        missing.unshift(path.basename(current))
        current = parent
    }
    const resolved = path.resolve(physicalPath(current), ...missing)
    return resolved
}

/** Contencao por componentes: igual ou descendente, sem prefixo textual frouxo. */
export function isContained(rootReal, targetReal) {
    const relative = path.relative(rootReal, targetReal)
    return relative === '' || (relative !== '..' && !relative.startsWith('..' + path.sep) && !path.isAbsolute(relative))
}

/**
 * Valida e devolve o caminho FISICO do destino. `rootReal` deve vir de realRoot()
 * quando o chamador for reutilizar a raiz em varias validacoes.
 */
export function assertInsideRealRoot(rootReal, target, label, failureCode = 'PATH_ESCAPE') {
    const targetReal = realTarget(target)
    if (!isContained(rootReal, targetReal)) {
        throw new Error(`${failureCode}: ${label} fora da raiz: ${target}`)
    }
    return targetReal
}

export function assertInsideRoot(root, target, label, failureCode = 'PATH_ESCAPE') {
    return assertInsideRealRoot(realRoot(root), target, label, failureCode)
}
