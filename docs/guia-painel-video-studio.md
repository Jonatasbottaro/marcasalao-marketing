# Guia de uso diário do Video Studio (painel local)

Manual curto para o titular produzir imagens, carrosséis e Reels pelo painel, **sem FFmpeg manual e sem
depender de um agente por criativo**. Tudo roda local, em `127.0.0.1`; nada é publicado.

## Como abrir

```bash
python tools/video_studio.py --prepare --port 8765
# abra http://127.0.0.1:8765/
```

O painel mostra "Ambiente pronto ✓" quando o FFmpeg local e as dependências estão disponíveis. Use
"Reverificar ambiente" se algo mudar. Para só conferir, sem subir o painel:
`python tools/video_studio.py --check --json`.

## Os 9 passos do uso diário

**Nova campanha → escolher formato → criar/importar imagens → montar → visualizar → exportar → revisar.**

1. **Abrir o Studio.** Rode o comando acima e confira "Ambiente pronto". Se aparecer FFmpeg/FFprobe
   ausente ou alguma linha `[ATENCAO]`, veja "Runbook de ambiente" mais abaixo.
2. **Criar uma campanha (trabalho).** Em "Trabalhos & Projetos", use "Demonstração guiada" para ver o fluxo
   completo em 1 clique, "Criar a partir de modelo" para o seu conteúdo, ou "Reabrir" um trabalho existente.
   Cada trabalho é persistente: feche e reabra sem perder rascunhos, mídias e entregas.
   Ao criar, escolha o **modo de produção**: *Guiado* (roteiro passo a passo sobre as seções existentes — projeto, briefing, formato/preset, cenas, preview, validação, exportar, salvar/reabrir) ou *Avançado* (Studio completo). *Criativo IA* aparece como indisponível enquanto `STUDIO_LLM_*` não estiver configurado nesta estação; o guiado funciona sem credenciais de IA.
3. **Criar ou importar imagens** (aba **Mídias**), escolhendo o formato/destino primeiro:
   - **Vídeo/Reel** vertical 9:16 (1080×1920); **Carrossel/Imagem** quadrado 1:1 (1080×1080) e retrato 4:5 (1080×1350).
   - **Importação manual** (não exige chave): gere a arte em ferramenta autorizada e importe o arquivo.
   - **IA (Gemini)**: só funciona com `GEMINI_API_KEY` configurada **fora do código**. Sem a chave, o painel
     indica indisponível e você usa a importação manual.
   - **Simulador**: apenas para teste/demonstração; **nunca** use como arte comercial final.
4. **Montar a peça (editar).** Ajuste cenas, textos e enquadramento. Vídeo e Motion usam enquadramento;
   carrossel usa cards (título + corpo + imagem). Marque **"Vídeo limpo (sem legendas/SRT)"** para entregar
   MP4 **sem legenda queimada e sem SRT**, com o roteiro de narração em TXT separado (política MKT-VIDEO-002).
   Desmarcada, mantém o modo legado (legenda queimada + SRT). Nenhum modo gera ou embute áudio.
5. **Visualizar.** Use as prévias do painel e a aba **Revisão & Entrega** (storyboard, texto de narração,
   hashes quando houver).
6. **Exportar.** A produção gera os arquivos de entrega (imagem por perfil; carrossel com ZIP + manifest;
   vídeo MP4; Motion). Nada é publicado: todo pacote nasce com `autoPublish: false`.
7. **Revisar e ajustar.** Se algo não agradar, ajuste e gere de novo. Para publicar, a decisão e o envio são
   sempre manuais e fora deste painel.
8. **Encontrar os arquivos.** Trabalhos e entregas ficam no próprio checkout (ver "Onde ficam os arquivos").
9. **Encerrar e retomar.** Feche a aba do painel e pare o servidor com `Ctrl+C`. Reabra depois com o mesmo
   comando e use "Reabrir" no trabalho: rascunhos, mídias, fila e entregas continuam lá.

## Regras que o painel respeita

- **Sem áudio.** Os tenants `-an` (inclui Marca Salão) entregam MP4 sem faixa de áudio.
- **Sem publicação automática.** O painel não publica, agenda nem cria rascunho.
- **Arte comercial ≠ simulador.** O simulador existe para teste; a arte final é original, captura real ou
  provider autorizado.
- **Proveniência.** Mídia do fluxo ComfyUI passa pelo validador (`marcasalao_media_guard.py`); não contorne o gate.
- **Portabilidade.** Tudo dentro do checkout; auxiliares em `<RAIZ>/.workspace/`; alinhamento por Git.

## Onde ficam os arquivos

- Trabalhos: `<RAIZ>/.workspace/studio/works/<id>/` (documento do trabalho, rascunhos, mídias).
- Entregas: subpastas de `deliveries/` do próprio trabalho (imagens, `carousel.zip`, MP4, `manifest.json`).
- Nada em diretórios temporários externos. `.workspace/` é local e não vai para o Git.

