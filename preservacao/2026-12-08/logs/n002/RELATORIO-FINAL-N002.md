# N-002 — Relatório final de auditoria de aceite da PR #40

Data: 01/12/2026. Repositório: `Jonatasbottaro/marcasalao-marketing`. Base remota: `main` @ `f07c1c9aceb3f9f453147dd854c47973b088ba50`. Head final auditado: `577f63ab7cf7249ae35c531dec872d4c03aed101`.

## A. Escopo, método e limites

Auditoria de aceite, não desenvolvimento de produto. Foram examinados os 16 commits originais, o diff, a documentação de continuidade, onboarding, portabilidade, workflows, licenças, mídias, pipeline, testes e estado real da PR. A operação não mesclou, não alterou a main, não publicou campanha, não chamou API paga, não alterou credenciais/proteção e preservou a PR como Draft.

A validação funcional foi feita na estação Windows build 26200. Linux foi observado somente pelos runners do GitHub; macOS não foi executado. A banda render não foi executada localmente. A verificação visual inicial do Studio usou a árvore de acessibilidade e o endpoint real; o clique não pôde ser exercitado naquele momento porque o viewport nativo do navegador não estava disponível. Depois da correção CSS, a regressão completa de navegador exercitou os fluxos e cliques em Chromium headless.

## B. Estado Git e GitHub

- Head original: `78f04cece712959b98bb10844b68d707c007c4f6`, 8/8 check-runs `success` consultados na API.
- Commit corretivo N-002: `72c870cab594ebbee80e232e1bd0639c6233b8be`, enviado por push normal, sem force-push.
- Segunda correção N-002: `577f63ab7cf7249ae35c531dec872d4c03aed101`, contém o overflow dos advisories em 390px; push normal, sem force-push.
- PR #40 permanece `draft: true`, `state: open`; `mergeable: true` após o push.
- Nenhuma revisão humana foi identificada. O comentário automatizado do CodeRabbit informa que PRs Draft não são revisados.
- A proteção da main bloqueia force-push/exclusão e aplica-se a administradores, mas não possui required status checks nem revisões obrigatórias. Essa é a decisão vigente “opção C”, não uma regressão desta PR.
- A branch da PR foi trabalhada na worktree existente `.workspace/worktrees/n001`, sem trocar a branch do checkout principal. Ao final, o checkout principal estava limpo em `main` local `7f1c7ff`, enquanto `origin/main` permanece `f07c1c9a`; essa divergência local não foi criada nem alterada por esta tarefa.

## C. Código, arquitetura e escopo

O diff original continha 25 arquivos, +2002/−54, sendo somente 5 de código/testes. Os dois commits N-002 totalizam 18 commits sobre a base e 28 arquivos no diff da PR (+2062/−74). Não houve nova dependência, framework, funcionalidade de produto ou refatoração extensa.

O contrato `items`/`advisories` é aditivo: os cinco pré-requisitos continuam determinando `ready`. A resolução de FFmpeg em worktree usa a raiz principal, sem junction. A banda rápida permanece compatível com o contrato 28/32/24, união 56.

A fábrica FFmpeg é legada e ainda gera/queima SRT; não deve ser apresentada como entrega VIDEO CLEAN. O caminho principal de entrega limpa é Video Studio/HyperFrames, com validação de zero faixas de áudio.

## D. Documentação, onboarding e identidade

A documentação foi reconciliada com a política VIDEO CLEAN e com o comportamento real do diagnóstico. A identidade está distinguida: Marca Salão é a plataforma/apresentação comercial; Meu Salão é a experiência do cliente/PWA; Studio Bella é demonstração.

Pendências documentais não bloqueadoras: três anchors divergentes, contagem de pacote local (29 arquivos, não 34), caminho de evidência CP-08, portal descrito como somente leitura embora exista POST de aprovação, e fallback silencioso de adapter ausente do backlog. `git diff --check` integral aponta uma linha em branco preexistente no EOF de `docs/guia-painel-video-studio.md:172`; excluindo esse arquivo, o diff final passou.

## E. Portabilidade e ambiente

- Python medido: 3.15.2; Node medido: 26.13.1; FFmpeg/FFprobe resolvidos da raiz principal (FFmpeg 9.1).
- `check_readiness`: `ready: true`, cinco itens bloqueantes aprovados, cinco advisories, dois falsos (`nodeEngines` e `hyperframesRuntime`).
- O runtime Node fora do intervalo declarado permanece como aviso, não bloqueio.
- O caminho de exportação/integridade de archives depende da raiz principal. Em clone limpo, a ausência de `.workspace/archives/` faz o auditor não inspecionar os MP4s: CI verde não comprova mídia local.
- Nenhum caminho absoluto de máquina foi encontrado no código adicionado.

