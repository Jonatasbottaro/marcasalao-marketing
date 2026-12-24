# Backlog — HF-004

> **Conferência AUD-01.1 (22/12/2026):** backlog datado da HF-004 (29/11/2026), com
> atualizações até a HF-005.9 (30/11/2026); não é estado vigente nem autoriza retomada.
> Este documento não reflete automaticamente as rodadas HF-FIRST posteriores. As aprovações
> humanas (B04/B05/B06) e a decisão de licenças (B20) permanecem abertas. Estado atual:
> [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); missões:
> [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md). Classificação:
> `PENDENTE_DE_REVISAO` (P-09).

**Data:** 29/11/2026. Itens são ordens de trabalho, não autorização automática de
publicação, commit ou push. Prioridade P0 bloqueia liberação; P1 bloqueia robustez ou
rastreabilidade; P2 é evolução opcional.

## P0 — Bloqueios de entrega

| ID | Pendência | Evidência | Critério de aceite |
|---|---|---|---|
| B02 | Reconcililiar testes de revisão/clean | **Concluído na HF-004.1**: contratos SRT 400/404 e peças 6/4 corrigidos; regressão ampla posterior verde | Manter os casos negativos legados e a ausência de SRT no modo clean |
| B04 | Aprovação estética, editorial e comercial | `brand-v4-verify.json`: três aprovações `false` | Revisor/data/decisão registrados para a versão exata |
| B05 | Validação final do post e quatro cards | Hashes/dimensões passaram; aceite final pendente | Revisão visual de conteúdo, crop, CTA, marca e resolução dos cinco PNGs |
| B06 | Resolver desvio Arial → Arimo | Arimo local usado no v4; Arial bold normativa | Fonte normativa aplicada ou exceção humana explícita e registrada |

## P1 — Robustez e rastreabilidade

| ID | Pendência | Evidência | Critério de aceite |
|---|---|---|---|
| B10 | Pacote final e verificação de entrega | **Concluído na HF-004.1**: `hyperframes-hf004-1-campaign-v4-final.zip` (12.157.887 bytes, 153 entradas, SHA-256 `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d`) construído do HEAD `296c130` com árvore limpa; veredito externo `package-hf004-1-final-verification.json` `ok=true` | MP4, PNGs e narração separada verificados; hashes e linhagem no manifesto; veredito externo vinculado ao hash final — atendido |

## P0/P1 — Achados da revisão independente (HF-004.2)

Detalhe completo, linhas conferidas, cenário de risco, correção proposta, testes e
critério de aceite em [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md).
**Nenhum foi reproduzido nem corrigido nesta IDE.**

| ID | Achado | Severidade | Critério de aceite |
|---|---|---|---|
| B17 | RIP-01 — `assertInsideRoot()` sem `realpath` (escape por symlink/junction) | Alta | Reproduzir/refutar em sandbox, corrigir com ancestral real seguro, testes negativos, paridade Windows+Ubuntu, execução legítima em worktree preservada |
| B18 | RIP-02 — varredura estática não cobre requisições montadas em runtime | Média | Comprovar que `PRODUCER_RESTRICT_PAGE_NETWORK=1` bloqueia os vetores; limite da varredura declarado; testes negativos com script inline |
| B19 | RIP-03 — `data:`/`blob:` tratados como caminho local e rejeitados | Baixa | Política explícita por protocolo, aceite de recursos embutidos legítimos, bloqueio remoto mantido |

## P1 — Licenças, CI e integração (registrados na HF-004.2)

| ID | Pendência | Estado documentado | Critério de aceite |
|---|---|---|---|
| B20 | Licença por componente do registry e por asset | O lock não guarda licença, versão semântica, commit nem autor por item ([REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md) §2); a Apache-2.0 do runtime **não** se estende aos itens | Metadado de licença resgatado por item **ou** marcação explícita de "não utilizável comercialmente". Ausência de licença declarada não é autorização |
| B21 | Evidência multiplataforma das suítes HyperFrames | A regressão de 75 testes (exit 0, 1 skip de symlink por privilégio) foi executada **no Windows**; `hyperframes-validation.yml` continua rascunho `workflow_dispatch` | Execução em Ubuntu/GitHub Actions com resultado registrado, separando o que é específico de Windows do que é plataforma neutra |
| B22 | Estratégia de integração das branches | `codex/hyperframes-creative-hf004` tem merge-base `75f8ca9` com `codex/hyperframes-core-migration`; nenhuma PR formal, rebase ou merge foi feito | Decisão do titular sobre ordem de PRs e escopo de merge; **esta rodada não resolve dependência com merge** |

## Concluídos na HF-004.1

