# 12 · Checklist de aprovação humana — R4

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026; atualizado 06/12/2026 com o render do MP4 candidato). Nenhum item abaixo pode ser marcado pela sessão autônoma: todos exigem revisão humana real. Aprovação técnica ou merge de código **não** equivale a aprovação editorial/comercial nem autorização de publicação.

## Estado final desta rodada

**AGUARDANDO APROVAÇÃO DO TITULAR** — a campanha segue em `draft`; nada publicado, agendado, lançado em anúncio ou mesclado. Este pacote nunca deve ser descrito como "Publicado", "Aprovado comercialmente", "Pronto para campanha paga" ou "Autorizado para divulgação".

## Checklist dos 8 itens da missão

| # | Item | O que conferir | Evidência | ☐ |
| --- | --- | --- | --- | --- |
| 1 | Mensagem comercial | Hook-pergunta conecta com a dor (semana por profissional); promessa restrita ao que a interface mostra; sem claims proibidos (lembrete, automação, faturamento, no-show); ambiente de demonstração identificado | [11-revisao-tecnica.md](11-revisao-tecnica.md) §I.3 (gate de marca exit 0); [07-cta-e-destinos.md](07-cta-e-destinos.md) | ☐ |
| 2 | Identidade visual | Paleta canônica de vídeo (`#121620`/`#F5C107`/`#F5F7FA`/`#B4C0D2`), sem mistura com petróleo/menta de feed; header `MARCA SALAO` + badge; Arial do tenant | `revisao-de-identidade.md`; **no candidato B o header + badge aparecem nas 5 cenas** ([`quadros-amostra/hyperframes/`](quadros-amostra/hyperframes/)); pendência P1 da auditoria NS-001 continua aberta | ☐ |
| 3 | Qualidade das cenas | Áreas seguras com 0 violações (`midia/composition-report.json`); deriva 6 px; contraste ok; correção F-P4 de cor aplicada e provada (YAVG 91,9051→94,9681) | [11-revisao-tecnica.md](11-revisao-tecnica.md) §I.1/I.2 e §6; **cena 4 legível no candidato B** com placas Confirmado (16,5 s) e Concluído (19,5 s) | ☐ |
| 4 | Narração | TXT separado por cena e tempos (0–5–11–16–20–25 s), pt-BR sem glifos estranhos; nenhum áudio gerado no editor (política VIDEO CLEAN) | [03-narracao.txt](03-narracao.txt); 0 faixas de áudio medidas nos dois MP4 | ☐ |
| 5 | CTA | "Conheça o Marca Salão" neutra no vídeo; domínio oficial verificado HTTP 200 em 05/12; sem botão clicável simulado; chamada por rede correta nos rascunhos | [07-cta-e-destinos.md](07-cta-e-destinos.md); **`marcasalao.com.br` visível na cena 5 do candidato B** | ☐ |
| 6 | Mídias e licenças | 100% owned (capturas próprias + derivados locais); sem material de terceiros; proveniência conferida em disco (script exit 0); dados pessoais inexistentes (fixture fictícia) | [08-midias-e-licencas.md](08-midias-e-licencas.md); `09-manifesto.json` | ☐ |
| 7 | Arquivos finais | **dois MP4 candidatos** (Fila 06:47 e motor HyperFrames 07:01), geometria/fps/áudio medidos nos dois; conferir o candidato B como peça; demais arquivos íntegros e com hash verificado | [04-mp4-candidato.status.md](04-mp4-candidato.status.md); [`quadros-amostra/hyperframes/`](quadros-amostra/hyperframes/); [10-hashes.sha256](10-hashes.sha256) | ☐ |
| 8 | Publicação não autorizada | Confirmar que nada foi publicado/agendado; publicação só após aprovação explícita registrada abaixo, pelo fluxo autorizado (Postiz/guard) | [13-registro-de-restricoes.md](13-registro-de-restricoes.md) | ☐ |

## Os dois MP4 candidatos (renders de 06/12/2026)

| | A · Fila (`local-pipeline`) 06:47 | **B · motor HyperFrames 07:01** |
| --- | --- | --- |
| Técnica | 1080×1920, 30 fps, 25,000 s, H.264, **0 áudio** | idem (perfil Constrained Baseline) |
| Cabeçalho `MARCA SALAO` + badge | ausente | **presente nas 5 cenas** |
| Sublines e domínio no CTA | ausentes | **presentes** (`marcasalao.com.br` na cena 5) |
| Placas de status da cena 4 | ilegíveis | **Confirmado (16,5 s) e Concluído (19,5 s)** |
| Microcopy "Ambiente de demonstração" | ausente | **presente** (cenas 2 e 4) |
| Revelações/esvanecidos | cortes secos | presentes (o frame de 18 s é meio de transição, não defeito) |

