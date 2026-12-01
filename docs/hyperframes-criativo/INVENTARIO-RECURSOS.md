# Inventário de Recursos HyperFrames 0.9.103 — HF-004

**Consolidação:** 28/11/2026. **Escopo:** fatos verificáveis no checkout HF-004.
**Runtime:** `hyperframes` e `@hyperframes/producer` 0.9.103; Node ≥22; render local.
Este documento substitui o inventário de planejamento que ainda descrevia FFmpeg ausente,
GSAP por CDN e blocos 3–6 como pendentes.

## Legenda

| Classificação | Significado |
|---|---|
| **EM USO** | Integrado e exercitado no Reel v4 ou no pipeline atual |
| **DISPONÍVEL** | Presente no runtime/documentação, mas não necessariamente validado nesta tarefa |
| **PENDENTE** | Previsto, porém sem execução ou aprovação concluída |
| **NÃO APLICÁVEL** | Fora do escopo ou incompatível com a política do projeto |
| **BLOQUEADO** | Não pode ser liberado antes de uma decisão ou correção |

## 1. Runtime e composição nativa

| Recurso | Classificação | Evidência |
|---|---|---|
| HyperFrames 0.9.103 | **EM USO** | `renderers/hyperframes/package.json`; tag `hyperframes_version:0.9.103` no MP4 |
| `@hyperframes/producer` 0.9.103 | **DISPONÍVEL** | Instalado e pinado; adoção fina de progresso não é pré-requisito do adaptador CLI |
| Node ≥22 | **EM USO** | Runtime validado nesta estação em 26.13.1; o reminder inicial de 24.22.1 não correspondia ao binário observado |
| FFmpeg + FFprobe locais | **EM USO** | Log de comparação registra FFmpeg 6.1.1; `ffprobe` confirma o MP4 final |
| Chrome headless | **EM USO** | `check-v4-final.json`: `browserSkipped=false` |
| Composições aninhadas | **EM USO** | Host com cinco slots e cinco subcomposições HTML |
| Sidecars `.motion.json` | **EM USO** | Um do host e cinco de cena; validação estática executada com exit code 0 |
| Hash nativo determinístico | **EM USO** | `cc36aeab…c9c3` (CRLF) ou `cd733af0…0888` (LF), 23 arquivos; `.hyperframes/` excluído |
| `--native-project` | **EM USO** | Adaptador e Studio validam caminho relativo, inventário e imutabilidade |
| GSAP vendor local | **EM USO** | `vendor/gsap.min.js`; SHA-256 `c3a03a…618c` (LF do blob) ou `4408f4…04fc` (CRLF do checkout Windows), mesmo vendor |
| Dependências remotas em projeto nativo | **BLOQUEADO** | `native-project.mjs` rejeita URLs e assets ausentes |
| Symlinks em projeto nativo | **BLOQUEADO** | Inventário nativo rejeita symlinks |

O Reel v4 canônico está em
`renderers/hyperframes/compositions/marca-salao/reel-v4/`. Seu host tem 1080×1920,
24 s e slots contíguos: 0–4, 4–8, 8–12, 12–20 e 20–24 s. A quarta cena contém duas
fases internas; isso não cria um sexto slot.

## 2. Motion e componentes

