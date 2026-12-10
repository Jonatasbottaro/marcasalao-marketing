# Multitrack Hub — preparação da segunda homologação

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Objetivo:** preparar uma segunda homologação que comprove o funcionamento multimarca, sem tocar no motor de render.
- **Natureza:** análise e plano. Nada foi renderizado, publicado ou alterado.

## 1. Identidade e posicionamento

| Item | Valor | Fonte |
| --- | --- | --- |
| Marca | Multitrack Hub | `tenants/multitrack-hub/brand-kit.json` |
| Monograma | `MH` | idem |
| Domínio | `multitrackhub.com.br` | idem |
| Assinatura | "CATALOGO, STEMS E RATEIOS ORGANIZADOS" | idem |
| Paleta | ciano `#06B6D4`, roxo `#8B5CF6`, verde `#22C55E`, fundo `#090D16` | idem |
| Tipografia | Arial bold | idem |
| Público | músicos e produtores que compram stems e participam de rateios | campanhas |
| Identidade visual | `marcas/multitrackhub/identidade-visual/` | repositório |
| Posts publicados | 11 campanhas em `marcas/multitrackhub/posts/` | repositório |

Duas referências de qualidade publicadas mais recentes: `2026-11-01-bpm-tom` e `2026-10-31-ensaie-as-transicoes`. Revalidar no Postiz antes de qualquer nova campanha.

## 2. Campanhas existentes

| Slug | Cenas | Duração | Gancho | CTA |
| --- | --- | --- | --- | --- |
| `camp-shorts-completo-multitrack-001` | 5 | 30,0 s | "CATALOGO, STEMS E RATEIOS ORGANIZADOS" | site oficial |
| `camp-multitrack-hub-002` | 5 | 30,0 s | "SESSOES E STEMS POR PROJETO" | site oficial |
| `camp-shorts-rateios-002` | 5 | 30,0 s | "RATEIOS ORGANIZADOS POR FAIXAS" | "Abra a seção Rateios no site oficial: multitrackhub.com.br/rateios" |
| `camp-shorts-stems-workflow-003` | 5 | 30,0 s | "STEMS POR INSTRUMENTO" | "Conheça os stems disponíveis: multitrackhub.com.br" |

Todas têm contrato validado, manifesto, SRT, narração TXT, storyboard e pacote social. **Nenhuma tem aprovação registrada.** Nenhum MP4 está versionado; nesta estação o diretório de arquivos está vazio.

## 3. Destinos e chamadas

- Site: `https://multitrackhub.com.br`; rateios: `https://multitrackhub.com.br/rateios`.
- Facebook: URL completa na legenda + "Acesse pelo link da descrição".
- Instagram: link na bio do `@multitrackhub`; tema rateios orienta abrir a seção Rateios pelo site.
- **Proibido** pelo guardrail do tenant: WhatsApp comercial, telefone comercial, faturamento/lucro garantido, "100% livre de licenciamento", download automático ilimitado.
- Não configurar WhatsApp/telefone comercial; não alterar Marca Salão nem anúncios.

## 4. O problema da faixa silenciosa

### 4.1 O que a auditoria registrou

As 14 campanhas da fábrica se dividem em 10 entregas com **0 streams de áudio** e 4 com **1 stream AAC silencioso** — exatamente as quatro da Multitrack Hub. O relatório da fábrica confirma, para as quatro: `audioStreams: 1`, `audioCodec: aac`, 30,0 s.

### 4.2 Mecanismo

`tools/preset_runner.py` injeta `anullsrc=channel_layout=stereo:sample_rate=44100` e codifica AAC 128 kbps **sempre que o tenant permite áudio e nenhum arquivo de áudio é passado** (`_audio_filter_chain`, `_build_render_command`). O guardrail da Multitrack declara `allowAudioTrack: true` — mas "permitido" é uma faculdade, não uma obrigação. O resultado é um MP4 que **declara ter áudio** e não tem som algum.