**Consequência:** o candidato **B é a peça para a sua revisão**; A permanece como material de reprodutibilidade e plano B operacional, caso o motor de navegador volte a falhar. Detalhes, hashes e quadros em [04-mp4-candidato.status.md](04-mp4-candidato.status.md).

**Correção de registro:** as "4 ressalvas" atribuídas ao MP4 em 06/12 pela manhã eram do **adaptador**, não da campanha — o render do motor as resolve. Uma delas estava errada de origem: "sem movimento" não viola nada, porque o pedido aprovado define `motionIntent: "none"` nas 5 cenas.

**O que passa a pesar na decisão editorial:** no candidato B lê-se com clareza o que antes só se adivinhava — o **sino** de notificações no topo da cena 2 (F-P2), o nome fictício **"Mariana Silva"** como profissional (F-P3) e **"Cliente não identificado"** nos cartões das cenas 3 e 4 (F-P1).

## Decisões editoriais pendentes (Fase F, abertas para o titular)

- [ ] **F-P1** — Cartão "Confirmado" exibe "Cliente não identificado" (anomalia de fixture); em peça comercial lê-se como defeito. Correção simples possível no manifesto, se autorizada.
- [ ] **F-P2** — Ícone de sino (notificações) visível no topo da CAP-03; a peça não alega notificação, mas pode ser lido como promessa.
- [ ] **F-P3** — Nome fictício de fixture "Mariana Silva" aparece como profissional (narração e interface).
- [ ] **F-B1** — Recorte de 309 px mantém a coluna de chips de pagamento fora do quadro (guardrail); exibir interface integral é decisão do titular.
- [ ] **P1 identidade** — Confirmar a paleta canônica para vídeo (escura vs petróleo/menta das artes de feed).

## Parecer técnico (sessão autônoma R4)

**GO PARA REVISÃO HUMANA**, com duas ressalvas objetivas:

1. **Não há mais pendência de render.** Existem dois MP4 candidatos, ambos VIDEO CLEAN nos números medidos: o da Fila (06:47, `local-pipeline`) e o do motor HyperFrames (07:01, composição real). O bloqueio de Chrome de 05/12 **não se reproduziu** na tentativa única autorizada — a causa-raiz continua não estabelecida, então o candidato da Fila permanece como plano B se o abort voltar. Todos os sub-gates não-navegador passaram; a verificação integral com navegador passou em 22:41 de 05/12 (composição pré-normalização) e o export de 06/12 rodou 103 s com `returncode` 0, sem cache de check emprestado.
2. As decisões F-P1/F-P2/F-P3 e a pendência de identidade P1 seguem abertas e são humanas.

Base do parecer: gates técnicos verdes (marca, lint, layout, motion, contraste, craft), revisão de 5 dimensões concluída ([11-revisao-tecnica.md](11-revisao-tecnica.md)), única correção elegível (F-P4) aplicada e provada, proveniência íntegra, vídeo 100% owned e VIDEO CLEAN.

## Recomendação editorial (não substitui a decisão comercial)

Sequência sugerida: assistir ao **candidato B** (`deliveries/hyperframes/…`, 25 s) e conferir os 7 quadros de [`quadros-amostra/hyperframes/`](quadros-amostra/hyperframes/) → decidir F-P1 (texto "Cliente não identificado", agora legível nas cenas 3 e 4), F-P2 (sino na cena 2) e F-P3 (nome "Mariana Silva" na cena 2) → aprovar/ajustar legendas → decidir identidade P1 → só então avaliar publicação. O candidato A não precisa de decisão: é material de reprodutibilidade e plano B de render. A recomendação editorial é da sessão autônoma; a decisão comercial é exclusiva do titular.

## Registro de aprovação

| Item | Decisão (aprovado / ajustado / reprovado) | Revisor | Data |
| --- | --- | --- | --- |
| Render MP4 | | | |
| F-P1 | | | |
| F-P2 | | | |
| F-P3 | | | |
| F-B1 | | | |
| P1 identidade | | | |
| Legendas FB/IG | | | |
| Publicação | | | |