| ID | Resultado | Evidência |
|---|---|---|
| B01 | Regressão ampla aprovada: 75 testes, 0 falhas, 1 skip por privilégio de symlink; exit code 0 | `.workspace/logs/hf004/regression-native-08.log` |
| B03 | Hash/linhagem reconciliados: MP4 canônico técnico `058c8827…f7dff`, PSNR 64,576685 dB e SSIM 0,999800 | `.workspace/logs/hf004/mp4-equivalence-review.json` |
| B07 | `check --strict` do projeto canônico aprovado: zero erros; aviso `film_silent` e informativo `audio_none` esperados em VIDEO CLEAN | `.workspace/logs/hf004/check-v4-strict-current.json` |
| B09 | Ficha completa e prova executável/renderizada dos itens registry consolidadas | `REGISTRY-E-COMPONENTES.md`; `registry-consumption-recheck-01.log`; provas A/B em `registry-render/` |
| B12 | Testes legados preservados; VIDEO CLEAN não exige SRT e usa `kind=narration` | Regressão ampla e contratos de revisão/clean |
| B08 | Wrappers aceitam `HYPERFRAMES_TASK` validado; padrão `hf001` preservado; nomes com caminho ou `..` rejeitados | `.workspace/logs/hf004/wrapper-env-default-01.log`, exit code 0 |
| B11 | `UnicodeDecodeError` em threads resolvido: leitura de subprocesso com `encoding="utf-8", errors="replace"`; regressão final sem exceções de decodificação | `.workspace/logs/hf004/regression-native-08.log`, `OK (skipped=1)` |

## P2 — Evoluções não bloqueantes

| ID | Item | Condição para iniciar |
|---|---|---|
| B13 | Qualificar variáveis de composição e batch | Caso de uso aprovado e matriz de compatibilidade 0.9.103 |
| B14 | Avaliar 3D, shaders, Lottie, WAAPI ou Anime.js | Prova controlada, sem dependência remota e com revisão de performance |
| B15 | Admitir skill comunitária | Procedência, licença, segurança e compatibilidade VIDEO CLEAN revisadas |
| B16 | Reduzir ambiguidade de nomes de demonstração | Decisão editorial sobre Studio Bella/Meu Salão nas telas, sem alterar a decisão de marca |

## Ordem sugerida

1. B06/B05/B04: revisar tipografia, PNGs e frames; colher aprovação humana da versão exata.
2. B17: reproduzir ou refutar o achado de alta severidade em sandbox antes de qualquer
   correção; depois B18 e B19 na mesma revisão de `native-project.mjs`/`hf_adapter.mjs`.
3. B20: licenças por item do registry (bloqueia uso comercial, não o rascunho interno).
4. B21: evidência das suítes em Ubuntu/Actions quando houver autorização; B22 é decisão do
   titular sobre PRs e ordem de integração.
5. Commit/push normal da branch somente no fluxo autorizado; nenhum merge, publicação ou deploy.

B10 está fechado: o pacote final foi construído do HEAD commitado e o veredito externo
confere os 15 itens, os hashes, a geometria e a ausência de áudio. Reempacotar só se a
versão mudar.

Não usar B04 como atalho: aprovação humana não corrige falha técnica. Não usar gate
verde como substituto de B04: aprovação comercial não torna uma regressão vermelha verde.
## HF-005.2 — atualização de itens (29/11/2026)

| ID | Novo estado | Referência |
|---|---|---|
| B17 | **CORRIGIDO** (RIP-01; reprodução com junction e 7 testes) | [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md) §5 |
| B18 | **CORRIGIDO E PROVADO**: guarda fail-closed no adaptador + proxy de negação; matriz executada no projeto nativo e no gerado, com controle positivo 200 e todos os vetores externos bloqueados; `forbiddenHits=[]`. Risco residual: loopback e serviços locais permanecem alcançáveis por desenho | §6 e §16.4 |
| B19 | **CORRIGIDO** (política de protocolos; 6 testes) | §7 |
| B23 (novo) | Hash nativo instável entre LF/CRLF: **CORRIGIDO**; a allowlist foi atualizada para o hash revisado `cc36aeab…c9c3` depois das correções visuais da HF-005.2 | §8/§16.6 |
| B21 | Ubuntu/Actions continuam **PENDENTES** nesta estação; render real do Reel v4 **EXECUTADO** na HF-005.1 | §13 e §15.8 |
| B22 | Integração/PR: push realizado (branch rastreando a origin); `main` é ancestral e **nenhuma integração/PR foi aberto** | §14 e §15 |
| B20 | Licenças: Arimo (OFL 1.1), GSAP (“No Charge”, texto oficial) e HyperFrames (Apache-2.0) **verificadas**; parecer jurídico não emitido | §11 e §15.5 |
| B24 (novo) | Validador de schema ignorava `uniqueItems`: allowlist duplicada era aceita; **CORRIGIDO** com teste existente | §15.4 |
| B25 (novo) | **CORRIGIDO**: calendário, portal e dashboard usam cópias/fixtures em `.workspace/tmp` (`mkdtemp`), sem mutar `tenants/`, `schemas/`, `04-legendas/` ou `05-review-portal/`; `git status` limpo após a suíte | §16.5 |
| B26 (novo) | **CORRIGIDO**: cena 4 restaura o mockup completo (Cliente, Serviço, Profissional/Mariana Silva, horário) e chips dentro da área segura; cena 1 move o sublinhado para baixo dos descendentes. `check` 0 erros/0 avisos; frames do MP4 final inspecionados; novo hash `cc36aeab…c9c3` aprovado tecnicamente, sem herdar aprovação anterior | §16.2/§16.3 |