Há um segundo caminho legado com o mesmo padrão: `tools/edit_link_reel.py:91` usa `anullsrc` e declara a peça como "com áudio".

### 4.3 Por que isso importa

1. **Engana o QA por metadado.** `audioStreams = 1` passa a ser lido como "tem áudio" — quando o arquivo é mudo. É o oposto do que a política VIDEO CLEAN pede: "não confundir faixa silenciosa com narração gerada".
2. **Contradiz a documentação.** O calendário e o checklist descrevem essas peças como "com faixa de áudio própria (permitida pelo guardrail)". Não há faixa própria: há silêncio fabricado.
3. **Custo inútil.** Bytes e tempo de codificação para um stream que ninguém ouve.
4. **Risco de publicação.** Uma peça "com áudio" silenciosa pode ser publicada como se tivesse trilha, e a ausência de som só é percebida pelo público.

### 4.4 Evidência disponível e limite dela

| Evidência | Onde | Confirma |
| --- | --- | --- |
| Relatório da fábrica com `audioStreams: 1`, `aac` | `02-reels-shorts/deliveries/factory-report.json` | metadado |
| Código que gera o silêncio | `tools/preset_runner.py` (`anullsrc`) | causa |
| Guardrail que permite áudio | `tenants/multitrack-hub/guardrails.json` | política |
| MP4 para medir volume | **ausente nesta estação** | — |

Não foi possível medir `mean_volume`/`max_volume` porque nenhum MP4 da Multitrack está presente nesta estação. A conclusão de "silêncio" se apoia na causa no código (`anullsrc`, sem trilha de entrada) e no metadado; a medição direta fica pendente para a estação que tiver a mídia.

### 4.5 Opções (decisão técnica pertence à N-003)

| Opção | O que muda | Efeito |
| --- | --- | --- |
| **A — exportar com `-an` quando não houver arquivo de áudio** | `include_audio` só com trilha explícita | peça realmente muda; metadado honesto; compatível com VIDEO CLEAN |
| **B — falhar sem trilha** | erro explícito em vez de silêncio | força decisão de trilha; pode quebrar lotes existentes |
| **C — manter o silêncio e rotular** | documentação e QA passam a dizer "faixa silenciosa" | nenhuma mudança de código; o problema conceitual permanece |

Recomendação editorial: **A**. É a menor mudança de comportamento, elimina a ambiguidade e não impede uma trilha futura — quando houver trilha, ela entra normalmente. A implementação, os testes e a reexecução do tier de render são da N-003.

### 4.6 Impacto nas campanhas

| Grupo | Campanhas | Estado atual | Efeito de uma correção |
| --- | --- | --- | --- |
| Multitrack Hub | 4 (`camp-shorts-completo-multitrack-001`, `camp-multitrack-hub-002`, `camp-shorts-rateios-002`, `camp-shorts-stems-workflow-003`) | 1 stream AAC silencioso; nenhum master versionado | qualquer opção A/B exige **novo render** e novo hash; os arquivos atuais permanecem como histórico |
| Demais tenants | 10 | 0 streams de áudio | não são afetadas |
| QA e publicação | todas | `audioStreams: 1` pode ser lido como "tem áudio" | passa a valer `audio.source`/`ffprobe` como fonte de verdade |

Nenhuma campanha é publicada ou re-renderizada por esta operação; a mudança de comportamento vale para renders novos.

## 5. Formatos

| Perfil | Geometria | Uso nas campanhas |
| --- | --- | --- |
| `instagram-reels-video`, `facebook-reels-video`, `youtube-shorts` | 1080×1920, 30 fps | master e cópias |
| `youtube-video-horizontal` | 1920×1080 | derivado |
| `instagram-feed-image-square`, `facebook-feed-image-square` | 1080×1080 | derivado/estático |
| `instagram-feed-image-portrait`, `facebook-feed-image-portrait` | 1080×1350 | derivado/estático |
| `instagram-stories-image`, `facebook-stories-image` | 1080×1920 | estático |

