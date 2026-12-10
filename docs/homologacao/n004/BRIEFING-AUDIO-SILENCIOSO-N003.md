# Briefing técnico — áudio AAC silencioso na Multitrack Hub (para a N-003)

- **De:** operação N-004 · **Para:** operação N-003 (dona do motor de render)
- **Data:** 02/12/2026 · **Base do briefing:** `origin/main` @ `f07c1c9`
- **Natureza:** relato de defeito com reprodução, causa apontada e critérios de aceite. **Nenhuma linha de código foi alterada nesta branch.**

## 1. Sintoma

As quatro campanhas da Multitrack Hub saem com **1 stream de áudio AAC que não contém som**:

| Campanha | `audioStreams` | codec | duração |
| --- | --- | --- | --- |
| `camp-shorts-completo-multitrack-001` | 1 | aac | 30,0 s |
| `camp-multitrack-hub-002` | 1 | aac | 30,0 s |
| `camp-shorts-rateios-002` | 1 | aac | 30,0 s |
| `camp-shorts-stems-workflow-003` | 1 | aac | 30,0 s |

Fonte: `02-reels-shorts/deliveries/factory-report.json`. As outras 10 campanhas dos demais tenants têm 0 streams.

**Por que isso é defeito e não configuração:** `allowAudioTrack: true` significa "áudio é permitido neste tenant", não "todo vídeo deve ter faixa de áudio". O resultado atual é um arquivo que **declara** ter áudio e é mudo — o oposto do que a política VIDEO CLEAN pede ao dizer "não confundir faixa silenciosa com narração gerada".

## 2. Reprodução mínima (executada em 02/12/2026)

Sem renderizar campanha, o mecanismo se reproduz em 1 segundo:

```powershell
.workspace/tools/ffmpeg/ffmpeg.exe -y -f lavfi -i "color=c=black:s=64x64:d=1" `
  -f lavfi -i "anullsrc=channel_layout=stereo:sample_rate=44100" -shortest `
  -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 128k .workspace/tmp/n004/probe/silencio.mp4
```

Resultado medido (reproduzido em 02/12/2026 nesta estação):

```
stream 0: h264 (video)
stream 1: aac, 44100 Hz, 2 canais
mean_volume: -91.0 dB
max_volume:  -91.0 dB
```

Ou seja: **1 stream declarado, silêncio digital**. Qualquer QA que leia apenas `audioStreams` conclui "tem áudio".

## 3. Reprodução completa (para a N-003 executar)

```powershell
python tools/preset_runner.py --tenant multitrack-hub `
  --config tenants/multitrack-hub/campaigns/camp-shorts-rateios-002.json `
  --output-dir <RAIZ>/.workspace/tmp/n003/audio-repro
```

Conferir depois:

```powershell
.workspace/tools/ffmpeg/ffprobe.exe -v error -show_entries stream=index,codec_type,codec_name `
  -of csv=p=0 <arquivo>.mp4