## F. CI/CD e governança

Seis workflows inspecionados: 21 referências `uses:` por tags mutáveis, nenhuma fixada por SHA; nenhum uso de `pull_request_target` ou secrets nesses workflows. Não há checksum de actions/upstream. Path filters deixam lacunas e `docs/**` pode disparar render caro.

O head final `577f63a` teve **8/8 check-runs `success`**, todos concluídos: frontend e HyperFrames em Windows/Ubuntu, mais quatro renders reais (dois por sistema, devido aos eventos `push` e `pull_request`). Consulta direta à API antes da atualização da PR. Nenhum check pendente, falho ou cancelado nesse SHA.

No head anterior `72c870c`, quatro checks de frontend falharam em Linux e Windows na regressão de navegador: `Overflow em 390px: {'docOverflow': True, 'dlgOverflow': False}`. A notificação de término do monitor local não foi aceita como prova: a consulta direta à API contradisse seu resumo, e o monitor foi encerrado. Toda decisão de CI usa a resposta direta da API. Logs dos dois jobs estão preservados em `.workspace/logs/n002/`.

## G. Testes, builds e verificações locais

- Suíte rápida original: 506 testes, 505 passaram, 1 ignorado, 0 falhas/erros, 322,087 s, 32 módulos, `ok: true`, `archivesGuard.ok: true`.
- Reexecução completa no head corretivo: smoke com 438 testes, 437 passaram, 1 ignorado, 0 falhas/erros, 90,465 s; fast com 506 testes, 505 passaram, 1 ignorado, 0 falhas/erros, 323,196 s. Ambos `ok: true`.
- Testes focados após a correção: 17 passaram em 4,825 s.
- `node --check tools/studio/app.js`: passou.
- Endpoint real do Studio: `ready: true` e resumo contendo os avisos de Node/runtime.
- Árvore de acessibilidade: “Ambiente pronto com avisos !”, detalhes dos cinco itens e dois advisories com `AVISO`/instruções.
- Clique não validado isoladamente por indisponibilidade do viewport nativo; não houve contorno por script.
- Regressão completa de navegador Astryx após a segunda correção: exit 0, todas as etapas concluídas, 390px sem overflow e 0 exceções JavaScript. Foram usados o venv e o Chromium já existentes em `.workspace/tools/`; nenhum navegador foi baixado.
- `workspace_doctor --check --json`: exit 1 esperado pelo estado da estação (8 erros, 85 avisos, 84 archives ausentes, 8 órfãos, worktree não registrada). Nenhuma mídia foi apagada para obter verde.

## H. Pipeline, entregas e mídias órfãs

A classificação das oito mídias foi preservada: hashes já declarados nos manifestos locais Op-23/Op-24. Dois MP4 de 1080×1920, 30 fps, 20 s e 19 s, zero áudio: `REINTEGRATE_INTO_MANIFEST`. Seis PNG de revisão: `PRESERVE` agora e `ARCHIVE_AFTER_APPROVAL` após aprovação. Nenhum `REMOVE_AFTER_APPROVAL` foi autorizado.

A entrega transacional gera e valida em staging, mas promove arquivo a arquivo; o conjunto não é transacional. A documentação foi corrigida para não afirmar rollback atômico do conjunto.

## I. Licenças e supply chain

- GSAP: Standard License; Arimo: OFL 1.1; FFmpeg: GPLv3-or-later.
- `@hyperframes/producer 0.9.103`: Apache-2.0 confirmada no `package/LICENSE` do tarball exato, inspecionado em memória.
- Upstream `vtake-skills`: licença ainda não comprovada.
- Não existe parecer jurídico nem evidência de direitos comerciais de GSAP/FFmpeg. O inventário não declara direitos que não comprovou.

## J. Segurança e integridade

Nenhum padrão comum de segredo foi encontrado nas adições. Nenhum binário, modo de arquivo ou path suspeito foi identificado no diff. O risco residual é supply chain por tags mutáveis e a ausência de required checks, ambos registrados, não explorados nem contornados.

## K. Multimarca e prontidão comercial

- Marca Salão: a NS-001 v28 falha no gate de marca pelo termo proibido “no-show”; v1, v2 e v25 passam, todas com `humanReviewRequired: true`.
- Existem dois objetos NS-001 distintos: campanha da fábrica (6 cenas/30 s) e revisão Studio Bella (7 cenas/47 s). A escolha publicável exige identificação inequívoca e SHA do master.
- Multitrack Hub: quatro manifestos ainda declaram faixa AAC silenciosa, `anullsrc` e `allowAudioTrack: true`; não está VIDEO CLEAN. Não possui `frame.md` nem VideoRequest local.
- P0 comercial para homologação com tráfego: `/conheca-a-agenda` responde 404; PR #74 do Salao02 está Draft; persistência de UTM e `registration_completed` não está em produção. O merge dessa PR não corrige esses fatos.

