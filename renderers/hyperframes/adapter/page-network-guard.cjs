// Preload CJS: instala o proxy negador e aplica o guard no modulo real do
// puppeteer-core antes de o CLI importa-lo. Nao substitui o modulo por um
// wrapper (isso quebrava exports nomeados e o instanceof interno do Puppeteer).
const { installPuppeteerGuard } = require('./page-network-guard.mjs')

const imported = require('puppeteer-core')
const puppeteer = imported.default ?? imported
installPuppeteerGuard(puppeteer)
