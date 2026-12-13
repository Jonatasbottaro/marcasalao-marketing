// Criativo IA (HF-FIRST-03/03F): ideia livre -> proposta estagiada editavel.
// Reutiliza o fluxo de sugestoes do planejamento (validacao da platform,
// aceite humano e anti-409 existentes); a geracao so acontece no clique
// explicito do operador. Edicao e regeneracao parcial reestagiam o par
// (historico preservado) e o aceite e atomico via /api/works/creative/accept.
(function () {
  'use strict';

  let lastProposal = null;
  let lastIds = null;
  let proposalWorkId = null;
  let proposalDirty = false;
  let generating = false;
  // Concorrencia assincrona (HF-FIRST-03G): cada operacao de proposta recebe
  // um token monotonico e uma chave estavel de origem (id do trabalho +
  // projeto/tenant). Resposta com token superado ou origem diferente e
  // descartada SEM tocar a UI atual — o par ja estagiado no servidor
  // permanece no historico daquele trabalho (sem perda de dados).
  let opSeq = 0;
  let statusSeq = 0;
  let proposalBusyToken = 0;

  function activeWork() {
    return (typeof currentWork !== 'undefined' && currentWork) ? currentWork : null;
  }

  function originKeyOf(work) {
    if (!work) return '';
    // Tenant estavel vem do proprio trabalho (tenantId), NAO do <select> do
    // cabecalho: ele e sincronizado de forma assincrona apos abrir o trabalho
    // e mudaria no meio de uma operacao legitima.
    return [work.id || '', work.project || '', work.tenantId || ''].join('|');
  }

  function beginProposalOp() {
    proposalBusyToken = ++opSeq;
    return opSeq;
  }

  function isCurrentProposalOp(token, originKey) {
    const work = activeWork();
    return token === opSeq && Boolean(work) && originKeyOf(work) === originKey;
  }

  function clearProposalState() {
    opSeq += 1; // invalida qualquer operacao em voo da proposta anterior
    lastProposal = null;
    lastIds = null;
    proposalWorkId = null;
    proposalDirty = false;
    const hint = $('creative-dirty-hint');
    if (hint) hint.hidden = true;
    const box = $('creative-proposal');
    if (box) { box.hidden = true; box.innerHTML = ''; }
    const actions = $('creative-actions');
    if (actions) actions.hidden = true;
  }

  function proposalBelongsToCurrentWork() {
    return Boolean(currentWork && lastProposal && proposalWorkId === currentWork.id);
  }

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
  }

  function showError(message) {
    const box = $('creative-error');
    if (!box) return;
    box.hidden = !message;
    box.textContent = message || '';
  }

  function fingerprintNow() {
    return window.planningOverview && window.planningOverview.fingerprints
      ? window.planningOverview.fingerprints.contextFingerprint : undefined;
  }

  async function refreshStatus() {
    const statusEl = $('creative-status');
    const btn = $('btn-creative-generate');
    const section = $('sec-creative');
    // Sequencia propria: trocas rapidas A→B→A nao deixam a disponibilidade
    // de um trabalho vazar para outro (a protecao e por ID, nao pelo titulo).
    const myStatus = ++statusSeq;
    const originKey = originKeyOf(activeWork());
    // Proposta estagiada pertence ao trabalho que a gerou: trocar de
    // trabalho limpa o estado visivel (o servidor tambem vincula por ID).
    const widNow = activeWork() ? activeWork().id : null;
    if (lastProposal && widNow !== proposalWorkId) clearProposalState();
    let data;
    try {
      const wid = widNow || '';
      const projSel = document.querySelector('#work-project');
      const proj = !wid && projSel && projSel.value ? projSel.value : '';
      const qs = wid ? ('?workId=' + encodeURIComponent(wid))
        : (proj ? ('?project=' + encodeURIComponent(proj)) : '');
      data = await apiJson('/api/creative/status' + qs);
    } catch (err) {
      if (myStatus !== statusSeq) return undefined;
      if (statusEl) statusEl.textContent = 'Não foi possível verificar a disponibilidade da IA.';
      if (btn) btn.disabled = true;
      setModeOptionEnabled(false);
      return;
    }
    if (myStatus !== statusSeq || originKeyOf(activeWork()) !== originKey) return undefined;
    const widAfter = activeWork() ? activeWork().id : null;
    if (lastProposal && widAfter !== proposalWorkId) clearProposalState();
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

  function field(labelText, id, value, multiline) {
    const label = document.createElement('label');
    label.textContent = labelText + ' ';
    const input = document.createElement(multiline ? 'textarea' : 'input');
    input.id = id;
    if (multiline) input.rows = 2;
    else input.type = 'text';
    input.value = value || '';
    label.append(input);
    return label;
  }

  function collectProposal() {
    const get = (id) => { const el = $(id); return el ? el.value.trim() : ''; };
    const mediaOptions = (lastProposal && lastProposal._mediaOptions) || [];
    const scenes = [];
    document.querySelectorAll('#creative-proposal [data-scene-index]').forEach((box) => {
      const i = Number(box.getAttribute('data-scene-index'));
      const mediaSel = box.querySelector('[data-field="mediaId"]');
      scenes[i] = {
        narrativeFunction: box.getAttribute('data-function'),
        durationMs: Number(box.getAttribute('data-duration')),
        caption: (box.querySelector('[data-field="caption"]') || {}).value || '',
        narration: (box.querySelector('[data-field="narration"]') || {}).value || '',
        titleOverlay: (box.querySelector('[data-field="titleOverlay"]') || {}).value || undefined,
        mediaId: mediaSel && mediaSel.value ? mediaSel.value : undefined,
        mediaDescriptor: (box.querySelector('[data-field="mediaDescriptor"]') || {}).value || undefined,
      };
    });
    return {
      concept: get('creative-f-concept'),
      objective: get('creative-f-objective'),
      audience: get('creative-f-audience'),
      tone: get('creative-f-tone'),
      coreMessage: get('creative-f-coreMessage'),
      hook: get('creative-f-hook'),
      cta: get('creative-f-cta'),
      profileId: lastProposal ? lastProposal.profileId : undefined,
      presetId: lastProposal ? (lastProposal.presetId || undefined) : undefined,
      scenes: scenes.filter(Boolean),
      captionPost: lastProposal ? lastProposal.captionPost : undefined,
      totalDurationMs: lastProposal ? lastProposal.totalDurationMs : undefined,
    };
  }

  function renderStoryboard(box, prop, mediaOptions) {
    const wrap = document.createElement('div');
    wrap.className = 'creative-storyboard';
    const bar = document.createElement('div');
    bar.className = 'creative-timeline';
    let acc = 0;
    (prop.scenes || []).forEach((sc) => {
      const seg = document.createElement('div');
      seg.className = 'creative-timeline-seg';
      seg.style.flexGrow = String(sc.durationMs);
      seg.title = sc.narrativeFunction + ' ' + (acc / 1000) + '–' + ((acc + sc.durationMs) / 1000) + 's';
      const label = document.createElement('span');
      label.textContent = (acc / 1000) + '–' + ((acc + sc.durationMs) / 1000) + 's';
      seg.append(label);
      bar.append(seg);
      acc += sc.durationMs;
    });
    wrap.append(bar);
    const ol = document.createElement('ol');
    (prop.scenes || []).forEach((sc, i) => {
      const li = document.createElement('li');
      li.setAttribute('data-scene-index', String(i));
      li.setAttribute('data-function', sc.narrativeFunction);
      li.setAttribute('data-duration', String(sc.durationMs));
      const start = (prop.scenes.slice(0, i).reduce((a, s) => a + s.durationMs, 0)) / 1000;
      const head = document.createElement('strong');
      head.textContent = 'Cena ' + (i + 1) + ' · ' + sc.narrativeFunction +
        ' · ' + start + '–' + ((start * 1000 + sc.durationMs) / 1000) + 's';
      li.append(head);
      li.append(field('Texto visual', 'creative-scene-caption-' + i, sc.caption));
      li.append(field('Título sobreposto', 'creative-scene-title-' + i, sc.titleOverlay || '', false));
      const narr = field('Narração (TXT separado)', 'creative-scene-narration-' + i, sc.narration, true);
      narr.querySelector('textarea').setAttribute('data-field', 'narration');
      li.append(narr);
      li.querySelector('input').setAttribute('data-field', 'caption');
      const mediaLabel = document.createElement('label');
      mediaLabel.textContent = 'Mídia do trabalho ';
      const msel = document.createElement('select');
      msel.setAttribute('data-field', 'mediaId');
      const empty = document.createElement('option');
      empty.value = sc.mediaId || '';
      empty.textContent = sc.mediaId ? sc.mediaId : '— sem mídia selecionada (placeholder identificado) —';
      msel.append(empty);
      (mediaOptions || []).forEach((m) => {
        if (m.id === sc.mediaId) return;
        const o = document.createElement('option');
        o.value = m.id; o.textContent = m.id + ' (' + (m.type || 'mídia') + ')';
        msel.append(o);
      });
      if (sc.mediaId) msel.value = sc.mediaId;
      mediaLabel.append(msel);
      li.append(mediaLabel);
      li.append(field('Necessidade de mídia', 'creative-scene-media-' + i, sc.mediaDescriptor || '', false));
      li.querySelectorAll('input')[li.querySelectorAll('input').length - 1]
        .setAttribute('data-field', 'mediaDescriptor');
      const titleInput = li.querySelectorAll('input')[1];
      if (titleInput) titleInput.setAttribute('data-field', 'titleOverlay');
      const regen = document.createElement('button');
      regen.type = 'button';
      regen.className = 'secondary';
      regen.textContent = 'Regenerar narração';
      regen.setAttribute('data-regen-scene', String(i));
      li.append(regen);
      ol.append(li);
    });
    wrap.append(ol);
    box.append(wrap);
  }

  function renderProposal(res, originWorkId) {
    const prop = res.proposal;
    prop._mediaOptions = res.mediaOptions || [];
    lastProposal = prop;
    proposalWorkId = originWorkId ||
      ((typeof currentWork !== 'undefined' && currentWork) ? currentWork.id : null);
    clearProposalDirty();
    lastIds = { briefing: res.briefingSuggestionId, creative: res.creativeSuggestionId };
    const box = $('creative-proposal');
    if (!box) return;
    box.hidden = false;
    box.innerHTML = '';
    const h = document.createElement('h3');
    h.textContent = 'Proposta criativa (estagiada — edição valida no servidor)';
    box.append(h);
    box.append(field('Conceito', 'creative-f-concept', prop.concept));
    box.append(field('Objetivo', 'creative-f-objective', prop.objective));
    box.append(field('Público', 'creative-f-audience', prop.audience));
    box.append(field('Tom', 'creative-f-tone', prop.tone));
    box.append(field('Mensagem principal', 'creative-f-coreMessage', prop.coreMessage, true));
    const hookWrap = document.createElement('div');
    hookWrap.append(field('Gancho', 'creative-f-hook', prop.hook));
    const hookRegen = document.createElement('button');
    hookRegen.type = 'button'; hookRegen.className = 'secondary';
    hookRegen.textContent = 'Regenerar gancho'; hookRegen.id = 'btn-creative-regen-hook';
    hookWrap.append(hookRegen);
    box.append(hookWrap);
    const ctaWrap = document.createElement('div');
    ctaWrap.append(field('CTA', 'creative-f-cta', prop.cta));
    const ctaRegen = document.createElement('button');
    ctaRegen.type = 'button'; ctaRegen.className = 'secondary';
    ctaRegen.textContent = 'Regenerar CTA'; ctaRegen.id = 'btn-creative-regen-cta';
    ctaWrap.append(ctaRegen);
    box.append(ctaWrap);
    renderStoryboard(box, prop, res.mediaOptions || []);
    const meta = document.createElement('p');
    meta.className = 'muted';
    meta.textContent = 'Formato ' + prop.profileId +
      (prop.presetId ? (' · Preset sugerido ' + prop.presetId + ' (escolha manual em Modelos comerciais)') : ' · sem preset sugerido') +
      ' · Total ' + (prop.totalDurationMs / 1000) + ' s · Motor HyperFrames · Vídeo sem áudio (narração em TXT separado).' +
      ' Modelo: ' + (res.model || '-') + '.';
    box.append(meta);
    const saveEdit = document.createElement('button');
    saveEdit.type = 'button'; saveEdit.className = 'secondary';
    saveEdit.textContent = 'Salvar edição da proposta';
    saveEdit.id = 'btn-creative-save-edit';
    box.append(saveEdit);
    box.querySelectorAll('[data-regen-scene]').forEach((b) => {
      b.addEventListener('click', () => regenerate('sceneNarration', Number(b.getAttribute('data-regen-scene'))));
    });
    hookRegen.addEventListener('click', () => regenerate('hook'));
    ctaRegen.addEventListener('click', () => regenerate('cta'));
    saveEdit.addEventListener('click', saveEditProposal);
    const actions = $('creative-actions');
    if (actions) actions.hidden = false;
    const presetBtn = $('btn-creative-preset');
    if (presetBtn) presetBtn.hidden = !prop.presetId;
    const acceptBtn = $('btn-creative-accept');
    if (acceptBtn) acceptBtn.disabled = false;
  }

  function setAcceptEnabled(on) {
    const b = $('btn-creative-accept');
    if (b) b.disabled = !on;
  }

  // Edicao nao salva nao pode ser aceita: o aceite envia os IDs estagiados,
  // entao os valores exibidos precisam estar salvos/reestagiados antes.
  function setProposalFieldsEnabled(on) {
    const box = $('creative-proposal');
    if (!box) return;
    box.querySelectorAll('input, textarea, select, button').forEach((el) => { el.disabled = !on; });
  }

  function markProposalDirty() {
    // Editar durante uma operacao em voo invalida o token dela: a resposta
    // (baseada no snapshot anterior) nao pode apagar edicoes mais novas.
    if (proposalBusyToken) opSeq += 1;
    proposalDirty = true;
    setAcceptEnabled(false);
    const hint = $('creative-dirty-hint');
    if (hint) hint.hidden = false;
  }

  function clearProposalDirty() {
    proposalDirty = false;
    const hint = $('creative-dirty-hint');
    if (hint) hint.hidden = true;
  }

  async function saveEditProposal(retried) {
    if (!currentWork || !lastProposal) return;
    if (proposalBusyToken && !retried) return; // uma operacao de proposta por vez
    if (!proposalBelongsToCurrentWork()) {
      clearProposalState();
      showError('A proposta exibida era de outro trabalho e foi descartada. Gere uma nova proposta neste trabalho.');
      return;
    }
    const originId = currentWork.id;
    const originKey = originKeyOf(currentWork);
    const token = beginProposalOp();
    showError('');
    setAcceptEnabled(false);
    setProposalFieldsEnabled(false);
    try {
      const res = await apiJson('/api/works/creative/update-proposal', {
        method: 'POST',
        body: JSON.stringify({
          workId: originId, proposal: collectProposal(),
          creativeSuggestionId: lastIds ? lastIds.creative : undefined,
          expectedContextFingerprint: fingerprintNow(),
        }),
      });
      // Resposta obsoleta (troca de trabalho/tenant ou operacao mais nova,
      // mesmo voltando ao mesmo trabalho): descarta sem tocar a UI atual.
      if (!isCurrentProposalOp(token, originKey)) return;
      renderProposal(res, originId);
      document.getElementById('p-btn-refresh')?.click();
    } catch (err) {
      if (!isCurrentProposalOp(token, originKey)) return;
      if (!retried && /conflit|409|fingerprint|desatualiz/i.test(err.message + ' ' + (err.code || ''))) {
        // O fingerprint mudou com o reestagiamento anterior: recarrega o
        // planejamento e tenta uma unica vez com a versao atual.
        proposalBusyToken = 0;
        document.getElementById('p-btn-refresh')?.click();
        await new Promise((r) => setTimeout(r, 900));
        return saveEditProposal(true);
      }
      showError('Edição inválida: ' + err.message + ' A última proposta válida foi preservada.');
      setAcceptEnabled(!proposalDirty);
    } finally {
      if (proposalBusyToken === token) {
        proposalBusyToken = 0;
        setProposalFieldsEnabled(true);
      }
    }
  }

  async function regenerate(fieldName, sceneIndex) {
    if (!currentWork || !lastProposal) return;
    if (proposalBusyToken) return; // uma operacao de proposta por vez
    if (!proposalBelongsToCurrentWork()) {
      clearProposalState();
      showError('A proposta exibida era de outro trabalho e foi descartada. Gere uma nova proposta neste trabalho.');
      return;
    }
    const originId = currentWork.id;
    const originKey = originKeyOf(currentWork);
    const token = beginProposalOp();
    showError('');
    setAcceptEnabled(false);
    setProposalFieldsEnabled(false);
    try {
      const res = await apiJson('/api/works/creative/regenerate-field', {
        method: 'POST',
        body: JSON.stringify({
          workId: originId, proposal: collectProposal(), field: fieldName,
          sceneIndex: sceneIndex,
          creativeSuggestionId: lastIds ? lastIds.creative : undefined,
          expectedContextFingerprint: fingerprintNow(),
        }),
      });
      if (!isCurrentProposalOp(token, originKey)) return; // obsoleta: descarta sem tocar a UI
      renderProposal(res, originId);
      document.getElementById('p-btn-refresh')?.click();
      refreshStatus();
    } catch (err) {
      if (!isCurrentProposalOp(token, originKey)) return;
      showError('Não foi possível regenerar: ' + err.message + ' A proposta atual foi preservada.');
      setAcceptEnabled(!proposalDirty);
    } finally {
      if (proposalBusyToken === token) {
        proposalBusyToken = 0;
        setProposalFieldsEnabled(true);
      }
    }
  }

  function startElapsed(label) {
    const el = $('creative-status');
    const started = Date.now();
    const timer = setInterval(() => {
      if (el) el.textContent = label + '… (' + Math.round((Date.now() - started) / 1000) +
        's — modelos de raciocínio podem levar 1–2 min; a ideia digitada está preservada).';
    }, 1000);
    return () => clearInterval(timer);
  }

  async function generate() {
    if (generating) return;
    const instruction = ($('creative-instruction') || {}).value || '';
    if (!instruction.trim()) { showError('Descreva o que você deseja produzir antes de gerar.'); return; }
    if (!currentWork) { showError('Abra ou crie um trabalho primeiro.'); return; }
    generating = true;
    showError('');
    const originId = currentWork.id;
    const originKey = originKeyOf(currentWork);
    const token = beginProposalOp();
    setProposalFieldsEnabled(false);
    const stopElapsed = startElapsed('Gerando proposta');
    const btn = $('btn-creative-generate');
    if (btn) { btn.disabled = true; btn.textContent = 'Gerando proposta…'; }
    try {
      const profileId = ($('creative-profile') || {}).value || undefined;
      const res = await apiJson('/api/works/creative/propose', {
        method: 'POST',
        body: JSON.stringify({
          workId: originId, instruction: instruction.trim(),
          profileId: profileId, expectedContextFingerprint: fingerprintNow(),
        }),
      });
      // Troca rapida de trabalho/tenant durante a geracao (inclusive volta
      // ao mesmo trabalho apos sair): a resposta e descartada; o par ja
      // estagiado no servidor fica no historico do trabalho de origem.
      if (!isCurrentProposalOp(token, originKey)) return;
      renderProposal(res, originId);
      document.getElementById('p-btn-refresh')?.click();
    } catch (err) {
      if (!isCurrentProposalOp(token, originKey)) return;
      showError('Não foi possível gerar a proposta: ' + err.message +
        ' Sua ideia foi preservada acima; ajuste e tente novamente.');
    } finally {
      if (proposalBusyToken === token) {
        proposalBusyToken = 0;
        setProposalFieldsEnabled(true);
      }
      stopElapsed();
      generating = false;
      if (btn) { btn.disabled = false; btn.textContent = 'Gerar proposta criativa'; }
      refreshStatus();
    }
  }

  async function acceptPair() {
    if (!lastIds || !currentWork) return;
    if (proposalBusyToken) return; // uma operacao de proposta por vez
    if (proposalDirty) {
      showError('Salve a edição da proposta antes de aceitar — o aceite incorpora os valores salvos/estagiados, não os digitados ainda não salvos.');
      return;
    }
    if (!proposalBelongsToCurrentWork()) {
      clearProposalState();
      showError('A proposta exibida era de outro trabalho e foi descartada. Gere uma nova proposta neste trabalho.');
      return;
    }
    const originId = currentWork.id;
    const originKey = originKeyOf(currentWork);
    const token = beginProposalOp();
    setProposalFieldsEnabled(false);
    const btn = $('btn-creative-accept');
    if (btn) btn.disabled = true;
    try {
      await apiJson('/api/works/creative/accept', {
        method: 'POST',
        body: JSON.stringify({
          workId: originId,
          briefingSuggestionId: lastIds.briefing,
          creativeSuggestionId: lastIds.creative,
          expectedContextFingerprint: fingerprintNow(),
        }),
      });
      if (!isCurrentProposalOp(token, originKey)) return; // aceite feito no servidor; UI atual nao e tocada
      document.getElementById('p-btn-refresh')?.click();
      showError('');
      const box = $('creative-proposal');
      if (box) {
        const done = document.createElement('p');
        done.className = 'muted';
        done.textContent = 'Proposta aceita e incorporada ao planejamento. Revise as cenas, aplique o preset sugerido em Modelos comerciais se desejar e prepare a exportação pela Fila de Produção — nenhum render foi disparado.';
        box.append(done);
      }
      if (typeof renderGuidedMode === 'function') renderGuidedMode();
    } catch (err) {
      if (!isCurrentProposalOp(token, originKey)) return;
      showError('Não foi possível incorporar a proposta: ' + err.message +
        ' Se o briefing já foi incorporado, aceite o roteiro restante pela caixa de sugestões do Planejamento.');
      if (btn) btn.disabled = false;
    } finally {
      if (proposalBusyToken === token) {
        proposalBusyToken = 0;
        setProposalFieldsEnabled(true);
      }
    }
  }

  function bind() {
    const proposalBox = $('creative-proposal');
    if (proposalBox) {
      proposalBox.addEventListener('input', markProposalDirty);
      proposalBox.addEventListener('change', markProposalDirty);
    }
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
    // Disponibilidade na criacao depende do projeto selecionado (Conexao e por projeto).
    document.querySelectorAll('#work-project').forEach((sel) => {
      sel.addEventListener('change', () => refreshStatus());
    });
    const titleEl = $('active-work-title');
    if (titleEl && window.MutationObserver) {
      new MutationObserver(() => {
        if (typeof currentWork !== 'undefined' && currentWork && lastProposal &&
            currentWork.id !== proposalWorkId) {
          clearProposalState();
          refreshStatus();
        }
      }).observe(titleEl, { childList: true, characterData: true, subtree: true });
    }
    refreshStatus();
  }

  // HF-FIRST-05: a troca de modo (mode-switch.js) muda productionMode no
  // mesmo trabalho; a secao criativa precisa reavaliar visibilidade.
  document.addEventListener('studio:production-mode-changed', () => { refreshStatus(); });

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
