// Integracao dos modos (HF-FIRST-05): troca de productionMode no mesmo trabalho.
//
// Um unico modelo de trabalho, tres experiencias: trocar de modo salva o
// draft atual pelo fluxo existente (saveWork) e muda SOMENTE o campo
// productionMode via salvamento parcial (/api/works/save), que o servidor
// valida (inclusive o gate do Criativo IA). Briefing, cenas, preset,
// historico de sugestoes e drafts nao sao convertidos nem perdidos.
// A protecao usa a chave estavel de origem (id|projeto|tenantId): resposta
// pos-troca so e aplicada se o trabalho ativo ainda e o mesmo da origem.
(function () {
  'use strict';

  const MODE_LABELS = {
    guided: 'Guiado',
    'ai-creative': 'Criativo IA',
    advanced: 'Avançado',
  };

  let switching = false;
  let creativeAvailable = null;
  let availSeq = 0;
  // Dirty por evento para campos do Planejamento fora da comparacao direta
  // (perguntas, claims, hooks, cards, canais): qualquer input/change/clique
  // nas secoes de planejamento (exceto esta barra e o Criativo IA) marca
  // pendencia ate o fingerprint do servidor mudar (load/save de overview).
  let eventDirty = false;
  let lastSeenFingerprint = null;

  function $(id) { return document.getElementById(id); }

  function activeWork() {
    return (typeof currentWork !== 'undefined' && currentWork) ? currentWork : null;
  }

  function originKeyOf(work) {
    if (!work) return '';
    return [work.id || '', work.project || '', work.tenantId || ''].join('|');
  }

  function showError(message) {
    const box = $('mode-switch-error');
    if (!box) return;
    box.hidden = !message;
    box.textContent = message || '';
  }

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

  function creativeBusy() {
    const btn = $('btn-creative-generate');
    return Boolean(btn && /Gerando/i.test(btn.textContent || ''));
  }

  async function refreshCreativeAvailability(work) {
    const seq = ++availSeq;
    try {
      const data = await apiJson('/api/creative/status?workId=' + encodeURIComponent(work.id));
      if (seq !== availSeq) return;
      creativeAvailable = Boolean(data.available);
    } catch (err) {
      if (seq !== availSeq) return;
      creativeAvailable = false;
    }
  }

  // Checkpoint E (HF-FIRST-05F): o Planejamento tem salvamento proprio
  // (Etapas 1/2) e NAO e persistido pelo saveWork da troca de modo. Edicoes
  // no DOM do planejamento que nao foram salvas seriam perdidas ao recarregar
  // ou trocar de trabalho — a troca e bloqueada com instrucao explicita em
  // vez de salvar implicitamente (semantica aprovada preservada).
  // A comparacao e contra o planejamento PERSISTIDO buscado do servidor na
  // hora da troca: window.planningOverview e mutavel localmente
  // (syncPlanningFromDOM copia o DOM para ele antes de salvar), logo nao
  // serve como baseline confiavel (finding P2 da revisao 05F).
  function pendingAgainst(p) {
    if (!p) return false;
    const val = (id) => { const el = $(id); return el ? (el.value || '') : null; };
    const b = p.briefing || {};
    const ext = p.briefingExtended || {};
    const scalars = [
      ['p-idea-text', p.ideaText || ''],
      ['p-b-objective', b.objective || ''],
      ['p-b-audience', b.audience || ''],
      ['p-b-core', b.coreMessage || ''],
      ['p-b-evidence', b.supportEvidence || ''],
      ['p-b-cta', b.cta || ''],
      ['p-b-hook', b.hook || ''],
      ['p-b-script', (p.creative && p.creative.scriptSummary) || b.scriptSummary || ''],
      ['p-b-product', ext.product || ''],
      ['p-b-tone', ext.tone || ''],
    ];
    for (const [id, expected] of scalars) {
      const v = val(id);
      if (v !== null && v !== expected) return true;
    }
    const scenes = (p.creative && p.creative.videoScenes) || [];
    const rows = document.querySelectorAll('#p-scenes-list [data-s-index]');
    if (rows.length !== scenes.length) return true;
    for (const row of rows) {
      const s = scenes[Number(row.getAttribute('data-s-index'))];
      if (!s) return true;
      const cap = row.querySelector('.p-scene-caption');
      const dur = row.querySelector('.p-scene-duration');
      const title = row.querySelector('.p-scene-title');
      const narr = row.querySelector('.p-scene-narration');
      const media = row.querySelector('.p-scene-media');
      const idEl = row.querySelector('.p-scene-id');
      const nf = row.querySelector('.p-scene-nf');
      const motion = row.querySelector('.p-scene-motion');
      const obj = row.querySelector('.p-scene-objective');
      const desc = row.querySelector('.p-scene-desc');
      if (cap && cap.value !== (s.caption || '')) return true;
      if (dur && Number(dur.value) !== Number(s.durationMs || 0)) return true;
      if (title && title.value !== (s.titleOverlay || '')) return true;
      if (narr && narr.value !== (s.narration || '')) return true;
      if (media) {
        // Baseline hidratada: midia salva fora do catalogo renderiza vazia
        // de proposito; comparar com '' nesse caso, nao com o id salvo.
        const expectedMedia = [...media.options].some((o) => o.value === (s.mediaId || ''))
          ? (s.mediaId || '') : '';
        if ((media.value || '') !== expectedMedia) return true;
      }
      if (idEl && idEl.value !== (s.id || '')) return true;
      if (nf && nf.value !== (s.narrativeFunction || '')) return true;
      if (motion && motion.value !== (s.motionIntent || 'none')) return true;
      if (obj && obj.value !== (s.objective || '')) return true;
      if (desc && desc.value !== (s.requiredMediaDescriptor || '')) return true;
    }
    // Listas estruturais do planejamento (contagens DOM x persistido):
    const count = (sel) => document.querySelectorAll(sel).length;
    if (count('#p-questions-list [data-q-index]') !== (p.questions || []).length) return true;
    if (count('#p-claims-list [data-c-index]') !== (p.claims || []).length) return true;
    const creative = p.creative || {};
    if (count('#p-cards-list [data-card-index]') !== (creative.carouselCards || []).length) return true;
    if (count('#p-motion-suggestions-list [data-ms-index]') !== (creative.motionSuggestions || []).length) return true;
    // Perguntas/claims/hooks/cards: valores completos contra o persistido.
    const pick = (row, sel, expected) => {
      const elx = row.querySelector(sel);
      return elx && elx.value !== expected;
    };
    for (const row of document.querySelectorAll('#p-questions-list [data-q-index]')) {
      const q = (p.questions || [])[Number(row.getAttribute('data-q-index'))];
      if (!q) return true;
      if (pick(row, '.p-q-dim', q.dimension || '')) return true;
      if (pick(row, '.p-q-text', q.question || '')) return true;
      if (pick(row, '.p-q-answer', q.answer || '')) return true;
    }
    for (const row of document.querySelectorAll('#p-claims-list [data-c-index]')) {
      const c = (p.claims || [])[Number(row.getAttribute('data-c-index'))];
      if (!c) return true;
      if (pick(row, '.p-claim-statement', c.statement || '')) return true;
      if (pick(row, '.p-claim-warning', c.warning || '')) return true;
      if (pick(row, '.p-claim-status', c.status || '')) return true;
      if (pick(row, '.p-claim-evidence-media', c.evidenceMediaId || '')) return true;
      const conf = row.querySelector('.p-claim-requires-conf');
      if (conf && conf.checked !== Boolean(c.requiresConfirmation)) return true;
    }
    const hooks = creative.hookOptions || [];
    if (count('#p-hooks-list [data-h-index]') !== hooks.length) return true;
    for (const row of document.querySelectorAll('#p-hooks-list [data-h-index]')) {
      const h = hooks[Number(row.getAttribute('data-h-index'))];
      if (!h) return true;
      if (pick(row, '.p-hook-text', h.text || '')) return true;
      if (pick(row, '.p-hook-angle', h.angle || '')) return true;
      const radio = row.querySelector('.p-hook-radio');
      const shouldCheck = (creative.selectedHookId || '') === (h.id || radio?.value || '');
      if (radio && radio.checked !== shouldCheck) return true;
    }
    for (const row of document.querySelectorAll('#p-cards-list [data-card-index]')) {
      const c = (creative.carouselCards || [])[Number(row.getAttribute('data-card-index'))];
      if (!c) return true;
      if (pick(row, '.p-card-id', c.id || '')) return true;
      if (pick(row, '.p-card-role', c.role || 'content')) return true;
      if (pick(row, '.p-card-title', c.title || '')) return true;
      if (pick(row, '.p-card-body', c.body || '')) return true;
      if (pick(row, '.p-card-desc', c.requiredMediaDescriptor || '')) return true;
      const cardMedia = row.querySelector('.p-card-media');
      if (cardMedia) {
        const expectedMedia = [...cardMedia.options].some((o) => o.value === (c.mediaId || ''))
          ? (c.mediaId || '') : '';
        if ((cardMedia.value || '') !== expectedMedia) return true;
      }
    }
    const checkedProfiles = [...document.querySelectorAll('.p-profile-check:checked')].map((el) => el.value);
    const persistedProfiles = (p.briefingExtended || {}).recommendedProfiles || [];
    if (checkedProfiles.length !== persistedProfiles.length ||
        checkedProfiles.some((v) => !persistedProfiles.includes(v))) return true;
    const copies = creative.channelCopies || {};
    for (const card of document.querySelectorAll('#p-channels-list [data-p-channel-id]')) {
      const pid = card.getAttribute('data-p-channel-id');
      const entry = copies[pid] || {};
      for (const f of card.querySelectorAll('[data-pch-field]')) {
        const key = f.getAttribute('data-pch-field');
        if (f.value !== (entry[key] || '')) return true;
      }
    }
    return false;
  }

  let lastOverviewRef = null;

  function refreshBaseline() {
    const ov = window.planningOverview;
    if (!ov) return;
    const fp = ov.fingerprints ? ov.fingerprints.contextFingerprint : null;
    // Novo objeto de overview = carga/salvamento vindo do servidor: o DOM foi
    // re-renderizado a partir do persistido, entao o dirty por evento zera.
    if (ov !== lastOverviewRef) {
      lastOverviewRef = ov;
      lastSeenFingerprint = fp;
      eventDirty = false;
    } else if (fp && fp !== lastSeenFingerprint) {
      lastSeenFingerprint = fp;
      eventDirty = false;
    }
  }

  function planningPending() {
    refreshBaseline();
    if (eventDirty) return true;
    const ov = window.planningOverview;
    return pendingAgainst(ov && ov.planning);
  }

  async function planningPendingFresh(workId) {
    const data = await apiJson('/api/works/planning?id=' + encodeURIComponent(workId));
    return pendingAgainst(data && data.planning);
  }

  function renderPendingHint() {
    const hint = $('mode-switch-pending');
    if (hint) hint.hidden = !planningPending();
  }

  function renderModeButtons(work) {
    const current = work.productionMode || 'advanced';
    const info = $('mode-switch-current');
    if (info) {
      info.textContent = 'Trabalho ' + (work.name || work.id) + ' · modo atual: ' +
        (MODE_LABELS[current] || current) + ' (' + current + ')' +
        (current === 'ai-creative' && creativeAvailable === false
          ? ' — o Criativo IA não está disponível nesta estação para este projeto; os demais modos seguem funcionais.'
          : '');
    }
    document.querySelectorAll('#sec-mode-switch [data-target-mode]').forEach((btn) => {
      const target = btn.getAttribute('data-target-mode');
      const isCurrent = target === current;
      btn.disabled = switching || isCurrent ||
        (target === 'ai-creative' && creativeAvailable === false);
      btn.textContent = (MODE_LABELS[target] || target) + (isCurrent ? ' (atual)' : '');
      btn.title = target === 'ai-creative' && creativeAvailable === false
        ? 'Criativo IA indisponível: configure uma Conexão de texto para o projeto (aba Conexões) ou STUDIO_LLM_* nesta estação.'
        : '';
    });
  }

  window.renderModeSwitch = function renderModeSwitch() {
    const section = $('sec-mode-switch');
    if (!section) return;
    const work = activeWork();
    if (!work) {
      section.hidden = true;
      return;
    }
    section.hidden = false;
    renderPendingHint();
    renderModeButtons(work);
    refreshCreativeAvailability(work).then(() => {
      if (activeWork() && originKeyOf(activeWork()) === originKeyOf(work)) {
        renderModeButtons(activeWork());
      }
    }).catch(() => {});
  };

  async function switchProductionMode(target) {
    const work = activeWork();
    if (!work || switching) return;
    const current = work.productionMode || 'advanced';
    if (target === current) return;
    const originId = work.id;
    const originKey = originKeyOf(work);
    // Lock adquirido ANTES de qualquer await: cliques em dois botoes de modo
    // nao podem passar juntos pela guarda (finding P2 da revisao 05F).
    switching = true;
    showError('');
    renderModeButtons(work);
    try {
      if (creativeBusy()) {
        showError('Aguarde a geração da proposta criativa concluir antes de trocar de modo — nada foi trocado.');
        return;
      }
      refreshBaseline();
      let pending;
      try {
        pending = eventDirty || await planningPendingFresh(work.id);
      } catch (err) {
        showError('Não foi possível conferir o planejamento salvo antes de trocar de modo: ' + err.message +
          ' Nada foi trocado; tente novamente.');
        return;
      }
      if (!activeWork() || originKeyOf(activeWork()) !== originKey) return;
      if (pending) {
        showError('Há alterações no Planejamento ainda não salvas. Salve o planejamento ' +
          '(Salvar Etapa 1/2 ou Salvar planejamento) antes de trocar de modo — ' +
          'a troca não descarta nada, mas recarregar ou trocar de trabalho perderia essas edições. Nada foi trocado.');
        renderPendingHint();
        return;
      }
      // 1) Persiste o estado atual pelos fluxos existentes (drafts do editor).
      if (typeof saveWork === 'function') await saveWork(true);
      if (!activeWork() || originKeyOf(activeWork()) !== originKey) return; // trocou de trabalho no meio: nao toca no novo
      // 2) Troca somente o productionMode (servidor valida inclusive o gate IA).
      const data = await apiJson('/api/works/save', {
        method: 'POST',
        body: JSON.stringify({ workId: originId, productionMode: target }),
      });
      if (!activeWork() || originKeyOf(activeWork()) !== originKey) return;
      if (data && data.work) {
        activeWork().productionMode = data.work.productionMode || target;
        // A base de versao tambem muda no salvamento parcial: sem isto, a
        // PROXIMA troca enviaria baseUpdatedAt defasada e colidiria consigo.
        if (data.work.updatedAt) activeWork().updatedAt = data.work.updatedAt;
        if (data.work.workVersion !== undefined) activeWork().workVersion = data.work.workVersion;
      } else activeWork().productionMode = target;
      document.dispatchEvent(new CustomEvent('studio:production-mode-changed', {
        detail: { workId: originId, mode: target },
      }));
      if (typeof window.renderGuidedMode === 'function') window.renderGuidedMode();
      if (typeof window.renderAdvancedMode === 'function') window.renderAdvancedMode();
      if (typeof window.renderModeSwitch === 'function') window.renderModeSwitch();
      if (typeof renderActiveWorkBar === 'function') renderActiveWorkBar();
    } catch (err) {
      if (activeWork() && originKeyOf(activeWork()) === originKey) {
        showError('Não foi possível trocar para ' + (MODE_LABELS[target] || target) + ': ' + err.message +
          ' O modo atual foi preservado.');
      }
    } finally {
      switching = false;
      const now = activeWork();
      if (now) renderModeButtons(now);
    }
  }

  function bind() {
    document.querySelectorAll('#sec-mode-switch [data-target-mode]').forEach((btn) => {
      btn.addEventListener('click', () => {
        switchProductionMode(btn.getAttribute('data-target-mode')).catch(() => {});
      });
    });
    const planning = $('mode-planning');
    if (planning) {
      const markDirty = (ev) => {
        const t = ev.target;
        // Apenas edicoes das Etapas 1/2 do Planejamento contam como pendentes:
        // modos de preenchimento, checkboxes de aplicacao (Etapa 3), painel
        // avancado (edita o DRAFT, salvo pela propria troca), guiado
        // (somente leitura) e Criativo IA sao transientes ou de outro fluxo.
        if (!t || !(t.closest('#p-stage1-section') || t.closest('#p-stage2-section'))) return;
        eventDirty = true;
        renderPendingHint();
      };
      planning.addEventListener('input', markDirty);
      planning.addEventListener('change', markDirty);
    }
    if (planning && window.MutationObserver) {
      new MutationObserver(() => {
        if (!planning.hidden) window.renderModeSwitch();
      }).observe(planning, { attributes: true, attributeFilter: ['hidden'] });
    }
    window.renderModeSwitch();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