## Quando usar IA x importação manual

| Situação | Caminho |
| --- | --- |
| Quero gerar no painel | Gemini (exige `GEMINI_API_KEY` fora do código) |
| Não tenho chave / quero controle total da arte | Importação manual |
| Só quero testar o fluxo | Simulador (marcado como simulado) |
| Arte oficial de marca no ComfyUI | Fluxo ComfyUI + `marcasalao_media_guard.py` |

### Modo Criativo IA (planejamento)

Com uma **Conexão de texto** selecionada para o projeto (aba Conexões) ou o
legado `STUDIO_LLM_*` habilitado, trabalhos podem nascer no modo
**Criativo IA**: no Planejamento, a seção “Criativo IA” pede em linguagem
natural *o que você deseja produzir?*, monta o contexto autorizado da marca
e gera uma **proposta estagiada** (briefing + roteiro/cenas validados) para
você revisar e aceitar — nada é aplicado, renderizado ou publicado sem o seu
aceite, e o preset sugerido continua sendo escolha manual em Modelos
comerciais. Sem modelo configurado, a opção fica desabilitada com o motivo e
o modo guiado segue funcionando sem IA. Detalhes e limites:
[HF-FIRST-03](hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md).

## O que se repete em outro computador

O **conteúdo versionado** (código e documentação) alinha por Git. Já o **ambiente local não sincroniza** —
`.workspace/` é ignorado pelo Git e cada estação tem o seu. Ao trocar de computador, configure de novo:

| Item | O que fazer na nova estação |
| --- | --- |
| FFmpeg/FFprobe portáteis | `python tools/bootstrap_ffmpeg.py` (baixa para `<RAIZ>/.workspace/tools/ffmpeg/`, não versionado) ou exponha no PATH. Em worktree, a pasta da **raiz principal** também é consultada — ver "Runbook de ambiente". |
| Python | 3.12 ou mais novo. O piso é o mesmo dos workflows de CI (`python-version: '3.12'`), e o `--check` do Studio reprova abaixo dele. |
| Node.js | Use **Node 22 ou 24**. Os `package.json` versionados declaram `engines.node`: `>=22 <25` (`platform/`, `orchestration/temporal/`) e `>=22.12.0 <25.0.0` (`tools/studio/frontend/`); `renderers/hyperframes/` declara `>=22`. O CI roda `node-version: '22'` e a matriz `['22','24']` — fora dessa faixa nada é suportado. |
| Build da platform | `cd platform && npm ci && npm run build` (gera `platform/dist/`). |
| Runtime HyperFrames | `cd renderers/hyperframes && npm install` (pins exatos em `package.json`). É o motor principal de vídeo; a fábrica FFmpeg e o painel de imagem funcionam sem ele. |
| Chave Gemini (opcional) | Configure `GEMINI_API_KEY` **fora do código** e reinicie o Studio. Só é necessária para gerar por IA. |
| Trabalhos e entregas | Vivem em `.workspace/studio/works/` e **não** são versionados: para levá-los a outra estação, copie a pasta do trabalho manualmente para o novo `.workspace/studio/works/`. |

Passos que **não** precisam repetir: criar trabalho, montar peça, exportar e revisar são operações do próprio
painel, iguais em qualquer estação, desde que o ambiente acima esteja pronto.

## Runbook de ambiente (estação nova, clone novo ou worktree)

Comece pelo diagnóstico, não pela instalação. Um comando diz o que falta e por quê:

```bash
python tools/video_studio.py --check --json
```

O payload separa duas camadas, e a distinção é contratual:

| Camada | O que é | Efeito em `ready` |
| --- | --- | --- |
| `items` | Pré-requisitos que travam o painel: `python`, `node`, `platformBuild`, `ffmpeg`, `ffprobe` e, quando o runtime HyperFrames está instalado, `bash` (shell POSIX exigido pelo motor). | `ready` é derivada **só** daqui, de todos os itens presentes. |
| `advisories` | Versões e ferramentas que o painel tolera mas declara como não suportados: `pythonVersion`, `nodeEngines`, `hyperframesRuntime`, `ffmpegPortable`, `windowsPathBudget`. | Não alteram `ready`; resumem em `advisorySummary`. |

Ou seja: um ambiente com `ready: true` ainda pode ter lacunas reais — leia as advisories antes de
concluir que a estação está em dia. `recommendedCommands` traz os comandos como string executável
(`check`, `prepare`, `start`, `installHyperFrames`, `doctor`).

### Sequência de setup numa máquina limpa

