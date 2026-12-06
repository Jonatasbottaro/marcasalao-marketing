# R4.1 — Fase P: avaliação de correções simples da fábrica

- **Data:** 06/12/2026.
- **Escopo autorizado:** corrigir apenas defeitos simples comprovados na operação, com reprodução, causa, alteração mínima, teste e antes/depois. Nada estrutural; PR #51 intocada.

## Conclusão: nenhuma correção de código aplicada na fase

Nenhum defeito de código da fábrica foi comprovado **durante a operação da missão até aqui**. Os problemas encontrados foram de **estação, ferramenta ou ambiente**, classificados abaixo.

> **Este título vale para a Fase P.** A CI da PR #59, executada depois, comprovou uma correção simples necessária no contrato de allowlist e no EOL do projeto nativo. Ver **Aditamento pós-CI** ao final do arquivo.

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
- Alteração de código na Fase P: **nenhuma** (nenhum arquivo de `renderers/`, `tools/` ou `platform/` foi modificado nesta missão além do novo diretório de composição e do `guardrails.json` do tenant, que é configuração de marca autorizada para o novo projeto). A correção exigida pela CI veio depois; ver Aditamento.
- PR #51: **intocada** (nenhum checkout, push ou edição).
- Proposta futura (não executada): expor campo de VideoRequest na UI de criação de trabalhos do Studio.

## Aditamento pós-CI — 06/12/2026

A PR #59 foi criada após esta fase e a CI falhou nos dois jobs de render local (ubuntu-latest e windows-latest), de forma determinística. Root cause e correção, no formato exigido por esta fase (reprodução, causa, alteração mínima, teste, antes/depois):

| Item | Detalhe |
| --- | --- |
| Ocorrência | `tools/tests/run_tests.py --fast` → `test_05b_hyperframes_native_project_policy_is_validated` falha na CI; localmente passava. |
| Reprodução | 2/2 jobs, duas OS, mesma asserção; run 47648076002 (head `a84c1f6`). |
| Causa 1 | O teste compara o conjunto **literal** de hashes pinado com o conjunto lido de `tenants/marca-salao/guardrails.json`. A R4.1 adicionou um 5º projeto nativo ao allowlist e o pino ficou em 4. Contrato congelado, não lógica: precedente documentado em `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` ("Allowlist do HyperFrames: 4 hashes"). |
| Causa 2 | No checkout da CI, `native_project_inventory()` produzia hash diferente do registrado. `vendor/gsap.min.js`: 72.935 B e 10 CR no disco da estação, 72.925 B e 0 CR no objeto Git (LF-normalizado no commit). Para projeto nativo os bytes do arquivo **são** o hash (ACH-01), então o hash depende do `core.autocrlf` da estação. |
| Correção (mínima) | (a) pino do teste atualizado para os 5 hashes; (b) `.gitattributes` com `-text` no JS vendorizado do projeto `r41-candidato-c` e `text eol=lf` nos `.html`/`.json`/`.txt` do projeto — mesmo padrão de `ns001-hf-v1` (HF-006) e `ns001-hf-v11` (HF-007); (c) `git add --renormalize` para alinhar blob == disco. Commit `dad2141`. |
| Antes | Blob ≠ disco em `vendor/gsap.min.js`; hash nativo variava por estação; CI vermelha. |
| Depois | `git cat-file` vs disco: 0 diferenças nos 23 arquivos; inventário recalculado em 4 normalizações (cru, LF, CRLF, reordenado) sempre `5496f905ff6f03ff070732164fbc1bfe3aa3ce06a9733554990ef204fee924d9`, igual ao registrado; `--fast` 37/37 verde. |
| Risco aceito | `git diff --check --cached` sinaliza "trailing whitespace" nos CR preservados do GSAP vendorizado. É o efeito desejado de `-text` (arquivo de terceiros tratado como dado, não fonte editável); a CI não executa gate de whitespace. Nada foi mascarado — o motivo consta da mensagem do commit. |

Classificação: **causa 1 é defeito de contrato da fábrica** (pino que não acompanha o allowlist que ele mesmo valida) e **causa 2 é lacuna de configuração versionada** (faltava regra de EOL para o projeto novo). Ambas corrigíveis com alteração mínima, dentro do que a missão autoriza.
