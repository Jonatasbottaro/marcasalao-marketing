#!/usr/bin/env node
/**
 * hf_adapter.mjs — orquestrador do adaptador HyperFrames (HF-001, F6/F10).
 *
 * Entrada: um perfil compilado do render_bridge (--video-request), o tenant e a
 * raiz do projeto. Fluxo: carga de identidade/guardrails -> validacao textual ->
 * materializacao da composicao -> hyperframes check -> hyperframes render ->
 * verificacao ffprobe (VIDEO CLEAN: 0 streams de audio) -> veredito JSON.
 *
 * Modo --still (F10): em vez do render de video, captura um quadro PNG pelo
 * caminho oficial `hyperframes snapshot` no instante com entradas concluidas e
 * verifica codec/geometria por ffprobe. Video e imagem estatica nao sao
 * equivalentes: o still nao passa por encode H.264 nem por checagem de duracao.
 *
 * Uso (sempre via wrapper com env confinado):
 *   bash renderers/hyperframes/scripts/hf-adapter.sh \
 *     --profile-json <perfil.json> --root <raiz> --tenant marca-salao \
 *     --workdir <dir> --out <video.mp4> [--quality draft|looks|delivery] [--skip-render] \
 *     [--still]
 *
 * Exit codes: 0 ok; 2 uso; 3 entrada/guardrails; 4 check; 5 render/snapshot; 6 ffprobe.
 */

import { readFileSync, existsSync, readdirSync, copyFileSync, realpathSync, lstatSync, rmSync, writeSync, appendFileSync } from 'node:fs'
import { spawnSync } from 'node:child_process'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

import { loadTenant, resolveVideoTokens, validateGuardrails, validateNativeProjectHash } from './tenant.mjs'
import { composeProject } from './compose.mjs'
import { hashNativeProject, prepareNativeProject } from './native-project.mjs'
import { stageNativeProjectWithMedia } from './media-binding.mjs'
import { assertInsideRealRoot, realRoot } from './paths.mjs'

const RUNTIME_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const HF_CLI = path.join(RUNTIME_DIR, 'node_modules', 'hyperframes', 'bin', 'hyperframes.mjs')
// RIP-02: preload que confina o Chromium a um proxy local negando todo destino
// fora de loopback. PRODUCER_RESTRICT_PAGE_NETWORK sozinho nao bloqueia DNS publico.
const NETWORK_GUARD_PRELOAD = path.join(RUNTIME_DIR, 'adapter', 'page-network-guard.cjs')

function emit(payload, exitCode) {
    // C1 (HF-005.7): escrita sincrona no fd 1. process.stdout.write e assincrono e,
    // em pipes do Windows, o buffer podia nao ser drenado antes de process.exit(),
    // deixando o wrapper Python sem veredito (adapterVerdict null) justamente no
    // caminho de erro nao tratado (exit 1). writeSync garante a entrega antes do exit.
    writeSync(1, JSON.stringify(payload) + '\n')
    process.exitCode = exitCode
}

let diagTarget = null

function configureDiagnostic(root) {
    const target = process.env.HF005_DIAG
    if (!target) return
    const workspace = assertInsideRealRoot(root, path.join(root, '.workspace'), 'diagnostico')
    let resolved = path.resolve(target)
    try {
        resolved = realpathSync(resolved)
    } catch (error) {
        if (error.code !== 'ENOENT') throw error
        let targetExists = false
        try {
            lstatSync(resolved)
            targetExists = true
        } catch (statError) {
            if (statError.code !== 'ENOENT') throw statError
        }
        if (targetExists) throw error
        resolved = assertInsideRealRoot(workspace, resolved, 'diagnostico')
    }
    resolved = assertInsideRealRoot(workspace, resolved, 'diagnostico')
    if (existsSync(resolved) && !lstatSync(resolved).isFile()) {
        throw new Error('HF005_DIAG nao e um arquivo regular')
    }
    diagTarget = resolved
}

// HF-005.9 (C1): checkpoints de diagnostico, estritamente gated por HF005_DIAG
// (caminho de arquivo). Escrita sincrona (appendFileSync) para sobreviver a
// encerramento abrupto (STATUS_BREAKPOINT) sem depender de stdout. Nao inclui
// segredos: apenas nomes de etapa e codigos de status nao sensiveis.
function diag(marker) {
    if (!diagTarget) return
    try {
        appendFileSync(diagTarget, `${Date.now()} ${marker}\n`)
    } catch { /* diagnostico nunca pode derrubar o fluxo */ }
}