Itens de fechamento na HF-005.2: HF005-R1 (prova de rede) **RESOLVIDO**; HF005-R2 (regressão completa) **RESOLVIDO**; HF005-R3 (push/credencial) **RESOLVIDO** (local = remoto); HF005-R4 (aprovações humanas) **PENDENTE**. B21 (Ubuntu/CI) segue sem execução real.

## HF-005.3 — atualização de itens (29/11/2026)

| ID | Novo estado | Referência |
|---|---|---|
| B27 (novo) | **RIP-02 residual corrigido e provado**: guard por navegador/página, porta loopback exata, `CONNECT`/WS externos negados e preload fail-closed. Testes 5/5; laboratório real com B em `bHitCount=0`; `check` do adaptador no projeto nativo `ok=true`. **Risco residual:** CLI direta fora do wrapper/adaptador continua sem guarda; cobertura universal **BLOQUEADA** | [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md) §17.2–§17.4 e §17.9 |
| B28 (novo) | **BLOQUEADO na HF-005.3; CORRIGIDO na HF-005.4**: o ciclo completo falhava no Chrome com `2147483651`; a causa era o shell 158 com sandbox, não a guarda. Ver a seção HF-005.4 | §17.6 / HF-005.4 §2–§4 |
| B21 | Ubuntu/Actions continuam **PENDENTES**: dispatch manual bloqueado por ausência de `gh`, `GITHUB_TOKEN`/`GH_TOKEN` e senha; nenhum run Windows/Ubuntu desta rodada | §17.8 |
| B22 | Integração/PR: branch apenas local/remota, sem merge nem PR aberto; decisão do titular pendente | §17.11 |
| B26 | Continua **CORRIGIDO** na HF-005.2; hash nativo `cc36aeab…c9c3` preservado sem edição nesta rodada | §17.1 |

A HF-005.3 não fecha B21 nem B28. O fechamento de B27 é limitado ao wrapper/adaptador; a
CLI direta não foi declarada coberta.

| ID | Novo estado | Referência |
|---|---|---|
| B29 (novo) | **BLOQUEADO**: caches globais legados fora da raiz (`~/.cache/hyperframes`, 324 MB; `~/.cache/puppeteer`, 751 MB). Não removidos por serem compartilhados; remoção exige autorização e confirmação de ausência de processos ativos | §17.10 |

## HF-005.4 — atualização de itens (29/11/2026)

| ID | Novo estado | Referência |
|---|---|---|
| B28 | **CORRIGIDO**: o `chrome-headless-shell` 158.0.8127.88 aborta no Windows com sandbox (`2147483651`); o Chrome completo 158.0.8127.89 funciona. `config/env.sh` prefere o Chrome do sistema no Windows, mantendo precedência de `HYPERFRAMES_BROWSER_PATH` e o sandbox ativo. Exportação única e teste de ciclo do Studio passaram (150,252 s) | [HF-005-4-RELATORIO-DESBLOQUEIO.md](HF-005-4-RELATORIO-DESBLOQUEIO.md) §2–§4 |
| B27 | **REVALIDADO**: 5/5 testes, com registro, isolamento, exposição e teardown; laboratório real com B em zero requisições. O CLI direto continua sem guarda e a cobertura universal permanece **BLOQUEADA**; não há nova alegação | §5 |
| B21 | **BLOQUEADO ESTRUTURALMENTE**: workflow só `workflow_dispatch`, ainda ausente da branch padrão; sem `gh`, token ou PR autorizado. Nenhum run Windows/Ubuntu; não declarar paridade | §7 |
| B22 | Integração/PR continua decisão do titular; **não** foi aberta PR nem feito merge | §9 |
| B29 | **BLOQUEADO**: caches legados externos (324.418.224 + 750.651.223 bytes) preservados; nenhuma escrita nova observada. Remoção exige autorização e confirmação de ausência de processos ativos | §8 |
| B04/B05/B06 | Aprovações visual/editorial/comercial e decisão Arial/Arimo continuam **PENDENTES** | §10 |

