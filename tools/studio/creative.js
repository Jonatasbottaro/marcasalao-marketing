// Criativo IA (HF-FIRST-03): entrada livre -> proposta estruturada estagiada.
// Reutiliza o fluxo de sugestoes do planejamento (validacao da platform,
// aceite humano e anti-409 existentes); nao cria motor, fila ou persistencia
// paralelos. A geracao so acontece no clique explicito do operador.
(function () {
  'use strict';

  let lastProposal = null;
  let generating = false;

  function $(id) { return document.getElementById(id); }

  async function apiJson(path, options) {
    const res = await fetch(path, Object.assign(
      { headers: { 'Content-Type': 'application/json' } }, options || {}));
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new Error(data.message || data.error || ('HTTP ' + res.status));
      err.code = data.code || null;
      err.status = res.status;
      throw err;
    }
    return data;
  }

  function setModeOptionEnabled(available) {
    document.querySelectorAll('#work-mode option[value="ai-creative"]').forEach((opt) => {
      opt.disabled = !available;
      opt.textContent = available
        ? 'Criativo IA (proposta assistida)'
        : 'Criativo IA (indisponível sem modelo configurado)';
    });
    // Astryx (React) tem seu proprio select com o mesmo id; o estado dele e
    // consultado na propria tela de criacao. Aqui vale a copia classica.
  }

  function showError(message) {
    const box = $('creative-error');
    if (!box) return;
    box.hidden = !message;
    box.textContent = message || '';
  }

  async function refreshStatus() {
    const statusEl = $('creative-status');
    const btn = $('btn-creative-generate');
    const section = $('sec-creative');
    let data;
    try {
      const wid = (typeof currentWork !== 'undefined' && currentWork) ? currentWork.id : '';
      data = await apiJson('/api/creative/status' + (wid ? ('?workId=' + encodeURIComponent(wid)) : ''));
    } catch (err) {
      if (statusEl) statusEl.textContent = 'Não foi possível verificar a disponibilidade da IA.';
      if (btn) btn.disabled = true;
      setModeOptionEnabled(false);
      return;
    }
    const available = Boolean(data.available);
    setModeOptionEnabled(available);
    if (section) section.hidden = !(typeof currentWork !== 'undefined' && currentWork &&
      currentWork.productionMode === 'ai-creative');
    if (statusEl) {
      statusEl.textContent = available
        ? ('IA disponível (' + (data.source === 'connection' ? 'Conexão' : 'configuração local') +
           (data.model ? (': ' + data.model) : '') + '). Gere uma proposta para revisão.')
        : (data.message || 'Criativo IA indisponível nesta estação. O modo guiado continua disponível sem IA.');
    }
    if (btn) btn.disabled = !available || generating;
    return data;
  }

  function populateProfiles() {
    const sel = $('creative-profile');
    if (!sel) return;
    const overview = window.planningOverview;
    const profiles = ((overview && overview.allowedProfiles) || [])
      .filter((p) => p.localExportVideo);
    if (!profiles.length) return;
    const current = sel.value;
    sel.innerHTML = '';
    profiles.forEach((p) => {
      const opt = document.createElement('option');
      opt.value = p.id;
      opt.textContent = p.name || p.id;
      sel.append(opt);
    });
    if (current && profiles.some((p) => p.id === current)) sel.value = current;
  }

  function renderProposal(prop, meta) {
    const box = $('creative-proposal');
    if (!box) return;
    box.hidden = false;
    box.innerHTML = '';
    const add = (title, text) => {
      const h = document.createElement('h4'); h.textContent = title; box.append(h);
      const p = document.createElement('p'); p.textContent = text; box.append(p);
    };
    add('Conceito', prop.concept + ' — ' + prop.objective);
    add('Público e tom', prop.audience + ' · ' + prop.tone + ' · ' + prop.coreMessage);
    add('Gancho', prop.hook);
    const hScenes = document.createElement('h4'); hScenes.textContent = 'Cenas (' + (prop.totalDurationMs / 1000) + ' s)'; box.append(hScenes);
    const ol = document.createElement('ol');
    (prop.scenes || []).forEach((sc) => {
      const li = document.createElement('li');
      li.textContent = sc.narrativeFunction + ' (' + (sc.durationMs / 1000) + ' s) — ' + sc.caption +
        ' | Narração: ' + sc.narration +
        (sc.mediaId ? ' | Mídia: ' + sc.mediaId : (sc.mediaDescriptor ? ' | Mídia pendente: ' + sc.mediaDescriptor : ''));
      ol.append(li);
    });
    box.append(ol);
    add('CTA', prop.cta);
    add('Recursos técnicos',
      'Formato ' + prop.profileId +
      (prop.presetId ? (' · Preset sugerido ' + prop.presetId + ' (escolha manual em Modelos comerciais)') : ' · sem preset sugerido') +
      ' · Cenas ' + (prop.scenes || []).length + ' · Motor HyperFrames · Vídeo sem áudio (narração em TXT separado).');
    if (meta) {
      const p = document.createElement('p');
      p.className = 'muted';
      p.textContent = 'Modelo: ' + (meta.model || '-') + ' · Contexto ' + String(meta.contextHash || '').slice(0, 12) + '…';
      box.append(p);
    }
    const actions = $('creative-actions');
    if (actions) actions.hidden = false;
    const presetBtn = $('btn-creative-preset');
    if (presetBtn) presetBtn.hidden = !prop.presetId;
  }

  async function generate() {
    if (generating) return;
    const instruction = ($('creative-instruction') || {}).value || '';
    if (!instruction.trim()) { showError('Descreva o que você deseja produzir antes de gerar.'); return; }
    if (!currentWork) { showError('Abra ou crie um trabalho primeiro.'); return; }
    generating = true;
    showError('');
    const btn = $('btn-creative-generate');
    if (btn) { btn.disabled = true; btn.textContent = 'Gerando proposta…'; }
    try {
      const profileId = ($('creative-profile') || {}).value || undefined;
      const fp = window.planningOverview && window.planningOverview.fingerprints
        ? window.planningOverview.fingerprints.contextFingerprint : undefined;
      const res = await apiJson('/api/works/creative/propose', {
        method: 'POST',
        body: JSON.stringify({
          workId: currentWork.id, instruction: instruction.trim(),
          profileId: profileId, expectedContextFingerprint: fp,
        }),
      });
      lastProposal = res;
      renderProposal(res.proposal, res);
      document.getElementById('p-btn-refresh')?.click();
    } catch (err) {
      showError('Não foi possível gerar a proposta: ' + err.message +
        ' Sua ideia foi preservada acima; ajuste e tente novamente.');
    } finally {
      generating = false;
      if (btn) { btn.disabled = false; btn.textContent = 'Gerar proposta criativa'; }
      refreshStatus();
    }
  }

  async function acceptPair() {
    if (!lastProposal || !currentWork) return;
    const btn = $('btn-creative-accept');
    if (btn) btn.disabled = true;
    try {
      await apiJson('/api/works/planning/accept-suggestion', {
        method: 'POST',
        body: JSON.stringify({
          workId: currentWork.id,
          suggestionId: lastProposal.briefingSuggestionId,
          expectedContextFingerprint: window.planningOverview?.fingerprints?.contextFingerprint,
        }),
      });
      document.getElementById('p-btn-refresh')?.click();
      await new Promise((r) => setTimeout(r, 900));
      await apiJson('/api/works/planning/accept-suggestion', {
        method: 'POST',
        body: JSON.stringify({
          workId: currentWork.id,
          suggestionId: lastProposal.creativeSuggestionId,
          expectedContextFingerprint: window.planningOverview?.fingerprints?.contextFingerprint,
          allowOutdated: true,
        }),
      });
      document.getElementById('p-btn-refresh')?.click();
      showError('');
      const box = $('creative-proposal');
      if (box) {
        const done = document.createElement('p');
        done.className = 'muted';
        done.textContent = 'Proposta aceita e incorporada ao planejamento. Revise as cenas e prepare a exportação pela Fila de Produção — nenhum render foi disparado.';
        box.append(done);
      }
      if (btn) btn.disabled = true;
      if (typeof renderGuidedMode === 'function') renderGuidedMode();
    } catch (err) {
      showError('Não foi possível incorporar a proposta: ' + err.message +
        ' O trabalho atual foi preservado; recarregue o planejamento e tente novamente.');
      if (btn) btn.disabled = false;
    }
  }

  function bind() {
    $('btn-creative-generate')?.addEventListener('click', generate);
    $('btn-creative-regenerate')?.addEventListener('click', generate);
    $('btn-creative-accept')?.addEventListener('click', () => acceptPair().catch(() => {}));
    $('btn-creative-preset')?.addEventListener('click', () => {
      if (typeof setMode === 'function') setMode('presets');
    });
    const planning = $('mode-planning');
    if (planning && window.MutationObserver) {
      new MutationObserver(() => {
        if (!planning.hidden) { refreshStatus(); populateProfiles(); }
      }).observe(planning, { attributes: true, attributeFilter: ['hidden'] });
    }
    refreshStatus();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
