#!/usr/bin/env node
/**
 * page-network-guard.mjs — RIP-02: bloqueio real de egresso do navegador.
 *
 * PRODUCER_RESTRICT_PAGE_NETWORK apenas recusa hosts literais nao publicos;
 * nomes DNS publicos seguem acessiveis. Este guard fecha a saida no nivel de
 * transporte: o Chromium e lancado com um proxy local que nega todo destino
 * fora de loopback. Como o proxy atua antes da conexao, ele cobre fetch, XHR,
 * WebSocket, sendBeacon, imagem, script, CSS, import dinamico, redirect e
 * iframe/subcomposicao, sem depender de regex, CSP ou lista de URLs.
 */
import http from 'node:http'

let proxyPromise = null

function record(req) {
    const host = String(req.headers?.host ?? req.url ?? 'desconhecido')
    process.stderr.write(`[hf-network-guard] bloqueado: ${host}\n`)
}

/** Proxy local que so aceita loopback (bypass do Chromium); todo o resto e 403. */
export function ensureDenyProxy() {
    if (proxyPromise) return proxyPromise
    proxyPromise = new Promise((resolve, reject) => {
        const server = http.createServer((req, res) => {
            record(req)
            res.writeHead(403, { 'content-type': 'text/plain; charset=utf-8', connection: 'close' })
            res.end('bloqueado pelo guard de rede do HyperFrames\n')
        })
        server.on('connect', (req, socket) => {
            record(req)
            socket.end('HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n')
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
                close: () => new Promise((done) => server.close(() => done())),
            })
        })
    })
    return proxyPromise
}

/** Flags que tornam o proxy a unica saida e fecham rotas laterais (UDP/QUIC/DNS). */
export function guardChromeArgs(proxyUrl) {
    return [
        `--proxy-server=${proxyUrl}`,
        '--proxy-bypass-list=localhost;127.0.0.1;[::1]',
        '--disable-quic',
        '--dns-prefetch-disable',
        '--force-webrtc-ip-handling-policy=disable_non_proxied_udp',
        '--disable-background-networking',
    ]
}

/** Envolve puppeteer.launch para que todo navegador do processo nasca confinado. */
export function installPuppeteerGuard(puppeteer) {
    if (!puppeteer || typeof puppeteer.launch !== 'function') {
        throw new Error('puppeteer-core sem launch; guard de rede nao pode ser aplicado')
    }
    if (puppeteer.__hfNetworkGuard) return puppeteer
    const launch = puppeteer.launch.bind(puppeteer)
    puppeteer.launch = async (options = {}) => {
        const proxy = await ensureDenyProxy()
        const args = [...(Array.isArray(options.args) ? options.args : []), ...guardChromeArgs(proxy.url)]
        return launch({ ...options, args })
    }
    Object.defineProperty(puppeteer, '__hfNetworkGuard', { value: true })
    return puppeteer
}