A HF-005.4 fecha B28, mas **não** fecha B21, B22, B29 nem as aprovações humanas. A CLI
direta sem guarda permanece um limite declarado, não uma cobertura universal.

## HF-005.5 — atualização de itens (29/11/2026)

| ID | Novo estado | Referência |
|---|---|---|
| B21 | **BLOQUEADO, com causa refinada**: workflow só `workflow_dispatch` e ausente de `origin/main`; WSL não instalado, sem Docker/Podman, Node 22/Python 3.12 ausentes. Nenhum run Windows/Ubuntu. O YAML foi inspecionado, não executado por parser/Actions; faltam `pull_request`, timeout e passo dedicado da guarda | [HF-005-5-RELATORIO-CI-PRONTIDAO.md](HF-005-5-RELATORIO-CI-PRONTIDAO.md) §3–§4 |
| B22 | **PROPOSTA PRONTA, SEM PR**: três PRs staged A/B/C (38+8+23 commits), base `main`, merge commit; alternativa cumulativa e rollback documentados. Abertura depende de autorização | [HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md) |
| B27 | **REVALIDADO**: guarda 5/5; Chrome do sistema com sandbox; wrapper 0.9.103; precedência de `HYPERFRAMES_BROWSER_PATH`. CLI direta continua fora da guarda; cobertura universal **BLOQUEADA** | §5 do relatório HF-005.5 |
| B28 | **CORRIGIDO e preservado**: Chrome completo 158.0.8127.89 com sandbox; nenhuma mudança nesta rodada | HF-005.4 §2–§4 |
| B29 | **BLOQUEADO**: 324.418.224 + 750.651.223 bytes; nenhuma escrita nova; remoção exige autorização e ausência de processos ativos | §8 do relatório HF-005.5 |
| B20 | **PENDENTE**: Arimo OFL 1.1, GSAP “No Charge” e HyperFrames Apache-2.0 verificados; licença por item do registry e parecer comercial continuam humanos; nenhuma nova dependência de runtime | §7 do relatório HF-005.5 |
| B04/B05/B06 | **PENDENTES**: aprovações visual/editorial/comercial e decisão Arial/Arimo | §9 da proposta de PR |

A HF-005.5 não fecha B21, B22, B29, B20 nem as aprovações humanas. Ela reduz a incerteza
sobre o workflow e prepara a decisão, mas **não declara integração concluída**.

## HF-005.9 — atualização de itens (30/11/2026)

| ID | Novo estado | Critério de aceite / referência |
|---|---|---|
| B21 | **CI VERDE nos SHAs finais**: #36 `fc6e707` 10/10, #37 `4255504` 6/6, #38 `950da95` 8/8 completed/success; push normal `5929b27..950da95`; integração segue pendente de aprovação humana | Todos os checks obrigatórios verdes por SHA; [relatório HF-005.9](HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) §D–§F |
| B22 | **PRs #36/#37/#38 ABERTAS E DRAFT**; #36 e #37 atualizadas, #38 reconciliada por merge normal `fa6413b`; sete provas legadas verdes nas bases #36/#37 e no HEAD mesclado da #38 | CI verde do SHA de fechamento; merge na main continua decisão humana |
| B30 (novo) | Regressões HF-005.9 **APROVADAS LOCALMENTE**: render 365/364/0/0/1 em 2948,205 s (2ª tentativa; 1ª interrompida por timeout); fast mesclada 494/493/0/0/1 | CI remoto dos SHAs finais continua critério distinto; JSON final com contagens, `failureNames` e exit 0 |
| B31 (novo) | H.264 sintético **BLOQUEADO** após duas falhas do Chromium | MP4 real + FFprobe + duração + frames + detector de preto; não aceitar teste FFmpeg legado como substituto |
| B32 (novo) | Auditoria estrita **REPROVADA** por oito `MIDIA_ORFA` preexistentes | Decisão do titular para preservar/transferir/vincular; não excluir automaticamente |
| B33 (novo) | Supply chain: permissões efetivas observadas (workflow padrão em leitura; `main` sem branch protection/rulesets); tags mutáveis, Playwright sem pin, locks Python/notices ausentes | Pin/checksum, inventário de licenças, proteção da `main` e permissões revisados em rodada autorizada |
| B34 (novo) | Responsividade do Studio **CORRIGIDA E TESTADA**: 9 páginas × 6 larguras, zero overflow | Manter medição e capturas; aceite estético humano continua pendente |
| B04/B05/B06/B20 | **PENDENTES HUMANOS** | Aprovações da versão exata, Arial/Arimo e licenças por item |

A HF-005.9 não fecha B21/B22/B30/B31/B32/B33 nem as aprovações humanas. Ela corrige causas
locais, preserva evidências e impede que um teste verde seja apresentado como integração.
