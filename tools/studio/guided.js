// Modo guiado (HF-FIRST-01B): roteiro passo a passo sobre as secoes e acoes
// existentes do Studio. Nao cria motor, persistencia nem preview paralelos:
// cada etapa apenas navega para a secao real e le o estado real do trabalho
// aberto (currentWork/draft/planningOverview e os paineis ja renderizados).
(function () {
  'use strict';

  function scrollToId(id) {
    const node = document.getElementById(id);
    if (node) node.scrollIntoView({ behavior: 'smooth', block: 'start' });
    return node;
  }

  // As seções do roteiro vivem em modos diferentes (Vídeos, Revisão, Modelos,
  // Planejamento). Sem trocar de modo antes, rolar para uma seção oculta não
  // produz efeito visível — o botão do passo parecia não responder.
  function goToMode(mode, id) {
    if (mode && typeof setMode === 'function') setMode(mode);
    requestAnimationFrame(() => requestAnimationFrame(() => scrollToId(id)));
  }

  function textOf(id) {
    const node = document.getElementById(id);
    return node ? (node.textContent || '').trim() : '';
  }

  function briefingState() {
    const planning = (typeof planningOverview !== 'undefined' && planningOverview)
      ? planningOverview.planning : null;
    const idea = ((planning && planning.ideaText) || '').trim();
    const objective = (((planning && planning.briefing) || {}).objective || '').trim();
    return (idea || objective)
      ? 'Ideia/briefing registrado — revise na etapa 1 do planejamento.'
      : 'Briefing pendente — preencha ideia e objetivo na etapa 1.';
  }

  function previewState() {
    return textOf('preview-output')
      ? 'Preview gerado no painel de preview abaixo.'
      : 'Preview indisponível — gere na seção Preview; nenhuma imagem estática é apresentada como preview.';
  }

  function deliveryState() {
    const has = textOf('delivery-output') || textOf('c-delivery-output') || textOf('m-delivery-output');
    return has
      ? 'Entrega existente registrada no painel de entregas.'
      : 'Nenhuma entrega ainda — prepare a exportação na seção Exportar (preparar não publica).';
  }

  function stepItem(step) {
    const li = document.createElement('li');
    li.className = 'guided-step';
    const title = document.createElement('strong');
    title.textContent = step.title;
    const status = document.createElement('span');
    status.className = 'badge ' + (step.ok ? 'ok' : 'muted');
    status.textContent = step.status;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'secondary';
    btn.textContent = step.actionLabel;
    btn.addEventListener('click', step.action);
    li.append(title, document.createTextNode(' '), status, document.createTextNode(' — '), btn);
    return li;
  }

  window.renderGuidedMode = function renderGuidedMode() {
    const section = document.getElementById('sec-guided');
    const list = document.getElementById('guided-steps');
    const note = document.getElementById('guided-note');
    if (!section || !list) return;
    const work = (typeof currentWork !== 'undefined') ? currentWork : null;
    if (!work || work.productionMode !== 'guided') {
      section.hidden = true;
      list.innerHTML = '';
      return;
    }
    section.hidden = false;
    const scenes = (typeof draft !== 'undefined' && draft && Array.isArray(draft.scenes))
      ? draft.scenes.length : 0;
    const profile = (typeof draft !== 'undefined' && draft && Array.isArray(draft.profiles))
      ? (draft.profiles[0] || '') : '';
    const presetId = (work.preset && work.preset.presetId) || '';
    const steps = [
      {
        title: '1. Projeto e objetivo',
        status: `${work.name || work.id} · projeto ${work.projectId || work.project || '-'}`,
        ok: true,
        actionLabel: 'Ver projeto',
        action: () => goToMode('video', 'sec-project'),
      },
      {
        title: '2. Ideia e briefing',
        status: briefingState(),
        ok: /registrado/.test(briefingState()),
        actionLabel: 'Abrir etapa 1',
        action: () => {
          document.getElementById('p-stage-btn-briefing')?.click();
          document.getElementById('p-stage-btn-briefing')
            ?.closest('section')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
        },
      },
      {
        title: '3. Formato e preset',
        status: presetId
          ? `Preset vinculado: ${presetId}`
          : `Sem preset vinculado${profile ? ` · perfil de vídeo: ${profile}` : ''}`,
        ok: Boolean(presetId || profile),
        actionLabel: 'Escolher preset',
        action: () => goToMode('presets', 'sec-preset-library'),
      },
      {
        title: '4. Cenas e textos',
        status: scenes ? `${scenes} cena(s) no editor` : 'Nenhuma cena ainda',
        ok: scenes > 0,
        actionLabel: 'Editar cenas',
        action: () => goToMode('video', 'sec-scenes'),
      },
      {
        title: '5. Preview',
        status: previewState(),
        ok: /^Preview gerado/.test(previewState()),
        actionLabel: 'Ver preview',
        action: () => goToMode('video', 'sec-preview'),
      },
      {
        title: '6. Validação',
        status: 'Erros impeditivos bloqueiam a exportação — corrija na Revisão & Entrega.',
        ok: false,
        actionLabel: 'Revisar e validar',
        action: () => goToMode('review', 'sec-delivery'),
      },
      {
        title: '7. Exportar (preparar, sem publicar)',
        status: deliveryState(),
        ok: /^Entrega existente/.test(deliveryState()),
        actionLabel: 'Preparar exportação',
        action: () => goToMode('video', 'sec-export'),
      },
      {
        title: '8. Salvar e reabrir',
        status: `Modo guiado · atualizado em ${work.updatedAt || '-'}`,
        ok: true,
        actionLabel: 'Salvar trabalho',
        action: async () => {
          if (typeof saveWork === 'function') await saveWork(false);
          renderGuidedMode();
        },
      },
    ];
    list.innerHTML = '';
    for (const step of steps) list.appendChild(stepItem(step));
    if (note) {
      note.textContent = 'Ao reabrir um trabalho guiado, este painel retorna com o estado salvo. '
        + 'O modo Criativo IA não é oferecido sem STUDIO_LLM_* nesta estação; o Avançado é o Studio completo abaixo.';
    }
  };
})();