| Recurso | Classificação | Evidência / limite |
|---|---|---|
| Timelines GSAP pausadas e seekable | **EM USO** | `gsap.timeline({ paused: true })`, `seek(0)` e `window.__timelines` |
| Typewriter | **EM USO — ADAPTADO** | Executado isoladamente; hook copia markup/CSS e adapta a recipe, sem montar o arquivo do registry |
| Inline highlight | **EM USO — PARCIAL** | Executado isoladamente; hook preserva a variável de escala e substitui o marcador `::after` |
| UI focus zoom / callout | **EXPERIMENTAL — RENDER ISOLADO** | A/B renderizados mudam âncora, zoom e halo; há avisos de safe zone/recorte; anéis `.ag-*`/`.hr-*`/`.ap-*` do Reel são independentes |
| Push-in / câmera | **EXPERIMENTAL — RENDER ISOLADO** | A/B renderizados mudam texto e intensidade; câmeras do Reel são wrappers GSAP próprios, não montagem direta |
| Match cut, curtain reveal | **DISPONÍVEL** | Instalados e lockados; não executados nem consumidos no Reel v4 |
| Fade-through | **VALIDADO ISOLADO EM DOM** | Variáveis e receita GSAP executadas em sandbox; não consumido no Reel v4 canônico |
| Logo sting | **EXPERIMENTAL — RENDER ISOLADO** | A/B renderizados mudam wordmark e acento; não consumido no Reel v4 canônico |
| `hw-callout-circle` | **EXPERIMENTAL** | Self-preview com fonte Caveat e geometria SVG; sem qualificação em browser |
| `carousel-circle-4` | **PARCIAL** | Block de 12 imagens executa; wrapper diverge em duração, variáveis e timeline descritiva |
| `ai-chat-reveal` | **NÃO INTEGRADO** | Instalado e lockado; nenhuma montagem no Reel v4 |
| Stagger e easing | **EM USO** | Offsets determinísticos; `power3.out`, `sine.inOut`, `back.out`, `expo.out` |
| Variáveis de composição / batch | **PENDENTE** | Existem no CLI, mas não foram qualificados para o fluxo desta tarefa |
| 3D, shaders, Lottie, WAAPI, Anime.js | **DISPONÍVEL** | Não integrados; exigiriam prova controlada antes de adoção |

A seleção inicial de nove componentes está em
`renderers/hyperframes/compositions/components/` e registrada em
`renderers/hyperframes/hyperframes.lock.json`. Isso conclui o **Bloco 3 no escopo
selecionado**, não a instalação de todo o catálogo especulativo. Os states detalhados
FUNCIONAL/PARCIAL/EXPERIMENTAL/NÃO INTEGRADO, os dois blocks, a ficha por item e as provas
executável e renderizada estão em [REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md).
Presença no lock não é consumo real.

## 3. Tipografia, cor e layout

| Recurso | Classificação | Evidência / decisão |
|---|---|---|
| Paleta escura de vídeo | **EM USO** | `#121620`, `#222C40`, `#F5C107`, `#4F8CFF`, `#28B463`, `#F5F7FA`, `#B4C0D2` |
| Header overlay | **EM USO** | `MARCA SALAO` + `AGENDAMENTO ONLINE` |
| Arial bold normativa | **EM USO** | `frame.md` e `brand-kit.json` |
| Arimo local | **BLOQUEADO** | Usado como compatível métrico temporário no v4; desvio exige revisão humana |
| Safe zone vertical | **EM USO** | `y 288–1248`, `x 120–888`; abaixo de `y=840`, limite direito `780` |
| Recortes seguros | **EM USO** | Cinco derivados autorizados em `assets/provenance.json` |
| Capturas completas | **BLOQUEADO** | Contêm UI financeira/valores/no-show/depuração; não referenciar |
| CTA com aparência de botão | **BLOQUEADO** | URL textual, sem simulação de clique |

## 4. Qualidade, render e entrega

| Recurso | Classificação | Evidência |
|---|---|---|
| `lint` | **EM USO** | `check-v4-final.json`: 6 arquivos, zero erros/avisos |
| `check` | **EM USO** | Runtime/layout/motion/contraste aprovados; 42 contrastes e 300 amostras de motion |
| `check --strict` no projeto canônico atual | **EM USO** | `check-v4-strict-current.json`: `ok=true`, seis arquivos, zero erros; `film_silent` e `audio_none` esperados em VIDEO CLEAN; browser executado |
| Snapshot e pranchas de revisão | **EM USO** | 30 frames e 6 contact sheets em `snapshot-review-v4-final.json` |
| Comparação v3 × v4 | **EM USO** | 20 frames, 10 pares e contact sheet |
| Render H.264 | **EM USO** | 1080×1920, 30 fps, 24 s, 720 frames, 1 stream de vídeo, 0 áudio |
| Export `-an` | **EM USO** | Política VIDEO CLEAN; `ffprobe` sem stream de áudio |
| Narração TXT separada | **EM USO** | `narration-pt-br.txt`, seis trechos temporizados |
| Post 4:5 e quatro cards | **EM USO — TÉCNICO** | Cinco PNGs finais regenerados, conferidos por geometria/hash e inspeção; aceite visual humano pendente |
| ZIP/pacote final | **GATE EXTERNO DE ENTREGA** | `hyperframes-hf004-1-campaign-v4-final.zip` deve ser gerado do HEAD commitado; hash e veredito da versão exata em `package-hf004-1-final-verification.json` |
| Aprovação estética/editorial/comercial | **BLOQUEADO** | Gate técnico não aprova conteúdo para publicação |

