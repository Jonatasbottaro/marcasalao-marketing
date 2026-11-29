// RIP-02: o guard fecha o egresso no nivel de transporte (proxy local), cobrindo
// recursos que CSP/regex nao alcancam. Nao abre navegador: valida flags, proxy e preload.
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import http from 'node:http'
import net from 'node:net'
import path from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

import { ensureDenyProxy, guardChromeArgs } from '../adapter/page-network-guard.mjs'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const RUNTIME = path.resolve(HERE, '..')
const PRELOAD = path.join(RUNTIME, 'adapter', 'page-network-guard.cjs').replace(/\\/g, '/')

test('RIP-02: flags tornam o proxy a saida unica e fecham UDP/QUIC/DNS', () => {
    const args = guardChromeArgs('http://127.0.0.1:9999')
    assert.ok(args.includes('--proxy-server=http://127.0.0.1:9999'))
    assert.ok(args.includes('--proxy-bypass-list=localhost;127.0.0.1;[::1]'))
    assert.ok(args.includes('--disable-quic'))
    assert.ok(args.includes('--dns-prefetch-disable'))
    assert.ok(args.includes('--force-webrtc-ip-handling-policy=disable_non_proxied_udp'))
})

test('RIP-02: proxy nega HTTP absoluto e tunel CONNECT', async (t) => {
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

test('RIP-02: preload cobre import() dinamico do engine e marca o puppeteer', () => {
    const result = spawnSync(process.execPath, ['-e', "import('puppeteer-core').then(p=>{console.log(String(p.default.__hfNetworkGuard));process.exit(p.default.__hfNetworkGuard?0:3)}).catch(e=>{console.error(e);process.exit(4)})"], {
        cwd: RUNTIME,
        encoding: 'utf8',
        env: { ...process.env, NODE_OPTIONS: `--require "${PRELOAD}"` },
    })
    assert.equal(result.status, 0, result.stderr || result.stdout)
    assert.equal(result.stdout.trim(), 'true')
})