```bash
# 1. dependências e build da platform (Node 22 ou 24)
cd platform && npm ci && npm run build && cd ..

# 2. FFmpeg/FFprobe portáteis -> <RAIZ>/.workspace/tools/ffmpeg/
python tools/bootstrap_ffmpeg.py

# 3. runtime HyperFrames (motor principal)
cd renderers/hyperframes && npm install && cd ../..

# 4. diagnóstico
python tools/video_studio.py --check

# 5. smoke test da fábrica (faixa rápida, sem render)
python tools/run_tests.py --smoke --json

# 6. abrir o painel
python tools/video_studio.py --prepare --port 8765
```

A ordem importa: o passo 2 grava dentro de `<RAIZ>/.workspace/` (resolvido pelo Git, não por variável de
ambiente), e o passo 5 cobre os gates que as etapas 1–3 podem quebrar silenciosamente. `bootstrap_ffmpeg.py`
reporta o SHA-256 do pacote baixado, mas **não** o compara a um valor publicado — só confere o
`Content-Length` e o CRC do zip. `--check-only` faz o mesmo diagnóstico sem baixar nada.

### Worktree

`ensure_video_tools()` (`tools/render_local.py`) procura os binários em `<raiz-atual>/.workspace/tools/ffmpeg`
e, se não achar, na pasta equivalente do **checkout principal** (resolvido por `git rev-parse --git-common-dir`
via `bootstrap_ffmpeg._resolve_main_root`). Por isso uma worktree sob `<RAIZ>/.workspace/worktrees/<tarefa>/`
não precisa de junction nem de cópia de binários. O caminho só é aceito quando `ffmpeg -version` e
`ffprobe -version` respondem; ausente nas duas origens, a falha é explícita e aponta o bootstrap.

`windowsPathBudget` lê `core.longpaths` **somente para informar** (`git config --get`): a ferramenta nunca
escreve configuração Git. Se precisar de longpaths, habilite por comando (`git -c core.longpaths=true ...`).

### Evidência desta estação (01/12/2026, Windows build 26200, worktree sob `<RAIZ>/.workspace/worktrees/`)

Executado nesta base (`codex/nightly-consolidation-20261130`), com saída real:

| Comando | Resultado |
| --- | --- |
| `python tools/video_studio.py --check --json` | `ready: true`; 5/5 `items` OK; 3 advisories `ok` e 2 em atenção. |
| `[ATENCAO] Node vs engines` | Node 26.13.1 fora de `>=22 <25` (`platform/`, `orchestration/temporal/`) e `>=22.12.0 <25.0.0` (`tools/studio/frontend/`). |
| `[ATENCAO] Runtime HyperFrames` | `renderers/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs` ausente nesta worktree — falta `npm install`. `node_modules/` não é versionado: cada checkout precisa da sua instalação. |
| FFmpeg nesta worktree | `ffmpeg version 9.1-essentials_build-www.gyan.dev` (e o `ffprobe` equivalente) resolvido do `.workspace/tools/ffmpeg` da **raiz principal**, sem junction nem cópia. |
| `cd platform && npm ci && npm run build` | exit 0 (build TS da platform concluído na worktree). |
| `python tools/run_tests.py --smoke --json` | 28 módulos, 438 testes: 437 aprovados, 1 pulado, 0 falhas, 0 erros, 89,8 s, `ok: true`. |
| `python tools/run_tests.py --fast --json` | 32 módulos, 506 testes: 505 aprovados, 1 pulado, 0 falhas, 0 erros, 330,3 s, `ok: true`. Partição lida pelo runner: smoke 28 / fast 32 / render 24. |

Os números acima são de uma execução local datada, não de CI. O `archivesGuard` do runner fotografou
**0 masters** nesta worktree: `<worktree>/.workspace/archives/` não existe, e os 34 arquivos de mídia
arquivada estão no `.workspace/archives/` do checkout principal. A blindagem rodou, mas sem mídia real
para proteger — a restauração de arquivos alterados não foi exercitada a partir daqui.

### Limitações do diagnóstico

- O `--check` valida o ambiente local. Não testa rede social, Postiz, chave Gemini nem publicação — e não
  comprova que um render HyperFrames completo roda: para isso existe a faixa `--render`.
- As advisories de versão comparam com os `package.json` da base; se um `package.json` não existir ou não
  tiver `engines.node`, aquela fonte é ignorada em silêncio (a lista lida aparece no texto da advisory).
- O aviso de `MAX_PATH` é específico de Windows. Em Linux/macOS a advisory declara que o limite de 260
  caracteres não se aplica e que o comportamento em Windows não foi verificado a partir dali.

## Operação diária — os três modos (HF-FIRST-05F, 13/12/2026)