// C1 (HF-005.7): um throw nao tratado (síncrono ou rejeicao de promessa) antes de
// qualquer emit() deixava o wrapper Python sem veredito (adapterVerdict null) e com
// stderr vazio no Windows. Aqui garantimos um veredito estruturado com o codigo
// causal preservado (nao um ADAPTER_FAILED generico): o detail carrega a mensagem e
// o fim do stack, sem segredos. Os codigos de falha especificos (2..6) seguem nos
// pontos de emit() existentes e nao chegam aqui.
function reportUncaught(label, error) {
    const message = String((error && error.message) || error)
    const stack = String((error && error.stack) || '')
    const detail = (message + (stack ? '\n' + stack.split('\n').slice(0, 6).join('\n') : '')).slice(-4000)
    emit({ ok: false, failureCode: 'ADAPTER_FAILED', error: `${label}: ${message}`, detail }, 1)
    process.exit(1)
}
process.on('uncaughtException', (error) => reportUncaught('excecao nao tratada', error))
process.on('unhandledRejection', (error) => reportUncaught('rejeicao nao tratada', error))

function parseArgs(argv) {
    const args = {
        profileJson: null,
        root: process.cwd(),
        tenant: null,
        workdir: null,
        nativeProject: null,
        variablesFile: null,
        mediaBindings: null,
        out: null,
        quality: 'draft',
        skipRender: false,
        skipCheck: false,
        still: false,
    }
    for (let i = 0; i < argv.length; i++) {
        const arg = argv[i]
        if (arg === '--profile-json' && i + 1 < argv.length) args.profileJson = argv[++i]
        else if (arg === '--root' && i + 1 < argv.length) args.root = argv[++i]
        else if (arg === '--tenant' && i + 1 < argv.length) args.tenant = argv[++i]
        else if (arg === '--workdir' && i + 1 < argv.length) args.workdir = argv[++i]
        else if (arg === '--native-project' && i + 1 < argv.length) args.nativeProject = argv[++i]
        else if (arg === '--variables-file' && i + 1 < argv.length) args.variablesFile = argv[++i]
        else if (arg === '--media-bindings' && i + 1 < argv.length) args.mediaBindings = argv[++i]
        else if (arg === '--out' && i + 1 < argv.length) args.out = argv[++i]
        else if (arg === '--quality' && i + 1 < argv.length) args.quality = argv[++i]
        else if (arg === '--skip-render') args.skipRender = true
        else if (arg === '--skip-check') args.skipCheck = true
        else if (arg === '--still') args.still = true
        else {
            process.stderr.write(`erro: flag desconhecida: ${arg}\n`)
            process.exit(2)
        }
    }
    if (!args.profileJson || !args.tenant || !args.workdir) {
        process.stderr.write('uso: hf_adapter.mjs --profile-json <perfil.json> --root <raiz> --tenant <id> --workdir <dir> [--native-project <dir>] [--out <mp4|png>] [--quality draft|looks|delivery] [--skip-render] [--skip-check] [--still]\n')
        process.exit(2)
    }
    if (!['draft', 'looks', 'delivery'].includes(args.quality)) {
        process.stderr.write('erro: --quality aceita draft|looks|delivery\n')
        process.exit(2)
    }
    if (!args.skipRender && !args.out) {
        process.stderr.write('erro: --out e obrigatorio sem --skip-render\n')
        process.exit(2)
    }
    if (args.still && args.out && !args.out.endsWith('.png')) {
        process.stderr.write('erro: no modo --still a saida --out deve ser um arquivo .png\n')
        process.exit(2)
    }
    return args
}

/** Confinamento fisico (RIP-01): symlink/junction nunca contornam a raiz logica. */
function insideRoot(rootReal, target, label) {
    try {
        return assertInsideRealRoot(rootReal, target, label)
    } catch (error) {
        emit({ ok: false, failureCode: 'PATH_ESCAPE', subject: label, path: target, detail: String(error.message ?? error) }, 3)
        process.exit(3)
    }
}

/** O produtor le este mesmo conjunto de valores em resolveRestrictPageNetwork(). */
const RESTRICT_ON = new Set(['true', '1', 'yes', 'on'])

