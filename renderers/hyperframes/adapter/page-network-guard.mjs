#!/usr/bin/env node
/**
 * page-network-guard.mjs — RIP-02: bloqueio real de egresso do navegador.
 *
 * PRODUCER_RESTRICT_PAGE_NETWORK apenas recusa hosts literais nao publicos;
 * nomes DNS publicos seguem acessiveis. Este guard fecha a saida no nivel de
 * transporte: o Chromium e lancado com um proxy local que encaminha apenas a
 * origem loopback exata do servidor de pagina (porta registrada em page.goto)
 * e nega todo o resto. Como o proxy atua antes da conexao, cobre fetch, XHR,
 * WebSocket, sendBeacon, imagem, script, CSS, import dinamico, redirect e
 * iframe/subcomposicao, sem depender de regex, CSP ou lista de URLs.
 *
 * O bypass implicito de loopback do Chromium e removido com <-loopback>; sem
 * isso, qualquer porta em localhost escaparia do proxy.
 */
import http from 'node:http'
import net from 'node:net'

const DEFAULT_POLICY = { allowedPorts: new Set() }
let defaultProxyPromise = null
let activeGuard = null
let pageGotoPatched = false

function loopbackHostname(hostname) {
    const host = String(hostname ?? '').replace(/^\[|\]$/g, '').toLowerCase()
    return host === 'localhost' || host === '127.0.0.1' || host === '::1'
}

function connectHost(hostname) {
    const host = String(hostname ?? '').replace(/^\[|\]$/g, '').toLowerCase()
    return host === '::1' ? '::1' : '127.0.0.1'
}

/** Porta loopback HTTP de uma URL; null para protocolo/host nao permitido. */
export function loopbackPort(value) {
    let url
    try {
        url = value instanceof URL ? value : new URL(String(value))
    } catch {
        return null
    }
    if (url.protocol !== 'http:' || !loopbackHostname(url.hostname)) return null
    const port = Number(url.port || 80)
    return Number.isInteger(port) && port > 0 && port < 65536 ? port : null
}

/** Registra a origem do documento; apenas HTTP loopback e aceito. */
export function allowLoopbackOrigin(value, policy = DEFAULT_POLICY) {
    const port = loopbackPort(value)
    if (port === null) return null
    policy.allowedPorts.add(port)
    return port
}

export function resetAllowedOrigins(policy = DEFAULT_POLICY) {
    policy.allowedPorts.clear()
}

export function isAllowedLoopbackUrl(value, policy = DEFAULT_POLICY) {
    const port = loopbackPort(value)
    return port !== null && policy.allowedPorts.has(port)
}

function targetFromRequest(req) {
    const raw = String(req.url ?? '')
    if (/^https?:\/\//i.test(raw)) {
        try { return new URL(raw) } catch { return null }
    }
    const host = req.headers?.host
    if (!host) return null
    try { return new URL(`http://${host}${raw.startsWith('/') ? raw : `/${raw}`}`) } catch { return null }
}

function record(req, target = null) {
    const host = target?.host ?? String(req.headers?.host ?? req.url ?? 'desconhecido')
    process.stderr.write(`[hf-network-guard] bloqueado: ${host}\n`)
}

function deny(res, message = 'bloqueado pelo guard de rede do HyperFrames') {
    if (res.headersSent) { res.destroy(); return }
    res.writeHead(403, { 'content-type': 'text/plain; charset=utf-8', connection: 'close' })
    res.end(message + '\n')
}

function requestHeaders(req, target) {
    const headers = { ...req.headers, host: target.host }
    delete headers['proxy-connection']
    return headers
}

