# NS-001 — narração corrigida: três propostas para a v2.8

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Escopo:** texto falado da candidata v2.8 (4 cenas, 22,0 s). **Nenhum master, arquivo de produção ou peça aprovada foi alterado.**
- **O que este documento é:** três alternativas editoriais validadas contra os guardrails do tenant, prontas para escolha humana.
- **O que este documento não é:** aprovação, geração de áudio ou autorização de render.

## 1. Ponto de partida — e um achado que muda o diagnóstico

A auditoria anterior apontou a narração da v2.8 como portadora de uma violação real (`no-show`). A revisão de hoje encontrou algo mais preciso:

| Arquivo | Texto falado | Violações no texto falado | Violações no arquivo inteiro | Causa da diferença |
| --- | --- | --- | --- | --- |
| `ns001_roteiro_001_v28_studio_bella_narracao.txt` | usa "no-show" | 1 | 1 | o termo está na fala |
| `ns001_roteiro_001_v28_studio_bella_narracao_final.txt` | usa "não compareceu" | **0** | **1** | o termo aparece só na **anotação técnica** "(Confirmado → Concluído → No-show)" |

Verificação executada em 02/12/2026 com `validate_text_against_guardrails` do projeto, sobre os arquivos versionados.

Ou seja: o roteiro `_final`, escrito depois, **já corrigiu a fala**; o que ainda reprova é a nota de rodapé que descreve o chip da interface em inglês. Duas consequências:

1. **Editorial:** a fala do `_final` está limpa e é a base natural das propostas abaixo.
2. **Técnico (para a N-003):** o validador audita o arquivo inteiro, incluindo cabeçalho, tempos e anotações. Um roteiro com fala correta é reprovado por uma nota técnica. Isso é um falso positivo estrutural, não um erro de texto — registrado como pendência P2, sem alterar código nesta branch.

## 2. Regras que toda proposta precisa cumprir

Do `tenants/marca-salao/guardrails.json` e do briefing:

- **Termos vetados:** whatsapp, sms, lembrete, 24 horas/24h, automático e flexões, confirmação automática, envio automático, redução de faltas, zero faltas, no-show, aumento de faturamento, faturamento garantido, agenda sempre cheia, "meu salão".
- **Elementos de UI vetados:** pagamento, cobrança, "a pagar", checkout, cartão de crédito.
- **Promessas:** nada de resultado garantido, número de clientes, faturamento, redução de faltas ou "sistema completo".
- **Identidade:** "Marca Salão" é a marca da campanha; "Meu Salão" não entra na fala; "Studio Bella" é o salão fictício da demonstração e não deve ser confundido com a oferta (decisão D-N4).
- **Formato:** 4 cenas de 6/6/5/5 s, 22,0 s no total, sem áudio no MP4; esta narração é texto para síntese externa.

## 3. As três propostas

Todas com o mesmo mapa de cenas da v2.8: **C1** agenda da semana (0–6 s), **C2** status do atendimento (6–12 s), **C3** filtro por profissional (12–17 s), **C4** endcard (17–22 s).

### P-A — Operacional direta

Descreve o que está na tela, sem adjetivo. É a mais próxima do `_final` e a de menor risco editorial.

| Cena | Texto | Palavras | Fala a 140 ppm |
| --- | --- | --- | --- |
| C1 | "Na agenda da semana, cada atendimento mostra horário, serviço e status." | 11 | 4,7 s |
| C2 | "Confirmado, concluído ou não compareceu: o status de cada cliente num relance." | 12 | 5,1 s |
| C3 | "Filtre por profissional e acompanhe só os atendimentos dele." | 9 | 3,9 s |
| C4 | "Conheça o Marca Salão e organize seus atendimentos." | 8 | 3,4 s |

**Total:** 40 palavras · fala estimada 17,1 s · folga 4,9 s em 22,0 s.

### P-B — Pergunta do gestor

Abre com a pergunta que o gestor faz na segunda-feira; ancora a peça no problema antes de mostrar a tela.

| Cena | Texto | Palavras | Fala a 140 ppm |
| --- | --- | --- | --- |
| C1 | "Quem atende hoje e em que horário? Está tudo na agenda da semana." | 13 | 5,6 s |
| C2 | "Cada atendimento tem um status: confirmado, concluído ou não compareceu." | 10 | 4,3 s |
| C3 | "Selecione um profissional e veja a agenda dele." | 8 | 3,4 s |
| C4 | "Conheça o Marca Salão e organize a sua semana." | 9 | 3,9 s |

**Total:** 40 palavras · fala estimada 17,1 s · folga 4,9 s. Atenção: C1 é a mais apertada (5,6 s em 6,0 s) — exige locução a 140 ppm ou mais, sem pausa de entrada longa.

### P-C — Marca e síntese

Mais curta, com mais respiro; o endcard usa a chamada oficial do Instagram ("Conheça o sistema").