O warning `film_silent` do check é esperado: a ferramenta sugere som, mas VIDEO CLEAN
proíbe áudio. O relatório registra `audio_none` como informativo.

## 5. Studio e fila nativa

| Capacidade | Classificação | Evidência |
|---|---|---|
| Seleção persistente `work.renderer` | **EM USO** | `tools/video_studio.py` e controles em `tools/studio/app.js`; frontend sem padrão HyperFrames; API mantém padrão condicional por prontidão quando omitido |
| Roteamento sem fallback silencioso | **EM USO** | Exportação HyperFrames aborta se o tenant não estiver pronto; FFmpeg continua disponível como escolha legada |
| Guardrails do projeto nativo | **EM USO** | Hash técnico `internal-draft` allowlistado no tenant; alteração de bytes bloqueada |
| Referências nativas | **EM USO COM LIMITE** | Varredura estática de HTML/CSS/JS declarados; rede bloqueada no runtime, sem alegação de análise dinâmica completa |
| Caminho nativo relativo e confinado | **EM USO** | Rejeita caminho absoluto, `..` e projeto sem `index.html` |
| Inventário SHA-256 por arquivo | **EM USO** | `native_project_inventory()` |
| Snapshot congelado no enfileiramento | **EM USO** | `_build_frozen_snapshot()` |
| Divergência de projeto/mídia | **EM USO** | `PROJECT_DIVERGENCE`, `MEDIA_DIVERGENCE`, `NATIVE_PROJECT_DIVERGENCE` |
| Staging isolado do projeto nativo | **EM USO** | `_stage_frozen_native_project()` |
| Linhagem da entrega | **EM USO** | `record_export_lineage()` |
| Revisão vinculada à versão | **EM USO** | `draftFingerprint` e decisões por versão |
| Regressão completa verde | **EM USO** | `regression-native-08.log`: 75 testes, 0 falhas, 1 skip de symlink; exit code 0 |

## 6. Situação dos blocos

| Bloco | Situação real |
|---|---|
| 1 — Setup | Concluído na worktree/branch autorizada |
| 2 — Pesquisa | Inventário e skills consolidados nesta documentação |
| 3 — Fundação | Nove componentes selecionados instalados e lockados |
| 4 — Integração | Projeto nativo, Studio e fila integrados; variáveis/batch ainda não qualificados |
| 5 — Produção | Reel e cinco stills finais renderizados e verificados tecnicamente; aprovação humana pendente |
| 6 — Validação | Checks, marca, snapshots, comparação, E2E nativo e regressão ampla concluídos; ZIP preliminar extraído e aprovado; ZIP final sujeito a build do HEAD commitado e veredito externo |

## 7. Próximos passos

1. Concluir a inspeção visual por clique/captura do Studio; o E2E nativo já passou,
   mas o viewport do navegador integrado ficou indisponível nesta sessão.
2. Corrigir os avisos de safe zone/recorte da prova registry antes de qualquer adoção criativa.
3. Submeter frames e comparação à revisão estética/editorial humana e registrar aprovação comercial.
4. Reconstruir e verificar o ZIP final a partir do HEAD commitado, preservando o preliminar.
5. Usar [REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md) como fonte detalhada de
   proveniência, consumidores, estados e limitações dos itens registry.