1. **Iniciar/verificar:** clique duas vezes em `INICIAR-MARCA-SALAO.cmd` na raiz do projeto (resolve Python, diagnostica, sobe só em 127.0.0.1:8765, aguarda a saúde e abre o navegador; segunda abertura detecta a instância ativa; Ctrl+C na janela encerra só o Studio iniciado por ele). Verificação manual equivalente: `python tools/video_studio.py --check --json` (ready) e `python tools/workspace_doctor.py --check --json` (ok).
2. **Criar trabalho:** aba Trabalhos & Projetos → marca/tenant no cabeçalho →
   projeto → nome/id → modo inicial (Guiado, Criativo IA ou Avançado) → Criar.
3. **Guiado:** siga o painel passo a passo no Planejamento (briefing → formato/preset → cenas → preview → validar → exportar). Cada etapa usa as seções reais do Studio.
4. **Criativo IA:** Planejamento → seção Criativo IA (requer Conexão de texto selecionada para o projeto na aba Conexões, ou `STUDIO_LLM_*` na estação): descreva a ideia → Gerar proposta → revise/edite → regenerações são por campo (gancho, CTA, narração/legenda de cena) → **Aceitar** só incorpora; nada é aplicado/renderizado sem o aceite. Edição não salva trava o aceite (salve a edição antes).
5. **Avançado:** Planejamento → workspace avançado: selecione a cena na lista/timeline (ID estável), edite duração (bloqueada com preset vinculado), função, movimento, mídia, título, legenda e narração; confira camadas e o estado do preview (atual/desatualizado/indisponível — preview desatualizado precisa ser regenerado em Vídeos).
6. **Trocar de modo:** barra “Modo de produção” no topo do Planejamento. A troca salva os drafts do editor e muda só o modo; o **planejamento não salvo bloqueia a troca** com aviso (salve as Etapas 1/2 antes). Proposta estagiada não aceita permanece no histórico ao sair e voltar ao Criativo IA no mesmo trabalho.
7. **Salvar/reabrir:** “Salvar trabalho” persiste drafts; o Planejamento salva pelas Etapas 1/2. Recarregar a página mantém modo, briefing, cenas e preset.
8. **Validar/exportar:** Revisão & Entrega mostra erros/avisos; exportar usa a **Fila de Produção** (snapshot congelado por destino). Acompanhe o item até `completed`; em falha, leia a mensagem do item — o snapshot enviado não muda se você editar depois.
9. **Onde ficam os resultados:** `deliveries/` do trabalho (manifesto `delivery-manifest.json`, MP4, narração `.txt` separado). Conferência rápida: ffprobe deve mostrar **1 stream de vídeo, 0 de áudio** (VIDEO CLEAN); a narração é o TXT ao lado do MP4 (sem SRT por padrão).
10. **Erros comuns:** “modo indisponível” = configure a Conexão/env de IA; “conflito” = o trabalho mudou desde a geração — atualize o planejamento e gere de novo; preview “da versão anterior” = gere a prévia outra vez em Vídeos; Multitrack Hub ainda não renderiza por HyperFrames (tenant sem `frame.md` — usa o pipeline legado até decisão do titular).

## Operação profissional (HF-FIRST-05H, 14/12/2026)

11. **Saúde do ambiente:** botão “Saúde do ambiente” no cabeçalho (ou `GET /api/health-center`) — agrega prontidão, HyperFrames, política/limites de IA, fila e trabalhos; só verificações locais, sem expor segredos.
12. **Limites de IA:** aba Conexões → “Consumo e limites de IA”: por execução, por dia (America/Sao_Paulo), por mês (vazio = sem limite; `0` bloqueia). O mais restritivo entre a tela e o ambiente sempre vence; salvar preserva os contadores.
13. **Fila sem duplicar:** confirmar duas vezes a mesma produção devolve o lote existente; chave usada com conteúdo diferente pede chave nova. Produção deliberadamente nova = nova confirmação (nova chave/`forceNew`).
14. **Rascunho não salvo:** se a página fechar com alterações não salvas, ao reabrir aparecerá um aviso com **Recuperar / Manter atual / Descartar** — nada é aplicado sozinho; salvar limpa o aviso.
15. **Versões:** botão “Versões” na barra do trabalho lista os snapshots de cada salvamento; “Restaurar como nova versão” nunca apaga o histórico.
16. **Antes de renderizar:** botão “Pré-render” mostra o checklist APROVADO/ATENÇÃO/BLOQUEADO (mídias ausentes bloqueiam).
17. **Recuperação (05H.1):** o rascunho não salvo é guardado por trabalho **e por aba**; o aviso aparece quando o conteúdo difere do salvo — inclusive na mesma versão. Se o servidor avançou, o aviso diz isso e salvar bate no conflito (409) em vez de sobrescrever. Registro corrompido aparece com recuperação desabilitada.
18. **Comparar candidatas (05H.1):** aba “Comparar candidatas” — duas produções da mesma marca lado a lado (vídeo confinado ao workspace com hash do manifesto, metadados e narração). Marcar preferência é revisão interna, **não** aprovação comercial.

