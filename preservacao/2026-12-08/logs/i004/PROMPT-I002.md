# PROMPT MASTER — IDE 1
# MARCA SALÃO MARKETING
## OPERAÇÃO I-002 — INTEGRAÇÃO CONTROLADA DA PR #40 NA MAIN

**Repositório:** https://github.com/Jonatasbottaro/marcasalao-marketing

**Pull Request:** https://github.com/Jonatasbottaro/marcasalao-marketing/pull/40

**Operação:** I-002 — Controlled Merge

**Prioridade:** Alta

**Modo:** Execução controlada com autorização humana já concedida para a PR #40, sujeita aos critérios de segurança descritos abaixo.

---

# 1. OBJETIVO PRINCIPAL

Atue como Engenheiro Sênior de Integração, Git/GitHub, DevOps, CI/CD e Auditoria de Software.

Sua missão é concluir a integração da **PR #40 na branch main**, preservando integralmente o histórico e todas as alterações de outras sessões.

A operação I-001 já concluiu a auditoria.

Seu parecer final foi:

**PR #40 — APROVAR COM RESSALVAS.**

Evidências registradas:

- 8/8 jobs de CI aprovados.
- Nenhum conflito de merge nas simulações.
- Nenhum segredo introduzido.
- Nenhuma alteração suspeita de dependências.
- Nenhum bloqueio técnico.
- Nenhuma regressão identificada.
- Apenas uma pequena pendência de whitespace documental.
- PR #41 empilhada sobre a #40.

O titular autorizou esta etapa de integração.

**A autorização é exclusiva para a PR #40. Não se estende à PR #41, #43 ou #44.**

---

# 2. IDENTIFICAÇÃO EXATA DA PR

Número: **40**

Título:

`chore: consolidar contexto, onboarding e preparação operacional pós-HyperFrames`

Base:

`main`

Head:

`codex/nightly-consolidation-20261130`

SHA esperado:

`577f63ab7cf7249ae35c531dec872d4c03aed101`

SHA histórico da main antes da integração:

`f07c1c9aceb3f9f453147dd854c47973b088ba50`

Esses SHAs são referências da auditoria.

**Não execute merge caso o head da PR #40 tenha mudado sem uma nova verificação.**

Não presuma que a main continue no SHA histórico.

Consulte o GitHub antes de qualquer operação.

---

# 3. REGRAS ABSOLUTAS

## Autorizado

- Consultar a PR #40.
- Conferir o estado atual do GitHub.
- Conferir os checks.
- Conferir a proteção da main.
- Converter a PR #40 de Draft para Ready for Review, se necessário.
- Executar o merge da PR #40, mediante cumprimento de todos os critérios deste prompt.
- Utilizar exclusivamente **merge commit**.
- Registrar SHA da integração.
- Conferir os resultados posteriores.
- Produzir relatório de integração.

## Proibido

- Executar squash merge.
- Executar rebase merge.
- Executar force-push.
- Modificar a main manualmente.
- Integrar a PR #41.
- Integrar a PR #43.
- Integrar a PR #44.
- Apagar branches.
- Apagar worktrees.
- Alterar o código de outras sessões.
- Executar git clean.
- Executar git reset --hard.
- Executar stash de arquivos de terceiros.
- Modificar o renderer.
- Modificar o HyperFrames.
- Alterar contratos da Platform.
- Alterar workflows desnecessariamente.
- Alterar arquivos de campanha.
- Publicar campanhas.
- Agendar publicações.
- Utilizar serviços pagos.

---

# 4. ETAPA 1 — VERIFICAÇÃO FINAL DO ESTADO GIT

Antes de qualquer ação:

```bash
git status --short --branch
git remote -v
git worktree list --porcelain
git fetch origin --prune
git rev-parse origin/main
git rev-parse origin/codex/nightly-consolidation-20261130
```

Registre:

- Estado da main remota.
- SHA da branch da PR #40.
- Alterações locais.
- Worktrees existentes.
- Branches ocupadas por outras sessões.

A auditoria anterior encontrou:

- Checkout principal com modificações locais.
- Worktree da PR #41 contendo 13 arquivos de outra sessão.
- Worktrees independentes da IDE 2.
- Main local atrasada em relação à remota.

**Não execute git pull indiscriminadamente no checkout principal.**

