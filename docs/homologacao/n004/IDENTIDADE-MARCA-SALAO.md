# Identidade da marca Marca Salão — o que está decidido, o que diverge

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Natureza:** auditoria editorial. Nenhuma decisão de marca foi alterada; nenhum arquivo de `tenants/` foi tocado.
- **Fontes canônicas:** [MKT-BRAND-001](../../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) · [frame.md do tenant](../../../tenants/marca-salao/frame.md) · [brand-kit](../../../tenants/marca-salao/brand-kit.json) · [guardrails](../../../tenants/marca-salao/guardrails.json) · [auditoria de identidade da NS-001](../../../00-briefings/campanhas/NS-001/AUDITORIA-IDENTIDADE-VISUAL.md)

## 1. Três nomes, três escopos

| Nome | O que é | Onde aparece |
| --- | --- | --- |
| **Marca Salão** | Projeto, plataforma e apresentação comercial (site, campanhas, aquisição) | CTA das peças, header overlay `MARCA SALAO`, artes de feed |
| **Meu Salão** | Experiência pessoal do cliente após adesão e **nome intencional do PWA** | Interface do produto, título e navegação do site |
| **Studio Bella** | Salão fictício de demonstração | Capturas, fixtures editoriais, narração da v2.8 |

A coexistência é decisão registrada, não erro. O que a auditoria deve avaliar é a **clareza da transição** entre os três — não impor renomeação. Duas consequências práticas:

- `guardrails.json` de `marca-salao` veta o termo "meu salão" na comunicação da marca; o `headerOverlay` existe para substituir o rótulo legado nas capturas.
- Citar "Studio Bella" em narração pública **não** é vetado por guardrail, mas apresenta o salão fictício como parte da oferta. É decisão editorial, não erro técnico.

## 2. Sistema de identidade de vídeo (vigente)

Definido em `frame.md` (v2, atualizado 27/11/2026), que declara precedência `frame.md → design.md → DESIGN.md`:

| Token | Valor |
| --- | --- |
| Fundo | `#121620` |
| Superfície | `#222C40` |
| Acento principal | `#F5C107` (amarelo) |
| Apoio | `#4F8CFF` (azul) |
| Confirmação | `#28B463` (verde) |
| Texto | `#F5F7FA` / `#B4C0D2` |
| Cabeçalho | `#0E121C`, altura 170 px, rótulo `MARCA SALAO` + badge `AGENDAMENTO ONLINE` |
| Tipografia | Arial bold (título e corpo) |
| Áudio | `allowAudioTrack: false`, `-an` |
| Legendas | modo clean: sem legenda narrativa queimada, sem SRT por padrão, narração TXT |

Regras de composição: um foco por cena, acento amarelo com parcimônia, hierarquia badge → headline → subline, CTA sem aparência de botão, sem UI de pagamento.

## 3. Sistema de identidade de arte de feed (separado)

O próprio `frame.md` separa os dois sistemas:

- **Cores:** verde-petróleo `#073f40`, menta `#c8efe1`, papel `#f6faf7`, dourado discreto.
- **Logo:** monograma MS com tesoura em placa verde-petróleo, filete menta, ~15% da largura, topo central.
- **Tipografia:** sem serifa geométrica, pesada e arredondada.
- **Formato:** arte quadrada compartilhada (mesma peça nas duas redes), CTA neutra "Conheça o Marca Salão".
- **Produção:** ComfyUI08 + guard de proveniência (`marcasalao_media_guard.py`).
- **Regra explícita:** "Não misturar a paleta escura do vídeo com o teal/menta da arte de feed no mesmo quadro."

As duas referências de qualidade publicadas mais recentes confirmam esse padrão: [2026-11-01 — troca de profissional](../../../marcas/marcasalao/posts/2026-11-01-troca-profissional-combinado/README.md) e [2026-10-31 — conforto também é cuidado](../../../marcas/marcasalao/posts/2026-10-31-conforto-tambem-e-cuidado/README.md) (parede verde-petróleo, MS/tesoura, menta, CTA neutra).

## 4. A divergência central: NS-001 usa a paleta de feed no vídeo

| Fonte | O que determina | Quando |
| --- | --- | --- |
| Registro de aprovação da NS-001, decisão 4 | Identidade **opção A**: identidade pública verde-petróleo/menta/branco, MS/tesoura nas artes | 24/11/2026 |
| `frame.md` | Vídeo usa paleta escura `#121620`/`#F5C107`; não misturar com teal/menta | 27/11/2026 |

