// Modo avancado (HF-FIRST-04): workspace formal sobre os editores existentes.
// Nao cria persistencia, preview, validacao ou exportacao paralelos: le e
// edita o MESMO draft (VideoRequest) do editor de Videos, reutiliza a
// timeline de montagem/preview existentes e salva pelo fluxo atual do
// trabalho. A selecao usa o ID estavel da cena (nunca titulo/indice volatil
// como identidade); o indice interno (selectedSceneIndex) e resolvido pelo
// ID a cada clique, como nos demais componentes.
(function () {
  'use strict';

  let saving = false;
  let renderedOriginKey = '';

  function $(id) { return document.getElementById(id); }

  function activeWork() {
    return (typeof currentWork !== 'undefined' && currentWork) ? currentWork : null;
  }

  function originKeyOf(work) {
    if (!work) return '';
    return [work.id || '', work.project || '', work.tenantId || ''].join('|');
  }

  function scenes() {
    return (typeof draft !== 'undefined' && draft && Array.isArray(draft.scenes)) ? draft.scenes : [];
  }

  function mediaList() {
    return (typeof draft !== 'undefined' && draft && Array.isArray(draft.media)) ? draft.media : [];
  }

  function fmtLocal(ms) {
    if (typeof fmtMs === 'function') return fmtMs(ms);
    const v = Math.max(0, Number(ms) || 0);
    return (v / 1000).toFixed(1).replace(/\.0$/, '') + 's';
  }

  function narrativeOptions() {
    if (typeof NARRATIVE !== 'undefined' && Array.isArray(NARRATIVE)) return NARRATIVE;
    return ['hook', 'context', 'problem', 'demonstration', 'explanation', 'proof', 'transition', 'cta', 'closing'];
  }

  function motionOptions() {
    if (typeof MOTION !== 'undefined' && Array.isArray(MOTION)) return MOTION;
    return ['none', 'slow-zoom'];
  }

  function selectedIndex() {
    const list = scenes();
    if (!list.length) return -1;
    let idx = (typeof selectedSceneIndex !== 'undefined' && Number.isInteger(selectedSceneIndex))
      ? selectedSceneIndex : 0;
    if (idx < 0 || idx >= list.length) idx = 0;
    return idx;
  }

  function selectedScene() {
    const idx = selectedIndex();
    return idx >= 0 ? scenes()[idx] : null;
  }

  function selectSceneById(sceneId) {
    const idx = scenes().findIndex((s) => String(s.id) === String(sceneId));
    if (idx < 0) return false;
    if (typeof selectedSceneIndex !== 'undefined') selectedSceneIndex = idx;
    if (typeof vLastFrameInfo !== 'undefined') vLastFrameInfo = null;
    if (typeof renderScenes === 'function') renderScenes();
    renderAdvancedMode();
    return true;
  }

  function goToMode(mode, id) {
    if (mode && typeof setMode === 'function') setMode(mode);
    requestAnimationFrame(() => requestAnimationFrame(() => {
      const node = document.getElementById(id);
      if (node) node.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }));
  }

  function showError(message) {
    const box = $('advanced-error');
    if (!box) return;
    box.hidden = !message;
    box.textContent = message || '';
  }

  function activeProfileInfo() {
    const work = activeWork();
    const profileId = (typeof activeVideoProfileId !== 'undefined' && activeVideoProfileId)
      || ((draft && draft.profiles && draft.profiles[0]) || '');
    let fps = null;
    const overview = window.planningOverview;
    const allowed = (overview && overview.allowedProfiles) || [];
    const found = allowed.find((p) => p.id === profileId);
    if (found && found.fps !== undefined && found.fps !== null) fps = found.fps;
    return { profileId, fps };
  }

  function previewStateText() {
    const badge = $('v-preview-render-badge');
    const badgeText = badge ? (badge.textContent || '').trim() : '';
    const planOut = $('preview-output');
    const hasPlan = Boolean(planOut && (planOut.textContent || '').trim());
    if (/Prévia atualizada/.test(badgeText)) {
      return 'Preview audiovisual atual — sincronizado com a edição deste destino (gerado em Vídeos › Prévia; não é render de produção).';
    }
    if (/versão anterior/.test(badgeText)) {
      return 'Preview DESATUALIZADO — a montagem mudou desde a última prévia; gere novamente em Vídeos › Prévia.';
    }
    if (/Gerando|Iniciando/.test(badgeText)) return 'Preview sendo gerado…';
    if (/Falha|Erro/.test(badgeText)) return 'Última geração de preview FALHOU — veja o detalhe em Vídeos › Prévia.';
    if (hasPlan) return 'Plano de montagem calculado (sem FFmpeg) em Vídeos › Prévia; nenhuma imagem é apresentada como preview audiovisual.';
    return 'Preview indisponível — gere em Vídeos › Prévia da montagem.';
  }

  function field(labelText, input) {
    const label = document.createElement('label');
    label.textContent = labelText + ' ';
    label.append(input);
    return label;
  }

  function makeInput(type, value) {
    const input = document.createElement('input');
    input.type = type;
    input.value = value === undefined || value === null ? '' : String(value);
    return input;
  }

  function renderTimeline() {
    const bar = $('advanced-timeline');
    if (!bar) return;
    bar.innerHTML = '';
    const list = scenes();
    const sel = selectedScene();
    if (!list.length) {
      const span = document.createElement('span');
      span.className = 'muted';
      span.textContent = 'Nenhuma cena no editor de Vídeos ainda.';
      bar.append(span);
      return;
    }
    let acc = 0;
    list.forEach((s, i) => {
      const dur = Math.max(0, Number(s.durationMs) || 0);
      const start = acc;
      acc += dur;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'timeline-chip advanced-seg' + (sel && String(s.id) === String(sel.id) ? ' active' : '');
      btn.setAttribute('data-scene-id', String(s.id));
      btn.setAttribute('data-start-ms', String(start));
      btn.style.flexGrow = String(Math.max(1, dur));
      const strong = document.createElement('strong');
      strong.textContent = (i + 1) + '. ' + (s.id || ('cena-' + (i + 1)));
      const small = document.createElement('small');
      small.textContent = fmtLocal(start) + ' → ' + fmtLocal(acc) + ' (' + fmtLocal(dur) + ')';
      btn.append(strong, small);
      btn.addEventListener('click', () => selectSceneById(s.id));
      bar.append(btn);
    });
    const total = $('advanced-total');
    if (total) {
      total.textContent = 'Duração total (draft): ' + fmtLocal(acc) + ' · ' + list.length +
        ' cena(s) · seleção por ID estável; recortes/enquadramento detalhados no editor de Vídeos.';
    }
  }

  function renderSceneList() {
    const box = $('advanced-scenes');
    if (!box) return;
    box.innerHTML = '';
    const list = scenes();
    const sel = selectedScene();
    if (!list.length) {
      const p = document.createElement('p');
      p.className = 'muted';
      p.textContent = 'Nenhuma cena. Adicione pelo editor de Vídeos (Adicionar cena).';
      box.append(p);
      return;
    }
    const mediaIds = new Set(mediaList().map((m) => m.id));
    list.forEach((s, i) => {
      const hasMedia = Boolean(s.mediaId && mediaIds.has(s.mediaId));
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'secondary advanced-scene-btn' + (sel && String(s.id) === String(sel.id) ? ' active-scene' : '');
      btn.setAttribute('data-scene-id', String(s.id));
      const title = document.createElement('strong');
      title.textContent = (i + 1) + '. ' + (s.id || ('cena-' + (i + 1)));
      const meta = document.createElement('small');
      meta.textContent = (s.narrativeFunction || '-') + ' · ' + fmtLocal(s.durationMs) + ' · ' +
        (hasMedia ? ('mídia ' + s.mediaId) : 'sem mídia válida');
      btn.append(title, meta);
      btn.addEventListener('click', () => selectSceneById(s.id));
      box.append(btn);
    });
  }

  function renderLayers(scene) {
    const ul = $('advanced-layers');
    if (!ul) return;
    ul.innerHTML = '';
    const add = (text) => {
      const li = document.createElement('li');
      li.textContent = text;
      ul.append(li);
    };
    if (!scene) { add('Selecione uma cena para ver suas camadas reais.'); return; }
    const media = mediaList().find((m) => m.id === scene.mediaId);
    add(media ? ('Mídia: ' + media.id + ' (' + (media.type || 'tipo não declarado') + ')')
      : 'Mídia: nenhuma válida vinculada a esta cena');
    let framingText = 'Enquadramento: ver editor de Vídeos';
    if (typeof getSceneFraming === 'function' && typeof activeVideoProfileId !== 'undefined' && activeVideoProfileId) {
      const f = getSceneFraming(scene, activeVideoProfileId);
      framingText = f ? ('Enquadramento (' + activeVideoProfileId + '): Preencher ' + f.zoomPercent +
        '% centro (' + Number(f.centerX).toFixed(2) + ', ' + Number(f.centerY).toFixed(2) + ')')
        : ('Enquadramento (' + activeVideoProfileId + '): Ajustar');
    }
    add(framingText);
    add('Título sobreposto: ' + (scene.title ? ('“' + scene.title + '”') : '—'));
    add('Legenda da cena: ' + (scene.caption ? ('“' + scene.caption + '”') : '—'));
    add('Narração (roteiro TXT externo, não é faixa de áudio): ' +
      (scene.narration ? ('“' + String(scene.narration).slice(0, 80) + '”') : '—'));
    add('Movimento: ' + (scene.motionIntent || 'none') + ' · Função: ' + (scene.narrativeFunction || '-'));
  }

  function renderProps(scene, work) {
    const box = $('advanced-props');
    if (!box) return;
    box.innerHTML = '';
    if (!scene) {
      const p = document.createElement('p');
      p.className = 'muted';
      p.textContent = 'Selecione uma cena para editar suas propriedades suportadas.';
      box.append(p);
      return;
    }
    const originKey = renderedOriginKey;
    const stillMine = () => originKeyOf(activeWork()) === originKey;
    const touchStructural = () => {
      if (typeof renderScenes === 'function') renderScenes();
      if (typeof schedulePreviewStatusRefresh === 'function') schedulePreviewStatusRefresh();
      renderAdvancedMode();
    };
    const queuePreview = () => {
      // Sincroniza o editor de Videos (cards/timeline) com o mesmo draft:
      // sem isto, abrir Videos mostrava valores antigos e uma edicao la
      // podia sobrescrever as do painel avancado (finding P2 HF-FIRST-04F).
      if (typeof renderScenes === 'function') renderScenes();
      if (typeof schedulePreviewStatusRefresh === 'function') schedulePreviewStatusRefresh();
    };

    const idInput = makeInput('text', scene.id);
    idInput.id = 'advanced-f-id';
    idInput.addEventListener('change', () => {
      if (!stillMine()) { renderAdvancedMode(); return; }
      const next = idInput.value.trim();
      if (!next) { idInput.value = scene.id || ''; return; }
      scene.id = next;
      touchStructural();
    });
    box.append(field('ID da cena', idInput));

    const presetId = (work && work.preset && work.preset.presetId) || '';
    const durInput = makeInput('number', scene.durationMs);
    durInput.id = 'advanced-f-duration';
    durInput.min = '1';
    durInput.step = '100';
    if (presetId) {
      durInput.disabled = true;
      durInput.title = 'Preset vinculado: durações autorais são geridas em Modelos comerciais.';
    }
    durInput.addEventListener('input', () => {
      if (!stillMine()) return;
      const v = Number(durInput.value);
      if (Number.isFinite(v) && v >= 1) {
        scene.durationMs = v;
        renderTimeline();
        const layers = $('advanced-layers');
        if (layers) renderLayers(scene);
        queuePreview();
      }
    });
    box.append(field(presetId ? 'Duração (ms) — bloqueada pelo preset' : 'Duração (ms)', durInput));

    const nfSel = document.createElement('select');
    nfSel.id = 'advanced-f-narrative';
    narrativeOptions().forEach((v) => {
      const o = document.createElement('option');
      o.value = v; o.textContent = v;
      nfSel.append(o);
    });
    nfSel.value = scene.narrativeFunction || 'demonstration';
    nfSel.addEventListener('change', () => {
      if (!stillMine()) { renderAdvancedMode(); return; }
      scene.narrativeFunction = nfSel.value;
      touchStructural();
    });
    box.append(field('Função narrativa', nfSel));

    const motionSel = document.createElement('select');
    motionSel.id = 'advanced-f-motion';
    motionOptions().forEach((v) => {
      const o = document.createElement('option');
      o.value = v; o.textContent = v;
      motionSel.append(o);
    });
    motionSel.value = scene.motionIntent || 'none';
    motionSel.addEventListener('change', () => {
      if (!stillMine()) { renderAdvancedMode(); return; }
      scene.motionIntent = motionSel.value;
      touchStructural();
    });
    box.append(field('Movimento', motionSel));

    const mediaSel = document.createElement('select');
    mediaSel.id = 'advanced-f-media';
    const emptyOpt = document.createElement('option');
    emptyOpt.value = '';
    emptyOpt.textContent = '— mídia —';
    mediaSel.append(emptyOpt);
    mediaList().forEach((m) => {
      const o = document.createElement('option');
      o.value = m.id;
      o.textContent = m.id + ' (' + (m.type || 'mídia') + ')';
      mediaSel.append(o);
    });
    mediaSel.value = scene.mediaId || '';
    mediaSel.addEventListener('change', () => {
      if (!stillMine()) { renderAdvancedMode(); return; }
      scene.mediaId = mediaSel.value;
      touchStructural();
    });
    box.append(field('Mídia do trabalho', mediaSel));

    const titleInput = makeInput('text', scene.title || '');
    titleInput.id = 'advanced-f-title';
    titleInput.addEventListener('input', () => {
      if (!stillMine()) return;
      scene.title = titleInput.value || undefined;
      renderLayers(scene);
      queuePreview();
    });
    box.append(field('Título sobreposto', titleInput));

    const captionInput = makeInput('text', scene.caption || '');
    captionInput.id = 'advanced-f-caption';
    captionInput.addEventListener('input', () => {
      if (!stillMine()) return;
      scene.caption = captionInput.value;
      renderLayers(scene);
      queuePreview();
    });
    box.append(field('Legenda da cena', captionInput));

    const narrationInput = document.createElement('textarea');
    narrationInput.id = 'advanced-f-narration';
    narrationInput.rows = 3;
    narrationInput.value = scene.narration || '';
    narrationInput.addEventListener('input', () => {
      if (!stillMine()) return;
      scene.narration = narrationInput.value;
      renderLayers(scene);
      queuePreview();
    });
    box.append(field('Narração (TXT separado)', narrationInput));
  }

  function renderPreview() {
    const box = $('advanced-preview');
    if (!box) return;
    box.innerHTML = '';
    const p = document.createElement('p');
    p.textContent = previewStateText();
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'secondary';
    btn.textContent = 'Abrir preview em Vídeos';
    btn.addEventListener('click', () => goToMode('video', 'sec-preview'));
    box.append(p, btn);
  }

  window.renderAdvancedMode = function renderAdvancedMode() {
    const section = $('sec-advanced');
    if (!section) return;
    const work = activeWork();
    if (!work || work.productionMode !== 'advanced') {
      section.hidden = true;
      renderedOriginKey = '';
      const scenesBox = $('advanced-scenes');
      if (scenesBox) scenesBox.innerHTML = '';
      const propsBox = $('advanced-props');
      if (propsBox) propsBox.innerHTML = '';
      const timeline = $('advanced-timeline');
      if (timeline) timeline.innerHTML = '';
      const layers = $('advanced-layers');
      if (layers) layers.innerHTML = '';
      return;
    }
    section.hidden = false;
    renderedOriginKey = originKeyOf(work);
    const list = scenes();
    const sel = selectedScene();
    const totalMs = list.reduce((acc, s) => acc + Math.max(0, Number(s.durationMs) || 0), 0);
    const mediaIds = new Set(mediaList().map((m) => m.id));
    const missing = list.filter((s) => !s.mediaId || !mediaIds.has(s.mediaId)).length;
    const info = activeProfileInfo();
    const summary = $('advanced-summary');
    if (summary) {
      summary.textContent = 'Modo avançado · ' + (work.name || work.id) + ' · projeto ' +
        (work.project || '-') + ' · tenant ' + (work.tenantId || '-') +
        (info.profileId ? (' · perfil ' + info.profileId + (info.fps ? (' · ' + info.fps + ' fps') : '')) : ' · nenhum perfil de vídeo ativo') +
        ' · ' + list.length + ' cena(s) · ' + fmtLocal(totalMs) + ' · ' + missing + ' sem mídia válida.';
    }
    const presetNote = $('advanced-preset-note');
    if (presetNote) {
      const presetId = (work.preset && work.preset.presetId) || '';
      presetNote.textContent = presetId
        ? ('Preset vinculado: ' + presetId + ' v' + ((work.preset && work.preset.version) || '?') +
           ' — as durações autorais do preset ficam bloqueadas aqui; parâmetros e restrições em Modelos comerciais. Textos/mídias seguem editáveis como no editor de Vídeos.')
        : 'Sem preset vinculado — durações editáveis livres dentro dos limites do editor de Vídeos.';
    }
    renderSceneList();
    renderPreview();
    renderProps(sel, work);
    renderTimeline();
    renderLayers(sel);
  };

  async function saveAdvancedWork() {
    if (saving) return;
    const work = activeWork();
    if (!work) return;
    const originKey = originKeyOf(work);
    const btn = $('btn-advanced-save');
    saving = true;
    if (btn) btn.disabled = true;
    showError('');
    try {
      if (typeof saveWork === 'function') await saveWork(false);
      if (originKeyOf(activeWork()) === originKey) renderAdvancedMode();
    } catch (err) {
      if (originKeyOf(activeWork()) === originKey) {
        showError('Não foi possível salvar: ' + err.message + ' As edições permanecem no editor; tente novamente.');
      }
    } finally {
      saving = false;
      if (btn) btn.disabled = false;
    }
  }

  function bind() {
    $('btn-advanced-save')?.addEventListener('click', () => { saveAdvancedWork().catch(() => {}); });
    $('btn-advanced-open-video')?.addEventListener('click', () => {
      if (typeof renderScenes === 'function') renderScenes();
      goToMode('video', 'sec-scenes');
    });
    $('btn-advanced-open-review')?.addEventListener('click', () => goToMode('review', null));
    const planning = $('mode-planning');
    if (planning && window.MutationObserver) {
      new MutationObserver(() => {
        if (!planning.hidden) window.renderAdvancedMode();
      }).observe(planning, { attributes: true, attributeFilter: ['hidden'] });
    }
    // Ao entrar no editor de Videos, reconstruir os cards a partir do draft
    // atual (que o painel avancado pode ter editado) — nunca mostrar valores
    // obsoletos que sobrescreveriam as edicoes ao salvar.
    const videoMode = $('mode-video');
    if (videoMode && window.MutationObserver) {
      new MutationObserver(() => {
        if (!videoMode.hidden && typeof renderScenes === 'function') renderScenes();
      }).observe(videoMode, { attributes: true, attributeFilter: ['hidden'] });
    }
    // O estado do preview muda assincronamente (badge do editor de Videos);
    // o cartao avancado escuta essa mudanca em vez de ficar com o snapshot.
    const previewBadge = $('v-preview-render-badge');
    if (previewBadge && window.MutationObserver) {
      new MutationObserver(() => {
        const section = $('sec-advanced');
        if (section && !section.hidden) renderPreview();
      }).observe(previewBadge, { childList: true, characterData: true, subtree: true });
    }
    window.renderAdvancedMode();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