function forwardHttp(req, res, target, policy) {
    if (!isAllowedLoopbackUrl(target, policy)) { record(req, target); deny(res); return }
    if (!['GET', 'HEAD', 'OPTIONS'].includes(String(req.method).toUpperCase())) {
        record(req, target)
        res.writeHead(405, { 'content-type': 'text/plain; charset=utf-8', connection: 'close' })
        res.end('metodo nao permitido no guard de rede\n')
        return
    }
    const upstream = http.request({
        hostname: connectHost(target.hostname),
        port: Number(target.port || 80),
        method: req.method,
        path: `${target.pathname}${target.search}`,
        headers: requestHeaders(req, target),
    }, (upstreamRes) => {
        res.writeHead(upstreamRes.statusCode ?? 502, upstreamRes.statusMessage, upstreamRes.headers)
        upstreamRes.pipe(res)
    })
    upstream.on('error', () => {
        if (!res.headersSent) res.writeHead(502, { 'content-type': 'text/plain; charset=utf-8' })
        res.end('servidor local indisponivel\n')
    })
    req.pipe(upstream)
}

function tunnel(req, socket, head, policy) {
    let target = null
    try { target = new URL(`http://${String(req.url ?? '')}`) } catch { /* negado abaixo */ }
    if (!target || !isAllowedLoopbackUrl(target, policy)) {
        record(req, target)
        socket.end('HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n')
        return
    }
    const upstream = net.connect({ host: connectHost(target.hostname), port: Number(target.port || 80) }, () => {
        socket.write('HTTP/1.1 200 Connection Established\r\n\r\n')
        if (head?.length) upstream.write(head)
        upstream.pipe(socket)
        socket.pipe(upstream)
    })
    upstream.on('error', () => socket.destroy())
    socket.on('error', () => upstream.destroy())
}

function upgrade(req, socket, head, policy) {
    const target = targetFromRequest(req)
    if (!target || !isAllowedLoopbackUrl(target, policy)) {
        record(req, target)
        socket.end('HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n')
        return
    }
    const upstream = net.connect({ host: connectHost(target.hostname), port: Number(target.port || 80) }, () => {
        let raw = `${req.method} ${target.pathname}${target.search} HTTP/1.1\r\n`
        for (const [name, value] of Object.entries(req.headers)) {
            if (name.toLowerCase() === 'proxy-connection') continue
            const values = Array.isArray(value) ? value : [value]
            for (const item of values) raw += `${name}: ${item}\r\n`
        }
        raw += '\r\n'
        upstream.write(raw)
        if (head?.length) upstream.write(head)
        upstream.pipe(socket)
        socket.pipe(upstream)
    })
    upstream.on('error', () => socket.destroy())
    socket.on('error', () => upstream.destroy())
}

function startDenyProxy(policy) {
    return new Promise((resolve, reject) => {
        const sockets = new Set()
        const server = http.createServer((req, res) => forwardHttp(req, res, targetFromRequest(req), policy))
        server.on('connect', (req, socket, head) => tunnel(req, socket, head, policy))
        server.on('upgrade', (req, socket, head) => upgrade(req, socket, head, policy))
        server.on('connection', (socket) => {
            sockets.add(socket)
            // O cliente pode resetar depois de um 403; sem listener o processo cai.
            socket.on('error', () => {})
            socket.once('close', () => sockets.delete(socket))
        })
        server.on('clientError', (err, socket) => {
            if (socket.writable) socket.end('HTTP/1.1 400 Bad Request\r\n\r\n')
        })
        server.once('error', reject)
        server.listen(0, '127.0.0.1', () => {
            const port = server.address().port
            // Nao segura o event loop: o CLI pode encerrar normalmente apos o comando.
            server.unref()
            process.stderr.write(`[hf-network-guard] ativo em http://127.0.0.1:${port}\n`)
            resolve({
                server,
                url: `http://127.0.0.1:${port}`,
                policy,
                close: () => new Promise((done) => {
                    for (const socket of sockets) socket.destroy()
                    server.close(() => done())
                }),
            })
        })
    })
}

/** Proxy padrao de processo, sem origem autorizada ate o page.goto. */
export function ensureDenyProxy() {
    if (!defaultProxyPromise) defaultProxyPromise = startDenyProxy(DEFAULT_POLICY)
    return defaultProxyPromise
}

/** Proxy isolado para testes/laboratorio, com politica propria. */
export function createDenyProxy(policy = { allowedPorts: new Set() }) {
    return startDenyProxy(policy)
}