As peças v2.7 e v2.8 seguem a opção A: `primaryColor #025C5D`, `backgroundColor #EDFCF7`, fundo claro, tipografia grande em petróleo. Ou seja, **a peça aprovada e a peça mais recente usam o sistema de feed dentro do vídeo**, exatamente o que o `frame.md` posterior proíbe.

Isso não é descuido de produção: é conflito de decisões datadas. O `frame.md` é posterior e normativo para vídeo; a decisão 4 é específica da NS-001 e anterior. **Nenhuma das duas revoga a outra explicitamente.** Precisa de decisão do titular:

- **A)** NS-001 é exceção aprovada (petróleo/menta) e o `frame.md` vale para as próximas campanhas;
- **B)** NS-001 migra para o `frame.md` (paleta escura) e a decisão 4 é substituída;
- **C)** o `frame.md` passa a admitir a paleta pública no vídeo (exige revisão de tokens e regressão de renders).

## 5. Tipografia

| Camada | Declarado | Renderizado |
| --- | --- | --- |
| `frame.md` e `brand-kit.json` | Arial bold | As composições HyperFrames e a peça editorial usam **Arimo** (OFL 1.1) local |
| Artes de feed | sem serifa geométrica pesada | conforme arte aprovada |

O uso de Arimo é desvio declarado, não nova regra (registrado na leitura da HF-004 e no inventário de licenças N-001). Consequência comercial: "Arial" é marca de terceiro; se a peça for distribuída, a licença do glifo efetivamente entregue é a que importa.

## 6. Componentes e templates

| Componente | Onde | Regra |
| --- | --- | --- |
| `headerOverlay` | `brand-kit.json` | 170 px, `MARCA SALAO` + badge, substitui o rótulo legado |
| Card de hook | `frame.md` | fundo escuro, headline grande, pergunta que espelha a dor |
| Prova na interface | `frame.md` | captura real com `highlightId`, UI é a estrela, não cobrir |
| Endcard | `frame.md` | headline de convite + domínio, sem botão |
| Chips de status | `frame.md` | cores funcionais (confirmado/aguardando/concluído) |
| Composições HyperFrames | `renderers/hyperframes/compositions/marca-salao/` | tokens do brand-kit, `check` obrigatório |
| Arte de feed | ComfyUI08 | workflow08, uma chamada de imagem, guard de proveniência |

## 7. Tom de voz e limites

- Claro, prático, profissional; frases curtas; uma ideia por frase; PT-BR natural.
- Sem jargão técnico, sem números sem fonte, sem promessa de resultado.
- Veta: automático/automatizado, WhatsApp, SMS, lembrete, 24 h, redução de faltas, zero faltas, no-show, faturamento garantido, agenda sempre cheia, "meu salão".
- Não simular botão/adesivo clicável; não mostrar pagamento/checkout.

## 8. Divergências encontradas (com evidência)

| # | Divergência | Evidência | Gravidade |
| --- | --- | --- | --- |
| I-1 | Dois sistemas visuais coexistindo (vídeo escuro × feed petróleo/menta) | `frame.md` × artes publicadas | estrutural, já documentada |
| I-2 | NS-001 usa a paleta de feed no vídeo, contra o `frame.md` | `campanha-v28.editorial.json` (`#025C5D`/`#EDFCF7`) × `frame.md` | **decisão pendente** |
| I-3 | "Arial" declarado, Arimo entregue | `brand-kit.json` × composições | licenciamento |
| I-4 | Interface mostra "Meu Salão"; campanha diz "Marca Salão" | auditoria de identidade NS-001 §2.3; site ao vivo | decisão D1 |
| I-5 | `brand-kit.json` não tem arquivo de logo; as artes usam MS/tesoura | `brand-kit.json` × posts publicados | baixo (composições usam asset do ComfyUI) |
| I-6 | Narração v2.8 cita "Studio Bella" | `ns001_roteiro_001_v28_studio_bella_narracao.txt` | editorial |
| I-7 | CTA em imagem "Conheça a agenda…" × CTA de feed "Conheça o Marca Salão" | briefing NS-001 §12 × regra de arte quadrada | aceitável por formato; registrar |

## 9. Matriz de identidade para as próximas campanhas

