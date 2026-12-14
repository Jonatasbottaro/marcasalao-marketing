# R4 — Fase G: exercício do fluxo real do Video Studio

- **Data:** 05/12/2026, 22:00–23:40 (horário local da estação).
- **Executor:** agente R4 ("IDE 1"), dentro da worktree `.workspace/worktrees/r4`.
- **Base:** runbook [RUNBOOK-HYPERFRAMES-WINDOWS.md](../../docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md) (versão I-016F).
- **Objetivo:** exercitar o fluxo operacional real (não apenas chamadas diretas de função) e classificar cada etapa quanto à operabilidade.

## 1. Tabela de classificação das 12 etapas (entrega central da R4)

| # | Etapa | Classificação | Evidência |
| --- | --- | --- | --- |
| 1 | Abrir o Studio | Operável pelo Studio (servidor iniciado por comando técnico) | `python tools/video_studio.py --port 8795 --root .`; painel em `http://127.0.0.1:8795/`; processo com SessionId=1 (sessão Console Ativa, `quser`) |
| 2 | Criar trabalho | Operável com auxílio | Botão "Criar" da UI cria trabalho básico; a semeadura do VideoRequest versionado é **API-only** (`POST /api/works/create` com `videoRequestPath`; a UI não expõe esse campo) |
| 3 | Tenant marca-salao | Operável pelo Studio | `work.json` com `tenantId: marca-salao`; cabeçalho "Conta"/selo do motor reflete o trabalho aberto |
| 4 | Formato/perfil de exportação | Operável pelo Studio | Seletor de perfil com `instagram-reels-video` (9:16, 30 fps); `captionsMode: clean` marcado no trabalho |
| 5 | Carregar materiais | Operável pelo Studio | Import por chunks (`/api/works/media/import-video/*`); 5 MP4s reais na pasta `media/` do trabalho, bytes idênticos às fontes |
| 6 | Roteiro/composição | Operável com auxílio | 5 cenas vinculadas às mídias no editor de cenas da UI; composição nativa gerada pelo adaptador HyperFrames; rascunho salvo em `drafts/video.request.json` |
| 7 | Visualizar cenas | Operável pelo Studio | Prévia por cena no painel (navigate + evaluate no browser conectado) |
| 8 | Validações (gates) | Operável pelo Studio, com ressalva | Export roda lint/check antes do render; **ressesalva:** cache de check pode mascarar falha de browser (ver §3); gate de marca via CLI versionado (validate-brand.py) exit 0 |
| 9 | Produzir vídeo | **Bloqueada no contexto do agente** | Chrome 158 aborta na inicialização (`2147483651` = STATUS_BREAKPOINT) em toda tentativa após 23:05; 10 hipóteses testadas e refutadas (§2); procedimento mínimo para o titular no §4 |
| 10 | Acompanhar a fila | Operável pelo Studio | Fila da UI + `GET /api/export/status?job=` verificados em 3 jobs reais (`50d6a2d9b61c`, `9fd3942ffd26`, `96783c4411ee`) |
| 11 | Abrir resultado | Bloqueada por dependência da etapa 9 | Sem MP4 composto; aba "Revisão & Entrega" operável (comprovada no trabalho demo-marca-salao na D2) |
| 12 | Preparar pacote | Operável com auxílio | Fase K do agente monta o pacote de avaliação; API `works/package` existe para revisão humana no painel |

## 2. Bloqueio da etapa 9 — investigação e conclusão

Sintoma: `HF_CHECK_FAILED` (adaptador exit 4) com `runtime.findings[0]`:
`Protocol error (Target.setDiscoverTargets): Target closed` +
`Chrome exited with code 2147483651 when launched on its own` (0x80000003 = STATUS_BREAKPOINT,
aborto antes de criar o perfil). Todos os demais sub-checks (lint/layout/motion/contrast/craft/audio) ok.

Cronologia (uma tentativa por hipótese, evidência preservada em `.workspace/tmp/r4/`):