function networkRestricted() {
    return RESTRICT_ON.has(String(process.env.PRODUCER_RESTRICT_PAGE_NETWORK ?? '').trim().toLowerCase())
}

function runCommand(bin, args, cwd) {
    // Windows: shims de node_modules/.bin nao sao executaveis; o CLI e um modulo
    // ESM do proprio pacote, entao o spawn e sempre [node, cli.mjs, ...args].
    const isCli = bin === HF_CLI
    const argv = isCli ? [process.execPath, bin, ...args] : [bin, ...args]
    const env = isCli
        ? { ...process.env, NODE_OPTIONS: [process.env.NODE_OPTIONS, '--require', JSON.stringify(NETWORK_GUARD_PRELOAD.replace(/\\/g, '/'))].filter(Boolean).join(' ') }
        : process.env
    const result = spawnSync(argv[0], argv.slice(1), { cwd, encoding: 'utf8', maxBuffer: 32 * 1024 * 1024, env })
    return {
        status: result.status,
        stdout: result.stdout ?? '',
        stderr: result.stderr ?? '',
        error: result.error ? String(result.error) : null,
    }
}

function tail(text, lines = 20) {
    const parts = String(text).trim().split(/\r?\n/)
    return parts.slice(-lines).join('\n')
}

function nativeMetadata(composed) {
    if (!composed.nativeProject) return {}
    return {
        nativeProject: true,
        nativeSlots: composed.nativeSlots,
        motionSidecars: composed.motionSidecars,
        projectHash: composed.projectHash,
        projectFileCount: composed.projectFileCount,
    }
}

function verifyNativeProjectUnchanged(composed) {
    if (!composed.nativeProject) return
    const current = hashNativeProject(composed.projectDir)
    if (current.sha256 !== composed.projectHash) {
        emit({
            ok: false,
            failureCode: 'NATIVE_PROJECT_MUTATED',
            expectedHash: composed.projectHash,
            actualHash: current.sha256,
        }, 5)
        process.exit(5)
    }
}

function ffprobeStreams(outAbs) {
    const probe = runCommand('ffprobe', [
        '-v', 'error',
        '-show_entries', 'stream=codec_type,codec_name,width,height',
        '-show_entries', 'format=duration',
        '-of', 'json',
        outAbs,
    ], path.dirname(outAbs))
    if (probe.status !== 0) {
        return { ok: false, failureCode: 'FFPROBE_FAILED', detail: tail(probe.stderr || probe.stdout) }
    }
    let parsed
    try {
        parsed = JSON.parse(probe.stdout)
    } catch {
        return { ok: false, failureCode: 'FFPROBE_OUTPUT_INVALID', detail: tail(probe.stdout) }
    }
    const streams = parsed.streams ?? []
    const video = streams.filter((s) => s.codec_type === 'video')
    const audio = streams.filter((s) => s.codec_type === 'audio')
    return { ok: true, video, audio, durationSeconds: Number(parsed.format?.duration ?? 0) }
}

/** Verificacao do PNG capturado (F10): codec png e geometria exata; sem duracao. */
function ffprobeStill(pngAbs) {
    const probe = runCommand('ffprobe', [
        '-v', 'error',
        '-show_entries', 'stream=codec_name,width,height',
        '-of', 'json',
        pngAbs,
    ], path.dirname(pngAbs))
    if (probe.status !== 0) {
        return { ok: false, failureCode: 'FFPROBE_FAILED', detail: tail(probe.stderr || probe.stdout) }
    }
    let parsed
    try {
        parsed = JSON.parse(probe.stdout)
    } catch {
        return { ok: false, failureCode: 'FFPROBE_OUTPUT_INVALID', detail: tail(probe.stdout) }
    }
    const stream = (parsed.streams ?? [])[0]
    if (!stream) {
        return { ok: false, failureCode: 'FFPROBE_STREAM_MISSING', detail: tail(probe.stdout) }
    }
    return { ok: true, codec: stream.codec_name, width: stream.width, height: stream.height }
}

