# Mídias e licenças — campanha R4 (Fase F)

Peça: `r4-agenda-por-profissional-001` · pacote: `execution-v1-8e6792cd…f65caa`
Data: 05/12/2026 · worktree `.workspace/worktrees/r4` · sem publicação, sem agendamento.
Versão machine-readable: [`provenance.json`](provenance.json) (mesmos números, conferidos por script).

## 1. Regra de priorização da missão, aplicada

| Prioridade | Situação nesta campanha |
| --- | --- |
| 1. Mídias oficiais do produto | **Usada.** As duas fontes são capturas da interface real do Marca Salão (`/gestor/agenda`), já versionadas no conjunto NS-001. |
| 2. Capturas reais autorizadas | **Usada.** CAP-02 e CAP-03, obtidas em sessão autenticada local com fixture de demonstração, registradas em `00-briefings/campanhas/NS-001/INVENTARIO-CAPTURAS-E-PLANO-GRAVACAO.md`. |
| 3. Assets próprios e licenciados | **Registrada, não composta.** Endcard v2.9.1 (cópia byte-idêntica das composições nativas) consta no manifesto como referência de identidade. |
| 4. Geração local conforme o fluxo autorizado | **Usada.** As 5 mídias de cena são derivadas localmente por `tools/editorial_compose.py` (recorte + escala + placa + fade), sem reamostrar o produto e sem nova captura. |
| 5. Recursos de demonstração claramente identificados | **Aplicada.** Toda a mídia vem do ambiente de demonstração "Studio Bella – Demonstração"; a cena 2 traz o microcopy editorial "Ambiente de demonstração — Studio Bella". Nenhuma mídia simulada é apresentada como evidência factual de algo que o produto não faz. |

## 2. Inventário — fontes (2)

| ID | Arquivo | SHA-256 | Bytes | Dim. | Origem | Licença |
| --- | --- | --- | --- | --- | --- | --- |
| `cap-02-semana` | `ns-001-reels-organizacao-agenda/editorial-v27/fontes/CAP-02-inapp-semana-scroll.png` | `52424a3d…f44c` | 36 554 | 665×605 | Captura real da visão Semana, ambiente de demonstração, dados fictícios | owned |
| `cap-03-agenda-filtro` | `…/editorial-v27/fontes/CAP-03-v24-filtro.jpg` | `455505b4…fc7a` | 66 581 | 1080×1920 | Captura real da moldura do app com painel de filtros | owned |

Hashes reconfereidos em disco pelo script `confere_provenance.py` (exit 0).

## 3. Inventário — mídias de cena derivadas (5)

Todas 1080×1920, 30/1 fps, H.264, **0 faixas de áudio** (ffprobe `-select_streams a` vazio nos cinco).

| Cena | Arquivo | SHA-256 | Bytes | Duração | pix_fmt | Derivada de (região na fonte) |
| --- | --- | --- | --- | --- | --- | --- |
| `r4-m1-hook` | `midia/r4-m1-hook.mp4` | `971a59a1…95b1` | 33 321 | 5 000 ms | yuv420p | CAP-02 `filtros-top` 64,100 549×150 |
| `r4-m2-agenda-filtro` | `midia/r4-m2-agenda-filtro.mp4` | `775209fd…ddec` | 140 997 | 6 000 ms | yuv420p (normalizada F-P4) | CAP-03 `app-agenda-filtro` 48,440 990×790 |
| `r4-m3-recortes` | `midia/r4-m3-recortes.mp4` | `f1b87b85…cd8e` | 56 431 | 5 000 ms | yuv420p | CAP-02 `filtros-top` + `cartao-confirmado-limpo` 77,450 309×93 |
| `r4-m4-cartoes` | `midia/r4-m4-cartoes.mp4` | `24811b05…07107` | 91 973 | 4 000 ms | yuv420p | CAP-02 `cartao-confirmado-limpo` + `cartao-concluido-limpo` 77,350 309×92 |
| `r4-m5-cta` | `midia/r4-m5-cta.mp4` | `4f2b8a81…925d` | 135 002 | 5 000 ms | yuv420p (normalizada F-P4) | CAP-03 `app-agenda-filtro` 48,440 990×790 |

Licença de todas: **owned** — derivado 100 % local de captura própria do projeto, sem material de terceiros.

## 4. O que NÃO foi usado e por quê

- **Endcard v2.9.1** (`fontes/arte-endcard-v291.png`, `4a82f4f5…`): registrada como referência de
  identidade, mas não entra no quadro — `frame.md` veda misturar a paleta escura do vídeo com o
  teal/menta da arte de feed no mesmo quadro. No caminho gerado pelo adaptador, a cena de CTA é o
  `cta-card` de marca definido pelo próprio sistema de vídeo.