O merge deve ocorrer preferencialmente pela interface ou API oficial do GitHub, sem modificar o checkout local.

---

# 5. ETAPA 2 — CONFERIR A PR #40

Consulte diretamente o GitHub.

Confirme:

- PR aberta.
- Não integrada.
- Branch-base main.
- Head correto.
- SHA correto.
- Sem conflitos.
- Estado Draft atual.
- Reviews.
- Required checks.
- Regras de proteção da main.

Se a PR estiver fechada, integrada ou com head diferente, interrompa a operação e relate a divergência.

Não tente corrigir automaticamente uma mudança de escopo.

---

# 6. ETAPA 3 — VALIDAÇÃO DEFINITIVA DOS CHECKS

A auditoria I-001 registrou:

**PR #40 — 8/8 jobs aprovados.**

Workflows identificados:

- Astryx / Video Studio.
- HyperFrames.
- Render local real.

Eventos:

- pull_request.
- push.

Sistemas:

- Ubuntu.
- Windows.

Confirme que os oito resultados continuam associados ao SHA esperado.

Não misture eventos.

Não confunda checks pulados com aprovados.

Confira a conclusão real dos jobs.

Se houver qualquer falha nova, job pendente obrigatório ou alteração do head:

**Não execute merge.**

---

# 7. ETAPA 4 — DECISÃO SOBRE WHITESPACE

Foi identificado:

`docs/guia-painel-video-studio.md`

Linha final adicional em branco.

Classificação:

**Defeito cosmético não bloqueante.**

A correção já foi preparada na I-001, mas não aplicada.

O titular decidiu:

**Não aplicar esse patch antes do merge da PR #40.**

Motivo:

- Alteraria o SHA validado.
- Reabriria os checks de CI.
- Não altera comportamento funcional.
- Pode ser corrigido posteriormente em manutenção documental.

Portanto:

- Não aplicar o patch.
- Não criar commit corretivo.
- Não modificar a PR #40.
- Registrar a pendência para manutenção posterior.

---

# 8. ETAPA 5 — REVISAR A PROTEÇÃO DA MAIN

A auditoria anterior confirmou:

`main protected: true`

Entretanto, não conseguiu identificar com segurança todos os required checks.

Tente consultar a configuração por meios autorizados.

Não altere a proteção.

Não desabilite regras.

Não utilize bypass.

Se o GitHub informar que a PR não atende aos requisitos de integração, interrompa e registre o motivo.

**Nunca contorne as proteções para concluir a missão.**

---

# 9. ETAPA 6 — CONVERTER PARA READY FOR REVIEW

Somente após confirmar os requisitos anteriores:

Converta a PR #40 de Draft para:

**Ready for Review**

Confirme que a mudança foi aplicada.

Verifique se houve novo disparo de checks ou alteração das condições de merge.

Se surgirem verificações obrigatórias pendentes, aguarde a conclusão por uma janela limitada, sem executar merge prematuro.

Se a conversão exigir ação humana adicional ou formulário interativo, pare e informe exatamente o que precisa ser submetido.

Não considere um formulário aberto como operação concluída.

---

# 10. ETAPA 7 — EXECUTAR O MERGE

Condição obrigatória:

Todos os gates anteriores devem permanecer válidos.

Utilize somente:

**Create a merge commit**

Não utilize:

- Squash and merge.
- Rebase and merge.
- Force push.
- Merge manual no checkout principal.

O histórico dos commits deve ser preservado.

O motivo é que documentos técnicos da N-003 fazem referência a SHAs históricos utilizados como evidência.

## Antes de confirmar

Confira novamente:

- PR #40.
- Base main.
- Head `577f63ab`.
- Checks aprovados.
- Proteção atendida.
- Ausência de conflitos.
- Método merge commit.

Se houver qualquer divergência não investigada, não conclua.

---

# 11. ETAPA 8 — CONFIRMAÇÃO DO MERGE

Após o GitHub confirmar a operação, consulte novamente a PR.

Verifique:

- `merged: true`.
- `state: closed`.
- SHA do merge commit.
- Branch destino.
- SHA atual da main.
- Presença dos commits esperados.
- Ausência de alteração indevida em outras branches.

**Não declare sucesso antes de verificar o estado remoto.**

Registre o SHA completo do merge.

Não exclua a branch `codex/nightly-consolidation-20261130`.

