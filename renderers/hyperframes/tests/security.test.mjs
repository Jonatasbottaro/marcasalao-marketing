// Testes de confinamento (RIP-01/B17) e politica de referencias (RIP-03/B19).
// Reproduzem os cenarios negativos em sandbox DENTRO da raiz do checkout.
// Uso: node --test renderers/hyperframes/tests/security.test.mjs
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { cpSync, mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

import { assertInsideRealRoot, isContained, realRoot, realTarget } from '../adapter/paths.mjs'
import { classifyReference, hashNativeProject, validateReference } from '../adapter/native-project.mjs'
import { stageAssets } from '../adapter/compose.mjs'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..', '..', '..')
const BASE = path.join(ROOT, '.workspace', 'tmp', 'hf005', 'security-fixtures')

function fixture(name) {
    mkdirSync(BASE, { recursive: true })
    const dir = mkdtempSync(path.join(BASE, name + '-'))
    return dir
}

function linkedDir(target, link) {
    // junction no Windows nao exige privilegio administrativo; symlink no POSIX.
    symlinkSync(target, link, process.platform === 'win32' ? 'junction' : 'dir')
}

function png() {
    return Buffer.from('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000a49444154789c6360000002000154a24f5f0000000049454e44ae426082', 'hex')
}

test('RIP-01: caminho interno legitimo e aceito e normalizado', () => {
    const dir = fixture('inside')
    const root = path.join(dir, 'allowed-root')
    mkdirSync(root, { recursive: true })
    const target = path.join(root, 'sub', 'nao-existe', 'video.mp4')
    assert.equal(assertInsideRealRoot(realRoot(root), target, 'out'), realTarget(target))
})

test('RIP-01: traversal e caminho absoluto externo sao reprovados', () => {
    const dir = fixture('escape')
    const root = path.join(dir, 'allowed-root')
    mkdirSync(root, { recursive: true })
    assert.throws(() => assertInsideRealRoot(realRoot(root), path.join(root, '..', 'outside', 'x.mp4'), 'out'), /PATH_ESCAPE/)
    assert.throws(() => assertInsideRealRoot(realRoot(root), path.join(dir, 'outside', 'x.mp4'), 'out'), /PATH_ESCAPE/)
})

test('RIP-01: junction/symlink interno apontando para fora e reprovado', (t) => {
    const dir = fixture('link-out')
    const root = path.join(dir, 'allowed-root')
    const outside = path.join(dir, 'outside-root')
    mkdirSync(root, { recursive: true })
    mkdirSync(outside, { recursive: true })
    const link = path.join(root, 'linked-dir')
    try {
        linkedDir(outside, link)
    } catch (error) {
        t.skip('ambiente nao permite criar junction/symlink: ' + String(error.message))
        return
    }
    // O caminho textual esta dentro da raiz; o fisico nao esta.
    assert.equal(isContained(realRoot(root), path.resolve(link, 'x.mp4')), true)
    assert.throws(() => assertInsideRealRoot(realRoot(root), path.join(link, 'x.mp4'), 'out'), /PATH_ESCAPE/)
})

test('RIP-01: link interno apontando para outro diretorio interno e aceito', (t) => {
    const dir = fixture('link-in')
    const root = path.join(dir, 'allowed-root')
    const realDir = path.join(root, 'real-dir')
    mkdirSync(realDir, { recursive: true })
    writeFileSync(path.join(realDir, 'a.png'), png())
    const link = path.join(root, 'link-interno')
    try {
        linkedDir(realDir, link)
    } catch (error) {
        t.skip('ambiente nao permite criar junction/symlink: ' + String(error.message))
        return
    }
    assert.equal(assertInsideRealRoot(realRoot(root), path.join(link, 'a.png'), 'out'), path.join(realDir, 'a.png'))
})

test('RIP-01: raiz alcancada por link e normalizada pela forma fisica', (t) => {
    const dir = fixture('root-link')
    const root = path.join(dir, 'root')
    mkdirSync(root, { recursive: true })
    const alias = path.join(dir, 'alias')
    try {
        linkedDir(root, alias)
    } catch (error) {
        t.skip('ambiente nao permite criar junction/symlink: ' + String(error.message))
        return
    }
    assert.equal(assertInsideRealRoot(realRoot(alias), path.join(root, 'a.png'), 'out'), path.join(root, 'a.png'))
})

test('RIP-01: stageAssets recusa midia via link externo e beatId com traversal', (t) => {
    const dir = fixture('stage')
    const root = path.join(dir, 'root')
    const outside = path.join(dir, 'outside')
    mkdirSync(root, { recursive: true })
    mkdirSync(outside, { recursive: true })
    writeFileSync(path.join(outside, 'foto.png'), png())
    const link = path.join(root, 'midia-link')
    try {
        linkedDir(outside, link)
    } catch (error) {
        t.skip('ambiente nao permite criar junction/symlink: ' + String(error.message))
        return
    }
    assert.throws(
        () => stageAssets([{ beatId: 'hook', mediaPath: 'midia-link/foto.png' }], root, path.join(root, 'work')),
        /PATH_ESCAPE/,
    )
    assert.throws(
        () => stageAssets([{ beatId: '../escape', mediaPath: 'midia-link/foto.png' }], root, path.join(root, 'work')),
        /ASSET_BEAT_ID_INVALID/,
    )
})

test('RIP-01: stageAssets copia midia interna legitima e deduplica', () => {
    const dir = fixture('stage-ok')
    const root = path.join(dir, 'root')
    mkdirSync(path.join(root, 'media'), { recursive: true })
    writeFileSync(path.join(root, 'media', 'foto.png'), png())
    const staged = stageAssets(
        [{ beatId: 'hook', mediaPath: 'media/foto.png' }, { beatId: 'cta', mediaPath: 'media/foto.png' }],
        root,
        path.join(root, 'work'),
    )
    assert.equal(staged.get('hook').file, 'assets/hook.png')
    assert.equal(staged.get('cta').file, 'assets/hook.png')
})

test('RIP-03: data URI de imagem/fonte e aceita; conteudo ativo e recusado', () => {
    const dir = fixture('data')
    const root = path.join(dir, 'root')
    mkdirSync(root, { recursive: true })
    const file = path.join(root, 'index.html')
    const img = 'data:image/png;base64,' + png().toString('base64')
    assert.equal(classifyReference(img).kind, 'data')
    assert.doesNotThrow(() => validateReference(root, root, img, file))
    assert.equal(classifyReference('data:text/html,<script>alert(1)</script>').kind, 'unsupported-data')
    assert.equal(classifyReference('data:image/svg+xml,<svg onload="alert(1)"></svg>').kind, 'unsupported-data')
    assert.equal(classifyReference('data:application/javascript,alert(1)').kind, 'unsupported-data')
    const huge = 'data:image/png;base64,' + 'A'.repeat(3 * 1024 * 1024)
    assert.equal(classifyReference(huge).kind, 'unsupported-data')
})

test('RIP-03: blob e aceito fora de contexto executavel e recusado em script/import', () => {
    const dir = fixture('blob')
    const root = path.join(dir, 'root')
    mkdirSync(root, { recursive: true })
    const file = path.join(root, 'index.html')
    assert.doesNotThrow(() => validateReference(root, root, 'blob:https://local/123', file))
    assert.throws(() => validateReference(root, root, 'blob:https://local/123', file, { executable: true }), /NATIVE_BLOB_EXECUTABLE_CONTEXT/)
})

test('RIP-03: protocolos remotos e desconhecidos sao reprovados', () => {
    const dir = fixture('protocols')
    const root = path.join(dir, 'root')
    mkdirSync(root, { recursive: true })
    const file = path.join(root, 'index.html')
    for (const ref of ['https://example.com/a.png', 'HTTP://example.com/a.png', '//example.com/a.png']) {
        assert.throws(() => validateReference(root, root, ref, file), /NATIVE_REMOTE_DEPENDENCY/)
    }
    assert.throws(() => validateReference(root, root, 'javascript:alert(1)', file), /NATIVE_PROTOCOL_UNSUPPORTED/)
    assert.throws(() => validateReference(root, root, 'vbscript:msgbox(1)', file), /NATIVE_PROTOCOL_UNSUPPORTED/)
    assert.throws(() => validateReference(root, root, 'about:blank', file), /NATIVE_PROTOCOL_UNSUPPORTED/)
})

test('RIP-03: caminho local com query funciona e traversal/link externo e bloqueado', (t) => {
    const dir = fixture('local')
    const root = path.join(dir, 'root')
    const outside = path.join(dir, 'outside')
    mkdirSync(path.join(root, 'media'), { recursive: true })
    mkdirSync(outside, { recursive: true })
    writeFileSync(path.join(root, 'media', 'foto.png'), png())
    writeFileSync(path.join(outside, 'segredo.png'), png())
    const file = path.join(root, 'index.html')
    assert.doesNotThrow(() => validateReference(root, root, 'media/foto.png?v=2#x', file))
    assert.throws(() => validateReference(root, root, '../outside/segredo.png', file), /NATIVE_PATH_ESCAPE/)
    const link = path.join(root, 'link-externo')
    try {
        linkedDir(outside, link)
    } catch (error) {
        t.skip('ambiente nao permite criar junction/symlink: ' + String(error.message))
        return
    }
    assert.throws(() => validateReference(root, root, 'link-externo/segredo.png', file), /NATIVE_PATH_ESCAPE/)
})

test('RIP-03: file URL interna e aceita, externa e recusada', () => {
    const dir = fixture('fileurl')
    const root = path.join(dir, 'root')
    mkdirSync(path.join(root, 'media'), { recursive: true })
    writeFileSync(path.join(root, 'media', 'foto.png'), png())
    const file = path.join(root, 'index.html')
    const inside = new URL('file:///' + path.join(root, 'media', 'foto.png').replaceAll('\\', '/')).href
    assert.doesNotThrow(() => validateReference(root, root, inside, file))
    const outsidePath = path.join(dir, 'fora.png')
    writeFileSync(outsidePath, png())
    const outside = new URL('file:///' + outsidePath.replaceAll('\\', '/')).href
    assert.throws(() => validateReference(root, root, outside, file), /NATIVE_PATH_ESCAPE/)
})

test('RIP-03: fragmento e vazio sao ignorados; asset ausente reprova', () => {
    const dir = fixture('missing')
    const root = path.join(dir, 'root')
    mkdirSync(root, { recursive: true })
    const file = path.join(root, 'index.html')
    assert.doesNotThrow(() => validateReference(root, root, '#ancora', file))
    assert.doesNotThrow(() => validateReference(root, root, '   ', file))
    assert.throws(() => validateReference(root, root, 'nao-existe.png', file), /NATIVE_ASSET_MISSING/)
})
test('ACH-01: hash do projeto nativo e estavel entre checkout LF e CRLF', () => {
    const dir = fixture('hash-eol')
    const lf = path.join(dir, 'lf')
    const crlf = path.join(dir, 'crlf')
    mkdirSync(path.join(lf, 'vendor'), { recursive: true })
    mkdirSync(path.join(crlf, 'vendor'), { recursive: true })
    const html = '<div data-composition-id="main"></div>\n<p>texto</p>\n'
    const gsap = '// vendor\nvar x = 1\n'
    writeFileSync(path.join(lf, 'index.html'), html)
    writeFileSync(path.join(crlf, 'index.html'), html.replaceAll('\n', '\r\n'))
    writeFileSync(path.join(lf, 'vendor', 'gsap.min.js'), gsap)
    writeFileSync(path.join(crlf, 'vendor', 'gsap.min.js'), gsap)
    assert.equal(hashNativeProject(lf).sha256, hashNativeProject(crlf).sha256)
})

test('ACH-01: bytes de midia e JS vendorizado continuam significativos no hash', () => {
    const dir = fixture('hash-bytes')
    const a = path.join(dir, 'a')
    const b = path.join(dir, 'b')
    mkdirSync(path.join(a, 'vendor'), { recursive: true })
    mkdirSync(path.join(b, 'vendor'), { recursive: true })
    writeFileSync(path.join(a, 'index.html'), '<div></div>\n')
    writeFileSync(path.join(b, 'index.html'), '<div></div>\n')
    writeFileSync(path.join(a, 'vendor', 'gsap.min.js'), 'var x = 1\n')
    writeFileSync(path.join(b, 'vendor', 'gsap.min.js'), 'var x = 2\n')
    assert.notEqual(hashNativeProject(a).sha256, hashNativeProject(b).sha256)
})

test('HF-006 G7: projeto nativo NS-001 HF v1 esta pinado na allowlist do tenant', () => {
    const project = path.join(ROOT, 'renderers', 'hyperframes', 'compositions', 'marca-salao', 'ns001-hf-v1')
    const guardrails = JSON.parse(readFileSync(path.join(ROOT, 'tenants', 'marca-salao', 'guardrails.json'), 'utf8'))
    const frozen = hashNativeProject(project)
    assert.ok(
        guardrails.hyperframes.nativeProjectSha256Allowlist.includes(frozen.sha256),
        `hash do projeto nativo mudou sem nova revisao: ${frozen.sha256}`,
    )
})

test('HF-006 G7: alteracao nao revisada no projeto NS-001 sai da allowlist', () => {
    const project = path.join(ROOT, 'renderers', 'hyperframes', 'compositions', 'marca-salao', 'ns001-hf-v1')
    const guardrails = JSON.parse(readFileSync(path.join(ROOT, 'tenants', 'marca-salao', 'guardrails.json'), 'utf8'))
    const dir = fixture('ns001-alterado')
    const changed = path.join(dir, 'ns001-hf-v1')
    cpSync(project, changed, { recursive: true })
    writeFileSync(path.join(changed, 'narration-pt-br.txt'),
        readFileSync(path.join(changed, 'narration-pt-br.txt'), 'utf8') + '\nalteracao nao revisada\n')
    const mutated = hashNativeProject(changed)
    assert.ok(!guardrails.hyperframes.nativeProjectSha256Allowlist.includes(mutated.sha256))
})

// Bytes de JS vendorizado sao significativos no hash (ACH-01). Sem -text,
// core.autocrlf=true entrega CRLF no Windows e LF no ubuntu para o mesmo commit.
test('HF-006 G7: vendor JS do NS-001 tem bytes canonicos no Git (sem conversao de EOL)', () => {
    const rel = 'renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/vendor/gsap.min.js'
    const out = execFileSync('git', ['check-attr', 'text', '--', rel], { cwd: ROOT, encoding: 'utf8' })
    assert.match(out, /text: unset/, `vendor JS sujeito a conversao de EOL: ${out.trim()}`)
})
