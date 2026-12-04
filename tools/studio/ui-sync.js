/* I-016: logica pura de sincronizacao entre o estado do trabalho e o painel.
   Carregado antes de app.js/planning.js (index.html) e exercitado por
   tools/tests/test_studio_ui_sync.py via `node`. Sem DOM no carregamento. */
(function (root) {
  'use strict';

  // D2: escreve no alvo apenas quando o campo existe no DOM. Campo de outra
  // etapa do painel (ausente) nao pode apagar o valor ja gravado.
  function applyText(target, key, element, trim) {
    if (!target || !element) return false;
    const raw = element.value;
    const text = raw == null ? '' : String(raw);
    target[key] = trim ? text.trim() : text;
    return true;
  }

  // fields: [[chave, seletor, trim], ...]; read(seletor) devolve elemento ou null.
  function applyFields(target, fields, read) {
    if (!target || typeof read !== 'function') return false;
    let touched = false;
    for (const [key, selector, trim] of fields) {
      if (applyText(target, key, read(selector), trim)) touched = true;
    }
    return touched;
  }

  // D3: o cabecalho deve mostrar o tenant do trabalho aberto, nao o que estava
  // selecionado antes. Devolve null quando o tenant do trabalho nao esta na lista
  // (nao inventa opcao nem troca a conta por engano).
  function pickHeaderTenant(optionValues, workTenantId) {
    if (!workTenantId || !Array.isArray(optionValues)) return null;
    return optionValues.indexOf(workTenantId) >= 0 ? workTenantId : null;
  }

  // D2 (causa raiz): o painel existe desde o primeiro render, mas so e hidratado
  // quando a leitura do planejamento chega. Ler o DOM antes disso grava vazio.
  function canSyncFields(state) {
    return Boolean(state && state.hydrated && state.planning);
  }

  const api = { applyText, applyFields, pickHeaderTenant, canSyncFields };
  root.studioUiSync = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
