// RIP-02: o guard fecha o egresso no nivel de transporte (proxy local), cobrindo
// recursos que CSP/regex nao alcancam. Nao abre navegador: valida flags, proxy e preload.
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import http from 'node:http'
import net from 'node:net'
import path from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

import { allowLoopbackOrigin, createDenyProxy, ensureDenyProxy, guardChromeArgs, installPuppeteerGuard } from '../adapter/page-network-guard.mjs'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const RUNTIME = path.resolve(HERE, '..')
const PRELOAD = path.join(RUNTIME, 'adapter', 'page-network-guard.cjs').replace(/\\/g, '/')

function listen(server) {
    return new Promise((resolve, reject) => {
        server.once('error', reject)
        server.listen(0, '127.0.0.1', () => resolve(server.address().port))
    })
}

function close(server) {
    return new Promise((resolve) => { server.close(() => resolve()) })
}

function proxyRequest(proxy, url, method = 'GET') {
    return new Promise((resolve, reject) => {
        const req = http.request({ host: '127.0.0.1', port: proxy.server.address().port, method, path: url, headers: { host: new URL(url).host } }, (res) => {
            const chunks = []
            res.on('data', (chunk) => chunks.push(chunk))
            res.on('end', () => resolve({ status: res.statusCode, body: Buffer.concat(chunks).toString('utf8'), headers: res.headers }))
        })
        req.on('error', reject)
        req.end()
    })
}

test('RIP-02: flags removem o bypass de loopback e fecham UDP/QUIC/DNS', () => {
    const args = guardChromeArgs('http://127.0.0.1:9999')
    assert.ok(args.includes('--proxy-server=http://127.0.0.1:9999'))
    assert.ok(args.includes('--proxy-bypass-list=<-loopback>'))
    assert.ok(!args.some((arg) => arg.includes('localhost;127.0.0.1')))
    assert.ok(args.includes('--disable-quic'))
    assert.ok(args.includes('--dns-prefetch-disable'))
    assert.ok(args.includes('--force-webrtc-ip-handling-policy=disable_non_proxied_udp'))
})

test('RIP-02: proxy nega HTTP absoluto e tunel CONNECT externos', async (t) => {
    const proxy = await ensureDenyProxy()
    t.after(() => proxy.close())
    const status = await new Promise((resolve, reject) => {
        const req = http.request({ host: '127.0.0.1', port: proxy.server.address().port, path: 'http://example.com/segredo', headers: { host: 'example.com' } }, (res) => {
            res.resume()
            resolve(res.statusCode)
        })
        req.on('error', reject)
        req.end()
    })
    assert.equal(status, 403)
    const tunnel = await new Promise((resolve, reject) => {
        const socket = net.connect(proxy.server.address().port, '127.0.0.1', () => {
            socket.write('CONNECT example.com:443 HTTP/1.1\r\nHost: example.com:443\r\n\r\n')
        })
        let data = ''
        socket.on('data', (chunk) => { data += chunk })
        socket.on('end', () => resolve(data))
        socket.on('error', reject)
    })
    assert.match(tunnel, /403/)
})

test('RIP-02: loopback autorizado em A; B e externo negados sem receber requisicao', async (t) => {
    let bHits = 0
    const a = http.createServer((req, res) => {
        if (req.url === '/redirect') {
            res.writeHead(302, { location: `http://127.0.0.1:${b.address().port}/probe` })
            res.end()
            return
        }
        res.writeHead(200, { 'content-type': 'text/plain' })
        res.end('A')
    })
    const b = http.createServer((req, res) => { bHits += 1; res.end('B') })
    const portA = await listen(a)
    const portB = await listen(b)
    const policy = { allowedPorts: new Set() }
    assert.equal(allowLoopbackOrigin(`http://localhost:${portA}`, policy), portA)
    assert.equal(allowLoopbackOrigin('http://example.com:80', policy), null)
    const proxy = await createDenyProxy(policy)
    t.after(async () => { await proxy.close(); await close(a); await close(b) })

    assert.equal(proxy.server.address().address, '127.0.0.1', 'proxy nao pode escutar fora do loopback')
    assert.deepEqual([...policy.allowedPorts], [portA], 'somente A foi registrado')

    const allowed = await proxyRequest(proxy, `http://localhost:${portA}/control`)
    assert.equal(allowed.status, 200)
    assert.equal(allowed.body, 'A')

    const denied = await proxyRequest(proxy, `http://127.0.0.1:${portB}/probe`)
    assert.equal(denied.status, 403)
    assert.equal(bHits, 0, 'servidor B nao pode receber a requisicao')

    const redirect = await proxyRequest(proxy, `http://localhost:${portA}/redirect`)
    assert.equal(redirect.status, 302)
    assert.match(String(redirect.headers.location), new RegExp(`:${portB}/probe$`))
    assert.equal((await proxyRequest(proxy, `http://127.0.0.1:${portB}/probe`)).status, 403)

    const external = await proxyRequest(proxy, 'http://192.0.2.1/fora')
    assert.equal(external.status, 403)
})

