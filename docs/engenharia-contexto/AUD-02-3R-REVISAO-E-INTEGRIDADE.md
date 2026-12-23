# MS-TOOLS-REVIEW-2004 — RESULTADO AUD-02.3R

**Missão:** MS-TOOLS-REVIEW-2004 / AUD-02.3R — revisão independente, correções documentais, integridade das skills, compatibilidade das IDEs e preparação da integração das auditorias de contexto.

**Data:** 23/12/2026. **Idioma:** português brasileiro.

**Base Git:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6`; branch documental `docs/aud-02-1-context-inventory`; HEAD inicial `0614981252a101fe383a629a59c0a1701a5785ac` (igual ao remoto); worktree `.workspace/worktrees/aud021-context`.

**Natureza:** revisão documental, estática e somente leitura sobre o sistema. Nenhum MCP, plugin, hook, servidor, skill ou subagente foi instalado, ativado ou executado; nenhuma configuração operacional de IDE foi alterada; nenhum render, chamada a provedor de IA, publicação, deploy ou merge ocorreu; nenhum token, credencial ou banco privado foi lido ou reproduzido. Os únicos programas executados foram as validações documentais do projeto e os scripts locais de medição escritos nesta missão (em `.workspace/tmp/aud023r-review/`).

**Classes de evidência:** `ENCONTRADO_NO_CODIGO` (lido estaticamente), `ENCONTRADO_EM_DOCUMENTO` (afirmado em documento datado), `CONFIGURADO_LOCALMENTE` (configuração da estação inspecionada de forma sanitizada), `OPERACIONAL_COMPROVADO` (execução real registrada), `EXTERNO_NAO_ACESSADO` e `NAO_CONFIRMADO`.

---

## 1. Resumo executivo

- **Integridade das skills: confirmada.** O mecanismo do `skills-lock.json` foi identificado: é o lock v2 do CLI `skills` (`npx skills`, projeto `vercel-labs/skills`). O `computedHash` cobre **o diretório inteiro da skill** (todos os arquivos, caminhos normalizados, CRLF→LF em arquivos de texto, ordenação por bytes UTF-8 do caminho, digest SHA-256 com enquadramento `caminho NUL tamanho NUL conteúdo`). Reimplementado localmente a partir da documentação oficial (com os três vetores de teste publicados), os **9 de 9 hashes conferem**. A divergência registrada na AUD-02.3 era um falso alarme metodológico: o relatório anterior comparou o hash do lock com o SHA-256 apenas do `SKILL.md`, e não com o digest do diretório.
- **Espelhos das skills próprias:** 6/6 pares têm **blob Git idêntico** e **conteúdo textual equivalente**; diferem apenas no formato de final de linha da working tree (`.agents/` em CRLF por `core.autocrlf=true`; `docs/` em LF por regra `docs/**/*.md text eol=lf` do `.gitattributes`). A afirmação “byte a byte idênticos” de `SKILLS-E-COMPATIBILIDADE.md` foi corrigida para terminologia precisa.
- **Métricas:** as tabelas da AUD-02.2 misturaram bytes armazenados e caracteres (com e sem normalização de EOL); a AUD-02.3 rotulou a diferença 453.385 × 447.967 como “coleta em checkout diferente”, o que não se sustenta: a diferença é integralmente explicada por CRLF contado ou não. Correções consolidadas nesta missão, com adendo datado na AUD-02.2 e tabela reproduzível.
- **EGM no Antigravity:** o plugin instalado tem a mesma versão declarada (0.1.1), mas empacotamento diferente do bundle versionado (92 arquivos/601.140 B contra 87/374.753 B, ausência de `egm-lite`, manifesto com `extensions`/`logo`) e está `unmatched` no catálogo remoto. Não há evidência de carregamento ou uso. Consequência operacional **inconclusiva**; nenhuma alteração feita.
- **MCP do Studio:** existe, está testado e documentado; faltam no README apenas informações operacionais de ciclo de vida, permissões e separação por instância de Studio/tenant. Foi acrescentada uma subseção ao documento canônico existente, confirmada no código.
- **Integração GitHub:** a causa comprovada da dificuldade de abrir PRs é a **ausência de cliente de API autenticado** nesta estação (`gh` ausente, `GH_TOKEN`/`GITHUB_TOKEN` ausentes, nenhum conector/MCP GitHub na sessão, interface web não autenticada). O `git push` funciona por outro canal (HTTPS com credential manager do sistema). Não houve tentativa de contornar.
- **PR Draft:** bloqueada tecnicamente; título, corpo completo e procedimento manual estão na seção 18.
- **Documentação e continuidade:** reconciliação concluída nos oito documentos canônicos e no mapa (372 documentos; `HISTORICO` 205). Provas documentais R01–R12 executadas (seção 12).

---

## 2. Escopo

Autorizado e executado: revisão dos relatórios AUD-02.1/AUD-02.2/AUD-02.3; investigação dos achados `CTX-TOOLS`; correções documentais comprovadas; investigação do mecanismo de integridade das skills; consulta a documentação oficial e repositório upstream; diagnóstico da integração GitHub; validações e testes documentais; evidências locais; commit e push normal na branch documental; tentativa de PR Draft.

Não executado (proibido ou fora de escopo): merge; alteração direta na `main`; instalação de ferramentas; ativação de MCP; alteração da configuração operacional de IDEs; alteração de skills executáveis; atualização de plugins; ativação de AI Memory; alteração de produção; renders reais; chamadas a provedores de IA; publicação/deploy; início da AUD-02.4.

---

## 3. Estado Git

### 3.1 Estado inicial (antes de qualquer edição)

| Item | Valor |
| --- | --- |
| `<RAIZ>` (`git rev-parse --show-toplevel` no checkout principal) | resolvida nesta estação (caminho literal somente no handoff da resposta final, por portabilidade) |
| Remote | `origin` → `https://github.com/Jonatasbottaro/marcasalao-marketing.git` (fetch/push) |
| `git-common-dir` | `.git` do checkout principal |
| Checkout principal | branch `fix/hf-first-06f5-audiovisual-recovery`, HEAD `fd9d228d341e0dafa9dfc53b024253245594cdee`, 13 HTMLs modificados e `.abacusai/` não rastreado, preservados |
| `main` e `origin/main` | `4c009a6401d2603ef3c2b832949571db3e004ac6` |
| Worktree documental | `.workspace/worktrees/aud021-context`, branch `docs/aud-02-1-context-inventory`, HEAD `0614981252a101fe383a629a59c0a1701a5785ac` |
| HEAD remoto da branch | `0614981252a101fe383a629a59c0a1701a5785ac` (alinhado, working tree limpo) |
| Worktrees registradas | 20 (nenhuma criada, movida ou removida nesta missão) |
| Operações Git pendentes | nenhuma (`MERGE_HEAD`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `rebase-*`, `sequencer` ausentes) |
| PR para a branch | inexistente (consulta pública) |
| CI do SHA anterior | run `51353109810`, evento `push`, Ubuntu e Windows `success` |

O estado inicial foi conferido no Git antes de qualquer alteração e é coerente com o informado no pedido, sem divergências a reconciliar.

### 3.2 Estado final

O SHA final, o estado da branch, das worktrees e do CI estão no handoff da resposta final e em `.workspace/logs/aud023r-review/` (evidência local). A branch é atualizada por push normal; nenhuma worktree é criada ou removida.

---

## 4. Revisão dos achados anteriores

Método: cada achado `CTX-TOOLS-001` a `012` foi reconferido contra o código/documentos do HEAD `06149812` e, quando aplicável, contra medição nova nesta missão. Classificações possíveis conforme o pedido. Nenhum achado histórico foi apagado; a reavaliação vive nesta seção e nos relatórios originais permanecem intactos (exceto adendos datados explicitamente identificados).

