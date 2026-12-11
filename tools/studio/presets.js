/* Área "Modelos comerciais" (R4.2 Fases K e L): catálogo de presets, aplicação num trabalho e
   painel da instância. Consome só as rotas /api/presets* e a biblioteca de mídia existente —
   nenhuma regra de validação é reimplementada aqui. */

(function () {
  let catalogData = null;
  let catalogSeq = 0;
  let presetWorks = [];
  let panelState = null;
  let panelSeq = 0;
  let panelEdit = null;
  let libraryByWork = {};
  let librarySeq = 0;
  let dialogState = null;

  const MODES_ALL = ['home', 'presets', 'planning', 'video', 'carousel', 'motion', 'media', 'review'];
  const AUTH_LABEL = {
    allowlisted: 'liberado no guardrail do tenant',
    'not-allowlisted': 'bloqueado até a allowlist do tenant',
    unknown: 'sem registro de autorização',
  };
  const FIELD_STATE = {
    filled: ['ok', 'preenchido'],
    missing: ['err', 'faltando'],
    default: ['muted', 'padrão do modelo'],
    optional: ['muted', 'opcional'],
  };
  const SCENE_STATE = { ready: ['ok', 'pronta'], blocked: ['err', 'bloqueada'] };
  const FORMAT_STATE = {
    'export-observed': ['ok', 'exportação observada'],
    'export-unverified': ['warn', 'exportação não verificada'],
    unresolved: ['err', 'perfil não resolvido'],
  };

  // Helper variadico local (o el global de app.js usa assinatura (tag, attrs, children[])).
  function el(tag, attrs, ...children) {
    const node = document.createElement(tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        if (v === undefined || v === null || v === false) continue;
        if (k === 'text') node.textContent = String(v);
        else if (k === 'class') node.className = String(v);
        else if (k === 'checked') { node.checked = true; node.setAttribute('checked', ''); }
        else if (k === 'disabled') { node.disabled = Boolean(v); if (v) node.setAttribute('disabled', ''); }
        else if (k === 'value') { node.setAttribute('value', String(v)); if (tag !== 'textarea') node.value = String(v); }
        else if (k.startsWith('on') && typeof v === 'function') node.addEventListener(k.slice(2), v);
        else if (v === true) node.setAttribute(k, '');
        else node.setAttribute(k, String(v));
      }
    }
    const appendItem = (item) => {
      if (item === undefined || item === null || item === false || item === '') return;
      if (Array.isArray(item)) { for (const sub of item) appendItem(sub); return; }
      node.append(item);
    };
    for (const child of children) appendItem(child);
    return node;
  }

  function badge(state, map, fallbackText) {
    const hit = map[state];
    if (!hit) return el('span', { class: 'badge muted', text: fallbackText || state || '—' });
    return el('span', { class: 'badge ' + hit[0], text: hit[1] });
  }

  function showError(err) {
    const box = $('#preset-error-box');
    if (!box) return;
    box.hidden = false;
    box.textContent = err && err.message ? err.message : String(err);
  }

  function clearError() {
    const box = $('#preset-error-box');
    if (box) { box.hidden = true; box.textContent = ''; }
  }

  function technicalBlock(code, technical) {
    if (!technical && !code) return null;
    return el('details', { class: 'preset-tech' },
      el('summary', { text: 'Detalhe técnico' }),
      el('div', { class: 'muted', text: code ? `${code} — ${technical || 'sem detalhe adicional'}` : (technical || '') }),
    );
  }

  function sec(text) {
    return el('h3', { class: 'preset-h3', text });
  }

  // ---- K.1: catálogo em cartões ----

  async function loadCatalog() {
    const seq = ++catalogSeq;
    const data = await api('/api/presets');
    if (seq !== catalogSeq) return;
    catalogData = data;
    renderCards();
  }

  function previewChips(preview) {
    if (!preview) return null;
    const rows = ['thumbnail', 'staticPreview', 'animatedPreview', 'finalRender'].map((key) => {
      const p = preview[key] || {};
      const chips = [
        el('span', { class: 'preset-k5-kind', text: p.kind || key }),
        el('span', { class: 'badge ' + (p.available ? 'ok' : 'warn'), text: p.available ? 'disponível' : 'indisponível' }),
      ];
      if (p.isPlaybackProof) chips.push(el('span', { class: 'badge info', text: 'prova de reprodução' }));
      else chips.push(el('span', { class: 'badge muted', text: 'não prova reprodução' }));
      return el('div', { class: 'preset-k5-row' }, chips, el('div', { class: 'muted', text: p.note || '' }));
    });
    return el('div', { class: 'preset-k5' }, rows);
  }

  function renderCards() {
    const host = $('#preset-cards');
    if (!host) return;
    host.innerHTML = '';
    const list = (catalogData && catalogData.presets) || [];
    const summary = $('#preset-summary');
    if (summary) {
      summary.textContent = list.length
        ? `${list.length} modelo(s) no catálogo · ${catalogData.readyCount} pronto(s) para exportar`
        : 'nenhum modelo instalado nesta estação';
    }
    if (!list.length) {
      host.append(el('div', { class: 'alert-box warn', text: 'O catálogo não devolveu modelos. Confira se a branch da missão está presente nesta estação.' }));
      return;
    }
    const warn = (catalogData && catalogData.warnings) || [];
    if (warn.length) {
      host.append(el('div', { class: 'alert-box warn' },
        ...warn.map((w) => el('div', { text: typeof w === 'string' ? w : `${w.code || 'aviso'}: ${w.message || w.detail || ''}` })),
      ));
    }
    const grid = el('div', { class: 'preset-grid' });
    for (const p of list) grid.append(cardNode(p));
    host.append(grid);
  }

  function cardNode(p) {
    const it = p.integrity || {};
    const eng = p.engine || {};
    const preview = p.preview || {};
    const thumb = preview.thumbnail || {};
    return el('article', { class: 'review-card preset-card' },
      el('div', { class: 'preset-card-head' },
        el('h3', { text: p.name || p.presetId }),
        el('div', { class: 'preset-card-badges' },
          el('span', { class: 'badge info', text: `v${p.version}` }),
          p.latest ? el('span', { class: 'badge ok', text: 'mais recente' }) : null,
          el('span', { class: 'badge muted', text: p.status || '—' }),
          el('span', { class: 'badge ' + (it.authorization === 'allowlisted' ? 'ok' : 'warn'), text: AUTH_LABEL[it.authorization] || it.authorization || '—' }),
        ),
      ),
      el('p', { class: 'muted', text: p.description || 'sem descrição' }),
      thumb.available
        ? el('p', { class: 'muted preset-thumb-note', text: `Miniatura do modelo (identidade visual): ${thumb.path}` })
        : el('p', { class: 'muted preset-thumb-note', text: 'Sem miniatura versionada no catálogo; o que existe é a capacidade de still declarada pelo motor.' }),
      el('dl', { class: 'preset-facts' },
        el('div', {}, el('dt', { text: 'Categoria' }), el('dd', { text: p.category || '—' })),
        el('div', {}, el('dt', { text: 'Formato' }), el('dd', {}, ...(p.formats || []).map((f) => el('div', {},
          el('span', { text: f.text }), badge(f.state, FORMAT_STATE, f.state),
          f.pendingRuleIds && f.pendingRuleIds.length ? el('span', { class: 'muted', text: ` · regras pendentes: ${f.pendingRuleIds.join(', ')}` }) : null,
        )))),
        el('div', {}, el('dt', { text: 'Duração' }), el('dd', { text: p.durationLabel })),
        el('div', {}, el('dt', { text: 'Cenas' }), el('dd', { text: `${p.sceneCount} · ${p.fieldCount} campos · ${p.slotCount} espaços de mídia` })),
        el('div', {}, el('dt', { text: 'Motor' }), el('dd', {},
          el('span', { text: `${eng.label || '—'}${eng.pinnedVersion ? ' ' + eng.pinnedVersion : ''}` }),
          el('span', { class: 'badge ' + (eng.availability === 'ready' ? 'ok' : 'warn'), text: eng.availability === 'ready' ? 'tenant pronto' : 'motor indisponível' }),
        )),
        el('div', {}, el('dt', { text: 'Versão' }), el('dd', { text: `definição ${p.definitionPath}` })),
        el('div', {}, el('dt', { text: 'Tenant / projeto' }), el('dd', { text: `${it.tenant || '—'} · ${it.nativeProject || '—'} (${it.nativeProjectScope || '—'})` })),
        el('div', {}, el('dt', { text: 'Identidade' }), el('dd', { text: it.identity ? `${it.identity.slice(0, 12)}… · derivação ${it.localDerivationMatches ? 'confere' : 'diverge'} · evidência ${it.evidence || '—'}` : '—' })),
      ),
      previewChips(preview),
      (p.messages || []).length ? el('ul', { class: 'preset-messages' },
        ...p.messages.map((m) => el('li', {}, el('div', { text: m.message }), technicalBlock(m.code, m.technical)))) : null,
      el('div', { class: 'row-actions' },
        el('button', { type: 'button', class: 'ok-btn', text: 'Utilizar modelo', onclick: () => openApplyDialog(p.presetId, p.version) }),
      ),
    );
  }

  // ---- K.4: biblioteca existente como fonte das mídias ----

  async function loadLibrary(workId) {
    if (!workId) return { assets: [], files: [] };
    if (libraryByWork[workId]) return libraryByWork[workId];
    const seq = ++librarySeq;
    const data = await api('/api/works/media-library?id=' + encodeURIComponent(workId));
    if (seq !== librarySeq && !dialogState) return libraryByWork[workId] || { assets: [], files: [] };
    const assets = [];
    for (const a of (data.mediaLibrary || {}).assets || []) {
      for (const v of a.versions || []) {
        if (v.missing) continue;
        assets.push({
          path: v.path,
          origin: v.origin || 'studio-work',
          label: `${a.id} · ${v.versionId} · ${v.width || '?'}×${v.height || '?'}`,
          assetId: a.id,
          versionId: v.versionId,
          workId,
          width: v.width,
          height: v.height,
        });
      }
    }
    const files = (data.unregisteredFiles || []).map((f) => ({
      path: f.path, origin: '', label: `${f.name} · ${Math.round((f.bytes || 0) / 1024)} KB · sem registro na biblioteca`,
      assetId: null, versionId: null, workId,
    }));
    const payload = { assets, files };
    libraryByWork[workId] = payload;
    return payload;
  }

  function thumbUrlFor(opt) {
    if (!opt || !opt.assetId || !opt.versionId) return '';
    return `/library-media?work=${encodeURIComponent(opt.workId)}&asset=${encodeURIComponent(opt.assetId)}&version=${encodeURIComponent(opt.versionId)}`;
  }

  // ---- K.2: diálogo de criação do trabalho ----

  async function openApplyDialog(presetId, version) {
    clearError();
    try {
      const qs = '/api/presets/get?id=' + encodeURIComponent(presetId)
        + (version ? '&version=' + encodeURIComponent(version) : '');
      const data = await api(qs);
      applyDialog(data.preset);
    } catch (err) {
      showError(err);
    }
  }

  function tenantControl(wantedTenant) {
    const header = document.getElementById('studio-tenant-select');
    const options = header && header.options ? Array.from(header.options).filter((o) => o.value) : [];
    if (!options.length) {
      return el('input', { type: 'text', id: 'preset-tenant', value: wantedTenant });
    }
    const sel = el('select', { id: 'preset-tenant' },
      ...options.map((o) => {
        const label = (o.textContent || '').trim();
        return el('option', { value: o.value, text: label && label !== o.value ? `${o.value} — ${label}` : o.value });
      }),
    );
    if (options.some((o) => o.value === wantedTenant)) sel.value = wantedTenant;
    return sel;
  }

  function applyDialog(detail) {
    const root = $('#preset-dialog-root');
    root.innerHTML = '';
    const overlay = el('div', { class: 'media-dialog-overlay' });
    const dialog = el('div', { class: 'media-dialog preset-dialog', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Aplicar modelo comercial' });
    const errorBox = el('div', { class: 'alert-box err', hidden: 'hidden', 'aria-live': 'polite' });
    const body = el('div', { class: 'media-dialog-body' });
    dialog.append(
      el('div', { class: 'media-dialog-head' },
        el('h2', { text: `Aplicar modelo — ${detail.name} v${detail.version}` }),
        el('button', { type: 'button', class: 'secondary', text: 'Fechar', onclick: closeApplyDialog }),
      ),
      errorBox,
      body,
    );
    overlay.append(dialog);
    overlay.addEventListener('click', (ev) => { if (ev.target === overlay) closeApplyDialog(); });
    root.append(overlay);
    dialogState = { detail, errorBox, body, fields: {}, slots: {}, narration: {} };
    renderApplyBody();
    document.addEventListener('keydown', onDialogKey);
    const first = body.querySelector('input:not([disabled]), textarea');
    if (first) first.focus();
    const source = $('#preset-lib-source');
    if (source && source.value) refreshSlotOptions(source.value).catch(showError);
  }

  function onDialogKey(ev) {
    if (ev.key === 'Escape') closeApplyDialog();
  }

  function closeApplyDialog() {
    const root = $('#preset-dialog-root');
    if (root) root.innerHTML = '';
    document.removeEventListener('keydown', onDialogKey);
    dialogState = null;
  }

  function dialogError(messages, code, technical) {
    const box = dialogState && dialogState.errorBox;
    if (!box) return;
    box.innerHTML = '';
    box.hidden = false;
    for (const m of [].concat(messages)) box.append(el('div', { text: m }));
    const tech = technicalBlock(code, technical);
    if (tech) box.append(tech);
  }

  function dialogClearError() {
    const box = dialogState && dialogState.errorBox;
    if (box) { box.hidden = true; box.innerHTML = ''; }
  }

  function groupByScene(items) {
    const map = {};
    for (const item of items || []) {
      const sid = item.scene || 'geral';
      if (!map[sid]) map[sid] = [];
      map[sid].push(item);
    }
    return map;
  }

  function renderApplyBody() {
    const st = dialogState;
    if (!st) return;
    const detail = st.detail;
    const scenes = (detail.scenes || []).length ? detail.scenes : [{ id: 'geral', name: 'Geral' }];
    const bySceneFields = groupByScene(detail.fields);
    const bySceneSlots = groupByScene(detail.media);
    const workIdInput = el('input', { type: 'text', id: 'preset-work-id', placeholder: 'ex.: outback-reel-2026-12' });
    const nameInput = el('input', { type: 'text', id: 'preset-work-name', value: `${detail.name} — campanha` });
    const wantedTenant = (detail.integrity && detail.integrity.tenant) || '';
    const tenantInput = tenantControl(wantedTenant);
    const projectInput = el('input', { type: 'text', id: 'preset-project', placeholder: 'deixe vazio para o projeto padrão do tenant' });
    const autoSlug = () => {
      if (workIdInput.dataset.touched === '1') return;
      workIdInput.value = slugifyKebab(nameInput.value || '') || '';
    };
    nameInput.addEventListener('input', autoSlug);
    workIdInput.addEventListener('input', () => { workIdInput.dataset.touched = '1'; });

    const formatBox = el('div', { class: 'preset-checks' },
      ...(detail.formats || []).map((f) => {
        const chk = el('input', { type: 'checkbox', value: f.profileId });
        if (f.state !== 'unresolved') chk.checked = true;
        chk.dataset.profile = f.profileId;
        return el('label', { class: 'inline-check' }, chk, ` ${f.text}`);
      }),
    );

    st.body.innerHTML = '';
    st.body.append(
      el('p', { class: 'muted', text: `${detail.description || ''} Duração ${detail.durationLabel}; ${detail.sceneCount} cenas; ${detail.fieldCount} campos; ${detail.slotCount} espaços de mídia.` }),
      el('p', { class: 'muted', text: `Este modelo pertence ao tenant "${wantedTenant || '—'}" e ao projeto nativo declarado. Escolher outro tenant faz o servidor recusar a criação; trocar aqui não libera exportação.` }),
      sec('Identificação'),
      el('div', { class: 'preset-form-grid' },
        el('label', {}, el('span', { text: 'Id do trabalho (kebab-case)' }), workIdInput),
        el('label', {}, el('span', { text: 'Nome do trabalho' }), nameInput),
        el('label', {}, el('span', { text: 'Tenant' }), tenantInput),
        el('label', {}, el('span', { text: 'Projeto' }), projectInput),
      ),
      sec('Formato'),
      formatBox,
    );

    const fieldsHost = el('div', { class: 'preset-scene-blocks' });
    const slotsHost = el('div', { class: 'preset-scene-blocks' });
    const narrationHost = el('div', { class: 'preset-scene-blocks' });
    for (const scene of scenes) {
      const sid = scene.id;
      const flds = bySceneFields[sid] || [];
      const slots = bySceneSlots[sid] || [];
      if (flds.length) {
        fieldsHost.append(sceneBlock(scene, flds.map((f) => fieldNode(f, st))));
      }
      if (slots.length) {
        slotsHost.append(sceneBlock(scene, slots.map((s) => slotNode(s, st))));
      }
      const area = el('textarea', { rows: '3', placeholder: 'Texto de narração desta cena (sai em TXT separado, nunca no vídeo)' });
      st.narration[sid] = area;
      narrationHost.append(sceneBlock(scene, [area]));
    }
    st.body.append(sec('Campos por cena'), fieldsHost);
    st.body.append(sec('Mídias por cena'), el('div', { class: 'row-actions' },
      el('label', { class: 'inline-check' }, 'Buscar mídias do trabalho ', sourceWorkSelect()),
      el('span', { class: 'muted', id: 'preset-lib-note', text: 'nenhuma biblioteca carregada ainda' }),
    ), slotsHost);
    st.body.append(sec('CTA e textos de encerramento'), ctaBlock(detail, st));
    st.body.append(sec('Narração'), narrationHost);

    const submit = el('button', { type: 'button', class: 'ok-btn', text: 'Criar trabalho a partir do modelo' });
    submit.addEventListener('click', () => submitApply(submit));
    st.body.append(el('div', { class: 'row-actions' }, submit,
      el('span', { class: 'muted', text: 'Nada é publicado nem agendado: o resultado é um trabalho editável na área de trabalhos.' })));
  }

  function sceneBlock(scene, nodes) {
    return el('div', { class: 'preset-scene-block' },
      el('h4', { text: `${scene.name || scene.id} · ${scene.id}` }),
      ...nodes,
    );
  }

  function fieldNode(field, st) {
    const idAttr = 'preset-field-' + field.id;
    let input;
    if ((field.enumValues || []).length) {
      input = el('select', { id: idAttr },
        el('option', { value: '', text: '— selecione —' }),
        ...field.enumValues.map((v) => el('option', { value: v, text: v })),
      );
    } else if ((field.maxLength || 0) > 60 || field.type === 'text') {
      input = el('textarea', { rows: '2', id: idAttr });
    } else {
      input = el('input', { type: field.type === 'number' ? 'number' : 'text', id: idAttr });
      if (field.maxLength) input.setAttribute('maxlength', String(field.maxLength));
      if (field.minValue !== null && field.minValue !== undefined) input.setAttribute('min', String(field.minValue));
      if (field.maxValue !== null && field.maxValue !== undefined) input.setAttribute('max', String(field.maxValue));
    }
    if (field.defaultValue !== undefined && field.defaultValue !== null) input.value = String(field.defaultValue);
    if (field.editable === false) input.disabled = true;
    st.fields[field.id] = input;
    const counter = el('span', { class: 'muted preset-count' });
    const updateCount = () => {
      if (!field.maxLength) { counter.textContent = ''; return; }
      const len = (input.value || '').length;
      counter.textContent = `${len}/${field.maxLength}`;
      counter.className = 'preset-count ' + (len > field.maxLength ? 'err-text' : 'muted');
    };
    input.addEventListener('input', updateCount);
    updateCount();
    return el('label', { class: 'preset-field' },
      el('span', { text: (field.label || field.id) + (field.required ? ' *' : '') }),
      input,
      el('div', { class: 'preset-field-meta' },
        counter,
        field.editable === false
          ? el('span', { class: 'badge muted', text: 'brand kit do tenant' })
          : null,
        field.limitMessage ? el('span', { class: 'muted', text: field.limitMessage }) : null,
      ),
    );
  }

  function sourceWorkSelect() {
    const sel = el('select', { id: 'preset-lib-source' },
      el('option', { value: '', text: '— escolha um trabalho com mídias —' }),
      ...presetWorks.map((w) => el('option', { value: w.id, text: `${w.name || w.id} (${w.id})` })),
    );
    if (currentWork && presetWorks.some((w) => w.id === currentWork.id)) sel.value = currentWork.id;
    sel.addEventListener('change', () => refreshSlotOptions(sel.value));
    return sel;
  }

  async function refreshSlotOptions(workId) {
    const note = $('#preset-lib-note');
    if (!dialogState) return;
    if (!workId) {
      if (note) note.textContent = 'nenhuma biblioteca carregada ainda';
      for (const slot of Object.values(dialogState.slots)) fillSlotOptions([], slot);
      return;
    }
    try {
      if (note) note.textContent = 'carregando biblioteca…';
      const lib = await loadLibrary(workId);
      const options = [...lib.assets, ...lib.files];
      for (const slot of Object.values(dialogState.slots)) fillSlotOptions(options, slot);
      if (note) note.textContent = `${options.length} arquivo(s) disponíveis na biblioteca de ${workId} (${lib.files.length} sem registro)`;
    } catch (err) {
      if (note) note.textContent = 'falha ao ler a biblioteca: ' + err.message;
    }
  }

  // "16:9" -> 1.777...; devolve null quando o pedido não é um par W:H.
  function ratioNumber(wanted) {
    const m = String(wanted || '').match(/^(\d+(?:\.\d+)?)\s*[:/x]\s*(\d+(?:\.\d+)?)$/i);
    if (!m) return null;
    const h = Number(m[2]);
    return h > 0 ? Number(m[1]) / h : null;
  }

  // Compara a razão real do arquivo com a pedida pelo slot, na mesma unidade,
  // e diz o efeito prático: geometria conforme ou recorte pela geometria autoral.
  function ratioNote(wanted, width, height) {
    const pedida = ratioNumber(wanted);
    if (pedida == null || !width || !height) return '';
    const real = width / height;
    const txt = `razão do arquivo ${real.toFixed(2)} vs. pedida ${wanted} (${pedida.toFixed(2)})`;
    return Math.abs(real - pedida) <= 0.01 ? txt + ' · geometria conforme' : txt + ' · será recortada';
  }

  function fillSlotOptions(options, slot) {
    const sel = slot.select;
    const keep = sel.value;
    sel.innerHTML = '';
    sel.append(el('option', { value: '', text: '— sem mídia —' }));
    slot.byId = {};
    for (const o of options) {
      const allowed = !slot.allowedOrigins.length || !o.origin || slot.allowedOrigins.indexOf(o.origin) >= 0;
      const label = `${o.label}${allowed ? '' : ' · origem não admitida'}`;
      const opt = el('option', { value: o.path, text: label });
      sel.append(opt);
      slot.byId[o.path] = o;
    }
    if (keep && slot.byId[keep]) sel.value = keep;
    slot.onchange();
  }

  function slotNode(slot, st) {
    const select = el('select', { id: 'preset-slot-' + slot.slotId });
    const thumb = el('div', { class: 'preset-slot-thumb' }, el('span', { class: 'muted', text: 'sem mídia escolhida' }));
    const facts = el('div', { class: 'muted preset-slot-facts' });
    const entry = { select, thumb, allowedOrigins: slot.allowedOrigins || [], acceptedTypes: slot.acceptedTypes || [] };
    entry.onchange = () => {
      const opt = entry.byId && entry.byId[select.value];
      thumb.innerHTML = '';
      if (!opt) {
        thumb.append(el('span', { class: 'muted', text: 'sem mídia escolhida' }));
        facts.textContent = slot.required ? 'obrigatório — sem ele a criação é recusada' : 'opcional';
        return;
      }
      const url = thumbUrlFor(opt);
      if (url) thumb.append(el('img', { src: url, alt: `Miniatura de ${opt.label}`, loading: 'lazy' }));
      else thumb.append(el('span', { class: 'muted', text: 'arquivo sem versão registrada: sem miniatura' }));
      const dims = opt.width && opt.height ? `${opt.width}×${opt.height}` : 'dimensões não medidas';
      const note = ratioNote(slot.aspectRatio, opt.width, opt.height);
      facts.textContent = `${dims} · origem ${opt.origin || 'desconhecida'}${note ? ' · ' + note : ''}`;
    };
    select.addEventListener('change', entry.onchange);
    st.slots[slot.slotId] = entry;
    return el('div', { class: 'preset-slot' },
      el('div', { class: 'preset-slot-head' },
        el('strong', { text: slot.slotId + (slot.required ? ' *' : '') }),
        el('span', { class: 'muted', text: `${slot.aspectRatio || '—'} · ${slot.recommendedWidth || '?'}×${slot.recommendedHeight || '?'} · aceita ${(slot.acceptedTypes || []).join('/') || '—'}` }),
      ),
      el('div', { class: 'preset-slot-row' }, thumb, el('div', {}, select, facts)),
      el('div', { class: 'muted', text: slot.purpose || '' }),
    );
  }

  function ctaBlock(detail) {
    const cta = (detail.fields || []).filter((f) => /^cta/.test(f.id) || /cta|chamada/i.test(f.label || ''));
    if (!cta.length) return el('p', { class: 'muted', text: 'Este modelo não declara campos de CTA separados.' });
    return el('div', { class: 'preset-scene-block' },
      ...cta.map((f) => el('p', { class: 'muted', text: `${f.label || f.id}: já editado no bloco da cena ${f.scene}; limite ${f.maxLength || '—'} caracteres.` })),
      el('p', { class: 'muted', text: 'Padrão de chamada aprovado: link na descrição (Facebook) e link na bio (Instagram); a arte não simula botão clicável.' }),
    );
  }

  async function submitApply(submit) {
    if (!dialogState) return;
    dialogClearError();
    const detail = dialogState.detail;
    const values = {};
    for (const [fid, input] of Object.entries(dialogState.fields)) {
      if (input.disabled) continue;
      const raw = input.value;
      if (raw === '' || raw === null || raw === undefined) continue;
      values[fid] = raw;
    }
    const media = [];
    for (const [slotId, entry] of Object.entries(dialogState.slots)) {
      if (!entry.select.value) continue;
      const opt = entry.byId[entry.select.value] || {};
      media.push({ slotId, path: entry.select.value, origin: opt.origin || undefined });
    }
    const narration = {};
    for (const [sid, area] of Object.entries(dialogState.narration)) {
      if ((area.value || '').trim()) narration[sid] = area.value.trim();
    }
    const profileIds = Array.from(dialogState.body.querySelectorAll('input[data-profile]:checked')).map((c) => c.dataset.profile);
    const body = {
      presetId: detail.presetId,
      version: detail.version,
      workId: ($('#preset-work-id') || {}).value,
      name: ($('#preset-work-name') || {}).value,
      tenantId: ($('#preset-tenant') || {}).value,
      project: ($('#preset-project') || {}).value,
      profileIds,
      values,
      media,
      narration,
    };
    submit.disabled = true;
    let res;
    try {
      res = await apiDetailed('/api/presets/use', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
      });
    } catch (err) {
      submit.disabled = false;
      dialogError('Falha de comunicação com o Studio: ' + err.message);
      return;
    }
    submit.disabled = false;
    const data = res.data || {};
    if (!res.ok) {
      const det = data.presetDetails || {};
      const summary = data.error || `HTTP ${res.status}`;
      const lines = [summary];
      // O resumo do servidor ja embute as mensagens de campo e de midia; os itens
      // so entram quando acrescentam algo, para nao repetir o mesmo texto.
      const addLine = (msg) => { if (msg && summary.indexOf(msg) < 0) lines.push('· ' + msg); };
      for (const issue of det.fieldIssues || []) if (issue && !issue.ok) addLine(issue.message);
      for (const issue of det.slotIssues || []) if (issue && !issue.ok) addLine(issue.message);
      dialogError(lines, data.code, JSON.stringify({ code: data.code, status: res.status }));
      return;
    }
    const work = data.work || {};
    closeApplyDialog();
    toast(`Trabalho "${work.id}" criado a partir do modelo.`);
    await loadPresetWorks();
    const sel = $('#preset-work-select');
    if (sel) sel.value = work.id;
    await loadWorkPanel(work.id);
    renderCards();
  }

  // ---- K.3/K.5/K.6/K.7: painel do trabalho com modelo ----

  async function loadPresetWorks() {
    const data = await api('/api/works');
    presetWorks = data.works || [];
    const sel = $('#preset-work-select');
    if (!sel) return;
    const keep = sel.value || (currentWork && currentWork.id) || '';
    sel.innerHTML = '';
    const withPreset = presetWorks.filter((w) => w.preset && w.preset.presetId);
    sel.append(el('option', { value: '', text: withPreset.length ? '— escolha um trabalho do modelo —' : 'nenhum trabalho criado por modelo ainda' }));
    for (const w of withPreset) {
      sel.append(el('option', { value: w.id, text: `${w.name || w.id} · ${w.preset.presetId} v${w.preset.version || '?'}` }));
    }
    if (keep && withPreset.some((w) => w.id === keep)) sel.value = keep;
  }

  async function loadWorkPanel(workId) {
    const host = $('#preset-work-panel');
    if (!host) return;
    const seq = ++panelSeq;
    if (!workId) {
      panelState = null;
      panelEdit = null;
      host.innerHTML = '';
      host.append(el('p', { class: 'muted', text: 'Escolha um trabalho criado por modelo, ou use "Utilizar modelo" num cartão acima.' }));
      return;
    }
    try {
      const data = await api('/api/works/preset?workId=' + encodeURIComponent(workId));
      if (seq !== panelSeq) return;
      panelState = data;
      panelEdit = null;
      renderWorkPanel();
    } catch (err) {
      if (seq !== panelSeq) return;
      panelState = null;
      panelEdit = null;
      host.innerHTML = '';
      host.append(el('div', { class: 'alert-box err', text: err.message }),
        technicalBlock(null, 'GET /api/works/preset'));
    }
  }

  function renderWorkPanel() {
    const host = $('#preset-work-panel');
    if (!host || !panelState) return;
    host.innerHTML = '';
    if (!panelState.hasPreset) {
      host.append(el('div', { class: 'alert-box warn', text: 'Este trabalho não foi criado a partir de um modelo comercial; nada foi alterado nele.' }));
      return;
    }
    const p = panelState.preset || {};
    const exportInfo = panelState.export || {};
    host.append(
      el('div', { class: 'review-card' },
        el('div', { class: 'preset-card-head' },
          el('h3', { text: `${p.name} v${p.version}` }),
          el('div', { class: 'preset-card-badges' },
            el('span', { class: 'badge info', text: panelState.persisted ? 'instância gravada' : 'instância ausente' }),
            el('span', { class: 'badge muted', text: panelState.workId }),
            el('span', { class: 'badge muted', text: `${(p.profileIds || []).join(', ') || 'sem perfil'}` }),
          ),
        ),
        el('p', { class: 'muted', text: `Definição ${p.definitionPath} · projeto nativo ${p.integrity ? p.integrity.nativeProject : '—'} · motor ${p.engine ? p.engine.renderer : '—'} ${p.engine ? p.engine.pinnedVersion || '' : ''}` }),
        el('p', { class: 'muted', text: `Arquivos: ${p.instanceFile} · ${p.narrationFile} · ${p.narrationTextFile}` }),
      ),
    );
    const scenes = panelState.scenes || [];
    host.append(sec('Identidade gravada no trabalho'));
    host.append(identityCard());

    host.append(sec('Cenas do modelo'));
    if (scenes.length > 5) {
      host.append(el('p', { class: 'muted', text: `O painel mostra as cinco primeiras de ${scenes.length} cenas; a linha do tempo completa continua na aba Motion.` }));
    }
    const grid = el('div', { class: 'preset-scene-grid' });
    for (const sc of scenes.slice(0, 5)) grid.append(sceneCard(sc));
    host.append(grid);

    host.append(sec('Continuar edição da instância'));
    host.append(editBlock());
    fillPanelSlots(panelState.workId).catch(() => {});

    host.append(sec('Prévias distinguidas'));
    host.append(el('div', { class: 'review-card' }, previewChips(panelState.preview) || el('span', { class: 'muted', text: 'sem dados de prévia' })));

    host.append(sec('Exportação'));
    host.append(exportBlock(exportInfo));

    host.append(sec('Validação e mensagens'));
    const msgHost = el('div', { id: 'preset-validation-block' });
    renderValidation(msgHost);
    host.append(msgHost);
  }

  function renderValidation(msgHost) {
    const v = panelState ? panelState.validation : null;
    msgHost.innerHTML = '';
    if (v) {
      msgHost.append(el('div', { class: 'alert-box ' + (v.valid ? 'ok' : 'err') },
        el('div', { text: v.summary || (v.valid ? 'Instância válida contra a definição pinada.' : 'A camada TypeScript recusou a instância.') }),
        el('div', { class: 'muted', text: `cenas ${v.sceneCount} · parâmetros ${v.parameterCount} · espaços ${v.mediaSlotCount} · valores ${v.valueCount} · saída ${v.exitCode}` }),
      ));
      for (const e of v.errors || []) msgHost.append(el('div', { class: 'alert-box err', text: typeof e === 'string' ? e : `${e.path || e.code}: ${e.message || ''}` }));
      for (const w of v.warnings || []) msgHost.append(el('div', { class: 'alert-box warn', text: typeof w === 'string' ? w : `${w.path || w.code}: ${w.message || ''}` }));
    }
    for (const m of (panelState && panelState.messages) || []) {
      msgHost.append(el('div', { class: 'preset-message' }, el('div', { text: m.message }), technicalBlock(m.code, m.technical)));
    }
  }

  // L.1: tudo que o trabalho precisa lembrar ao reabrir — vem do work.json, não de memória de tela.
  function identityCard() {
    const info = panelState.identity || {};
    const p = panelState.preset || {};
    const short = (v) => (v ? `${String(v).slice(0, 12)}…` : 'não registrado');
    const box = el('div', { class: 'review-card' });
    box.append(el('div', { class: 'preset-card-badges' },
      el('span', { class: 'badge muted', text: `trabalho ${info.workId || panelState.workId}` }),
      el('span', { class: 'badge ' + (info.state === 'regravado' ? 'info' : 'muted'), text: `estado ${info.state || 'sem registro'}` }),
      el('span', { class: 'badge muted', text: `revisão ${info.revision || 0}` }),
      el('span', { class: 'badge ' + (info.matches ? 'ok' : 'warn'), text: info.matches ? 'arquivo conforme o registro' : 'arquivo divergente do registro' }),
    ));
    box.append(el('p', { class: 'muted', text: `Tenant ${info.workTenant || 'não declarado'} · modelo ${p.presetId} v${p.version || '?'} · instância ${info.instanceTenant || '—'} · última gravação ${info.savedAt || '—'}` }));
    box.append(el('p', { class: 'muted' },
      el('span', { text: 'Composição: ' }), el('code', { text: info.composition || '—' }),
      el('span', { text: ' · manifesto ' }), el('code', { text: short(info.manifestSha256) })));
    const v = info.validation;
    if (v) {
      box.append(el('p', { class: 'muted', text: `Validado ${v.valid ? 'sem erros' : 'com erros'} por ${v.by} em ${v.at} (saída ${v.exitCode}, ${v.valueCount} valores).` }));
    }
    const hist = (info.history || []).slice().reverse();
    if (!hist.length) {
      box.append(el('p', { class: 'muted', text: 'Sem histórico de gravação neste trabalho.' }));
    } else {
      box.append(el('h4', { text: `Histórico de gravações (${hist.length})` }));
      box.append(el('div', { class: 'table-scroll' }, el('table', {},
        el('thead', {}, el('tr', {}, ...['Quando', 'Ação', 'Rev.', 'O que continha', 'Manifesto'].map((h) => el('th', { text: h })))),
        el('tbody', {}, ...hist.map((h) => {
          const s = h.summary || {};
          return el('tr', {},
            el('td', { text: h.at || '—' }),
            el('td', { text: h.action || '—' }),
            el('td', { text: String(h.revision || '—') }),
            el('td', { text: `${(s.profiles || []).join('/')} · ${s.valueCount || 0} valores · mídias: ${(s.filledSlots || []).join(', ') || 'nenhuma'} · narração: ${(s.narratedScenes || []).join(', ') || 'nenhuma'}` }),
            el('td', {}, el('code', { text: short(h.manifestSha256) })),
          );
        })),
      )));
    }
    for (const w of panelState.warnings || []) box.append(el('div', { class: 'alert-box warn', text: w }));
    return box;
  }

  // L.2: mesma construção do diálogo de criação (fieldNode/slotNode), só que pré-preenchida.
  function editBlock() {
    const st = { fields: {}, slots: {}, narration: {}, scenes: [] };
    panelEdit = st;
    const box = el('div', { class: 'review-card' });
    box.append(el('p', { class: 'muted', text: 'Salvar substitui a instância deste trabalho depois que a camada do contrato aceita o arquivo novo; em recusa a instância anterior continua igual. Formatos, motor e projeto nativo não mudam aqui — para outro conjunto de formatos, crie um trabalho novo a partir do modelo.' }));
    box.append(el('label', { class: 'preset-field' },
      el('span', { text: 'Ler mídias de' }),
      panelSourceSelect(),
      el('div', { class: 'preset-field-meta' }, el('span', { class: 'muted', id: 'preset-panel-lib-note', text: 'carregando biblioteca…' })),
    ));
    for (const sc of panelState.scenes || []) {
      st.scenes.push(sc.sceneId);
      const nodes = [];
      for (const f of sc.fields || []) {
        const current = f.value !== undefined && f.value !== null ? f.value : f.defaultValue;
        nodes.push(fieldNode({ ...f, defaultValue: current }, st));
      }
      for (const s of sc.slots || []) {
        nodes.push(slotNode(s, st));
        // Mídia gravada registrada já na renderização (síncrono): protege o
        // salvamento antes de a biblioteca assíncrona estabilizar os selects.
        const entry = st.slots[s.slotId];
        if (entry) { entry.boundPath = s.path || ''; entry.boundOrigin = s.origin; }
      }
      const area = el('textarea', { rows: '2', id: 'preset-panel-narr-' + sc.sceneId });
      area.value = sc.narration || '';
      st.narration[sc.sceneId] = area;
      nodes.push(el('label', { class: 'preset-field' },
        el('span', { text: 'Narração desta cena (texto separado; o vídeo sai sem faixa de áudio)' }), area));
      box.append(sceneBlock({ id: sc.sceneId, name: sc.name }, nodes));
    }
    box.append(el('div', { class: 'row-actions' },
      el('button', { type: 'button', class: 'primary', text: 'Salvar alterações', onclick: (ev) => savePanel(ev.target) }),
      el('button', { type: 'button', class: 'secondary', text: 'Descartar edição', onclick: () => refreshPanel() }),
      el('span', { class: 'muted', text: 'Nada é renderizado, publicado ou agendado por aqui.' }),
    ));
    return box;
  }

  function panelSourceSelect() {
    const sel = el('select', { id: 'preset-panel-source' });
    const own = panelState.workId;
    const seen = new Set();
    sel.append(el('option', { value: '', text: '— só as mídias já gravadas —' }));
    if (own) {
      sel.append(el('option', { value: own, text: `${own} (este trabalho)` }));
      seen.add(own);
    }
    for (const w of presetWorks) {
      if (seen.has(w.id)) continue;
      seen.add(w.id);
      sel.append(el('option', { value: w.id, text: `${w.name || w.id} (${w.id})` }));
    }
    sel.value = own || '';
    sel.addEventListener('change', () => fillPanelSlots(sel.value).catch((e) => {
      const note = $('#preset-panel-lib-note');
      if (note) note.textContent = 'falha ao ler a biblioteca: ' + e.message;
    }));
    return sel;
  }

  async function fillPanelSlots(sourceId) {
    const st = panelEdit;
    if (!st || !panelState) return;
    const note = $('#preset-panel-lib-note');
    let options = [];
    try {
      if (sourceId) {
        const lib = await loadLibrary(sourceId);
        options = [...lib.assets, ...lib.files];
      }
    } catch (err) {
      if (note) note.textContent = 'falha ao ler a biblioteca: ' + err.message;
      return;
    }
    const bound = {};
    for (const sc of panelState.scenes || []) {
      for (const s of sc.slots || []) bound[s.slotId] = s;
    }
    for (const [slotId, entry] of Object.entries(st.slots)) {
      const cur = bound[slotId] || {};
      // A mídia gravada continua oferecida mesmo fora da biblioteca escolhida, para a edição não apagá-la.
      const list = cur.path && !options.some((o) => o.path === cur.path)
        ? [{ path: cur.path, label: 'gravado nesta instância', origin: cur.origin }, ...options]
        : options;
      fillSlotOptions(list, entry);
      if (cur.path) entry.select.value = cur.path;
      // Caminho gravado lembrado no slot: um salvamento disparado antes desta
      // estabilização assíncrona não pode omitir a mídia já gravada.
      entry.boundPath = cur.path || '';
      entry.boundOrigin = cur.origin;
      entry.onchange();
    }
    if (note) {
      note.textContent = `${options.length} arquivo(s) em ${sourceId || 'nenhuma biblioteca'}; as mídias já gravadas continuam selecionadas.`;
    }
  }

  function panelSaveError(data, status) {
    const host = $('#preset-work-panel');
    if (!host) return;
    host.querySelector('.preset-save-error')?.remove();
    const det = data.presetDetails || {};
    const box = el('div', { class: 'alert-box err preset-save-error' },
      el('div', { text: data.error || `HTTP ${status}` }),
      technicalBlock(data.code, JSON.stringify({
        status,
        fields: (det.fieldIssues || []).filter((f) => f && !f.ok).map((f) => f.message),
        slots: (det.slotIssues || []).filter((s) => s && !s.ok).map((s) => s.message),
        errors: det.errors || [],
      })),
      el('p', { class: 'muted', text: 'A instância gravada continua a mesma e nada foi retirado do formulário.' }),
    );
    host.insertAdjacentElement('afterbegin', box);
  }

  async function savePanel(btn) {
    const st = panelEdit;
    if (!st || !panelState) { toast('Recarregue o painel antes de salvar.'); return; }
    const values = {};
    for (const [fid, input] of Object.entries(st.fields)) {
      if (input.disabled) continue;
      if (input.value === '' || input.value === null || input.value === undefined) continue;
      values[fid] = input.value;
    }
    const media = [];
    for (const [slotId, entry] of Object.entries(st.slots)) {
      if (!entry.select.value) {
        // Slot ainda não estabilizado (biblioteca pendente): preserva a mídia
        // gravada em vez de omiti-la do salvamento.
        if (entry.boundPath) media.push({ slotId, path: entry.boundPath, origin: entry.boundOrigin || undefined });
        continue;
      }
      const opt = (entry.byId || {})[entry.select.value] || {};
      media.push({ slotId, path: entry.select.value, origin: opt.origin || entry.boundOrigin || undefined });
    }
    const narration = {};
    for (const [sid, area] of Object.entries(st.narration)) {
      if ((area.value || '').trim()) narration[sid] = area.value.trim();
    }
    const body = { workId: panelState.workId, values, media, narration, coveredScenes: st.scenes };
    btn.disabled = true;
    let res;
    try {
      res = await apiDetailed('/api/presets/save', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
      });
    } catch (err) {
      btn.disabled = false;
      toast('Falha de comunicação com o Studio: ' + err.message);
      return;
    }
    btn.disabled = false;
    const data = res.data || {};
    if (!res.ok) {
      panelSaveError(data, res.status);
      toast('A edição não foi salva; a instância anterior continua valendo.');
      return;
    }
    panelState = data;
    panelEdit = null;
    renderWorkPanel();
    fillPanelSlots(data.workId).catch(() => {});
    toast(`Instância salva na revisão ${(data.identity || {}).revision || '?'}.`);
  }

  function sceneCard(sc) {
    const st = SCENE_STATE[sc.validation] || ['muted', sc.validation];
    return el('article', { class: 'review-card preset-scene-card' },
      el('div', { class: 'preset-card-head' },
        el('h4', { text: sc.name || sc.sceneId }),
        el('span', { class: 'badge ' + st[0], text: st[1] }),
      ),
      el('p', { class: 'muted', text: `${sc.sceneId} · ${sc.durationMs} ms · ${sc.purpose || 'finalidade não declarada'}` }),
      el('ul', { class: 'preset-list' },
        ...(sc.fields || []).map((f) => el('li', {},
          badge(f.state, FIELD_STATE, f.state),
          el('span', { text: ` ${f.label || f.id}: ` }),
          el('code', { text: f.value !== undefined && f.value !== null ? String(f.value) : (f.defaultValue !== undefined && f.defaultValue !== null ? String(f.defaultValue) : '—') }),
          f.maxLength ? el('span', { class: 'muted', text: ` (${String(f.value || '').length}/${f.maxLength})` }) : null,
          f.editable === false ? el('span', { class: 'badge muted', text: 'brand kit' }) : null,
        ))),
      el('ul', { class: 'preset-list' },
        ...(sc.slots || []).map((s) => el('li', {},
          badge(s.state, FIELD_STATE, s.state),
          el('span', { text: ` ${s.slotId}: ` }),
          el('code', { text: s.path || '—' }),
          el('span', { class: 'muted', text: ` · ${s.aspectRatio || '—'} · aceita ${(s.acceptedTypes || []).join('/')}` }),
        ))),
      sc.narration ? el('p', { class: 'preset-narration', text: 'Narração: ' + sc.narration }) : el('p', { class: 'muted', text: 'Sem narração escrita nesta cena.' }),
    );
  }

  function exportBlock(info) {
    const env = info.environment || {};
    const counts = info.counts || {};
    const box = el('div', { class: 'review-card' });
    box.append(el('p', { class: 'muted', text: `Saída oficial: ${info.route || 'fila-de-producao'} (${info.startEndpoint}). Comando manual de render não é oferecido pela área de modelos.` }));
    if (info.blocked) {
      box.append(el('div', { class: 'alert-box warn' },
        el('div', { text: info.blockMessage || 'Exportação bloqueada.' }),
        technicalBlock(info.blocked, 'guardrail do tenant · authorize=not-allowlisted'),
      ));
    }
    box.append(el('div', { class: 'preset-card-badges' },
      el('span', { class: 'badge ' + (env.availability === 'ready' ? 'ok' : 'warn'), text: env.availability === 'ready' ? 'ambiente pronto' : 'ambiente incompleto' }),
      ...(env.blocks || []).map((b) => el('span', { class: 'badge err', text: `${b.label}: ${b.message}` })),
    ));
    if (env.reason) box.append(el('div', { class: 'muted', text: env.reason }));
    box.append(el('div', { class: 'preset-card-badges' },
      ...(info.profiles || []).map((f) => el('span', { class: 'badge ' + (f.resolved ? 'ok' : 'warn'), text: `${f.profileId} · ${f.exportState || 'sem exportação observada'}${(f.pendingRuleIds || []).length ? ' · regras pendentes' : ''}` })),
    ));
    const eng = (panelState.preset || {}).engine || {};
    box.append(el('p', { class: 'muted', text: `Motor da composição: ${eng.renderer || '—'}${eng.pinnedVersion ? ` ${eng.pinnedVersion}` : ''}. A fila só enfileira peças desse motor; uma modalidade de outro motor aparece bloqueada com o motivo.` }));
    if (info.queueError) box.append(el('div', { class: 'alert-box warn', text: info.queueError }));
    box.append(el('div', { class: 'muted', text: `Fila deste trabalho: ${counts.queued || 0} na fila · ${counts.running || 0} em execução · ${counts.completed || 0} concluídos · ${counts.failed || 0} falhos` }));
    const attempts = info.attempts || [];
    if (attempts.length) {
      const table = el('div', { class: 'table-scroll' }, el('table', {},
        el('thead', {}, el('tr', {}, ...['Item', 'Perfil', 'Estado', 'Mensagem ao operador', 'Técnico'].map((h) => el('th', { text: h })))),
        el('tbody', {}, ...attempts.map((a) => el('tr', {},
          el('td', { text: a.itemId || '—' }),
          el('td', { text: `${a.profileId || '—'} (${a.modality || '—'})` }),
          el('td', {}, el('span', { class: 'badge ' + (a.status === 'completed' ? 'ok' : a.status === 'failed' ? 'err' : 'warn'), text: a.status || '—' })),
          el('td', { text: a.userMessage || '—' }),
          el('td', {}, a.errorCode ? el('code', { text: a.errorCode }) : el('span', { class: 'muted', text: '—' })),
        ))),
      ));
      box.append(el('h4', { text: 'Últimas tentativas na Fila de Produção' }), table);
    } else {
      box.append(el('p', { class: 'muted', text: 'Nenhuma tentativa registrada para este trabalho até agora.' }));
    }
    box.append(el('div', { class: 'row-actions' },
      el('button', {
        type: 'button', class: 'secondary', text: 'Abrir trabalho no editor',
        onclick: () => { if (typeof openWork === 'function') openWork(panelState.workId).catch((e) => toast(e.message)); },
      }),
      el('button', {
        type: 'button', class: 'secondary', text: 'Ir para a Fila de Produção',
        onclick: () => {
          const sel = $('#q-filter-work');
          if (sel) { sel.value = panelState.workId; }
          if (typeof setMode === 'function') setMode('queue');
          if (typeof loadQueue === 'function') loadQueue().catch(() => {});
        },
      }),
      el('button', {
        type: 'button', class: 'secondary', text: 'Revalidar instância',
        onclick: () => revalidate().catch((e) => toast(e.message)),
      }),
    ));
    return box;
  }

  async function revalidate() {
    const workId = ((panelState && panelState.workId) || ($('#preset-work-select') || {}).value || '').trim();
    if (!workId) { toast('Escolha um trabalho criado por modelo.'); return; }
    const res = await apiDetailed('/api/presets/validate', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ workId }),
    });
    const data = res.data || {};
    if (!res.ok) {
      panelState = panelState || {};
      panelState.validation = { valid: false, summary: data.error || `HTTP ${res.status}`, errors: [], warnings: [], exitCode: null };
      const host = $('#preset-validation-block');
      if (host) renderValidation(host); else renderWorkPanel();
      return;
    }
    panelState = panelState || {};
    panelState.validation = data;
    const host = $('#preset-validation-block');
    if (host) renderValidation(host); else renderWorkPanel();
    toast(data.valid ? 'Instância válida pela camada TypeScript.' : 'A validação retornou erros; veja o painel.');
  }

  function refreshPanel() {
    const sel = $('#preset-work-select');
    loadWorkPanel(sel ? sel.value : '').catch(showError);
  }

  function initPresetsUI() {
    $('#mode-presets-btn')?.addEventListener('click', () => setMode('presets'));
    $('#preset-btn-refresh')?.addEventListener('click', () => {
      clearError();
      loadCatalog().catch(showError);
    });
    $('#preset-btn-work-refresh')?.addEventListener('click', () => {
      clearError();
      Promise.all([loadPresetWorks(), refreshPanel()]).catch(showError);
    });
    $('#preset-btn-validate')?.addEventListener('click', () => revalidate().catch(showError));
    $('#preset-work-select')?.addEventListener('change', () => refreshPanel());
    loadPresetWorks().catch(() => {});
    loadCatalog().catch(showError);
  }

  const _prevSetMode = typeof setMode === 'function' ? setMode : null;
  const _prevApplyOpenedWork = typeof applyOpenedWork === 'function' ? applyOpenedWork : null;

  if (_prevSetMode) {
    setMode = function (mode) {
      if (mode === 'presets') {
        _prevSetMode('home');
        for (const m of MODES_ALL) {
          const panel = $('#mode-' + m);
          if (panel) panel.hidden = m !== 'presets';
          const btn = $('#mode-' + m + '-btn');
          if (btn) btn.classList.toggle('active', m === 'presets');
        }
        clearError();
        renderCards();
        loadPresetWorks().catch(() => {});
        refreshPanel();
        return;
      }
      const panel = $('#mode-presets');
      if (panel) panel.hidden = true;
      const btn = $('#mode-presets-btn');
      if (btn) btn.classList.remove('active');
      _prevSetMode(mode);
    };
  }

  if (_prevApplyOpenedWork) {
    applyOpenedWork = function (data) {
      _prevApplyOpenedWork(data);
      const work = data && data.work;
      if (work && work.preset && work.preset.presetId) {
        const sel = $('#preset-work-select');
        if (sel) sel.value = work.id;
        loadWorkPanel(work.id).catch(() => {});
      }
    };
  }

  window.StudioPresets = {
    refresh: loadCatalog,
    openApplyDialog,
    showWork: (id) => { setMode('presets'); const sel = $('#preset-work-select'); if (sel) sel.value = id; return loadWorkPanel(id); },
  };

  initPresetsUI();
})();
