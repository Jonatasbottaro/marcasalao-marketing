# Checklist de QA editorial — cinco camadas que não se substituem

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Uso:** marcar item por item, com evidência anexada. Item não verificado **não** é item aprovado.
- **Regra-mãe:** gate técnico verde, CI verde, `check` ok ou PSNR alto **não** são aprovação editorial, visual, comercial ou autorização de publicação (AGENTS.md; MKT-VIDEO-002).

## 1. As cinco camadas

| Camada | Pergunta que responde | Quem decide |
| --- | --- | --- |
| **QA técnico** | O arquivo é o que diz ser? | ferramenta (determinística) |
| **QA visual** | Dá para ler, entender e olhar sem erro? | pessoa |
| **QA editorial** | A peça diz o que foi aprovado, sem prometer o que não existe? | pessoa |
| **Aprovação comercial** | A oferta, o preço e a promessa podem ser feitos? | titular |
| **Autorização de publicação** | Pode ir ao ar, neste canal, nesta data? | titular, por escrito |

## 2. QA técnico (executável)

| # | Item | Como verificar | Fonte do critério |
| --- | --- | --- | --- |
| T-01 | 1 stream de vídeo, H.264, yuv420p | `ffprobe` | `frame.md` |
| T-02 | Geometria do perfil (1080×1920, 1920×1080, 1080×1080, 1080×1350) | `ffprobe` | catálogo de perfis |
| T-03 | 30 fps e duração igual à do manifesto | `ffprobe` | contrato do preset |
| T-04 | **0 streams de áudio** no Marca Salão | `ffprobe` | MKT-VIDEO-002 |
| T-05 | SHA-256 do MP4 igual ao do manifesto | `sha256sum` | `delivery_verify` |
| T-06 | Manifesto íntegro: artefatos, bytes, ffprobe, comando | leitura | `delivery-manifest.json` |
| T-07 | Narração TXT por cena/tempos, em `04-legendas/` | leitura | MKT-VIDEO-002 |
| T-08 | SRT **só** se solicitado ou campanha legada | conferência | MKT-VIDEO-002 |
| T-09 | Sem legenda narrativa queimada; sem banda reservada | inspeção de frames | MKT-VIDEO-002 |
| T-10 | Áreas seguras por perfil | medição/overlay | `safeAreas` do manifesto |
| T-11 | Textos contra `guardrails.json` | `validate_text_against_guardrails` | guardrails do tenant |
| T-12 | Nenhum caminho absoluto de máquina nos documentos/manifestos | busca | AGENTS.md |
| T-13 | `autoPublish: false` no pacote | leitura | política do projeto |
| T-14 | Sem PII real, credencial ou dado de cliente | inspeção | briefing §11 |
| T-15 | Disponibilidade de mídia declarada com estado (`versioned`/`local-only`/`missing`/`unverified`) e `checkedAt` | leitura do manifesto/checklist | [`CONTRATO-DISPONIBILIDADE-MIDIA.md`](CONTRATO-DISPONIBILIDADE-MIDIA.md) §4 |
| T-16 | **Texto visível em tela** (títulos, chips, microcopy, capturas) transcrito e validado contra o guardrail | transcrição de quadros + `validate_text_against_guardrails(..., check_ui_elements=True)` | guardrails do tenant; `frame.md` ("sem UI de pagamento") |

Comandos de referência (não substituem a leitura do resultado):

```bash
python tools/tenant_validator.py --tenant marca-salao --json
python tools/editorial_qa.py --all --json
python tools/release_audit.py --strict --json
```

## 3. QA visual (humano)

- [ ] Legibilidade a 360×640 e no aparelho: títulos, chips e CTA legíveis sem zoom.
- [ ] Contraste suficiente (texto claro sobre fundo escuro ou petróleo; nunca menta em texto longo).
- [ ] Hierarquia clara: um foco por cena; nada compete com a captura do produto.
- [ ] Nada essencial cortado, encoberto ou encostado nas bordas.
- [ ] Cortes sem quadro perdido, texto picado ou transição abrupta.
- [ ] Identidade correta: logo/monograma, header, paleta, tipografia.
- [ ] Sem botão/adesivo com aparência clicável.
- [ ] Movimento com função; nada que distorça a interface.
- [ ] Comparação com as duas referências de qualidade vigentes da marca.
- [ ] Texto em tela transcrito e conferido: nada vetado, nada de UI de pagamento, nada em inglês fora de contexto (T-16).

> O agente não aprova estética. `check` verde, OCR e correlação de frames são indícios objetivos, não veredito visual.