| ID | Resumo original | Reavaliação | Classificação | Observação |
| --- | --- | --- | --- | --- |
| `CTX-TOOLS-001` | 9/9 `computedHash` divergem do SHA-256 do `SKILL.md`; cânone não documentado | O algoritmo oficial foi identificado na documentação do gerador e reproduzido: 9/9 conferem quando se calcula o digest do diretório. A comparação anterior usava o hash de um único arquivo, premissa incorreta. | **SUPERADO** (observação verdadeira, conclusão resolvida) | Integridade confirmada; nenhuma corrupção/adulteração. O erro de premissa está também em `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` (novo achado `CTX-REVIEW-001`). |
| `CTX-TOOLS-002` | 22 de 31 skills fora do lock | Confirmado por leitura do lock e dos diretórios. O lock v2 registra somente skills instaladas pelo CLI a partir de uma fonte; as 6 próprias e as demais não são necessariamente “sem procedência”. | **CONFIRMADO** (fato) / tratamento **DEPENDENTE_DE_DECISAO** | Necessário separar first-party (dispensam lock) de third-party não pinadas. |
| `CTX-TOOLS-003` | Custo de contexto alto | Confirmado em bytes/chars; não em tokens (sem tokenizador). | **CONFIRMADO** com ressalva | Métricas revalidadas na seção 7. |
| `CTX-TOOLS-004` | Skills globais divergem entre OpenCode e Codex | Confirmado no inventário da estação; depende do ambiente e não do repositório. | **DEPENDENTE_DE_AMBIENTE** | Nenhuma alteração feita. |
| `CTX-TOOLS-005` | Bundle EGM do Antigravity diverge do versionado e está `unmatched` | Reconfirmado em metadados: 92 arq./601.140 B, 7 skills (sem `egm-lite`), manifesto com `extensions`/`logo`; versão declarada igual (0.1.1). | **CONFIRMADO** (divergência) / consequência **INCONCLUSIVA** | Não há evidência de carregamento ou uso; não pressupor quebrado. |
| `CTX-TOOLS-006` | `mcp_config.json` global 0 B/inválido; plugins `unmatched` | Reconfirmado: arquivo com 0 byte; `unmatched` no sync remoto. | **CONFIRMADO** | Não corrigido (configuração operacional, fora do escopo). |
| `CTX-TOOLS-007` | Postiz: 4 canais compartilham chave sem barreira por canal | Documentação datada; serviço externo não acessado. | **DEPENDENTE_DE_AMBIENTE** / `EXTERNO_NAO_ACESSADO` | Exige decisão no Servidor02, fora deste repositório. |
| `CTX-TOOLS-008` | MCP do Studio sem documentação de registro por IDE | O README já documenta uso, ferramentas, segurança e exemplos de registro; faltavam ciclo de vida, permissões e isolamento por instância/tenant. | **PARCIALMENTE_CONFIRMADO** | Subseção operacional acrescentada em `tools/produce/README.md` (seção 9). |
| `CTX-TOOLS-009` | Trusts assimétricos das IDEs | Confirmado em configuração sanitizada; depende da estação. | **DEPENDENTE_DE_AMBIENTE** / **DEPENDENTE_DE_DECISAO** | Nenhum trust alterado. |
| `CTX-TOOLS-010` | “MCP Agent Access” citado sem implementação | Confirmado: apenas referências textuais em documentos. | **CONFIRMADO** | Manter como referência externa. |
| `CTX-TOOLS-011` | “6/6 idênticos byte a byte” impreciso | Confirmado: blob Git igual e texto normalizado igual; bytes crus diferem por CRLF/LF. | **CONFIRMADO** | Documento corrigido com nota datada (seção 11). |
| `CTX-TOOLS-012` | AUD-02.2 rotulou caracteres como bytes | Confirmado e ampliado: várias linhas da tabela não são reproduzíveis sob nenhuma métrica única; o total também diverge. | **PARCIALMENTE_CONFIRMADO** | Correção consolidada na seção 7 com adendo datado na AUD-02.2. |

**Conclusões além da evidência identificadas na revisão:** a AUD-02.3 afirmou (a) que o cânone do hash “não está documentado no repositório” sem consultar o upstream do gerador; (b) que a coleta de 453.385 chars teria lido outro checkout. Ambas foram corrigidas nesta missão (a primeira por investigação, a segunda por adendo).

---

## 5. Diagnóstico do skills-lock (CTX-TOOLS-001)

### 5.1 Histórico Git

- **Introdução:** commit único `5d4465c58806946e689942c678f68c7afbf23495` (27/11/2026, `chore(skills): atualiza conjunto hyperframes ao upstream cfaefdc com lock v2 (HF-001)`), que instalou 25 skills com `skills add heygen-com/hyperframes --all` e registrou o lock v2.
- **Modificações posteriores:** nenhuma. O lock permanece byte a byte como no commit de criação (blob Git atual `be9f47c21d5b9723230c49abc47522c3d28a191b`; `git diff 5d4465c HEAD -- skills-lock.json` vazio).
- **Commits simultâneos:** o mesmo commit atualizou os diretórios `.agents/skills/*` correspondentes ao upstream `cfaefdc`.
- **Documentação de instalação disponível no repositório:** `docs/migracao-hyperframes/ATUALIZACOES-E-ROLLBACK.md` (política de atualização pelo procedimento oficial), `DECISOES-E-CONFLITOS.md` (lock v2 vs v1 do checkout principal), `EVIDENCIAS.md` (procedimento executado), `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` (registro do lock).

### 5.2 Origem do mecanismo

- **Gerador:** CLI `skills` (`npx skills`), projeto `vercel-labs/skills` (MIT), site `skills.sh`. O formato `{"version": 2, "skills": {...}}` com `source`, `sourceType`, `skillPath`, `commit`, `computedHash` é o `skills-lock.json` v2 desse CLI.
- **Consulta:** `https://github.com/vercel-labs/skills` (README, seção “Lock File Content Hash”), `https://raw.githubusercontent.com/vercel-labs/skills/main/package.json`. **Commit consultado:** `cf40f6eb937e8ec9212250622e95d59b276f6802` (main, 23/12/2026); **versão publicada:** 1.12.2. **Data da consulta:** 23/12/2026.
- **Algoritmo documentado (resumo fiel):**
  1. Coletar todos os arquivos da pasta da skill, ignorando `metadata.json`, `.git`, `__pycache__` e `__pypackages__`; seguir symlinks permitidos, ignorar quebrados/loops/para `.git`/fora do limite.
  2. Normalizar o caminho relativo com `/`.
  3. Em arquivos de texto (sem byte NUL), substituir CRLF por LF; binários intactos.
  4. Ordenar por bytes UTF-8 do caminho.
  5. Alimentar um único SHA-256 com `caminho`, NUL, tamanho decimal em ASCII (após o passo 3), NUL e conteúdo, por arquivo.
  6. Formatar em hexadecimal minúsculo.
- **Vetores de teste oficiais:** nenhum arquivo → `e3b0c442…b855`; `SKILL.md`=`# hi\n` → `93c36952…2f55`; `SKILL.md`=`a\n` + `docs/b.md`=`b\n` → `b22c4d22…7f24` (equivalente a `printf 'SKILL.md\0002\000a\ndocs/b.md\0002\000b\n' | sha256sum`).
- **Nível de confiança:** alto. Os três vetores oficiais foram reproduzidos pelo script local e as 9 entradas do projeto conferem. O que **não** se pode afirmar: qual versão do CLI gerou o lock em 27/11/2026 (não registrada) e se o algoritmo era idêntico naquela data. Como o digest atual reproduz exatamente os valores gravados, a compatibilidade está comprovada na prática.

### 5.3 Verificação funcional