test('RIP-02: preload cobre import() dinamico do engine e marca o puppeteer', () => {
    const result = spawnSync(process.execPath, ['-e', "import('puppeteer-core').then(p=>{console.log(String(p.default.__hfNetworkGuard));process.exit(p.default.__hfNetworkGuard?0:3)}).catch(e=>{console.error(e);process.exit(4)})"], {
        cwd: RUNTIME,
        encoding: 'utf8',
        env: { ...process.env, NODE_OPTIONS: `--require "${PRELOAD}"` },
    })
    assert.equal(result.status, 0, result.stderr || result.stdout)
    assert.equal(result.stdout.trim(), 'true')
})
test('RIP-02: cada navegador mantem o proprio guard (probe e render nao se misturam)', async () => {
    // Uma instancia nova isola o estado global do modulo ja importado no topo.
    const fresh = await import('../adapter/page-network-guard.mjs?multi-browser')
    class FakePage {
        async goto(url) { this.lastUrl = url }
    }
    const fake = {
        Page: FakePage,
        CdpPage: FakePage,
        launch: async () => ({
            newPage: async () => new FakePage(),
            pages: async () => [],
            close: async () => {},
        }),
    }
    fresh.installPuppeteerGuard(fake)
    const first = await fake.launch({ args: [] })
    const firstPage = await first.newPage()
    const second = await fake.launch({ args: [] })
    const secondPage = await second.newPage()
    assert.ok(firstPage.__hfNetworkGuard, 'pagina do primeiro navegador recebe guard')
    assert.ok(secondPage.__hfNetworkGuard, 'pagina do segundo navegador recebe guard')
    assert.notEqual(firstPage.__hfNetworkGuard, secondPage.__hfNetworkGuard, 'guards nao podem ser globais')
    const firstGuard = firstPage.__hfNetworkGuard
    const secondGuard = secondPage.__hfNetworkGuard
    assert.equal(firstGuard.proxy.server.address().address, '127.0.0.1', 'proxy do primeiro navegador e loopback')
    assert.equal(secondGuard.proxy.server.address().address, '127.0.0.1', 'proxy do segundo navegador e loopback')
    await firstPage.goto('http://example.com/fora')
    assert.equal(firstGuard.proxy.policy.allowedPorts.size, 0, 'goto externo nao registra porta')
    await firstPage.goto('http://127.0.0.1:65530/')
    assert.equal(firstPage.lastUrl, 'http://127.0.0.1:65530/')
    assert.deepEqual([...firstGuard.proxy.policy.allowedPorts], [65530], 'goto loopback registra apenas a porta exata')
    assert.equal(secondGuard.proxy.policy.allowedPorts.size, 0, 'goto do primeiro navegador nao autoriza o segundo')
    await first.close()
    assert.equal(firstGuard.proxy.server.listening, false, 'fechar o primeiro navegador encerra o proprio proxy')
    assert.equal(secondGuard.proxy.server.listening, true, 'fechar o primeiro navegador nao derruba o segundo')
    await second.close()
    assert.equal(secondGuard.proxy.server.listening, false, 'fechar o segundo navegador encerra o proprio proxy')
})