> **T-16 nasceu de um caso real.** A v2.8 chegou às rodadas de revisão com "No-show" a 144 px e chips "A pagar" na imagem, e nada disso foi visto, porque só o texto falado era auditado. Ver [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2 (F-08).

## 4. QA editorial (humano, com rastreabilidade)

| # | Item | Critério |
| --- | --- | --- |
| E-01 | A mensagem corresponde ao briefing e ao objetivo | §2/§8 do briefing |
| E-02 | Cada frase tem lastro na matriz de veracidade (A1–A22) | frase → linha "Sim" |
| E-03 | Nenhuma afirmação bloqueada (A12–A18, A20, A21) | lista da matriz |
| E-04 | Roteiro coerente: hook → prova → CTA, sem salto | storyboard |
| E-05 | Tom de voz: claro, prático, sem jargão nem sensacionalismo | [IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) §7 |
| E-06 | CTA explícito e compatível com o destino | ver NS001-CTA-E-DESTINO |
| E-07 | Destino responde 200, preserva UTM e cumpre o que o CTA promete | teste datado |
| E-08 | Adequação ao formato e ao canal (duração, proporção, áreas seguras) | catálogo |
| E-09 | Ausência de elementos incompatíveis (pagamento, WhatsApp, automação, "Meu Salão" quando vetado) | guardrails |
| E-10 | Nenhuma menção a salão fictício que confunda a oferta ("Studio Bella") sem aprovação | identidade §1 |
| E-11 | Consistência entre peça, legenda e texto de tela | comparação lado a lado |
| E-12 | Direitos dos assets: origem, licença, hash e recorte | `asset-manifest` / proveniência |
| E-13 | Dados fictícios plausíveis; nenhum dado real | fixture |
| E-14 | Aprovação humana registrada para **esta** versão | sign-off §7 |

## 5. Direitos e proveniência

- [ ] Toda mídia tem origem, licença e SHA-256 no manifesto.
- [ ] Recortes aprovados; capturas completas bloqueadas continuam bloqueadas.
- [ ] Nenhuma fonte, ícone ou trilha sem licença compatível com uso comercial.
- [ ] Tipografia: o glifo entregue (Arimo/OFL) é o licenciado, não o nome "Arial".
- [ ] Nenhuma imagem gerada sem registro no guard de proveniência (Marca Salão).
- [ ] Música/áudio: no Marca Salão não há; na Multitrack, a política de áudio foi decidida e registrada.

## 6. Aprovação comercial (titular)

- [ ] A oferta da peça é a oferta que a empresa quer fazer.
- [ ] Preço, plano e condição (quando citados) estão vigentes e são os praticados.
- [ ] Claims numéricos têm fonte atual e autorizada.
- [ ] Não há promessa de resultado, garantia ou automação não comprovada.
- [ ] O destino comercial é coerente com a promessa da peça.
- [ ] A campanha respeita o escopo autorizado (uma campanha, uma arte, dois rascunhos — quando for o caso).

## 7. Autorização de publicação (titular, por escrito)

| Campo | Obrigatório |
| --- | --- |
| Campanha / peça / versão | identificação exata |
| Hash do master | SHA-256 |
| Canal | Instagram / Facebook / YouTube / outro |
| Data e hora | com fuso |
| Texto final da legenda | aprovado, não "a definir" |
| Destino e UTM | URL completa conferida |
| Condição especial | legenda queimada, SRT, áudio etc. |
| Assinatura / registro | nome, data, onde está registrado |

Sem esse registro, a peça permanece **material de revisão**. Aprovação antiga não cobre versão nova.

## 8. Evidência mínima por camada

| Camada | Evidência a anexar |
| --- | --- |
| Técnico | saída de `ffprobe`, SHA-256, JSON do manifesto, log do gate |
| Visual | capturas de frames-chave + registro de quem revisou e quando |
| Editorial | checklist preenchido + matriz de veracidade aplicada + link do destino testado |
| Comercial | registro da decisão (e-mail, mensagem, documento datado) |
| Publicação | autorização com os campos da §7 + link público após publicar |

## 9. O que a automação cobre — e o que não cobre

| Automação | Cobre | Não cobre |
| --- | --- | --- |
| `tenant_validator` | contratos, textos contra guardrails | intenção, ironia, contexto visual |
| `editorial_qa` (7 lentes) | duração×SRT, legibilidade por contagem, paridade, guardrails, UTF-8, hooks×calendário, labels | estética, verdade comercial |
| `release_audit` (8 domínios) | integridade de entregas, pacotes, derivados, calendário, portal, higiene, empacotamento | aprovação editorial |
| `release_check` (9 gates) | regressão e higiene | decisão humana |
| `marcasalao_media_guard` | proveniência da arte de feed | qualidade da arte |

**Regra final:** nenhum item deste checklist se torna "aprovado" por ausência de erro automático.