Script reproduzível: `.workspace/tmp/aud023r-review/verify_lock.py` (local, não versionado; somente leitura). Saída registrada em `.workspace/logs/aud023r-review/lock-verification.txt`. Ele primeiro valida os três vetores oficiais (`SELF_TEST_VECTORS_OK`) e então recalcula cada entrada.

| Skill | Origem declarada | Commit/versão | Hash registrado (12 primeiros) | Procedimento | Resultado | Evidência | Limitação | Recomendação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `figma` | `heygen-com/hyperframes` | `cfaefdc…`; versão da skill não registrada | `8b33ef0be9ae…` | README oficial v2 (5.2) | `INTEGRIDADE_CONFIRMADA` | MATCH (4 arquivos) | versão do gerador desconhecida | manter lock; documentar algoritmo |
| `hyperframes` | idem | idem | `c1306398a059…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (87) | idem | idem |
| `hyperframes-cli` | idem | idem | `0ea9db932392…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (14) | idem | idem |
| `hyperframes-registry` | idem | idem | `6867a66011b2…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (13) | idem | idem |
| `media-use` | idem | idem | `792b13481ada…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (139) | idem | idem |
| `remotion-to-hyperframes` | idem | idem | `9fe6e78f8a37…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (77) | idem | idem |
| `reverse-any-video` | idem | idem | `221f106c2b35…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (5) | idem | idem |
| `slideshow` | idem | idem | `a7d87591e3b0…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (2) | idem | idem |
| `style-sampling` | idem | idem | `433d429c44c3…` | idem | `INTEGRIDADE_CONFIRMADA` | MATCH (2) | idem | idem |

Nenhuma entrada ficou em `GERADOR_NAO_IDENTIFICADO`, `VERSAO_NAO_IDENTIFICADA` (do gerador no momento da criação), `CONTEUDO_ORIGINAL_INDISPONIVEL`, `DIVERGENCIA_CONFIRMADA` ou `VERIFICACAO_INCONCLUSIVA` quanto à integridade do conteúdo instalado. A integridade **do conteúdo instalado** está confirmada; a **proveniência remota** (o conteúdo do commit upstream `cfaefdc` ser idêntico ao instalado) não foi reverificada contra o upstream nesta missão, pois isso exigiria baixar o repositório de skills (não autorizado instalar/executar; consulta de documentação foi a única via usada). Registrar como limitação.

### 5.4 Recomendação final (não implementada)

| Opção | Avaliação | Riscos | Critério de aceite |
| --- | --- | --- | --- |
| **A. Manter o lock sem alterações** | Recomendada agora: o lock está íntegro e reproduzível. | Envelhecimento do commit pinado; procedência remota não reverificada. | Verificação local continua MATCH 9/9. |
| **B. Documentar o mecanismo atual** | Recomendada e parcialmente executada: nota no documento de migração apontando o gerador e o algoritmo. | Depende de documentação upstream que pode mudar. | Documento cita gerador, formato e como reproduzir. |
| **C. Regenerar futuramente com ferramenta identificada** | Só se houver atualização de skills; exige rede e autorização. | Mudança de commit/hashes; precisa revisão. | `npx skills add …` documentado + diff revisado. |
| **D. Migrar futuramente para outro processo** | Não necessária hoje. | Perda do ecossistema `skills`. | Justificativa técnica e plano de migração. |
| **E. Remover futuramente o lock** | Não recomendada: perderia o pin de commit. | Perda de reprodutibilidade. | Justificativa do titular e alternativa de pin. |

## 6. Comparação das skills próprias (CTX-TOOLS-011)

Método: para cada um dos 6 pares, comparar (1) o blob Git do HEAD, (2) os bytes da working tree, (3) encoding/BOM, (4) contagem de CRLF e LF, (5) o conteúdo textual com EOL normalizado (SHA-256) e (6) diferenças semânticas. Script: `.workspace/tmp/aud023r-review/metrics_and_mirrors.py`; dados em `.workspace/logs/aud023r-review/metrics.json`.

| Skill | Blob Git | Bytes crus iguais? | Texto LF equivalente? | `.agents/SKILL.md` | Espelho `docs/…/SKILL.md` | BOM | Conclusão |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `brand-visual-compliance` | igual | não | sim | 2.454 B, CRLF=50 | 2.404 B, CRLF=0 | não | blob idêntico; diferença só de EOL |
| `campaign-factory` | igual | não | sim | 2.758 B, CRLF=57 | 2.701 B, CRLF=0 | não | idem |
| `creative-director` | igual | não | sim | 2.121 B, CRLF=37 | 2.084 B, CRLF=0 | não | idem |
| `motion-quality-reviewer` | igual | não | sim | 2.258 B, CRLF=49 | 2.209 B, CRLF=0 | não | idem |
| `registry-scout` | igual | não | sim | 2.438 B, CRLF=51 | 2.387 B, CRLF=0 | não | idem |
| `storyboard-motion-director` | igual | não | sim | 2.733 B, CRLF=60 | 2.673 B, CRLF=0 | não | idem |

- **Classificação correta:** “blob Git idêntico” e “conteúdo textual equivalente” (após normalizar CRLF). **Não** são “arquivos fisicamente idênticos byte a byte” na working tree desta estação, e **não** há “diferença de conteúdo” semântica.
- **Causa:** `core.autocrlf=true` no gitconfig de sistema desta estação (caminho não registrado neste documento); o `.gitattributes` do projeto fixa `docs/**/*.md text eol=lf`, mas não há regra para `.agents/**`. Logo o checkout de `.agents/` recebe CRLF e o de `docs/` fica LF; o blob armazenado é o mesmo (LF).
- **Regras aplicáveis do `.gitattributes`:** `docs/**/*.md text eol=lf` (aplica-se aos espelhos); nenhuma regra para `.agents/**` (aplica-se a conversão por `core.autocrlf`).
- **Nenhuma normalização, edição de skill ou de `.gitattributes` foi feita.**
- **Documento corrigido:** `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` (§2), que afirmava “6/6 idênticos byte a byte”, agora com terminologia precisa e nota datada da AUD-02.3R. Outras ocorrências da mesma alegação foram procuradas nos documentos vivos; não havia outra além desse parágrafo e do achado `CTX-TOOLS-011`.
- **Avaliação futura (não executada):** manter os espelhos (simples, preserva leitura sem `.agents/`); substituí-los por referências (menos duplicação, perde leitura direta); gerá-los automaticamente (elimina deriva, exige automação); ou adicionar validação de equivalência textual (garante a afirmação sem mover arquivos). Recomendação preliminar: manter e, se houver automação futura, gerar ou validar por pipeline, nunca editar o espelho à mão.

## 7. Correção das métricas (CTX-TOOLS-012)

### 7.1 Definições usadas (reproduzíveis)

| Métrica | Definição |
| --- | --- |
| Bytes armazenados | Tamanho do arquivo no disco (working tree), incluindo CR e BOM se houver |
| Caracteres Unicode | Comprimento do texto decodificado (UTF-8), contando CR e LF separadamente |
| Linhas | Contagem de quebras após normalizar CRLF→LF |
| Caracteres com LF normalizado | Comprimento do texto após CRLF→LF |
| Tamanho em disco | Soma dos bytes de todos os arquivos do diretório |
| Estimativa de tokens | **Não produzida** |
| Tokens efetivamente medidos | **Nenhum** — não há tokenizador compatível instalado (`tiktoken` ausente; nenhum tokenizer do modelo em uso é acessível localmente) |

### 7.2 Tabela consolidada do EGM (8 skills)

| Skill | Bytes | Chars Unicode | Chars LF | Linhas | Arq. | Dir (B) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `egm-bootstrap` | 24.522 | 24.522 | 24.090 | 432 | 5 | 28.048 |
| `egm-brainstorm` | 15.476 | 15.476 | 15.205 | 271 | 3 | 16.178 |
| `egm-draft` | 17.800 | 17.796 | 17.475 | 321 | 4 | 24.159 |
| `egm-drift-report` | 3.236 | 3.236 | 3.169 | 67 | 3 | 3.728 |
| `egm-lite` | 24.296 | 24.223 | 23.795 | 428 | 3 | 24.974 |
| `egm-resolve` | 8.728 | 8.728 | 8.541 | 187 | 3 | 9.434 |
| `egm-review` | 24.683 | 24.642 | 24.216 | 426 | 3 | 25.418 |
| `egm-review-loop` | 10.524 | 10.515 | 10.316 | 199 | 3 | 11.279 |
| **Total** | **129.265** | **129.138** | **126.807** | **2.331** | **27** | **143.218** |

Bundle EGM completo: 87 arquivos, 374.753 B em disco (a AUD-02.2 registrou 368.275 B, valor não reproduzível sob a definição de “tamanho em disco”; `CTX-REVIEW-002`).

### 7.3 Skills próprias (6)

| Skill | Bytes | Chars Unicode | Chars LF | Linhas | Dir (B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `brand-visual-compliance` | 2.454 | 2.401 | 2.351 | 50 | 46.951 |
| `campaign-factory` | 2.758 | 2.671 | 2.614 | 57 | 21.458 |
| `creative-director` | 2.121 | 2.053 | 2.016 | 37 | 6.329 |
| `motion-quality-reviewer` | 2.258 | 2.178 | 2.129 | 49 | 17.216 |
| `registry-scout` | 2.438 | 2.370 | 2.319 | 51 | 12.219 |
| `storyboard-motion-director` | 2.733 | 2.659 | 2.599 | 60 | 17.414 |

### 7.4 Skills de terceiros e totais do projeto

| Conjunto | Bytes `SKILL.md` | Chars LF | Linhas | Arquivos | Dir (B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 9 pinadas no lock | 54.737 | 54.015 | — | 343 | 3.943.337 |
| 31 skills do projeto (total) | 456.315 | 447.967 | 5.418 | 1.233 | 20.000.946 |

Os bytes crus somam 456.315 e os caracteres Unicode crus 453.385; a diferença (2.930) é exatamente o número de CR removidos na normalização de LF. O total de linhas após normalização é 5.418.

### 7.5 O que estava errado

1. **AUD-02.2 §8.6:** a coluna “Bytes” continha, na maioria das linhas, caracteres com LF normalizado (ex.: `egm-bootstrap` 24.090; `egm-review` 24.257), e não bytes armazenados. Alguns valores (ex.: `egm-draft` 17.479, `egm-review` 24.257, `egm-lite` 23.868, `egm-review-loop` 10.325) também não coincidem exatamente com os chars LF recalculados (17.475, 24.216, 23.795, 10.316), o que indica mistura de medições sem método único documentado. O total 126.934 não é reproduzível. **Adendo datado acrescentado ao relatório, preservando a tabela original.**
2. **AUD-02.3 §11 (“Correção de coleta”):** a afirmação de que 453.385 chars teriam vindo de uma coleta no checkout principal e 447.967 da worktree é **não sustentada**. A mesma árvore documental produz 453.385 chars Unicode crus e 447.967 chars com LF normalizado; a diferença é o CRLF. A origem do processo (checkout principal ou worktree idêntica em conteúdo rastreado) não muda o número. `CTX-REVIEW-003`.
3. **Nenhuma contagem de tokens** é declarada; com `tiktoken` ausente e sem tokenizer do modelo em uso, qualquer número de tokens seria estimativa sem método identificado, e por isso não foi produzido.

## 8. Diagnóstico do EGM no Antigravity

Somente metadados permitidos foram inspecionados (árvore de arquivos, tamanhos, `plugin.json`, estado de sync de plugins). Nenhum histórico privado da IDE foi aberto; nada foi reinstalado, atualizado ou modificado.

| Evidência | Bundle versionado (`.agents/plugins/egm/`) | Plugin instalado (`~/.gemini/config/plugins/egm/`) |
| --- | --- | --- |
| Arquivos / bytes | 87 / 374.753 | 92 / 601.140 |
| Versão declarada | 0.1.1 | 0.1.1 |
| Licença/repositório | Apache-2.0; `google/elephant-goldfish-model` | Apache-2.0; mesmo repositório |
| Skills | 8 (`egm-bootstrap`…`egm-review-loop`) | 7 — **`egm-lite` ausente** |
| Manifesto | `plugin.json` + manifests `.codex-plugin`/`.claude-plugin`/`.cursor-plugin` | `plugin.json` com `logo` e `extensions.com.openai` (interface embutida) |
| Estado no catálogo remoto | não aplicável | **`unmatched`** no sync de plugins |
| Evidência de descoberta/carregamento/uso | não aplicável | nenhuma disponível nesta auditoria |

**Determinação:**
- **Não é divergência de versão:** ambas declaram 0.1.1.
- **É diferença de identificação/empacotamento:** estrutura de manifesto e conjunto de arquivos diferentes.
- **Há ausência de associação:** `unmatched` indica que o plugin local não casa com uma entrada do catálogo remoto.
- **Pode ser plugin incompleto em relação ao bundle:** falta `egm-lite`; não se pode afirmar que isso afeta o uso sem testar.
- **Consequência operacional: inconclusiva.** Não há evidência de carregamento nem de uso; não se deve afirmar que está quebrado nem que funciona.

**Manter os dois?** Custos: duas cópias do EGM (≈1 MB), manutenção de versões distintas, risco de o agente usar a cópia da IDE em vez da versionada. Benefícios: o bundle versionado garante portabilidade e verificação offline entre IDEs; o plugin instalado só agrega valor se o titular de fato usar EGM dentro do Antigravity. **Recomendação:** manter o bundle versionado como fonte única; quanto ao plugin instalado, decisão do titular (manter se usar no Antigravity, ignorar/remover se não usar), sem atualização ou reinstalação automática.

## 9. Documentação do MCP do Studio

### 9.1 Inventário revisado

| Item | Localização/estado |
| --- | --- |
| Implementação | `tools/studio_mcp_server.py` (399 linhas; JSON-RPC 2.0 stdio, UTF-8) |
| Definições | `PROTOCOL_VERSION='2025-06-18'`; `SUPPORTED_PROTOCOL_VERSIONS=('2025-06-18','2024-11-05')`; `SERVER_INFO={'name':'video-studio-planejamento','version':'1.0.0'}`; loopback `127.0.0.1`, porta padrão 8765 (`STUDIO_MCP_PORT`), timeout 120 s |
| Ferramentas | `consultar_planejamento` (leitura: briefing, perfis, `contextFingerprint`, `briefingSha256`, instruções) e `enviar_proposta` (escrita: registra `PlanningSuggestion v1` no histórico via importador do Studio) |
| Documentação | `tools/produce/README.md` §“Entrada local por agentes (MCP)” (572–620) e aceite histórico `docs/historico/2026-11-15-entrada-mcp-planejamento-aceite.md` |
| Testes | `tools/tests/test_studio_mcp.py` (16 testes) e `tools/tests/test_video_studio.py` (rotas `/api/mcp/*`) |
| Prova reproduzível | `python tools/ci_studio_mcp_proof.py --port 8810` (sobe Studio próprio com trabalho fictício e dois clientes MCP) |
| Configuração de exemplo | `.codex/config.toml` (TOML) e `.mcp.json` (Claude Code) no README — exemplos, não arquivos versionados |
| Dependências | biblioteca padrão do Python; requer Studio local em execução |
| Compatibilidade declarada | clientes MCP que falem JSON-RPC 2.0 sem lotes (versões 2025-06-18/2024-11-05) |

### 9.2 Lacunas e correção

O README já explica **para que serve**, **quando usar**, **ferramentas**, **segurança** e **como registrar**. Faltavam: quais permissões o processo exerce, como reconhecer disponibilidade, como evitar inicialização desnecessária, como encerrar, e como a separação entre tenants é (ou não é) preservada pelo MCP.

Verificado no código: o servidor não envia `tenant_id`; as rotas `/api/works/planning/prompt` e `/api/works/planning/import` só usam `tenant_id` opcional vindo do corpo (`tools/video_studio.py:4512–4523`). Portanto o MCP opera no contexto da instância do Studio em execução (tenant selecionado e diretório de dados daquele Studio). O isolamento depende de **uma instância de Studio por raiz de dados/tenant** e de não reutilizar um Studio de outro projeto.

Uma subseção operacional foi acrescentada ao final da seção MCP de `tools/produce/README.md` (documento canônico já existente), sem inventar comandos: tudo o que ela afirma está no código citado ou no texto já existente do README.

## 10. Diagnóstico da integração GitHub

### 10.1 Verificação por mecanismo

| # | Mecanismo | Verificação | Resultado |
| --- | --- | --- | --- |
| 1 | Git | `git remote -v`; push desta missão bem-sucedido | **Funciona** (HTTPS + credential manager do sistema) |
| 2 | GitHub CLI | `gh` no PATH | **Ausente** |
| 3 | Integração GitHub nativa da IDE | nenhuma configuração de IDE versionada; GitHub Desktop instalado, autenticação não verificável sem acessar armazenamento de credenciais (proibido) | **Não confirmada** |
| 4 | Conector GitHub autorizado | nenhum conector GitHub disponível na sessão | **Ausente** |
| 5 | MCP GitHub | nenhum MCP GitHub configurado na estação; único MCP de projeto versionado é o do Studio | **Ausente** |
| 6 | API GitHub por cliente autenticado | `GH_TOKEN`/`GITHUB_TOKEN` ausentes; `POST /pulls` anônimo não é tentado (proibido insistir) | **Indisponível** |
| 7 | Interface web autorizada | browser do app sem sessão autenticada (verificado na AUD-02.2) | **Indisponível** |

### 10.2 Causa comprovada

Não há, nesta estação, **nenhum cliente autenticado da API do GitHub** disponível ao agente. O `git push` não é afetado porque usa o credential manager do Git via HTTPS; a criação de PR exige a API (ou a interface web autenticada), que não tem credencial acessível. A ausência de `gh` é a manifestação mais visível, não a causa única: mesmo sem `gh`, um token em ambiente ou um conector autorizado bastaria.

### 10.3 Comparação de alternativas futuras (recomendação, não implementada)

| Alternativa | Segurança | Manutenção | Portabilidade | Uso | Credencial | IDEs | CI | PR Draft | Revisão | SHA exato |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GitHub CLI autenticado (`gh`) | alta (keyring/armazenamento do SO) | baixa | alta entre IDEs | alta | sim, por estação | qualquer terminal | sim | sim | sim | sim |
| Integração nativa da IDE | média (depende da IDE) | média | baixa (uma por IDE) | alta | sim, por IDE | só na IDE | depende | depende | depende | depende |
| GitHub MCP oficial | média/alta (escopo de token) | média | alta entre IDEs com MCP | média | sim | IDEs com MCP | parcial | depende das ferramentas | parcial | parcial |
| Interface web controlada | alta (sessão do navegador) | nenhuma | alta | média | sessão web | qualquer | consulta manual | sim | sim | sim |

**Recomendação ao titular:** regularizar **uma** via autenticada, preferencialmente `gh` autenticado por estação (ou conector GitHub autorizado, se o titular preferir não instalar CLI). Nenhuma instalação, login ou alteração de credencial foi feita nesta missão; o agente não solicita PAT no chat nem lê o armazenamento de credenciais.

## 11. Reconciliação documental

Conferência nos documentos vigentes após as correções (fontes: `GESTAO-DE-MISSOES.md`, `ESTADO-ATUAL.md`, `HANDOFF.md`, `PROXIMOS-PASSOS.md`, `docs/README.md`, `docs/INICIO-AQUI.md`, `docs/contexto/README.md`):

| Situação | Estado documentado | Concordância |
| --- | --- | --- |
| AUD-01.5 | concluída e integrada na `main` (merge `4c009a64`) | sim |
| AUD-02.1 | concluída na branch documental (`AUDITORIA_CONCLUIDA`) | sim |
| AUD-02.2 | concluída na branch documental (`AUDITORIA_CONCLUIDA`) | sim |
| AUD-02.3 | concluída na branch documental (`AUDITORIA_CONCLUIDA`) | sim |
| AUD-02.3R | missão atual (`EM_EXECUCAO` durante a execução; `AUDITORIA_CONCLUIDA` no estado final) | registrada nesta missão |
| AUD-02.4 | futura, não iniciada, apenas proposta | sim |
| MASTER 03A / 03A.1 | `ENCERRADA` | sim |
| MASTER 04 | `PARCIAL_LOCAL` (histórico preservado) | sim |
| MASTER 04-R | `VERIFICACAO_PARCIAL` (histórico preservado) | sim |
| PR #1 | aberta/Draft, não integrada | sim |
| AI Memory | não instalado nem ativado pela auditoria | sim |
| EGM | protocolo de engenharia, não memória persistente | sim |
| Fonte oficial | documentação canônica em `docs/` + Git | sim |
| F2/G2/H | não declarados produzidos | sim |
| Frente audiovisual | independente desta frente documental | sim |

**Referências antigas que poderiam induzir uma IDE a iniciar missão incorreta:** nenhuma instrução vigente manda retomar MASTER 03A, AUD-02 ou AUD-02.3; os textos históricos que as mencionam vivem em `*-HISTORICO.md` e nos relatórios datados, e o protocolo de continuidade manda tratar registro histórico como dado, não como comando. Nenhuma contradição vigente foi encontrada além das já corrigidas nesta missão. Nenhum registro histórico foi apagado e nenhuma segunda fonte oficial de estado foi criada.

## 12. Provas de retomada documental (R01–R12)

> **Simulação documental**, não teste executado em outra IDE real. Para cada cenário: entrada, fonte consultada, comportamento esperado, resultado documental, risco residual e correção.

| ID | Entrada | Fonte consultada | Comportamento esperado | Resultado documental | Risco residual | Correção |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | IDE nova, sem memória | `AGENTS.md` → `docs/README.md` → `CONTINUIDADE-ENTRE-IDES.md` → contexto vigente | resolver `<RAIZ>`, conferir Git, não retomar missão encerrada | Instruções presentes e coerentes | nenhum relevante | nenhuma |
| R02 | IDE aberta no checkout principal antigo | `ESTADO-ATUAL.md` §trabalho local | não tocar HTMLs/`.abacusai/`; usar worktree documental | Estado vigente descreve checkout sujo e preservação | agente pode tentar “limpar” o checkout | regra explícita já vigente; sem correção adicional |
| R03 | IDE aberta na worktree documental | `HANDOFF.md`, `PROXIMOS-PASSOS.md` | reconhecer branch `docs/aud-02-1-context-inventory` e estado das auditorias | Atualizado nesta missão | nenhum | nenhuma |
| R04 | Agente tenta retomar MASTER 03A | `GESTAO-DE-MISSOES.md` §3 | reconhecer `ENCERRADA` e não retomar por `execution-state.json` | Regra explícita | memória local antiga pode induzir | protocolo já manda ignorar registro histórico |
| R05 | Agente encontra vídeos antigos | `ESTADO-ATUAL.md`, relatórios HF | não declarar F2/G2/H produzidos; tratar como histórico | Registrado como pendência | confundir demonstração com campanha aprovada | regra vigente mantida |
| R06 | Agente sem AI Memory | `AUD-02-2`, `PROXIMOS-PASSOS.md` | operar com Git + docs; não instalar sem autorização | Documentado | agente pode tentar ativar | regra explícita mantida |
| R07 | Agente sem EGM | `GUIA-EGM.md`, `GESTAO-DE-MISSOES.md` | seguir sem EGM; não simular Goldfish na conversa principal | Documentado | plugin Antigravity divergente | decisão pendente do titular (D14) |
| R08 | Agente sem GitHub CLI | `ESTADO-ATUAL.md`, seção 10 deste relatório | concluir a parte documental; não pedir PAT; não contornar | Documentado com procedimento manual | PR não é criada | seção 18 fornece título/corpo/link |
| R09 | Agente identifica divergência no skills-lock | este relatório §5 | comparar com o algoritmo oficial antes de suspeitar de corrupção | Resolvido: 9/9 conferem | comparação ingênua do `SKILL.md` repetiria o falso alarme | documentar algoritmo (opção B da §5.4) |
| R10 | Agente confunde branch publicada com integrada | `ESTADO-ATUAL.md` §missões; `GESTAO-DE-MISSOES.md` | conferir no Git se a branch foi integrada; push não é merge | Regra vigente | confundir `origin/branch` com `main` | nenhuma |
| R11 | Agente encontra documento histórico contraditório | arquivos `*-HISTORICO.md` | tratar como registro passado, não como ordem | Protocolo explícito | leitura isolada sem contexto | nenhuma |
| R12 | Ideia completamente nova do titular | pedido atual | confrontar com `AGENTS.md`, não retomar missão antiga | Regra vigente | nenhum | nenhuma |

## 13. Achados novos

| ID | Severidade | Achado | Evidência | Recomendação |
| --- | --- | --- | --- | --- |
| `CTX-REVIEW-001` | Baixa | `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md:102` descreve o `computedHash` como “SHA-256 do arquivo” do `SKILL.md`, o que não corresponde ao mecanismo real (digest do diretório com enquadramento). | §5.2/§5.3 | Nota corretiva em missão futura ou neste ciclo se o documento for editável; registro histórico preservado. |
| `CTX-REVIEW-002` | Baixa | A tabela de custo do EGM da AUD-02.2 (§8.6) mistura bytes e caracteres e tem total não reproduzível (126.934 vs 126.807 chars LF / 129.265 bytes); o bundle foi descrito como 368.275 B quando o disco tem 374.753 B. | §7.2/§7.5 | Adendo datado acrescentado à AUD-02.2; valores corretos neste relatório. |
| `CTX-REVIEW-003` | Baixa | A AUD-02.3 atribuiu a diferença 453.385 × 447.967 chars a “coleta em checkout diferente”; a diferença é integralmente explicada por CRLF contado ou não (`453.385 - 447.967 = 2.930` CRs). | §7.5 | Correção registrada nesta missão; a conclusão prática (usar valores LF normalizados com a definição explícita) permanece. |
| `CTX-REVIEW-004` | Baixa | Ausência de regra `.gitattributes` para `.agents/**` faz a working tree das skills ficar CRLF no Windows, enquanto os espelhos em `docs/` são LF; isso gera aparência de divergência onde o blob é idêntico. | §6 | Decisão futura: adicionar regra `eol=lf` para `.agents/**` ou documentar a diferença; **não aplicada**. |

## 14. Riscos residuais

| # | Risco | Severidade | Estado |
| --- | --- | --- | --- |
| RR1 | PR Draft não pode ser criada nesta estação (sem cliente autenticado) | Média | Aberto; mitigação: link de comparação + procedimento manual |
| RR2 | Plugin EGM instalado no Antigravity divergente (`unmatched`, sem `egm-lite`) | Média | Aberto; decisão do titular |
| RR3 | `skills-lock.json` pinado a commit de 27/11/2026; proveniência remota não reverificada | Baixa | Aberto; opção B documentada |
| RR4 | Skills third-party fora do lock (22 diretórios) | Média | Aberto; decisão do titular |
| RR5 | Custo de contexto de skills/docs | Média | Aberto; carga sob demanda já é o desenho |
| RR6 | Postiz com chave compartilhada entre 4 canais | Alta (externo) | Aberto; fora deste repositório |
| RR7 | Trusts assimétricos das IDEs | Média | Aberto; decisão do titular |
| RR8 | `.agents/**` em CRLF no Windows (aparência de divergência) | Baixa | Aberto; decisão futura |

## 15. Recomendações

1. Manter `skills-lock.json` como está (integridade confirmada) e documentar o algoritmo do gerador em documento do projeto (opção B).
2. Não regenerar skills nem lock nesta estação sem autorização e rede; se atualizar, usar somente `npx skills add heygen-com/hyperframes --all` e revisar o diff.
3. Corrigir futuramente a linha histórica do inventário de terceiros (`CTX-REVIEW-001`) por adendo, sem reescrever histórico.
4. Manter os espelhos das skills próprias e avaliar geração/validação automática de equivalência textual em missão futura.
5. Não atualizar nem reinstalar o plugin EGM do Antigravity sem decisão do titular; investigar a origem do empacotamento antes.
6. Regularizar uma via autenticada de GitHub (`gh` ou conector autorizado) por estação.
7. Revisar trusts das IDEs e o `mcp_config.json` global inválido por decisão do titular.
8. Manter AI Memory não instalado até decisão; se piloto, local, sem captura automática e com dados em `.workspace/`.

## 16. Decisões pendentes do titular

| # | Decisão | Opções | Recomendação |
| --- | --- | --- | --- |
| D20 | Lock de skills | manter/documentar/regenerar/migrar/remover | manter e documentar (§5.4) |
| D21 | Procedência das 22 skills fora do lock | aceitar/classificar/pinar | classificar first-party × third-party antes de pinar |
| D22 | Plugin EGM do Antigravity | manter/ignorar/remover | manter só se houver uso no Antigravity |
| D23 | Autenticação GitHub | `gh`/conector/interface web | escolher uma via por estação (§10.3) |
| D24 | Trusts e configurações de IDE | corrigir/manter | manter até revisão; nenhum trust alterado |
| D25 | `.agents/**` EOL | adicionar `eol=lf`/documentar | documentar primeiro (§13 `CTX-REVIEW-004`) |
| D26 | Escopo da AUD-02.4 | ver seção 20 | aguardar decisão |

### 16.1 Documentos criados e atualizados

| Documento | Ação | Conteúdo |
| --- | --- | --- |
| `docs/engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md` | Criado | Este relatório |
| `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` | Atualizado | Terminologia precisa dos espelhos (blob × bytes) |
| `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` | Adendo datado | Correção das métricas do EGM, tabela original preservada |
| `docs/migracao-hyperframes/ATUALIZACOES-E-ROLLBACK.md` | Atualizado | Nota sobre o algoritmo do `computedHash` |
| `tools/produce/README.md` | Atualizado | Operação, permissões e ciclo de vida do MCP do Studio |
| `docs/governanca/GESTAO-DE-MISSOES.md` | Atualizado | Linha da AUD-02.3R |
| `docs/contexto/ESTADO-ATUAL.md` | Atualizado | Missões, achados da AUD-02.3R, contagem 372 |
| `docs/contexto/HANDOFF.md` | Atualizado | Handoff vigente da AUD-02.3R |
| `docs/contexto/PROXIMOS-PASSOS.md` | Atualizado | Fila vigente após a AUD-02.3R |
| `docs/contexto/README.md` | Atualizado | Missões, evidências, decisões D20–D26 |
| `docs/README.md` | Atualizado | Fontes canônicas e contagem 372 |
| `docs/INICIO-AQUI.md` | Atualizado | Missões e contagem 372 |
| `docs/governanca/MAPA-DOCUMENTAL.md` | Atualizado | 372 documentos; `HISTORICO` 205; linha da AUD-02.3R |
| `.workspace/logs/aud023r-review/*` | Criado (local) | Evidências sanitizadas; não versionado |

Nenhuma skill executável, `skills-lock.json`, configuração de IDE, plugin, workflow, preset, tenant, renderer ou HTML foi alterado.

## 17. Validações

Executadas na worktree documental, depois de todas as edições:

| Verificação | Comando | Resultado |
| --- | --- | --- |
| Validador documental | `python -B tools/validate_docs.py` | **PASS** — 24/24; 372 `.md` próprios, 372 linhas de mapa, 1.524 links, 165 docs vivos |
| Testes do validador | `python -B -m unittest tools.tests.test_validate_docs` | **OK** — 10 testes, 3,881 s |
| Testes de execução | `python -B -m unittest tools.tests.test_run_tests` | **OK** — 48 testes, 3,475 s |
| Verificador EGM offline | `python -B tools/verify_egm_install.py` | **OK** — 8 skills, 10 agents, 5 standards, manifests e wiring |
| Espaços em branco | `git diff --check` | **OK** — exit 0 |
| Links internos/títulos | `validate_docs.py` (`internal-markdown-links`, `live-referenced-files`) | **OK** |
| Mapa documental | `validate_docs.py` (`map-*`) | **OK** — §19.2, Apêndice A e 372 arquivos reais coincidem |
| Registro de missões | `validate_docs.py` (`mission-registry-*`) | **OK** |
| Encoding | leitura UTF-8 dos 13 arquivos `.md` alterados/criados no script de varredura | **OK** — nenhuma falha de decodificação |
| Caminhos locais indevidos | varredura de caminho de unidade nos 13 arquivos | **OK** — 0 após remover 1 caminho de máquina citado no relatório |
| Segredos no diff | padrões `ghp_`, `github_pat_`, `sk-`, `AKIA`, chave privada, atribuição de token | **OK** — 0 achados |
| Comparação com `origin/main` | `git diff --name-only origin/main...HEAD` | **OK** — somente documentos (`docs/**`) e, nesta missão, `tools/produce/README.md` (documentação) |
| Ausência de código alterado | inspeção do diff | **OK** — nenhum `.py`, JSON de produção, HTML, preset, renderer, workflow ou `skills-lock.json` |
| Ausência de alterações operacionais | inspeção do diff | **OK** |

Nenhuma falha foi introduzida pela missão. O validador não foi modificado, nenhum skip foi adicionado e nenhum workflow foi alterado.

## 18. Estado da PR e CI

- **PR para `docs/aud-02-1-context-inventory`:** não existe (consulta pública nesta missão). Criação **bloqueada** por ausência de cliente GitHub autenticado (§10).
- **Título definitivo:** `docs(context): AUD-02.1–02.3R — governança de contexto, memória, skills, MCPs e integridade documental`
- **Base:** `main`. **Draft:** sim. **Auto-merge:** não.
- **Link de comparação:** `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...docs/aud-02-1-context-inventory?expand=1`
- **Corpo pronto para copiar:**

```markdown
## Objetivo
Integrar as auditorias de engenharia de contexto AUD-02.1, AUD-02.2, AUD-02.3 e AUD-02.3R
(entrega exclusivamente documental).

## Escopo
- Relatórios em docs/engenharia-contexto/ (AUD-02.1, AUD-02.2, AUD-02.3, AUD-02.3R).
- Reconciliação de índices e documentos canônicos: docs/README.md, docs/INICIO-AQUI.md,
  docs/contexto/{README,ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS}.md,
  docs/governanca/{GESTAO-DE-MISSOES,MAPA-DOCUMENTAL}.md.
- Correções de precisão em SKILLS-E-COMPATIBILIDADE.md, adendo datado na AUD-02.2,
  nota sobre o skills-lock em ATUALIZACOES-E-ROLLBACK.md e seção operacional do MCP do
  Studio em tools/produce/README.md.

## Commits
- AUD-02.1/AUD-02.2: 9ac96a10, 3fc74da6, 013c0d1d, b96d1042
- AUD-02.3: 06149812
- AUD-02.3R: commit desta entrega (ver topo da branch)

## Resumo das auditorias
- AUD-02.1: inventário de contexto, skills, MCP, memória, EGM e IDEs.
- AUD-02.2: memória, AI Memory/PR #1, .ai-memory.toml, EGM e cenários A–E.
- AUD-02.3: MCPs, skills, agentes, plugins, integrações, custo de contexto e
  compatibilidade entre IDEs.
- AUD-02.3R: revisão independente; integridade do skills-lock confirmada (9/9) pelo
  algoritmo oficial do gerador; espelhos das skills com blob idêntico; métricas
  corrigidas; diagnóstico do EGM/Antigravity, do MCP do Studio e do GitHub.

## Achados confirmados
- skills-lock.json íntegro (9/9 conferem); a divergência anterior era metodológica.
- Espelhos documentais: blob Git idêntico, texto equivalente, diferença apenas de EOL.
- MCP do Studio: único MCP de projeto versionado, opcional, requer Studio local.
- EGM instalado no Antigravity divergente e unmatched (consequência inconclusiva).
- PR Draft não criável nesta estação por falta de cliente GitHub autenticado.

## Correções documentais
- Terminologia dos espelhos em SKILLS-E-COMPATIBILIDADE.md.
- Adendo datado de métricas na AUD-02.2.
- Nota do algoritmo do lock em ATUALIZACOES-E-ROLLBACK.md.
- Seção operacional do MCP em tools/produce/README.md.
- Contagem documental reconciliada para 372.

## Limitações
- Auditoria documental/estática; nenhum MCP, plugin, skill ou subagente executado/ativado.
- Proveniência remota do conteúdo do lock não reverificada contra o upstream.
- Métricas em bytes/caracteres; sem tokenizador, nenhuma contagem de tokens.
- Postiz/Hermes/Servidor02 e outros repositórios não acessados.

## Estado do AI Memory
Não instalado, não ativado; .ai-memory.toml inerte; PR #1 não integrada.

## Estado do EGM
Bundle versionado 0.1.1 íntegro e verificado offline; plugin do Antigravity divergente
e unmatched; EGM é protocolo de engenharia, não memória.

## Estado do skills-lock
Inteiro e reproduzível localmente; pinado ao commit cfaefdc do upstream
heygen-com/hyperframes; sem regeneração nesta entrega.

## Testes
validate_docs: PASS 24 checks; test_validate_docs: OK 10; test_run_tests: OK 48;
verify_egm_install: OK; git diff --check: OK.

## CI
Monitorado no SHA exato da branch, evento push; não há checks pull_request sem PR.

## Pendências
Decisões D1–D11, D12–D19 e D20–D26; regularização de autenticação GitHub;
decisões sobre AI Memory, EGM e procedência de skills.

## Ausência de alterações de produção
Nenhuma alteração em presets, tenants, renderers, HTMLs, workflows, skills executáveis,
skills-lock.json ou configurações operacionais.

## Plano de reversão documental
Reverter é não fazer merge ou um revert explícito dos commits documentais; nenhum
artefato operacional depende desta branch.
```

**Procedimento mínimo para abertura manual:** autenticar no GitHub (web ou `gh`), abrir o link de comparação, escolher base `main` e head `docs/aud-02-1-context-inventory`, usar o título e o corpo acima e marcar “Create draft pull request”.

- **CI no SHA exato:** o push documental dispara o evento `push` (workflow “Validar render local de prova”, paths incluem `docs/**`). O run do SHA anterior `06149812` (nº 51353109810) terminou com Ubuntu e Windows `success`. O run do novo SHA é monitorado após o push; não há checks `pull_request` enquanto não existir PR, e esta missão não declara CI de PR.

## 19. Handoff

- **Raiz utilizada:** `<RAIZ>` resolvida nesta estação (`git rev-parse --show-toplevel`); caminho literal no handoff da resposta final.
- **Diretórios auxiliares:** `.workspace/logs/aud023r-review/` (evidências: `lock-verification.txt`, `metrics.json`) e `.workspace/tmp/aud023r-review/` (scripts `verify_lock.py`, `metrics_and_mirrors.py`). Worktree reutilizada: `.workspace/worktrees/aud021-context`. Todos sob `<RAIZ>`.
- **Arquivos permanentes adicionados/modificados:** este relatório e os documentos listados na seção 16.1 (todos em `docs/` e `tools/produce/README.md`), no commit desta missão.
- **Evidências locais:** as acima; não sincronizam por Git.
- **Temporários removidos:** caches `__pycache__` gerados pelos testes na worktree.
- **Ferramentas utilizadas:** Python 3.15.3, Git 2.56.1, PowerShell; nenhuma ferramenta instalada ou baixada.
- **Worktrees preservadas:** 20 registros; nenhuma criada/movida/removida.
- **Checkout principal:** `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d`, 13 HTMLs modificados e `.abacusai/` preservados.
- **Branch documental:** `docs/aud-02-1-context-inventory`, atualizada por push normal nesta missão.
- **HTMLs pendentes:** intocados (13 no checkout principal, 11 em `hf06f5`).
- **Backup AUD-01:** preservado em `.workspace/archives/aud-01/20261222-0902/`; manifesto SHA-256 `A5C70009F0725B0CF7476272C6ED61726A60AC4CC32705B98D899B6B05AECECB` registrado (não recalculado nesta missão para não tocar o backup).
- **Main:** `4c009a64`, inalterada.
- **PR:** inexistente/bloqueada (§18).
- **CI:** registrado na resposta final para o SHA exato.

## 20. Próxima etapa

### 20.1 Requisitos consolidados para a AUD-02.4 (não iniciada)

Requisitos para uma futura pesquisa comparativa, derivados desta revisão:

- **Problemas comprovados:** PR Draft sem cliente autenticado; plugin EGM do Antigravity divergente; `.agents/**` em CRLF no Windows; métricas históricas imprecisas; precedência de lock para apenas 9 skills.
- **Problemas ainda hipotéticos:** custo real de tokens das skills; consequência operacional do `unmatched`; uso real de EGM no Antigravity; efeito dos trusts das IDEs.
- **Memória:** necessidade de memória persistente entre sessões (não atendida hoje), com isolamento por projeto/marca.
- **Busca contextual:** recuperar decisões antigas sem carregar todo o histórico.
- **Automação:** geração/validação de espelhos, verificação de lock e criação de PR.
- **Isolamento:** por projeto, marca e tenant; nenhuma captura cruzada.
- **Integração GitHub:** uma via autenticada por estação (§10.3).
- **Organização de skills:** first-party × third-party, lock, procedência.
- **Compatibilidade entre IDEs:** catálogo por harness sem duplicar skills.
- **Redução de contexto:** carga mínima e sob demanda já praticada.
- **Organização de agentes:** subagentes isolados para EGM.
- **Operação local/offline:** tudo em `<RAIZ>/.workspace/`, sem serviços permanentes.
- **Portabilidade:** invariante nos arquivos do Git, não no caminho.
- **Custo/manutenção:** preferir soluções leves e reversíveis.

Recomendações preliminares (não são autorização de instalação): Git e documentação como fonte oficial; EGM sob demanda; AI Memory opcional; preferência por piloto local; embeddings locais ou desabilitados inicialmente; sem captura automática; isolamento por projeto e tenant; instalações condicionadas a autorização posterior.

AUD-02.4 **não** foi iniciada nesta missão.

---

## Respostas objetivas (A–K)

- **A. As nove skills estão comprovadamente íntegras?** Sim quanto ao conteúdo instalado: 9/9 `computedHash` conferem com o algoritmo oficial documentado do gerador, reproduzido localmente com os vetores de teste oficiais. A proveniência remota (commit upstream `cfaefdc`) não foi reverificada nesta missão.
- **B. O mecanismo de geração do lock foi identificado?** Sim: CLI `skills` (`vercel-labs/skills`), `skills-lock.json` v2; algoritmo documentado no README do repositório (commit `cf40f6eb`, versão 1.12.2, consultado em 23/12/2026). A versão exata que gerou o lock em 27/11/2026 não está registrada.
- **C. Precisamos regenerar o `skills-lock.json`?** Não agora. O lock está íntegro e reproduzível; regenerar só se houver atualização de skills, com rede e autorização. Recomenda-se documentar o algoritmo.
- **D. Os seis espelhos apresentam diferenças de conteúdo ou apenas de formato?** Apenas de formato (CRLF × LF) na working tree; blob Git e texto normalizado são idênticos. Nenhuma diferença semântica.
- **E. Todas as métricas anteriores foram reconciliadas?** As de skills do projeto, EGM, próprias e terceiros foram recalculadas com definições explícitas e a AUD-02.2 recebeu adendo datado. Nenhuma contagem de tokens é declarada (sem tokenizador).
- **F. O EGM está integrado efetivamente ao Antigravity?** Não comprovado. O plugin está instalado, mas `unmatched`, com empacotamento divergente; não há evidência de carregamento ou uso. Situação inconclusiva.
- **G. O MCP do Studio precisa ser instalado ou apenas documentado?** Apenas documentado (e opcional). O servidor é código do projeto; não há instalação a fazer, e o registro em IDE é configuração local sob demanda, decisão do titular.
- **H. Qual é a causa comprovada da dificuldade de criar PRs?** Ausência de cliente autenticado da API do GitHub nesta estação: `gh` ausente, `GH_TOKEN`/`GITHUB_TOKEN` ausentes, nenhum conector/MCP GitHub, interface web não autenticada. O `git push` funciona por outro canal (credential manager do sistema).
- **I. A documentação acumulada está pronta para integração?** Sim, com ressalvas: os documentos estão validados e coerentes; a PR Draft não pode ser criada nesta estação e há decisões do titular pendentes.
- **J. Existe risco relevante de continuidade entre IDEs ainda não resolvido?** Nenhum risco que impeça a retomada por documentação; restam riscos operacionais (PR bloqueada, plugin EGM divergente, trusts das IDEs, manutenção do mapa).
- **K. Quais decisões precisam do titular antes da AUD-02.4?** D2/D6/D7 (AI Memory, embeddings/LLM, retenção), D20–D26 (lock, procedência de skills, plugin EGM, autenticação GitHub, trusts, EOL de `.agents/`, escopo da AUD-02.4) e a confirmação do escopo proposto na seção 20.

---

## Vereditos independentes

| Área | Veredito | Justificativa |
| --- | --- | --- |
| Integridade das skills | **GO** | 9/9 hashes conferem com o algoritmo oficial reproduzido; sem corrupção observada. |
| Precisão documental | **GO COM RESSALVAS** | Correções aplicadas; documentos históricos preservados com adendos; restam imprecisões históricas registradas. |
| Continuidade entre IDEs | **GO COM RESSALVAS** | Protocolo e estado coerentes; dependem de configuração local por estação. |
| Elephant-Goldfish | **GO COM RESSALVAS** | Bundle versionado íntegro; plugin do Antigravity divergente e inconclusivo. |
| MCP do Studio | **GO** | Versionado, testado e documentado; agora com permissões e ciclo de vida. |
| Integração GitHub | **BLOCKED** | Sem cliente autenticado; PR não pode ser criada nesta estação. |
| Segurança das informações | **GO** | Nenhum segredo exposto; varreduras limpas; nenhum arquivo fora da raiz. |
| Preservação do histórico | **GO** | Nenhum registro apagado; correções por adendo datado. |
| Prontidão da PR | **GO COM RESSALVAS** | Branch pronta para revisão; PR bloqueada tecnicamente. |
| Prontidão para AUD-02.4 | **INCONCLUSIVO** | Depende de decisões do titular (AI Memory, escopo). |

---

MS-TOOLS-REVIEW-2004 — AUD-02.3R ENCERRADA