const args = parseArgs(process.argv.slice(2))
const rootAbs = realRoot(args.root)
try {
    configureDiagnostic(rootAbs)
} catch (error) {
    emit({ ok: false, failureCode: 'PATH_ESCAPE', subject: 'diagnostico', detail: String(error.message ?? error) }, 3)
    process.exit(3)
}
diag('ADAPTER_ENTRY')
diag('ARGUMENTS_VALIDATED')
// RIP-02: falhar fechado quando o processo que abre o navegador nao esta com a
// restricao de rede do produtor ativa. A variavel e lida pelo proprio CLI.
if ((!args.skipCheck || !args.skipRender) && !existsSync(NETWORK_GUARD_PRELOAD)) {
    emit({ ok: false, failureCode: 'NETWORK_GUARD_MISSING', path: NETWORK_GUARD_PRELOAD }, 3)
    process.exit(3)
}
if ((!args.skipCheck || !args.skipRender) && !networkRestricted()) {
    emit({
        ok: false,
        failureCode: 'NETWORK_GUARD_DISABLED',
        detail: 'PRODUCER_RESTRICT_PAGE_NETWORK deve estar true|1|yes|on para check/snapshot/render',
    }, 3)
    process.exit(3)
}
const workdirAbs = insideRoot(rootAbs, args.workdir, 'workdir')
const nativeProjectAbs = args.nativeProject
    ? insideRoot(rootAbs, args.nativeProject, 'native-project')
    : null
if (nativeProjectAbs && !existsSync(nativeProjectAbs)) {
    emit({ ok: false, failureCode: 'NATIVE_PROJECT_MISSING', path: nativeProjectAbs }, 3)
    process.exit(3)
}
if (nativeProjectAbs && realpathSync(nativeProjectAbs) !== realpathSync(workdirAbs)) {
    emit({ ok: false, failureCode: 'NATIVE_WORKDIR_MISMATCH', nativeProject: nativeProjectAbs, workdir: workdirAbs }, 2)
    process.exit(2)
}
const outAbs = args.out ? insideRoot(rootAbs, args.out, 'out') : null

let profile
try {
    profile = JSON.parse(readFileSync(path.resolve(args.profileJson), 'utf8'))
} catch {
    emit({ ok: false, failureCode: 'PROFILE_JSON_INVALID' }, 3)
    process.exit(3)
}
if (profile.status !== 'compiled' || !profile.plan) {
    emit({ ok: false, failureCode: 'PROFILE_NOT_COMPILED', profileId: profile.profileId ?? null, failureCodeFromCompiler: profile.failureCode ?? null }, 3)
    process.exit(3)
}

let tenant
try {
    tenant = loadTenant(rootAbs, args.tenant)
} catch (error) {
    emit({ ok: false, failureCode: String(error.message ?? error).split(':')[0], detail: String(error.message ?? error) }, 3)
    process.exit(3)
}

let tokens
try {
    tokens = resolveVideoTokens(tenant)
} catch (error) {
    emit({ ok: false, failureCode: String(error.message ?? error).split(':')[0], detail: String(error.message ?? error) }, 3)
    process.exit(3)
}

// Enrique os beats com o tipo de midia (composition.scenes carrega type por cena).
const typeByScene = new Map((profile.composition?.scenes ?? []).map((scene) => [scene.id, scene.type]))
for (const beat of profile.plan.beats) {
    beat.mediaType = typeByScene.get(beat.beatId) ?? 'image'
}

const violations = validateGuardrails(tenant, profile.plan.beats)
if (violations.length > 0) {
    emit({
        ok: false,
        failureCode: 'GUARDRAILS_VIOLATION',
        tenant: args.tenant,
        violations,
    }, 3)
    process.exit(3)
}

let composed
diag('COMPOSE_STARTED')
try {
    composed = nativeProjectAbs
        ? prepareNativeProject({ projectDir: nativeProjectAbs, profilePlan: profile.plan })
        : composeProject({ profile, tokens, root: rootAbs, workdir: workdirAbs, still: args.still })
} catch (error) {
    emit({ ok: false, failureCode: String(error.message ?? error).split(':')[0], detail: String(error.message ?? error) }, 3)
    process.exit(3)
}
diag('COMPOSE_COMPLETED')

if (composed.nativeProject && !validateNativeProjectHash(tenant, composed.projectHash)) {
    emit({
        ok: false,
        failureCode: 'NATIVE_PROJECT_HASH_NOT_ALLOWED',
        tenant: args.tenant,
        projectHash: composed.projectHash,
        detail: 'projeto nativo exige hash tecnicamente revisado na allowlist do tenant; alteracoes exigem nova revisao',
    }, 3)
    process.exit(3)
}

