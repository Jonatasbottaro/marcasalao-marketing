# HF-FIRST-06B — Diagnóstico audiovisual e candidata C (14/12/2026)

Missão: 06A.1 (diagnóstico A/B) + 06B (nova candidata sintética distinta).
**Orçamento conjunto: 1 render** (de 3) · **zero chamadas reais de IA** ·
zero publicação. Evidências locais em `.workspace/creative-lab/hf06b/candidate-c/`
e galeria atualizada em `.workspace/creative-lab/hf06a/index.html` (A/B/C).

## 1. Identificação A/B (com evidência)

| | A | B |
|---|---|---|
| Work | `hf06a-cand-a-ms` | `hf06a-cand-b-ms` (origin `duplicate` de A) |
| Fila | batch `batch-ce2accb742` / item `item-120ab107b5` | batch `batch-ba6505fd38` / item `item-292e84b550` |
| Manifesto | `candidate-a/delivery-manifest.json` | `candidate-b/delivery-manifest.json` |
| Hash MP4 | confere com `render-record.json` | confere |

## 2. Diagnóstico comparativo (A×B)

| Sintoma | Evidência | Causa | Correção | Teste |
|---|---|---|---|---|
| Vídeos quase idênticos | Drafts: mesmos 3 IDs de cena, mesmas durações (4s/6s/4s), mesmas mídias, mesmos perfis; diferem só `caption` da cena 1 e as 3 `narration` | **Entrada**: B nasceu por duplicação da A e o roteiro do lab trocou apenas textos (o pipeline preservou fielmente o resto) | C nasce de trabalho próprio com estrutura própria (§4) | Comparativo de drafts A/B arquivado em `.workspace/logs/hf06b/` |
| Fundo listrado + barras brancas na “demonstração” | `make_proof_assets.write_scene_png` gera listras diagonais + barras por desenho; mídia `tela-demo` com `origin: synthetic-demo` | **Fixture deliberada** do template de demonstração, apresentada com a legenda “Sistema em funcionamento” sem identificar o placeholder | Pré-render emite **ATENÇÃO** para mídia sintética; C usa agenda ilustrativa identificada na cena | `test_preflight_warns_on_synthetic_fixture_media` |
| Textos sem acento | Drafts A/B já nascem sem acento nos títulos do exemplo (`Marca Salao`, `Demonstracao`, `Conheca o sistema`) e nas narrações do lab 06A; JSON UTF-8 preserva acentos quando presentes | **Autoria ASCII** (exemplo + roteiro do lab), não stripping do pipeline | Regressão de acentos persistência→snapshot→composição; C escrita com acentuação plena | `test_accented_texts_persist_snapshot_and_preview` |
| Chamada final genérica | Cena `fecho` do exemplo: título fixo “Conheca o sistema”, caption “Acesse o link da descricao” | Texto fixo do exemplo reutilizado sem adaptação | C: fecho próprio (“Conheça o Marca Salão — link na bio”) | Frames da C |

Avaliação de movimento: feita por **frames amostrados** (início/meio/fim/cenas) — não assisti ao vídeo completo cena a cena em tempo real; ritmo é avaliação parcial.

## 3. Correções de código

- `tools/video_studio.py` — `preflight_check` ganha o item `media-synthetic` (ATENÇÃO) para mídias `synthetic-demo`/fixture, sem bloquear escolhas abstratas legítimas.
- `tools/tests/test_studio_operations_05h.py` — regressões de mídia sintética e de acentuação (persistência, snapshot da fila e composição da ponte).

## 4. Candidata C (render 1 de 3)

Trabalho próprio `hf06b-cand-c-ms` (não duplicação), briefing persistido,
5 cenas/24 s, perfil único `instagram-reels-video`, VIDEO CLEAN:

1. **gancho** (4s) — “Segunda-feira, 9h: tudo ao mesmo tempo”
2. **contexto** (5s) — “Horários espalhados viram correria”
3. **solucao** (6s) — agenda ilustrativa identificada: “A agenda organizada, em um só lugar (tela ilustrativa)”
4. **beneficio** (5s) — “Agendamento online, agenda e profissionais reunidos”
5. **fecho** (4s) — “Conheça o Marca Salão — link na bio”

Diferente de A/B em estrutura, durações, textos (acentuados), mídia (agenda
gerada pelo Studio, sem a fixture listrada) e chamada final. Limitação: a
mesma mídia de agenda sustenta as cenas; o lockup fixo do template
(“MARCA SALAO”) não tem acento.

## 5. Verificação técnica da C

- Fila: item `item-0d4414d363`, tentativa `att-647acfd9fc3a`, snapshot
  `64bc8385…4767` (conferido no banco da fila).
- Manifesto preservado; hashes recomputados **2/2**; MP4 preservado confere
  com o `sha256` do manifesto por recomputação independente.
- ffprobe: H.264 **1080×1920, 24,0 s, 1 vídeo / 0 áudios** (VIDEO CLEAN);
  narração em TXT separado, sem SRT.
- Frames de todas as cenas + contact-sheet preservados; textos acentuados
  legíveis nos frames (Marca Salão, Demonstração, você, só).

## 6. Avaliação criativa (técnica, não comercial)

Fortes: gancho reconhecível, demonstração compreensível (slots de horário),
acento correto, chamada específica, progressão em 5 tempos. Fracos: mídia
única repetida, cenas de texto sobre fundo escuro pouco variadas, lockup do
template sem acento. **Não é aprovação comercial.** Próxima ação do titular:
avaliar A/B/C na galeria local (`.workspace/creative-lab/hf06a/index.html`).