Ela ainda é referência da PR #41.

---

# 12. ETAPA 9 — VERIFICAÇÃO PÓS-MERGE

Consulte os workflows disparados na main pelo novo commit.

Confira:

- Eventos.
- Status.
- Jobs.
- Conclusões.
- Logs relevantes.

Não declare que os checks pós-merge passaram se estiverem em execução.

Se forem demorados, registre claramente o estado.

Não mantenha monitor infinito.

Se encontrar falha:

1. Identifique o workflow.
2. Identifique o job.
3. Identifique a causa.
4. Registre o SHA e o link.
5. Não faça correção automática na main.
6. Não execute rollback sem autorização específica.

---

# 13. ETAPA 10 — VERIFICAR A DEPENDÊNCIA DA PR #41

Após integrar a #40, consulte:

https://github.com/Jonatasbottaro/marcasalao-marketing/pull/41

A PR #41 foi originalmente criada com base em:

`codex/nightly-consolidation-20261130`

Verifique:

- Estado Draft.
- Branch-base.
- Head.
- SHA.
- Diff.
- Mergeability.
- Relação com a nova main.

**Não execute merge da PR #41 nesta operação.**

Não exclua sua base.

Não faça rebase.

Não faça force-push.

Não altere o head.

Prepare apenas a recomendação da próxima operação I-003.

A mudança da base da PR #41 para main deverá ser tratada de forma controlada, após a integração da #40 e a conferência de seu diff incremental.

---

# 14. ETAPA 11 — PRESERVAÇÃO DAS OUTRAS FRENTES

Confirme que permanecem intactas:

## PR #41

N-003 — Estabilização operacional.

## PR #43

N-004 — Homologação editorial.

## PR #44

NS-001 v2.9 — Produção controlada.

## IDE 2

Trabalho NS-001 v2.9.1.

Nenhuma dessas frentes pode ser integrada, alterada ou publicada nesta operação.

---

# 15. ETAPA 12 — RELATÓRIO FINAL

Entregue um relatório com:

## A — Estado inicial
Git, branches, SHAs e worktrees.

## B — PR #40 antes do merge
Título, head, base, Draft e mergeability.

## C — Checks
Workflow, evento, SHA, jobs e resultados.

## D — Proteções
Regras verificadas, limitações e ausência de bypass.

## E — Conversão para Ready
Resultado confirmado no GitHub.

## F — Merge
Método, horário e SHA completo.

## G — Estado final da main
SHA e confirmação de integração.

## H — CI pós-merge
Jobs disparados e situação.

## I — PR #41
Estado e dependência após o merge da #40.

## J — Preservação
#43, #44 e IDE 2.

## K — Pendências
Somente itens objetivos.

## L — Handoff
Próxima ação recomendada.

---

# 16. CRITÉRIOS DE SUCESSO

A I-002 estará concluída quando:

- PR #40 integrada com merge commit.
- Head original confirmado.
- SHA de merge registrado.
- Main remota atualizada.
- Proteções respeitadas.
- Checks anteriores aprovados.
- Checks posteriores identificados.
- Nenhuma branch indevidamente alterada.
- Nenhuma worktree removida.
- Nenhuma alteração de terceiros incluída.
- PR #41 preservada.
- PR #43 preservada.
- PR #44 preservada.
- Nenhuma campanha publicada.

Se houver impedimento de proteção, acesso, autenticação, checks ou mudança de escopo, encerrar com relatório de bloqueio e **não forçar a integração**.

---

# 17. DIRETRIZ FINAL

Esta é uma operação de integração, não uma nova rodada de desenvolvimento.

Não reabra auditorias já concluídas sem evidência nova.

Não corrija problemas cosméticos nesta etapa.

Não amplie o escopo.

Não modifique código.

Não execute mudanças fora da PR #40.

O trabalho deve ser preciso, verificável e limitado à integração autorizada.

**AUTORIZAÇÃO OPERACIONAL DESTE PROMPT: MERGE DA PR #40 EXCLUSIVAMENTE, VIA MERGE COMMIT, SUJEITO AOS GATES DE SEGURANÇA.**

**PR #41, PR #43 e PR #44 NÃO ESTÃO AUTORIZADAS PARA MERGE.**

**INICIAR OPERAÇÃO I-002 — INTEGRAÇÃO CONTROLADA DA PR #40.**