| Hipótese | Teste | Resultado |
| --- | --- | --- |
| H1 Chrome da estação quebrado | Chrome em primeiro plano e em segundo plano, manual | Abre normalmente → refutada como causa |
| H2 composição corrompida | Diretórios de check byte-idênticos entre falha e "pass" | Refutada |
| H3 MAX_PATH | Contagem de caracteres dos perfis 152 vs 154 | Refutada |
| H4 colisão de porta 9333 fixa | `netstat` + leitura do engine: o motor usa `--remote-debugging-port=0` (porta aleatória) e perfil temporário novo a cada check | Refutada (o 9333 é de um Chrome órfão alheio, ver §5) |
| H5 perfil CDP compartilhado trancado | Engine cria perfil novo por execução (`mkdtempSync`) | Refutada |
| H6 servidor fora da sessão interativa | `SessionId=1` no processo do servidor; `quser` Console/Ativo | Refutada (runbook §3 satisfeito) |
| H7 pressão de processos Chrome | Contagem: 3 browsers top-level; probes meus encerrados | Refutada |
| H8 interferência do Chrome do chrome-devtools MCP | MCP Chrome surgiu 23:05:30 (coincide com 1ª falha); fechado e novo export | Falhou igual → correlação era coincidência |
| H9 diferença caminho CLI vs servidor Studio | Mesmo comando CLI de 22:41 re-executado 23:09/23:11/23:12/23:3x | Falha nos dois caminhos → não é o caminho de invocação |
| H10 flap temporal recuperável | Check CLI às 23:3x | Falha persistente → quebra estável desde ~23:05 |

Contexto que ainda passa: check completo com browser **passou** às 22:41
(relatório `…hf001/r4-agenda-por-profissional-001/instagram-reels-video/.hyperframes/artifacts/checks/00c87e99-152c-4937-9c4f-48e7dcc897a3.json`,
`ok:true`, `browserSkipped:false`) e a D2 renderizou pela manhã. A quebra é
intermitente/temporal na estação, mecanismo não comprovado — em linha com a
limitação §8.1 do runbook.

**Conclusão:** paradas as tentativas (regra "uma tentativa por hipótese"). A etapa 9
fica **bloqueada para o executor do agente nesta estação/janela**; o caminho validado
(sessão interativa do titular) permanece disponível e é documentado no §4.

## 3. Achados operacionais novos

1. **Cache de check pode mascarar falha de browser.** `.hyperframes/cache/check.json`
   (chaves `key`/`at`/`report`) serve um "pass" antigo (22:41) mesmo com o browser
   quebrado (23:09). Um "pass" instantâneo sem `browserSkipped:false` atual deve ser
   tratado com desconfiança; conferir `at` do cache contra a tentativa atual.
2. **Chrome órfão de sessão anterior.** PID 21196, criado 04:04:42, pai morto,
   `--remote-debugging-port=9333 --user-data-dir=<checkout-principal>/.workspace/tmp/d1-render/cdp-profile`
   — sobrou da sessão D1 de missão anterior e segue vivo. **Não foi alterado** (processo
   de outra sessão); registrado como risco de estação (porta fixa ocupada por processo
   sem dono).
3. **Semeadura de trabalho via VideoRequest é API-only.** `create_work` aceita
   `videoRequestPath`; a UI envia apenas `{id,name,project,template,renderer}`. Para o
   titular produzir a partir de um pedido versionado, é preciso a API (comando no §4)
   ou criar o trabalho pela UI e vincular as mídias manualmente.
4. **`captionsMode` precisa ser definido explicitamente como `clean`** na criação/edição;
   o default da API é `burned`. Checkbox "Vídeo limpo" da UI cobre isso.

## 4. Procedimento mínimo para o titular (render de 1 clique)

Pré-requisitos já satisfeitos nesta estação: platform build, runtime HyperFrames,
FFmpeg portátil, bash portátil (`--check --json` → `ready:true`).

```bash
# 1. Na sessão de desktop interativa, a partir do checkout que contém a worktree r4:
cd <RAIZ>/.workspace/worktrees/r4
export BASH="<RAIZ>/.workspace/tools/gitbash/bin/bash.exe"
python tools/video_studio.py --port 8795 --root .

# 2. Abrir http://127.0.0.1:8795/ → aba Trabalhos → "Reabrir" o trabalho
#    r4-agenda-por-profissional (estado salvo: 5 cenas, mídias, perfil, modo limpo).
# 3. Conferir: motor hyperframes, perfil instagram-reels-video, "Vídeo limpo" marcado.
# 4. Clicar em Exportar (ou enfileirar pela Fila com pré-voo ready:true).
# 5. Acompanhar até completed e validar a entrega conforme runbook §6.
```

Alternativa por API (mesma sessão interativa): `POST /api/export` com
`{"request": <draft carregado>, "outputDir": ".workspace/studio/works/r4-agenda-por-profissional/deliveries/hyperframes", "profile": "instagram-reels-video", "workId": "r4-agenda-por-profissional", "captionsMode": "clean"}` —
o corpo precisa do `request` completo; `workId` sozinho retorna "caminho vazio".