- **Três cópias auxiliares** (`cap-agenda-semana.png`, `cap-filtro-agenda.png`,
  `cap-cartao-horario.png`): não referenciadas pelo manifesto final. Movidas para
  `<RAIZ>/.workspace/tmp/r4/fontes-nao-usadas/` (fora do Git, dentro da raiz) para que a pasta
  versionada contenha exatamente o material do pacote. Duas são byte-idênticas a assets das
  composições nativas `ns001-hf-v1/v11`; a terceira é recorte auxiliar desta sessão.
- **Capturas históricas de 05/11** (ex.: `04-agenda-visao-semana.png` com "Meu Salão E2E", "Gestor
  E2E", chip "A pagar" e cartão No-show) e a **massa E2E com preço de R$ 12 000,00**: mantidas no
  acervo como histórico/evidência, **excluídas** como mídia final — o próprio inventário da NS-001
  as classifica como impróprias para peça pública.
- **Nenhuma arte gerada por Gemini/ComfyUI08** nesta campanha: não houve chamada de API de imagem,
  então o guard de proveniência de arte (`marcasalao_media_guard.py`) não foi acionado. A
  rastreabilidade das mídias de vídeo está aqui e no `composition-report.json`.

## 5. Licenciamento e dados

- **Tipografia:** Arial resolvida do sistema operacional da estação (`arialbd.ttf`, `arial.ttf`),
  conforme o token `typography` do tenant. Nenhum arquivo de fonte foi baixado, versionado ou
  distribuído. **Consequência de estação:** o render depende da fonte instalada localmente.
- **Sem terceiros:** nenhum banco de imagens, ícone externo, música, efeito, foto de cliente real ou
  asset gerado por serviço pago.
- **Sem rede e sem credencial de produção:** todas as operações desta fase foram locais; nenhuma
  requisição externa foi feita.
- **Dados pessoais:** as capturas foram inspecionadas uma a uma; não há telefone, e-mail, credencial,
  token ou cookie visível. Os nomes são de fixture fictícia (salão fictício Studio Bella).

## 6. Bloqueio documentado e alternativa editorial

**F-B1** — não existe captura final da agenda que mostre o cartão na largura completa sem o indicador
de status de pagamento, vedado por `guardrails.json`. Alternativa editorial aplicada: recorte de
309 px que deixa a coluna de chips fora do quadro (motivo registrado em
`campanha-r4.editorial.json → regionNotes.motivoDoCorte` e em `.workspace/logs/r4/fase-d-pecas.md`,
item D-4). Nenhum pixel foi desenhado ou apagado; nada foi coberto por sobreposição. **Decisão do
titular pendente.**

## 7. Pendências desta fase

| ID | Pendência | Natureza |
| --- | --- | --- |
| F-P1 | O cartão Confirmado exibe "Cliente não identificado" (anomalia de fixture já registrada no inventário). Em peça comercial lê-se como defeito. | editorial / decisão do titular; correção simples possível no manifesto |
| F-P2 | Ícone de sino (notificações) no topo da CAP-03 pode ser lido como promessa de notificação, embora a peça não alegue lembrete/WhatsApp/SMS. | editorial / decisão do titular |
| F-P3 | "Mariana Silva" (nome fictício de fixture) aparece como profissional. | confirmar com o titular antes de publicar |
| F-P4 | ~~Duas cenas saem em `yuvj420p` (full-range, herdado da fonte JPEG) e três em `yuv420p`. Risco de descontinuidade de cor na concatenação.~~ **Resolvida em 05/12/2026 (Fases I+J):** `r4-m2` e `r4-m5` re-encodadas para yuv420p limited-range (`scale=in_range=full:out_range=limited`, libx264 crf 17, `-an`), geometria/duração/fps preservados, 0 faixas de áudio; conversão de níveis provada por signalstats (YAVG 91,9051→94,9681 = Y×219/255+16). Hashes antigos preservados em `provenance.json` (`normalizacao.sha256Anterior`); `composition-report.json` mantido como registro histórico da composição original (`shaConfereComCompositionReport: false` nos dois). | técnico; corrigido e verificado |

## 8. Verificação

```
python .workspace/tmp/r4/confere_provenance.py   # exit 0
```

Conferiu: JSON válido; SHA-256 e bytes de 2 fontes + 5 derivados + 1 asset não usado idênticos ao
disco; geometria/codec/fps/pix_fmt idênticos ao ffprobe; **zero faixas de áudio** nos cinco MP4;
`fontes/` contém apenas o arquivo referenciado; nenhum glifo CJK/cirílico nos textos do inventário.
