# R4.1 — Fase P: avaliação de correções simples da fábrica

- **Data:** 06/12/2026.
- **Escopo autorizado:** corrigir apenas defeitos simples comprovados na operação, com reprodução, causa, alteração mínima, teste e antes/depois. Nada estrutural; PR #51 intocada.

## Conclusão: nenhuma correção de código aplicada

Nenhum defeito de código da fábrica foi comprovado durante a missão. Os problemas encontrados foram de **estação, ferramenta ou ambiente**, classificados abaixo.

## Inventário dos problemas encontrados e classificação

| # | Ocorrência | Classificação | Por que não é correção de fábrica | Destino |
| --- | --- | --- | --- | --- |
| 1 | `ffmpeg.exe`/`ffprobe.exe` ausentes em `.workspace/tools/ffmpeg` da worktree r41 (existem só no checkout principal) | Config de estação (lacuna já conhecida: build/platform e tools não versionados) | Comportamento esperado do layout de worktree; solução é provisionar a worktree, não alterar código | Usado o binário do checkout principal (somente leitura); receituário já documentado no runbook |
| 2 | `ffmpeg -filter_complex_script` não reconhecido; build gyan 9.1 usa sintaxe `-/filter_complex <arquivo>` | Ferramenta (build de terceiros) | Não é código do projeto | Contornado com sintaxe equivalente; sem alteração no projeto |
| 3 | Git Bash (MSYS) converte caminhos e quebra o parser do `drawtext` (fontfile) e de `=` dentro de aspas | Ambiente shell | Comportamento do MSYS, não da fábrica | Contornado com `MSYS_NO_PATHCONV=1` e filtergraph em arquivo |
| 4 | Semeadura de trabalho do Studio só expõe `videoRequestPath` por API (UI não expõe o campo) | Limitação de produto já documentada no anexo 14 do pacote R4 | Corrigir envolveria mudar a UI do Video Studio — alteração além de "simples" e em componente que a missão proíbe reescrever | Documentado; proposta futura se o titular quiser |
| 5 | Formato de resposta de `GET /api/works/open` difere do esperado (work plano, não aninhado) | Descoberta operacional documentada | Não é defeito: a API responde conforme implementado; o erro estava na premissa do consumidor | Documentado na fase L |
| 6 | Cache de check (`.hyperframes/cache/check.json`) pode servir pass antigo com browser quebrado | Risco operacional já registrado no anexo 14 (R4) | Salvaguarda já aplicada (conferir `at`/hash antes e depois); mudar o cache seria mudar o adaptador HyperFrames (proibido) | Salvaguarda aplicada na Fase M |
| 7 | Abort do Chrome 05/12 (`Target.setDiscoverTargets` / 0x80000003) | Instabilidade de estação, causa-raiz não estabelecida | Não reproduzido em 06/12; preservar evidências e não mascarar é a regra do runbook §7 | Evidências preservadas; sem retry equivalente |

## Registros

- Alterações criativas: todas dentro da composição nativa `r41-candidato-c` (cenas HTML + sidecars + narração) e nos documentos editoriais — fora do escopo de "correção de fábrica".
- Alteração de código: **nenhuma** (nenhum arquivo de `renderers/`, `tools/` ou `platform/` foi modificado nesta missão além do novo diretório de composição e do `guardrails.json` do tenant, que é configuração de marca autorizada para o novo projeto).
- PR #51: **intocada** (nenhum checkout, push ou edição).
- Proposta futura (não executada): expor campo de VideoRequest na UI de criação de trabalhos do Studio.