O preset `shorts-completo` entrega 30,0 s; verificar duração e áreas seguras por perfil antes de publicar. SRT existe por exigência do fluxo legado (`requireSrt: true`) — não é requisito de VIDEO CLEAN e não deve ser tratado como obrigatório em produção nova.

## 6. Diferenças em relação ao Marca Salão

| Dimensão | Marca Salão | Multitrack Hub |
| --- | --- | --- |
| Política de áudio | proibido (`-an`) | permitido (opcional) |
| SRT | não exigido no modo clean (`requireSrt: false`) | exigido pelo fluxo legado (`true`) |
| Paleta | escura/amarelo (vídeo) + petróleo/menta (feed) | escura/ciano-roxo |
| Público | gestores de salão | músicos/produtores |
| Oferta | agenda/gestão | catálogo, stems e rateios |
| Destino | marcasalao.com.br | multitrackhub.com.br + `/rateios` |
| Guardrail de contato | sem WhatsApp/SMS | sem WhatsApp/telefone comercial |
| Nome de PWA | Meu Salão (PWA) | não se aplica |

A peça da Multitrack é, portanto, o melhor teste de **parametrização**: mesma fábrica, política de áudio diferente, oferta diferente, destino diferente.

## 7. Roteiro de teste para uma peça representativa (após a N-003)

Peça sugerida: `camp-shorts-rateios-002` — é a que tem CTA de destino mais específico (`/rateios`) e conteúdo com preço ("a partir de R$ 24,90") e vagas, que exigem conferência editorial.

| Passo | Ação | Critério de aceite | Evidência |
| --- | --- | --- | --- |
| 1 | Congelar o estado: commit, hash do contrato, política de áudio | base identificada | `git rev-parse`, SHA-256 do JSON |
| 2 | Decidir a política de áudio (§4.5) | opção A, B ou C registrada | registro de decisão |
| 3 | Renderizar com a política escolhida | 1080×1920, 30 fps, 30,0 s, 0 ou 1 stream conforme decisão | `ffprobe` |
| 4 | Conferir textos contra guardrails | 0 violações | `validate_text_against_guardrails` |
| 5 | Conferir preço e "vagas restantes" contra a fonte atual do site | valores vigentes ou remoção do dado | captura datada do site |
| 6 | Conferir CTA e destino | `/rateios` responde 200; URL completa no Facebook; bio confirmada | teste HTTP + perfil |
| 7 | QA visual humano | aprovado por pessoa identificada | registro com data |
| 8 | Pacote e ZIP | manifesto íntegro, `autoPublish: false` | `delivery_verify` |
| 9 | Registrar o resultado | aprovado/reprovado com motivo | este documento ou registro da campanha |

**Não** faz parte deste roteiro: publicar, agendar, criar rascunho externo, alterar o motor, gerar áudio.

## 8. Pendências

1. Política de áudio da fábrica (§4.5) — decisão técnica da N-003.
2. Medição do silêncio na estação com mídia disponível.
3. Aprovação editorial das 4 campanhas (nenhuma tem).
4. Verificação de preço e vagas contra o site (dados voláteis).
5. Confirmação do link da bio `@multitrackhub` e do mecanismo de `/rateios`.
6. Nenhum MP4 versionado: definir onde o master vive e como é transportado entre estações.

## 9. Questões editoriais pendentes

1. **Áudio:** a peça deve ser realmente muda (recomendação A) ou ter trilha licenciada? A política atual permite áudio, mas não obriga.
2. **Preço:** "a partir de R$ 24,90" e "vagas restantes" precisam de conferência na data ou remoção.
3. **CTA de rateios:** confirmar `https://multitrackhub.com.br/rateios` e o link da bio `@multitrackhub` antes de prometer acesso.
4. **Aprovação:** nenhuma das 4 campanhas tem aprovação editorial registrada; a segunda homologação não pode começar por elas sem sign-off.
5. **Identidade:** confirmar que os tokens do `brand-kit` (ciano/roxo, Arial) são os efetivamente entregues.