```

Esperado hoje: duas linhas (`h264` e `aac`). Esperado depois da correção: **uma** linha (`h264`), se a opção A for adotada.

## 4. Causa apontada

| Local | O que faz |
| --- | --- |
| `tools/preset_runner.py:426` `_audio_filter_chain` | Com `audio_path=None`, injeta `-f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100` |
| `tools/preset_runner.py:458-466` `_build_render_command` | Se `include_audio` e **não** há arquivo de áudio, chama `_audio_filter_chain(None, …)` "garantindo 1 stream de áudio AAC válido" (comentário do próprio código) |
| `tools/preset_runner.py:1218` | O manifesto já registra `"source": "anullsrc"` — ou seja, **o manifesto é honesto** |
| `02-reels-shorts/deliveries/factory-report.json` | O relatório agregado publica `audioStreams: 1` e **descarta** `source`, apagando a nuance |
| `tools/edit_link_reel.py:91` | Segundo caminho legado com o mesmo padrão (`anullsrc`, 27 s) |

Conclusão: a decisão de "garantir um stream" foi deliberada em algum momento. O efeito colateral — metadado que engana o QA e contraria a política vigente — não foi previsto.

## 5. Comportamento esperado

| Opção | Regra | Manifesto | Efeito |
| --- | --- | --- | --- |
| **A (recomendada)** | Sem trilha explícita → exportar com `-an` | `audioStream: false`, `source: "none"` | peça realmente muda; metadado honesto |
| B | Sem trilha explícita e `allowAudioTrack: true` → **falhar** com erro claro | pipeline interrompido | força decisão de trilha; quebra lotes existentes |
| C | Manter `anullsrc` e rotular em todos os consumidores | `source: "anullsrc"` propagado | nada muda no arquivo; QA passa a ler `source` |

**Recomendação da N-004: opção A**, com a opção C aplicada de imediato como paliativo de leitura (propagar `source` para o relatório da fábrica e para os checklists), já que A depende de render.

## 6. Critérios de aceite

| # | Teste | Critério |
| --- | --- | --- |
| T1 | Tenant com `allowAudioTrack: true` e sem `--audio` | arquivo final com **0 streams** de áudio (opção A) |
| T2 | Tenant com `allowAudioTrack: true` e `--audio trilha.wav` | **1 stream** AAC, duração igual ao vídeo (±1 frame) |
| T3 | Tenant com `allowAudioTrack: false` | **0 streams**, qualquer que seja o argumento |
| T4 | Manifesto | `audio.source` coerente com o que existe no arquivo (`none`/`external`/`anullsrc`); nunca `anullsrc` com `audioStream: false` |
| T5 | Relatório da fábrica | `audioStreams` conta o que existe; `source` visível; nenhuma campanha muda aparece como "com áudio" |
| T6 | Regressão | as 10 campanhas hoje mudas continuam mudas; durações inalteradas |
| T7 | Suíte | testes de `preset_runner`, `factory_report` e `release_audit` passam (`python tools/run_tests.py --tier ...`) |

**Atenção a hashes:** remover a faixa de áudio muda o SHA-256 do MP4. Nenhum master existente deve ser sobrescrito; a mudança vale para renders novos. Os artefatos atuais permanecem como estão (histórico).

## 7. Não-objetivos

- Não alterar identidade, copy ou campanhas.
- Não gerar trilha, TTS ou música.
- Não mexer em `requireSrt` (assunto separado, P2-3).
- Não re-renderizar as 14 campanhas nesta operação.

## 8. Risco de não corrigir

1. **QA enganado por metadado** — `audioStreams: 1` é lido como "tem áudio".
2. **Publicação de peça muda travestida de peça com áudio** — o público percebe antes do time.
3. **Contradição documental** — calendário e checklists descrevem "faixa de áudio própria" que não existe.
4. **Custo inútil** — bytes e tempo de codificação para um stream inaudível.

## 9. O que a N-004 já fez e não fez

- **Fez:** documentou o sintoma, reproduziu o mecanismo em 1 s, mediu o silêncio (`-91,0 dB`), localizou os dois caminhos de código, definiu critérios de aceite.
- **Não fez:** não alterou `preset_runner.py`, `edit_link_reel.py`, contratos, schemas, workflows nem qualquer campanha.

## 10. Impacto nas campanhas

| Campanha | Hoje | Depois da opção A | Observação |
| --- | --- | --- | --- |
| `camp-shorts-completo-multitrack-001` | 1 AAC silencioso | 0 áudio; novo hash | exige re-render e nova aprovação |
| `camp-multitrack-hub-002` | 1 AAC silencioso | 0 áudio; novo hash | idem |
| `camp-shorts-rateios-002` | 1 AAC silencioso | 0 áudio; novo hash | idem; conferir preço/vagas |
| `camp-shorts-stems-workflow-003` | 1 AAC silencioso | 0 áudio; novo hash | idem |
| Outras 10 campanhas | 0 áudio | inalteradas | não são afetadas |

Nenhum arquivo histórico é sobrescrito: a correção vale para renders novos, e os masters atuais permanecem como registro.

## 11. Questões editoriais pendentes

1. A peça da Multitrack deve ser muda (recomendação A) ou ter trilha licenciada?
2. Se houver trilha, quem licencia, qual é a origem e como o manifesto registra `source: external`?
3. O SRT legado (`requireSrt: true`) continua obrigatório nessas 4 campanhas ou passa a valer VIDEO CLEAN?
4. Preço e "vagas restantes" de `camp-shorts-rateios-002` continuam válidos na data da publicação?
5. Nenhuma das 4 campanhas tem aprovação editorial; quem assina o QA?
