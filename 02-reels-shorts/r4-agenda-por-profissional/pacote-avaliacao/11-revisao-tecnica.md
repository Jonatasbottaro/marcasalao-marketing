# R4 — Fases I+J: revisão de qualidade e correções simples

- **Data:** 05/12/2026, 23:30–23:45.
- **Objeto:** campanha `r4-agenda-por-profissional` (pedido `r4-agenda-por-profissional-001`,
  perfil `instagram-reels-video`, 5 cenas, 25 s) e mídias derivadas.
- **Estado do render na data:** bloqueado no contexto do agente (ver
  [fase-g-studio.md](fase-g-studio.md) §2); a revisão de vídeo final será refeita pelo
  titular após o render de 1 clique. Esta revisão cobre tudo o que existe sem o MP4 composto.

## 1. Revisão I.1 — técnica

| Item | Resultado | Evidência |
| --- | --- | --- |
| Geometria/fps/codec das 5 mídias | 1080×1920, 30/1, H.264 | `ffprobe` (tabela §3 de [midias-e-licencas](../../02-reels-shorts/r4-agenda-por-profissional/midias-e-licencas.md)) |
| Duração total | 25 s (5/6/5/4/5) | soma das durações; consulta no pedido |
| Zero faixas de áudio | 5/5 mídias sem áudio | ffprobe `-select_streams a` vazio; check `audio` finding "The film has no sound" |
| Integridade/hashes | JSON↔disco idênticos para 2 fontes + 5 derivados | `confere_provenance.py` exit 0 (23:40, pós-normalização) |
| Narração separada | criada nesta fase | `04-legendas/r4_agenda_por_profissional_001_narracao.txt` (25 s, por cena/tempo) — prometida pela `direcao-de-cenas.md` e inexistente até então |
| Manifesto de entrega | pendente (produzido pelo render) | bloqueio documentado |
| Gates | marca exit 0; lint/layout/motion/contrast/craft/audio `ok:true` no check fresco 23:35 (7696f127); check completo com browser passou 22:41 (00c87e99, composição pré-normalização); runtime/browser falha por ambiente de estação | [fase-g-studio.md](fase-g-studio.md) §2 |

## 2. Revisão I.2 — visual (limitada sem o MP4 final)

- Contraste/layout/motion verificados pelos sub-checks do motor (`ok:true`, 0 findings em
  layout/motion/contrast no check fresco) e safe areas com **0 violações** nos três perfis
  (`provenance.json` → `toolchain.safeAreas`).
- Deriva de 6 px por cena e desvio de proporção ≤ 0,004 confirmados na direção
  (`direcao-de-cenas.md` §38–40) e no `composition-report.json`.
- **Pendências visuais humanas** (mantidas, decisão do titular): F-P1 ("Cliente não
  identificado" no cartão Confirmado), F-P2 (ícone de sino na CAP-03), revisão visual humana
  obrigatória após o render. A normalização F-P4 remove o risco de descontinuidade de cor
  entre as cenas; a cena visível afetada era a 2 (hook e CTA são cobertos pelo card de marca).

## 3. Revisão I.3 — comercial

- **Hook** (cena 1): pergunta de dor específica ("quantos atendimentos cada profissional…") —
  não é promessa, é pergunta; alinhado ao conceito B aprovado na Fase C.
- **Demonstração verdadeira**: mídias são capturas reais da interface (fontes CAP-02/CAP-03
  versionadas, proveniência machine-verified); rótulo "Ambiente de demonstração — Studio Bella"
  visível na cena 2; nada é alegado além do que a tela mostra.
- **Benefício**: recortes por período/profissional/status — descrito, não exagerado.
- **CTA** (cena 5): "Conheça o Marca Salão em marcasalao.com.br" — chamada neutra, sem botão
  clicável simulado, sem promessa de resultado.
- Gate de marca (claims/elementos vedados — lembrete, WhatsApp/SMS, automação, 24 h,
  agenda sempre cheia, etc.): **exit 0**, nenhuma violação.

## 4. Revisão I.4 — editorial

- Ortografia/gramática pt-BR dos títulos, captions e narração: revisados, sem desvios
  ("doze e trinta", "dezesseis e trinta", "dezenove" — padrão por extenso consistente).
- Tempo de leitura: maior narração (cena 2, ~2 frases) cabe nos 6 s da cena; demais cenas
  confortáveis nas durações de 4–5 s.
- Coerência texto/imagem: cada narração descreve exatamente o que a captura da cena mostra
  (filtros → recortes → cartões → CTA).
- Narração TXT recriada com o nome exato prometido pela direção (`04-legendas/…001_narracao.txt`).

## 5. Revisão I.5 — governança

- **Licenças**: 100 % owned (capturas próprias; Arial resolvida do sistema operacional, nenhuma
  fonte distribuída; nenhum download, nenhuma rede) — `midias-e-licencas.md` §3 e §5.
- **Proveniência**: 2 fontes + 5 derivados com SHA-256/bytes conferidos no disco (exit 0);
  hashes originais das duas mídias normalizadas preservados em
  `provenance.json` (`normalizacao.sha256Anterior`).
- **Dados**: fixtures fictícios (Studio Bella, Mariana Silva), nenhum dado pessoal real,
  nenhum credencial/token; rótulo de ambiente de demonstração preservado.
- **Fronteiras**: nenhuma publicação/agendamento; nenhuma aprovação simulada; aprovação
  editorial/visual/comercial é decisão humana pendente.

## 6. Correção aplicada na Fase J (registro padrão)

| Campo | Registro |
| --- | --- |
| Defeito | F-P4: cenas `r4-m2-agenda-filtro` e `r4-m5-cta` em `yuvj420p`/full-range vs demais em `yuv420p`/limited — risco de descontinuidade de cor na concatenação |
| Causa | fontes derivadas de JPEG herdam full-range; cenas de fonte PNG saem limited |
| Escopo | somente as 2 mídias derivadas; fontes, pedido, composição e documentação de direção inalterados |
| Alteração mínima | re-encode `scale=in_range=full:out_range=limited,format=yuv420p`, libx264 crf 17 preset slow, `-an`, `+faststart`; mesmos nomes de arquivo |
| Teste | ffprobe (pix_fmt/color_range/geo/fps/duração/0 áudio) + signalstats no quadro central (YAVG 91,9051→94,9681 = exatamente Y×219/255+16) + `confere_provenance.py` exit 0 + gate de marca exit 0 + check fresco com sub-checks ok |
| Evidência | `.workspace/tmp/r4/f-p4/` (novos MP4s pré-cópia), relatório 7696f127 (23:35), tabela de hashes atualizada |
| Registro | `provenance.json` (novos sha/bytes + `normalizacao`), `midias-e-licencas.md` §3 e §7 (F-P4 resolvida), este arquivo |

Correção secundária: criação da narração separada ausente (item "referência de arquivo") —
causa: `direcao-de-cenas.md` marcava a entrega como feita sem o arquivo existir; escopo: 1
arquivo novo em `04-legendas/`; teste: leitura + tempos conferidos contra durações; registro: §4 acima.

**Não aplicadas** (fora da lista de baixo risco ou dependentes do titular): F-P1, F-P2, F-P3,
qualquer mudança em HyperFrames/Studio/código, fallback FFmpeg de render.