let activeWorkdir = workdirAbs
let activeVarsAbs = args.variablesFile ? insideRoot(rootAbs, args.variablesFile, 'variables file') : null
let boundSlots = []
let cleanupMediaStage = () => {}

if (composed.nativeProject && args.mediaBindings) {
    let bindingsPayload
    try {
        const bindingsPath = insideRoot(rootAbs, args.mediaBindings, 'media-bindings')
        bindingsPayload = JSON.parse(readFileSync(bindingsPath, 'utf8'))
    } catch (error) {
        emit({ ok: false, failureCode: 'MEDIA_BINDING_INVALID', detail: String(error.message ?? error) }, 3)
        process.exit(3)
    }
    try {
        const staged = stageNativeProjectWithMedia({
            nativeProjectDir: nativeProjectAbs,
            root: rootAbs,
            bindings: bindingsPayload,
            variablesFile: activeVarsAbs,
        })
        activeWorkdir = staged.stageDir
        activeVarsAbs = staged.variablesFile
        boundSlots = staged.boundSlots
        cleanupMediaStage = staged.cleanup
        process.on('exit', () => cleanupMediaStage())
    } catch (error) {
        const msg = String(error.message ?? error)
        emit({ ok: false, failureCode: msg.split(':')[0] || 'MEDIA_BINDING_FAILED', detail: msg }, 3)
        process.exit(3)
    }
}

