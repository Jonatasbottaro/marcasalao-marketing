// Service worker minimo do gate B49.2.
// Expoe chrome.tabs ao Playwright (context.service_workers) para aplicar
// chrome.tabs.setZoom na aba do Studio. Sem rede, sem coleta, sem conteudo.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (event) => event.waitUntil(self.clients.claim()));