/** Flags que tornam o proxy a unica saida e fecham rotas laterais (UDP/QUIC/DNS). */
export function guardChromeArgs(proxyUrl) {
    return [
        `--proxy-server=${proxyUrl}`,
        '--proxy-bypass-list=<-loopback>',
        '--disable-quic',
        '--dns-prefetch-disable',
        '--force-webrtc-ip-handling-policy=disable_non_proxied_udp',
        '--disable-background-networking',
    ]
}

function attachPageGuard(page, guard) {
    if (!page || typeof page !== 'object') return page
    try {
        Object.defineProperty(page, '__hfNetworkGuard', { value: guard, configurable: true })
    } catch {
        page.__hfNetworkGuard = guard
    }
    return page
}

function attachBrowserGuard(browser, guard) {
    if (typeof browser.newPage === 'function') {
        const newPage = browser.newPage.bind(browser)
        browser.newPage = async (...args) => attachPageGuard(await newPage(...args), guard)
    }
    if (typeof browser.pages === 'function') {
        const pages = browser.pages.bind(browser)
        browser.pages = async (...args) => (await pages(...args)).map((page) => attachPageGuard(page, guard))
    }
    return browser
}

function patchPageGoto(puppeteer) {
    if (pageGotoPatched) return
    const pageClass = puppeteer.Page ?? puppeteer.default?.Page
    const cdpPageClass = puppeteer.CdpPage ?? puppeteer.default?.CdpPage
    const classes = [pageClass, cdpPageClass].filter((cls) => cls?.prototype && typeof cls.prototype.goto === 'function')
    for (const cls of classes) {
        if (Object.prototype.hasOwnProperty.call(cls.prototype, '__hfNetworkGuardPatched')) continue
        const original = cls.prototype.goto
        cls.prototype.goto = function guardedGoto(url, ...args) {
            // A pagina pertence a um navegador concreto; usar o guard global aqui
            // autorizava a porta no proxy errado quando o engine abria probe e
            // render em paralelo (o proxy do render negava a propria pagina A).
            const guard = this.__hfNetworkGuard ?? activeGuard
            if (guard) guard.allow(url)
            return original.call(this, url, ...args)
        }
        Object.defineProperty(cls.prototype, '__hfNetworkGuardPatched', { value: true })
    }
    pageGotoPatched = true
}

/** Envolve puppeteer.launch para que todo navegador do processo nasca confinado. */
export function installPuppeteerGuard(puppeteer) {
    if (!puppeteer) throw new Error('puppeteer-core ausente; guard de rede nao pode ser aplicado')
    patchPageGoto(puppeteer)
    // Namespace ESM/CJS expoe Page, mas seu launch e somente leitura. Nesse caso
    // o objeto default e o alvo real do launch usado pelo engine.
    let target = puppeteer
    const moduleNamespace = Object.prototype.toString.call(target) === '[object Module]'
    if (moduleNamespace && target.default?.launch) target = target.default
    if (typeof target.launch !== 'function') target = puppeteer.default
    if (!target || typeof target.launch !== 'function') {
        throw new Error('puppeteer-core sem launch; guard de rede nao pode ser aplicado')
    }
    if (target.__hfNetworkGuard) return target
    const launch = target.launch.bind(target)
    target.launch = async (options = {}) => {
        const policy = { allowedPorts: new Set() }
        const proxy = await startDenyProxy(policy)
        const guard = {
            allow: (url) => allowLoopbackOrigin(url, policy),
            proxy,
        }
        activeGuard = guard
        const args = [...(Array.isArray(options.args) ? options.args : []), ...guardChromeArgs(proxy.url)]
        let browser
        try {
            browser = await launch({ ...options, args })
        } catch (error) {
            activeGuard = null
            await proxy.close()
            throw error
        }
        attachBrowserGuard(browser, guard)
        const close = browser.close.bind(browser)
        browser.close = async (...closeArgs) => {
            try { return await close(...closeArgs) } finally {
                if (activeGuard === guard) activeGuard = null
                await proxy.close()
            }
        }
        return browser
    }
    Object.defineProperty(target, '__hfNetworkGuard', { value: true })
    return target
}