try {
if (!args.skipCheck) {
    if (!existsSync(HF_CLI)) {
        emit({ ok: false, failureCode: 'HF_BINARY_MISSING', path: HF_CLI }, 4)
        process.exit(4)
    }
    diag('CHECK_STARTED')
    const check = runCommand(HF_CLI, ['check'], activeWorkdir)
    diag('CHECK_COMPLETED:' + String(check.status))
    if (check.status !== 0) {
        emit({
            ok: false,
            failureCode: 'HF_CHECK_FAILED',
            exitCode: check.status,
            detail: [check.error, tail(check.stderr || check.stdout, 40)].filter(Boolean).join('\n') || 'check sem stderr',
        }, 4)
        process.exit(4)
    }
}

if (args.skipRender) {
    verifyNativeProjectUnchanged(composed)
    emit({
        ok: true,
        adapter: 'hyperframes',
        caseId: profile.caseId,
        profileId: profile.profileId,
        rendered: false,
        workdir: workdirAbs,
        narrationFile: composed.narrationFile ?? path.join(workdirAbs, 'narracao.txt'),
        geometry: composed.geometry,
        totalSeconds: composed.totalSeconds,
        beats: composed.beats,
        quality: args.quality,
        still: args.still,
        ...nativeMetadata(composed),
    }, 0)
    process.exit(0)
}

// F10 — still: captura de quadro PNG pelo caminho oficial (hyperframes snapshot)
// no instante de entradas concluidas; sem encode de video e sem checagem de duracao.
if (args.still) {
    // Revalida no momento do uso: o diretorio pode ter sido trocado por link apos a checagem inicial.
    const snapDir = insideRoot(rootAbs, path.join(workdirAbs, '.still-capture'), 'snapshot dir')
    rmSync(snapDir, { recursive: true, force: true })
    const snapshot = runCommand(HF_CLI, [
        'snapshot',
        '--at', String(composed.stillAtSeconds),
        '--no-end',
        '--keep',
        '--output', snapDir,
        '--json',
    ], activeWorkdir)
    if (snapshot.status !== 0) {
        emit({
            ok: false,
            failureCode: 'HF_SNAPSHOT_FAILED',
            exitCode: snapshot.status,
            detail: tail(snapshot.stderr || snapshot.stdout, 40),
        }, 5)
        process.exit(5)
    }
    let pngs = []
    try {
        pngs = readdirSync(snapDir).filter((file) => file.toLowerCase().endsWith('.png'))
    } catch { /* diretorio ausente cai na verificacao abaixo */ }
    if (pngs.length !== 1) {
        emit({ ok: false, failureCode: 'HF_SNAPSHOT_OUTPUT_INVALID', pngCount: pngs.length }, 5)
        process.exit(5)
    }
    const captured = path.join(snapDir, pngs[0])
    const probe = ffprobeStill(captured)
    if (!probe.ok) {
        emit({ ok: false, failureCode: probe.failureCode, detail: probe.detail }, 6)
        process.exit(6)
    }
    if (probe.codec !== 'png') {
        emit({ ok: false, failureCode: 'FFPROBE_CODEC', expected: 'png', actual: probe.codec }, 6)
        process.exit(6)
    }
    if (probe.width !== composed.geometry.width || probe.height !== composed.geometry.height) {
        emit({
            ok: false,
            failureCode: 'FFPROBE_GEOMETRY_MISMATCH',
            expected: composed.geometry,
            actual: { width: probe.width, height: probe.height },
        }, 6)
        process.exit(6)
    }
    const stillOut = insideRoot(rootAbs, outAbs, 'out')
    copyFileSync(captured, stillOut)
    rmSync(snapDir, { recursive: true, force: true })
    verifyNativeProjectUnchanged(composed)
    emit({
        ok: true,
        adapter: 'hyperframes',
        kind: 'still',
        caseId: profile.caseId,
        profileId: profile.profileId,
        rendered: true,
        outputPath: stillOut,
        codec: 'png',
        geometry: { width: probe.width, height: probe.height },
        captureSeconds: composed.stillAtSeconds,
        quality: args.quality,
        workdir: workdirAbs,
        narrationFile: composed.narrationFile ?? path.join(workdirAbs, 'narracao.txt'),
        beats: composed.beats,
        ...nativeMetadata(composed),
    }, 0)
    process.exit(0)
}

const videoOut = insideRoot(rootAbs, outAbs, 'out')
const renderArgs = ['render', '--quality', args.quality, '--output', videoOut]
if (activeVarsAbs) renderArgs.push('--variables-file', activeVarsAbs)
diag('RENDER_STARTED')
const render = runCommand(HF_CLI, renderArgs, activeWorkdir)
diag('RENDER_COMPLETED:' + String(render.status))
if (render.status !== 0) {
    emit({
        ok: false,
        failureCode: 'HF_RENDER_FAILED',
        exitCode: render.status,
        detail: tail(render.stderr || render.stdout, 40),
    }, 5)
    process.exit(5)
}

const probe = ffprobeStreams(videoOut)
if (!probe.ok) {
    emit({ ok: false, failureCode: probe.failureCode, detail: probe.detail }, 6)
    process.exit(6)
}
if (probe.video.length !== 1) {
    emit({ ok: false, failureCode: 'FFPROBE_VIDEO_STREAMS', videoStreams: probe.video.length }, 6)
    process.exit(6)
}
if (probe.audio.length !== 0) {
    emit({ ok: false, failureCode: 'FFPROBE_AUDIO_PRESENT', audioStreams: probe.audio.length, policy: 'VIDEO_CLEAN' }, 6)
    process.exit(6)
}
const video = probe.video[0]
if (video.width !== composed.geometry.width || video.height !== composed.geometry.height) {
    emit({
        ok: false,
        failureCode: 'FFPROBE_GEOMETRY_MISMATCH',
        expected: composed.geometry,
        actual: { width: video.width, height: video.height },
    }, 6)
    process.exit(6)
}
const durationDelta = Math.abs(probe.durationSeconds - composed.totalSeconds)
if (durationDelta > 0.5) {
    emit({
        ok: false,
        failureCode: 'FFPROBE_DURATION_MISMATCH',
        expectedSeconds: composed.totalSeconds,
        actualSeconds: probe.durationSeconds,
    }, 6)
    process.exit(6)
}

verifyNativeProjectUnchanged(composed)
emit({
    ok: true,
    adapter: 'hyperframes',
    caseId: profile.caseId,
    profileId: profile.profileId,
    rendered: true,
    outputPath: videoOut,
    codec: video.codec_name,
    geometry: { width: video.width, height: video.height },
    durationSeconds: probe.durationSeconds,
    expectedDurationSeconds: composed.totalSeconds,
    audioStreams: 0,
    videoStreams: 1,
    quality: args.quality,
    workdir: workdirAbs,
    narrationFile: composed.narrationFile ?? path.join(workdirAbs, 'narracao.txt'),
    beats: composed.beats,
    boundSlots,
    ...nativeMetadata(composed),
}, 0)
} finally {
    cleanupMediaStage()
}
process.exit(0)
