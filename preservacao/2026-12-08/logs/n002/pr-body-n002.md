## N-002 — Auditoria final de aceite (01–02/12/2026)

**Head final:** `577f63ab7cf7249ae35c531dec872d4c03aed101` · **Base:** `f07c1c9aceb3f9f453147dd854c47973b088ba50` · **Estado:** Draft preservado, sem merge.

### A. Escopo e método

Auditoria dos commits, diff, documentação, onboarding, portabilidade, CI/CD, licenças, mídias, pipeline e testes. Nenhuma publicação, API paga, alteração de credenciais/proteção ou modificação da main. Validação local em Windows build 26200; Linux somente pelos runners; macOS não executado.

### B. Estado Git/GitHub

Head original `78f04ce` com 8/8 checks verdes. Correções N-002 em `72c870c` e `577f63a`, ambas por push normal, sem force-push. Dif final: 18 commits, 28 arquivos, +2062/−74. PR #40 permanece Draft, open e mergeável. Nenhuma revisão humana; CodeRabbit informa que Drafts não são revisados. A main segue na proteção “opção C”, sem required checks.

### C. Código e arquitetura

O contrato `items`/`advisories` é aditivo; os cinco pré-requisitos continuam determinando `ready`. FFmpeg em worktree resolve pela raiz principal. A fábrica FFmpeg permanece legada e não deve ser apresentada como entrega VIDEO CLEAN. Nenhuma dependência ou funcionalidade nova.

### D. Documentação/onboarding

Documentação alinhada ao VIDEO CLEAN e ao diagnóstico real. Identidade distinguida: Marca Salão (plataforma/apresentação), Meu Salão (experiência/PWA), Studio Bella (demonstração). Pendências menores: anchors, contagem de pacote, ponteiro CP-08, portal com POST, fallback de adapter e linha em branco preexistente no EOF de `docs/guia-painel-video-studio.md`.

### E. Portabilidade

Python 3.15.2, Node 26.13.1 e FFmpeg 9.1 medidos. `ready: true`, cinco itens aprovados, cinco advisories, dois falsos (`nodeEngines`, `hyperframesRuntime`). `release_audit --strict` resolve archives pela raiz principal: clone limpo não comprova os MP4s.

### F. CI/CD e governança

Seis workflows, 21 referências `uses:` por tags mutáveis, nenhuma por SHA; nenhum `pull_request_target` ou secrets. Path filters deixam lacunas e `docs/**` pode disparar render caro. **Head `577f63a`: 8/8 checks `success`, todos concluídos**, incluindo quatro renders reais em Windows/Ubuntu.

### G. Testes e builds

- Head original: fast com 506 testes, 505 aprovados, 1 ignorado, 0 falhas/erros.
- Head `72c870c`: smoke 438 testes (437 aprovados, 1 ignorado) e fast 506 (505 aprovados, 1 ignorado), ambos `ok: true`.
- Focados: 17 aprovados; `node --check` passou.
- Regressão completa Astryx/Chromium após `577f63a`: exit 0, 390px sem overflow, zero exceções JavaScript.
- `workspace_doctor --check --json`: exit 1 pelo estado local (8 erros, 85 avisos, 84 archives ausentes, 8 órfãos); nada foi apagado.

### H. Pipeline e mídias

Oito mídias preservadas: dois MP4 zero áudio → `REINTEGRATE_INTO_MANIFEST`; seis PNG de revisão → `PRESERVE` e `ARCHIVE_AFTER_APPROVAL`. Nenhuma remoção autorizada. Exportação valida em staging, mas promove arquivo a arquivo; o conjunto não é transacional.

### I. Licenças

GSAP Standard License; Arimo OFL 1.1; FFmpeg GPLv3-or-later; `@hyperframes/producer 0.9.103` Apache-2.0 confirmada no tarball exato. Upstream `vtake-skills` ainda sem licença comprovada. Não há parecer jurídico nem declaração de direitos comerciais.

### J. Segurança

Nenhum padrão comum de segredo, binário, modo ou path suspeito no diff. Riscos residuais: tags mutáveis e ausência de required checks.

### K. Multimarca/prontidão

NS-001 v28 reprovada pelo termo “no-show”; v1/v2/v25 passam, todas com revisão humana pendente. Há dois objetos NS-001 distintos. Multitrack Hub mantém AAC/`anullsrc`/`allowAudioTrack: true` em quatro manifestos e não está VIDEO CLEAN. **P0 comercial:** `/conheca-a-agenda` 404, PR #74 do Salao02 Draft, UTM/`registration_completed` fora de produção.

### L. Correções N-002

- `72c870c`: advisories no resumo/backend; banner e detalhes no Studio; estilo de aviso; teste determinístico; onboarding/arquitetura VIDEO CLEAN; licença do producer confirmada. 7 arquivos, +85/−45.
- `577f63a`: `#readiness-details` limitado com `overflow-wrap: anywhere`, corrigindo o overflow de 390px encontrado pela CI. 1 arquivo, +1/−1. O teste não foi enfraquecido.

### M. Plano de homologação

**Marca Salão:** escolher objeto NS-001/master/hash; corrigir ou selecionar versão aprovada; executar gates de marca/motion/editorial/mídia; gerar no Video Studio/HyperFrames sem áudio; validar `ffprobe`; revisão visual humana; para conversão, integrar PR #74 em operação separada e validar landing/UTM/evento. Publicação continua fora desta missão.

**Multitrack Hub:** escolher peça não crítica; criar `frame.md`/VideoRequest; retirar áudio do fluxo; gerar prévia e aplicar gates; verificar zero áudio; comparar identidade/CTA/manifest com Marca Salão; não publicar nem alterar campanhas existentes.

### N. Recomendação

**APROVAR COM RESSALVAS**. CI final 8/8 aprovado e regressão local de navegador sem falhas. Não há P0 técnico de merge. A PR **não** autoriza declarar a primeira campanha real pronta: permanecem o P0 comercial, escolha da NS-001 e revisão humana. P1 residuais: release audit sem prova de mídia em clone limpo, Multitrack Hub não limpo, licenças/direitos comerciais pendentes e riscos de governança/supply chain.

Relatório integral A–N: `.workspace/logs/n002/RELATORIO-FINAL-N002.md` (evidência local, não versionada).