| Cena | Texto | Palavras | Fala a 140 ppm |
| --- | --- | --- | --- |
| C1 | "Sua semana inteira na tela: horários, serviços e status." | 9 | 3,9 s |
| C2 | "Confirmado, concluído ou não compareceu — cada atendimento, um status." | 9 | 3,9 s |
| C3 | "Escolha o profissional e acompanhe o dia dele." | 8 | 3,4 s |
| C4 | "Marca Salão. Conheça o sistema e organize sua agenda." | 9 | 3,9 s |

**Total:** 35 palavras · fala estimada 15,0 s · folga 7,0 s.

## 4. Comparação

| Dimensão | P-A | P-B | P-C |
| --- | --- | --- | --- |
| Fidelidade ao corte atual | alta (reescrita mínima) | média | média |
| Força de abertura | descritiva | **pergunta** | síntese |
| Risco de soar promessa | **baixo** | baixo | baixo |
| Ritmo/folga | equilibrado | apertado em C1 | **mais folgado** |
| Alinhamento com a chamada oficial | bom | bom | **alto** |
| Custo de troca | **baixo** (mais perto do `_final`) | médio | médio |
| Risco de virar "locução de tutorial" | baixo | **menor** | maior |

### 4.1 Avaliação nas dez dimensões editoriais

| Dimensão | P-A — Operacional direta | P-B — Pergunta do gestor | P-C — Marca e síntese |
| --- | --- | --- | --- |
| Tom comercial | descritivo, sóbrio; convite no fim | consultivo, começa pela dor | afirmativo, mais publicitário |
| Clareza | alta: cada frase descreve um elemento visível | alta: pergunta → resposta → prova | alta, mas mais abstrata na abertura |
| Naturalidade | **alta** (mais próxima do `_final`) | alta, com C1 apertada | média: "sua semana inteira na tela" é síntese, não fala espontânea |
| Adequação à marca | alta: prática, sem promessa | alta: fala do cotidiano do gestor | alta: reforça o nome, tom de campanha |
| Consistência com a imagem | **alta**: horário/serviço/status, chips e filtro | alta: a pergunta antecipa a agenda da semana | média: "semana inteira" pode soar maior que a cena |
| Adequação à duração | 17,1 s em 22,0 s; folga 4,9 s | 17,1 s; C1 usa 5,6 s de 6,0 s | **melhor folga**: 15,0 s; 7,0 s livres |
| Guardrails | 0 violações | 0 violações | 0 violações |
| Risco de afirmação não comprovada | **baixo** | baixo | baixo; "semana inteira" é o mais exposto |
| CTA | "Conheça o Marca Salão e organize seus atendimentos." | "Conheça o Marca Salão e organize a sua semana." | "Marca Salão. Conheça o sistema e organize sua agenda." |
| Custo de adoção | **baixo** (reescrita mínima do `_final`) | médio | médio |

## 5. Validação executada

```
python .workspace/tmp/n004/validate_proposals.py
```

Script local (não versionado), executado nesta estação em 02/12/2026. Resultado:

- P-A: 40 palavras, fala estimada 17,1 s, **0 violações**, 4 cenas dentro da janela.
- P-B: 40 palavras, fala estimada 17,1 s, **0 violações**, 4 cenas dentro da janela.
- P-C: 35 palavras, fala estimada 15,0 s, **0 violações**, 4 cenas dentro da janela.
- **RESULTADO: OK — 0 violações, todas as cenas cabem na janela.**

O script roda `tools.tenant_validator.validate_text_against_guardrails` com `check_ui_elements=True`, o mesmo caminho usado pelo validador do projeto. Ele lê apenas o texto falado; o alerta do §1 vale para o arquivo de roteiro com anotações.

## 6. O que falta para virar produção

1. **Escolha humana** de uma proposta (ou de uma mistura) — é decisão editorial, não técnica.
2. **Decisão D-N4** sobre "Studio Bella": nenhuma proposta cita o salão; a demonstração fica só na imagem. Se a menção falada for desejada, ela precisa de regra própria e nova validação.
3. **Decisão D-N2** sobre o destino: a fala de C4 não promete link, mas o destino precisa existir.
4. **Gravação externa** (CapCut/Canva): esta operação não gera áudio e o MP4 continua mudo, conforme MKT-VIDEO-002.
5. **Nova aprovação** do conjunto peça + narração para a versão exata — a aprovação de 24/11 não cobre o corte de 22 s.

## 7. Recomendação

**P-A** como escolha padrão: é a de menor custo de adoção (parte do `_final` já revisado), mantém o tom descritivo que a peça demonstra e não introduz nenhuma promessa nova. **P-C** se o objetivo for um endcard mais forte e uma locução com mais respiro — ao custo de uma abertura menos informativa. **P-B** só se o hook interrogativo for a aposta editorial da campanha, com atenção ao aperto da C1.

Nenhuma das três substitui a decisão do titular nem a aprovação da peça.
