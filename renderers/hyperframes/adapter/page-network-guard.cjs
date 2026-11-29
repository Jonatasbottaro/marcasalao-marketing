// Preload CJS: instala o proxy negador e aplica o guard no modulo real do
// puppeteer-core antes de o CLI importa-lo. Nao substitui o modulo por um
// wrapper (isso quebrava exports nomeados e o instanceof interno do Puppeteer).
const { installPuppeteerGuard } = require('./page-network-guard.mjs')

const imported = require('puppeteer-core')
// O namespace CJS tem Page/CdpPage; o default (usado por import default no
// engine) tem launch. Os dois precisam ser envolvidos, senao o page.goto fica
// sem registro de porta ou o launch fica sem proxy.
installPuppeteerGuard(imported)
if (imported.default && imported.default !== imported) installPuppeteerGuard(imported.default)
