# Regras do projeto Marca Salão Marketing

> **Entrada de IDE.** Este arquivo encaminha para as mesmas fontes canônicas carregadas por
> outras IDEs; não mantém versão independente das regras. Contrato operacional completo:
> [AGENTS.md](AGENTS.md). Índice central da documentação: [docs/README.md](docs/README.md).
> Fluxo de marketing: [WORKFLOW.md](WORKFLOW.md). Retomada entre IDEs:
> [docs/contexto/CONTINUIDADE-ENTRE-IDES.md](docs/contexto/CONTINUIDADE-ENTRE-IDES.md);
> missões e estados: [docs/governanca/GESTAO-DE-MISSOES.md](docs/governanca/GESTAO-DE-MISSOES.md);
> estado técnico e entrada de contexto: [docs/contexto/README.md](docs/contexto/README.md).
> As regras abaixo são um resumo essencial; em caso de divergência, prevalece `AGENTS.md`.

## Regra de produção: VIDEO CLEAN / narração separada

> Vigente desde 26/11/2026. Substitui a política antiga "vídeo sem áudio" (legendas
> queimadas + SRT obrigatórios), que permanece apenas como histórico em campanhas antigas.
> Registro completo em [docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md](docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md);
> em caso de divergência, prevalece `AGENTS.md`.

- Renderizar sem nenhuma faixa de áudio, música ou narração; não preservar áudio original.
- Não inserir legendas narrativas queimadas nos MP4.
- Não gerar SRT por padrão; legendas somente por solicitação expressa.
- Entregar o roteiro de narração em TXT separado em `04-legendas/`, em português brasileiro,
  organizado por cenas e tempos.
- Preservar textos gráficos editoriais (títulos, chips, CTA) — não são legendas narrativas.
- Manter compatibilidade com campanhas antigas; não excluir vídeos, roteiros ou SRT anteriores.
- Na exportação com FFmpeg, mapear somente vídeo e usar `-an`; no caminho VideoRequest/
  Video Studio, usar `--clean` em `tools/produce_video.py`, `tools/render_pipeline.py` ou
  `tools/render_local.py`.
- Conferir com `ffprobe` que não há faixa de áudio e que não há legenda narrativa queimada.
- Os vídeos de demonstração/teste não são campanhas finais aprovadas.

Consulte `WORKFLOW.md` para o fluxo completo.

## Elephant-Goldfish Model (EGM)

EGM artifact directory: .workspace/tmp/egm

- Pacote canônico do EGM neste repositório: `.agents/plugins/egm/` (skills em `.agents/plugins/egm/skills/egm-*/SKILL.md`, personas em `.agents/plugins/egm/agents/*.md`, padrões em `.agents/plugins/egm/resources/document_standards/*.md` e guias em `.agents/plugins/egm/docs/*.md`).
- Especificações aprovadas ficam em `docs/designs/`; rascunhos, briefs intermediários e relatórios de revisão Goldfish ficam em `.workspace/tmp/egm/`.
- Revisões Goldfish exigem subagentes em contexto limpo (sem histórico da conversa principal); nunca simular Goldfish no mesmo contexto.
- Guia multi-harness e verificação: `docs/designs/GUIA-EGM.md` e `python tools/verify_egm_install.py`.