## L. Correções realizadas

Commit `72c870c` — `fix(n002): expõe avisos de ambiente e alinha onboarding VIDEO CLEAN`:

1. `tools/video_studio.py`: inclui advisories reprovados no resumo quando o ambiente está pronto.
2. `tools/studio/app.js`: mostra estado “pronto com avisos” e mantém detalhes/instruções dos advisories.
3. `tools/studio/style.css`: estilo visual do estado de aviso.
4. `tools/tests/test_studio_readiness.py`: prova determinística de que advisory falso não altera `ready`, mas aparece no resumo.
5. `docs/guia-novo-nicho.md`: exemplo de guardrails alinhado ao VIDEO CLEAN; fábrica identificada como legada.
6. `docs/arquitetura-fabrica.md`: escopo legado, SRT, promoção não transacional e semântica de `--strict` corrigidos.
7. `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md`: licença do producer confirmada no tarball exato.

Commit `577f63a` — `fix(n002): contém advisories em telas estreitas`: `tools/studio/style.css` passa a limitar `#readiness-details` e quebrar caminhos longos com `overflow-wrap: anywhere`. O teste de 390px não foi alterado. A regressão completa de navegador passou localmente antes do push.

Não foram feitas correções P2/P3 para evitar ampliação de escopo.

## M. Plano de homologação

### Marca Salão — primeira campanha real

1. Decidir qual objeto NS-001 e qual master/hash será homologado; registrar aprovação humana e versão.
2. Corrigir o termo reprovado pelo gate de marca ou escolher versão já aprovada; reexecutar `brand-visual-compliance`, motion, editorial e validação de mídia.
3. Gerar no Video Studio/HyperFrames, sem áudio; entregar MP4, SRT quando aplicável e narração TXT separada; confirmar com `ffprobe` zero faixas de áudio, geometria, fps e duração.
4. Revisar visualmente a peça final e registrar manifestos/hashes. Não usar o render legado como entrega limpa.
5. Para campanha de conversão, revisar e integrar PR #74 do Salao02 em operação separada, reler CI do SHA corrente e validar `/conheca-a-agenda`, UTMs e `registration_completed` em ambiente controlado. O push na main daquele repositório aciona deploy de regras Firebase.
6. Homologar em rascunho/prévia, sem publicação. Somente após aceite humano autorizar publicação em canal específico.

### Multitrack Hub — validação representativa

1. Escolher uma peça não crítica e registrar explicitamente o estado Multitrack Hub.
2. Criar/ajustar `frame.md` e VideoRequest local; remover `allowAudioTrack`, `anullsrc` e AAC do fluxo de homologação VIDEO CLEAN.
3. Gerar prévia, aplicar gates de marca/motion/editorial, verificar zero áudio e revisar o manifest.
4. Comparar o resultado com uma peça Marca Salão para detectar vazamento de tenant, preset, identidade ou CTA.
5. Não publicar nem alterar campanhas existentes; registrar divergências para correção futura.

### Critérios objetivos de saída

- CI real da head candidata concluído e aprovado.
- Escolha da NS-001/master registrada.
- Gates de marca, motion, editorial e mídia aprovados.
- `ffprobe` sem áudio e metadados conformes.
- Revisão visual humana concluída.
- Para conversão: landing, UTMs e evento persistido em produção após operação autorizada.
- Registro de aprovação separado da publicação; publicação continua fora desta missão.

## N. Recomendação e pendências

**Recomendação: APROVAR COM RESSALVAS**. Os 8 checks do head final `577f63a` terminaram aprovados e a regressão local de navegador passou. A PR é tecnicamente integrável e não contém bloqueador P0 de merge. Ela **não** autoriza declarar a plataforma pronta para a primeira campanha real: o P0 comercial da landing/medição, a seleção da NS-001 e a revisão humana permanecem pendentes. A PR permanece Draft; nenhum merge foi executado.

Pendências P1 que impedem uma homologação irrestrita:

- `release_audit --strict` não prova mídia em clone limpo porque resolve archives pela raiz principal.
- Multitrack Hub não está VIDEO CLEAN.
- NS-001 v28 reprovada; versões aprovadas ainda exigem revisão humana.
- Landing/UTM/evento de conversão fora de produção.
- Licença do upstream `vtake-skills` e direitos comerciais de GSAP/FFmpeg sem evidência decisória.
- Ausência de required checks e ações por tag mutável são riscos residuais de governança/supply chain.

P2/P3 permanecem registrados para operação futura. Nenhum teste foi enfraquecido, nenhum histórico foi reescrito e nenhum merge foi executado.
