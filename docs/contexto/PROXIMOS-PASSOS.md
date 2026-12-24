# Próximos passos

**Base verificada (AUD-02.1 a AUD-02.4B-R1, 23/12/2026):** `main` e `origin/main`
@ `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da **PR #82**; inclui PR #83, PR #80 e
PR #79). O ciclo documental AUD-01 está encerrado e as auditorias AUD-02.1 a AUD-02.4B-R1
foram concluídas; conferir sempre a ponta real no Git.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente após AUD-02.4C (24/12/2026)

1. **Aprovação da proposta arquitetural (D38/D41):** revisar
   [AUD-02-4C-ARQUITETURA.md](../engenharia-contexto/AUD-02-4C-ARQUITETURA.md),
   [DECISOES-CONTEXTO.md](../engenharia-contexto/DECISOES-CONTEXTO.md) e
   [CTX-ADR-001-ENGENHARIA-CONTEXTO.md](../decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md).
   Nenhuma adoção definitiva sem deliberação expressa do titular.
2. **Via GitHub autenticada (G06):** regularizar uma via por estação para criar as duas PRs Draft
   (documental e experimental) e consultar logs de CI autenticados; sem extrair ou versionar
   credenciais. Enquanto bloqueado, usar os arquivos locais em
   `.workspace/logs/aud024c-architecture/pr-*.md`.
3. **Decisões consolidadas (17 itens ativos):** G01–G11 e G13–G18 da matriz D1–D41; em particular
   PR #1, AI Memory, identidade canônica, EGM/Antigravity, skills fora do lock, trusts, FTS5 sob
   demanda, Serena opcional e `failureDetails`.
4. **Integração controlada (somente após aprovação):** planejar em missão própria a incorporação
   da documentação e dos módulos experimentais à `main`, com validação e CI; **não** executar
   merge/squash/rebase/force-push nesta missão.
5. **Não iniciar:** AUD-02.5, AUD-02.6, AUD-03, missões audiovisuais, instalações globais ou
   alterações de produção/presets/HTMLs/credenciais. Itens anteriores preservados abaixo como
   registro vigente remanescente.

## Fila vigente após AUD-02.4B-R1 (23/12/2026)

1. **Revisão das entregas AUD-02.1 a AUD-02.4B-R1:** conferir os relatórios
   `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`,
   `AUD-02-2-MEMORIA-E-EGM.md`, `AUD-02-3-MCPS-SKILLS-E-AGENTES.md`,
   `AUD-02-3R-REVISAO-E-INTEGRIDADE.md` e `AUD-02-4A-PESQUISA-TECNOLOGICA.md` e o estado da branch
   `docs/aud-02-1-context-inventory` no Git. Decidir D1–D11 (AUD-02.2), D12–D19 (AUD-02.3),
   D20–D26 (AUD-02.3R) e D27–D34 (AUD-02.4A) e D35–D38 (AUD-02.4B) e D39–D41 (AUD-02.4B-R1). Não fazer merge automático nem push na `main`.
2. **PR Draft bloqueada:** não há cliente GitHub autenticado nesta estação (`gh` e tokens
   ausentes; nenhum conector/MCP GitHub; interface web não autenticada). O diagnóstico e as
   alternativas estão na seção 10 do relatório da AUD-02.3R; a criação manual está descrita na
   seção 18. Regularizar uma via autenticada é decisão do titular.
3. **Integridade das skills (AUD-02.3R):** `skills-lock.json` íntegro (9/9 conferem com o
   algoritmo oficial do gerador). Não regenerar sem necessidade; se atualizar, somente por
   `npx skills add heygen-com/hyperframes --all` com rede e autorização, revisando o diff.
4. **EGM no Antigravity:** plugin instalado divergente do bundle versionado (92 arquivos/
   601.140 B contra 87/374.753 B; 7 skills, sem `egm-lite`) e `unmatched`. Decidir se mantém,
   ignora ou remove; não atualizar nem reinstalar sem decisão.
5. **AUD-02.4B e AUD-02.4B-R1 concluídas:** o piloto está em
   `docs/engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md` e a correção do CI em
   `AUD-02-4B-R1-CORRECAO-CI.md`. A AUD-02.4C é apenas proposta e só começa com pedido
   explícito do titular.
6. **AI Memory e PR #1:** manter o cenário E com operação padrão A (não instalar agora, não
   mesclar a PR #1). Se o titular autorizar piloto local, exigir uma estação/um harness,
   versão fixada, `data_dir` em `<RAIZ>/.workspace/`, embeddings `none` ou locais, sem LLM
   externo, sem captura automática, `--plan` antes de `--apply`, backup/restauração e
   isolamento por marca/projeto.
7. **EGM (bundle versionado):** manter `.agents/plugins/egm/` (0.1.1, 87 arquivos, 8 skills)
   íntegro e verificado offline; não atualizar para v0.2.0, não instalar adapter OpenCode sem
   decisão; scratchpad em `<RAIZ>/.workspace/`.
8. **Decisões do titular pendentes:** D1–D11 (item 14 da AUD-02.2), D12–D19 (seção 21.2 da
   AUD-02.3), D20–D26 (seção 16 da AUD-02.3R) e D27–D34 (seção 24 da AUD-02.4A) e D35–D38 (seção 25 da AUD-02.4B) e D39–D41 (seção 19 da AUD-02.4B-R1).
9. **MASTER 04 — `PARCIAL_LOCAL`:** preservar os 13 HTML do checkout principal e 11 do
   worktree `hf06f5`, os 17 scripts de `.workspace/tmp/hf-master-04/` e o diagnóstico; só com
   autorização explícita. Backup AUD-01 em `.workspace/archives/aud-01/20261222-0902/`
   (local, manifesto `A5C70009…AECECB`).
10. **MASTER 04-R — `VERIFICACAO_PARCIAL`:** três scripts em `.workspace/tmp/hf-master-04r/`;
    sem homologação. Ausência de F2/G2/H e defeitos audiovisuais de F/G seguem pendentes.
11. **Investigação HyperFrames futura:** não iniciada; sem relatório dedicado da HF-FIRST-06F.
    Escopo e decisão dependem do titular.
12. **Consolidação documental remanescente (P-09) e decisões do titular (P-10):** R42 (5),
    TEMPORAL-02, BACKLOG criativo, README criativo e plano de finalização seguem com avisos;
    D1–D3 do checklist, aderência funcional dos presets, aprovação de campanhas e teste em
    dispositivo físico continuam humanos e abertos. Nada disso autoriza produção, publicação
    ou agendamento.
13. **Itens humanos preservados:** avaliação das candidatas do lab (A–G) sem campanha
    iniciada; B06.2/B24.3/B30.4 (NOT RUN) e B06.3 (FAIL histórico) permanecem registros
    datados. Para qualquer entrega documental futura, validar com
    `python -B tools/validate_docs.py`,
    `python -B -m unittest tools.tests.test_validate_docs`,
    `python -B -m unittest tools.tests.test_run_tests` e `git diff --check`.