Se o Chrome abortar de novo mesmo na sessão interativa: seguir §7 do runbook
(preservar relatórios de check e dumps Crashpad; uma tentativa por hipótese).

## 5. Estado deixado

- Trabalho `r4-agenda-por-profissional` **salvo e reabrível** (comprovado por "Reabrir"
  na UI): `.workspace/studio/works/r4-agenda-por-profissional/` — fica em `.workspace/`
  (não sincroniza por Git; vale só nesta estação).
- Servidor Studio ainda rodando (porta 8795) para o titular assumir; encerrar com o
  processo Python se a estação for desligada.
- Nenhum arquivo do projeto criado fora de `<RAIZ>`; probes e evidências em
  `.workspace/tmp/r4/` (temporários, removíveis ao fim da missão).
- Processos encerrados pelo agente: apenas os probes Chrome criados pelo próprio
  agente (`cdp-probe`, 23:11) e o browser do conector chrome-devtools. O Chrome órfão
  21196 (outra sessão) foi preservado intacto.

## 6. Registro da tentativa de 06/12/2026 — **o motor HyperFrames passou** (1 tentativa, autorizada)

O titular autorizou exatamente uma tentativa pelo caminho do botão "Exportar" para testar
se o Chrome da estação voltou. Executada **uma** vez, sem retry. **Resultado: sucesso.**
O bloqueio da §2 não se reproduziu.

| Evidência | Valor |
| --- | --- |
| `jobId` | `0fffa766412e` |
| Chamada | `POST /api/export` com o mesmo corpo que o botão dispara (`request` = draft do work, `outputDir` = `…/deliveries/hyperframes`, `profile` = `instagram-reels-video`, `kind` = `video`, `workId` = `r4-agenda-por-profissional`, `captionsMode` = `clean`) |
| `startedAt` → `finishedAt` | 2026-12-06T10:00:06Z → 10:01:49Z (**103 s**) |
| `status` / `returncode` | `completed` / `0` |
| `renderer` | `{"adapter": "hyperframes", "version": "0.9.103"}` |
| `inspection` | 1 vídeo / **0 áudio**, h264, 1080×1920, 30 fps, yuv420p, 25,0 s |
| Arquivo | `…/deliveries/hyperframes/instagram-reels-video/execution-v1-db8a853c…-primary-output.mp4` — 1.549.129 B, SHA-256 `0c1518fd347c43b3669cdf04d42ef684ee84341db86f268b0bb2547eeefab60d` |
| Estado persistido | `.workspace/studio/export-status/21113ce31a102ea9.json` (substituiu o `failed` de 05/12 do mesmo destino) |
| ffprobe próprio | `nb_frames=750`, `avg_frame_rate=30/1`, `duration=25.000000`, `profile=Constrained Baseline`, 0 fluxos de áudio |

**Salvaguarda contra falso positivo.** O achado da §3 advertia que
`.hyperframes/cache/check.json` pode dar "pass" emprestado de cache antigo. Ele **não
existia nem antes nem depois** da tentativa (estat + hash conferidos pela sessão), logo
não houve cache de verificação envolvido: os 103 s são tempo real de render.

**Leitura honesta.**

1. A causa-raiz do abort de 05/12 (`Target.setDiscoverTargets` / `0x80000003`) **continua
   não estabelecida**. As 10 hipóteses refutadas permanecem refutadas; o que mudou entre
   23:05 de 05/12 e 07:01 de 06/12 não foi isolado. "Não se reproduziu" não é "corrigido".
2. Se o abort voltar, a **Fila** (`local-pipeline-render`) segue como plano B comprovado —
   foi ela que produziu o primeiro candidato do pacote.
3. Consequência editorial: o MP4 do motor **substitui** o da Fila como peça de revisão,
   porque é a composição real do Studio — traz o cabeçalho `MARCA SALAO` + badge, as
   sublines, o domínio no CTA, as placas **Confirmado**/**Concluído** e o microcopy
   "Ambiente de demonstração" da cena 4. As ressalvas do candidato anterior estavam no
   adaptador, não na campanha.
4. Correção de um erro meu: escrevi que o candidato da Fila pecava por "sem movimento".
   O pedido aprovado define `motionIntent: "none"` nas 5 cenas (conferido no
   `pedido-…video-request.json`), de modo que cortes secos **não** violam o roteiro. O que
   a composição tem são revelações/esvanecimentos próprios, visíveis só no render do motor.
5. Estado deixado nesta rodada: servidor do Studio **encerrado** pelo agente após a
   tentativa (porta 8795 livre); evidências de quadro em `quadros-amostra/hyperframes/`.
