# 04 · MP4 candidato — status

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026).

## Estado: PENDENTE — render de 1 clique pelo titular

O MP4 final não foi produzido nesta sessão autônoma. O critério da Fase H admitia "MP4 final reproduzível … ou bloqueio comprovado"; o bloqueio está comprovado e documentado, e o caminho de render ficou preparado para execução pelo titular.

## Motivo documentado

A inicialização do Chrome pelo motor de render falha nesta estação desde ~23:05 de 05/12/2026 (`Protocol error (Target.setDiscoverTargets): Target closed` / exit 0x80000003), nas duas vias oficiais (Video Studio e CLI do wrapper). Dez hipóteses foram testadas uma a uma e refutadas (não é MAX_PATH, não é colisão de porta — o motor usa porta aleatória e perfil temporário novo —, não é lock de perfil, não é contexto de sessão, não é o Chrome do conector de navegador, não é pressão de processo, não é o caminho CLI vs Studio). Mecanismo de causa-raiz não provado; consistente com limitação conhecida de estação (runbook §8.1). Detalhes completos: [14-anexo-fluxo-studio-e-bloqueio-render.md](14-anexo-fluxo-studio-e-bloqueio-render.md).

## O que já está pronto para o render

- Work do Studio reabrível: `R4 — Agenda por profissional (primeira campanha)` em `.workspace/studio/works/r4-agenda-por-profissional/` (servidor local iniciado na Fase G; servidor permanece no ar).
- Mídias de cena normalizadas (F-P4) já copiadas para o `media/` do work — o render do titular já usa a mídia corrigida.
- Sub-verificações não-navegador todas ok no último check (estrutura/lint/layout/motion/contraste/craft/áudio: 0 achados bloqueantes; áudio: "The film has no sound" — esperado).
- Verificação integral com navegador passou às 22:41 (histórica, composição pré-normalização).

## Procedimento mínimo (1 clique)

1. Abrir o Video Studio local (servidor já no ar em `http://127.0.0.1:8795`, ou iniciar por `python tools/video_studio.py`).
2. Abrir o work "R4 — Agenda por profissional (primeira campanha)".
3. Exportar com perfil `instagram-reels-video` (modo de legendas `clean` é o default gravado no work).
4. O MP4 sai em `.workspace/studio/works/r4-agenda-por-profissional/deliveries/hyperframes/` — pasta local que **não sincroniza** por Git.

Alternativa por API (equivalente ao botão): procedimento completo no anexo 14, §4.

## Critérios de aceitação do MP4 (após o render)

- `ffprobe`: 1080×1920, 30 fps, duração ≈ 25 s, codec H.264, **zero faixas de áudio**.
- Legibilidade dos textos gráficos em todas as cenas e das placas de status na cena 4.
- Nenhum claim proibido visível (guardrails) e ambiente de demonstração identificado (cenas 2 e 4).
- Registrar o resultado do render no checklist [12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md) (item A1).