Legenda da coluna "Decisão": **técnica** = correção objetiva, sem escolha de gosto; **estética** = direção de marca, exige titular; **registro** = apenas documentar o que já existe.

| Elemento | Regra atual | Material existente | Divergência | Decisão |
| --- | --- | --- | --- | --- |
| Paleta de vídeo | `frame.md`: fundo `#121620`, acento `#F5C107` | v2.7/v2.8 usam `#025C5D` / `#EDFCF7` | I-2: peça usa o sistema de feed no vídeo | **estética** — D-N3 (exceção, migração ou revisão do frame) |
| Paleta de feed | verde-petróleo `#073f40`, menta `#c8efe1`, papel `#f6faf7` | 17 posts publicados, incluindo as 2 referências | nenhuma nos posts recentes | registro — manter |
| Tipografia | `frame.md` e `brand-kit.json` dizem "Arial" | composições entregam Arimo (OFL 1.1) | I-3: nome do contrato ≠ glifo entregue | **técnica** — registrar a família real e a licença; não é escolha estética |
| Logotipo | headerOverlay `MARCA SALAO` no vídeo; monograma MS/tesoura no feed | asset do ComfyUI; `brand-kit.json` sem arquivo de logo | I-5: logo não está no brand-kit | **técnica** — incluir ponteiro/proveniência do asset |
| Header | `#0E121C`, 170 px, badge `AGENDAMENTO ONLINE` | composições HyperFrames | nenhuma | registro — manter |
| CTA na imagem | "Conheça o Marca Salão" (neutra, sem botão) | v1 usa "Conheça a agenda do Marca Salão" | I-7: CTA antigo por formato | **editorial** — aceitável na v1; novas peças seguem a regra vigente (D-N5) |
| Nome comercial | Marca Salão na vitrine; Meu Salão é a experiência/PWA | site diz "Meu Salão" em todas as páginas | I-4: transição não explicada no destino | **estética/negócio** — D-N3 e D1 do checklist canônico |
| Studio Bella | salão fictício de demonstração | capturas, fixture e narração da v2.8 | I-6: nome na fala pública | **editorial** — D-N4 (remover ou declarar) |
| Legendas | modo clean: sem legenda queimada, sem SRT por padrão | v1 e v2–v2.7 com legenda queimada; v2.8 clean | legado × política | **técnica** — v2.8 é o padrão; v1 exige exceção escrita |
| Áudio | 0 faixas (`-an`) | todos os masters NS-001 verificados com 0 áudio | nenhuma | registro — manter |
| Hierarquia visual | badge → headline → subline; um foco por cena | composições e artes | não medida nesta rodada | **estética** — revisão visual humana |
| Formatos | 9:16 1080×1920@30; derivados por perfil | masters NS-001 1080×1920@30 | nenhuma | registro — manter |

**Separação obrigatória:** trocar "Arial" por "Arimo" no contrato é correção **técnica** (o glifo entregue é Arimo/OFL); escolher entre a paleta escura do `frame.md` e a paleta petróleo/menta da NS-001 é decisão **estética** do titular. A primeira não muda a aparência; a segunda muda.

## 10. Checklist de identidade para homologação

- [ ] Objeto da campanha definido (v1 × v2.8) e paleta correspondente escolhida.
- [ ] Nenhuma ocorrência visual de "Meu Salão" fora do overlay, quando a regra for substituir.
- [ ] "Studio Bella" ausente de textos públicos, ou presença aprovada como demonstração.
- [ ] Logo/monograma conforme a arte de referência (MS/tesoura no feed; header no vídeo).
- [ ] Tipografia com licença adequada ao uso comercial.
- [ ] CTA sem botão desenhado; domínio correto (`marcasalao.com.br`).
- [ ] Claims conferidos contra `guardrails.json` e contra a matriz de veracidade.
- [ ] Áreas seguras respeitadas no 9:16 e nos derivados.
- [ ] Aprovação visual humana registrada por versão exata.

## 11. Decisões necessárias

1. **I-2 / §4:** NS-001 é exceção (opção A) ou migra para o `frame.md`?
2. **I-4:** manter overlay ou atualizar a identidade na origem (D1 de `docs/checklist-decisoes-titular.md`)?
3. **I-3:** adotar "Marca Salão Sans" como nome da família ou manter o apelido "Arial" no contrato?
4. **I-6:** autorizar menção ao Studio Bella na comunicação pública?

Nenhuma foi decidida por esta operação.
