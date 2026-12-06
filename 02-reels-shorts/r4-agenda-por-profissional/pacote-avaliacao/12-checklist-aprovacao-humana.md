# 12 · Checklist de aprovação humana — R4

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026; atualizado 06/12/2026 com o render do MP4 candidato). Nenhum item abaixo pode ser marcado pela sessão autônoma: todos exigem revisão humana real. Aprovação técnica ou merge de código **não** equivale a aprovação editorial/comercial nem autorização de publicação.

## Estado final desta rodada

**AGUARDANDO APROVAÇÃO DO TITULAR** — a campanha segue em `draft`; nada publicado, agendado, lançado em anúncio ou mesclado. Este pacote nunca deve ser descrito como "Publicado", "Aprovado comercialmente", "Pronto para campanha paga" ou "Autorizado para divulgação".

## Checklist dos 8 itens da missão

| # | Item | O que conferir | Evidência | ☐ |
| --- | --- | --- | --- | --- |
| 1 | Mensagem comercial | Hook-pergunta conecta com a dor (semana por profissional); promessa restrita ao que a interface mostra; sem claims proibidos (lembrete, automação, faturamento, no-show); ambiente de demonstração identificado | [11-revisao-tecnica.md](11-revisao-tecnica.md) §I.3 (gate de marca exit 0); [07-cta-e-destinos.md](07-cta-e-destinos.md) | ☐ |
| 2 | Identidade visual | Paleta canônica de vídeo (`#121620`/`#F5C107`/`#F5F7FA`/`#B4C0D2`), sem mistura com petróleo/menta de feed; header `MARCA SALAO` + badge; Arial do tenant | `revisao-de-identidade.md`; pendência P1 da auditoria NS-001 continua aberta (item C1 abaixo) | ☐ |
| 3 | Qualidade das cenas | Áreas seguras com 0 violações (`midia/composition-report.json`); deriva 6 px; cortes secos; contraste ok; correção F-P4 de cor aplicada e provada (YAVG 91,9051→94,9681) | [11-revisao-tecnica.md](11-revisao-tecnica.md) §I.1/I.2 e §6 | ☐ |
| 4 | Narração | TXT separado por cena e tempos (0–5–11–16–20–25 s), pt-BR sem glifos estranhos; nenhum áudio gerado no editor (política VIDEO CLEAN) | [03-narracao.txt](03-narracao.txt) | ☐ |
| 5 | CTA | "Conheça o Marca Salão" neutra no vídeo; domínio oficial verificado HTTP 200 em 05/12; sem botão clicável simulado; chamada por rede correta nos rascunhos | [07-cta-e-destinos.md](07-cta-e-destinos.md) | ☐ |
| 6 | Mídias e licenças | 100% owned (capturas próprias + derivados locais); sem material de terceiros; proveniência conferida em disco (script exit 0); dados pessoais inexistentes (fixture fictícia) | [08-midias-e-licencas.md](08-midias-e-licencas.md); `09-manifesto.json` | ☐ |
| 7 | Arquivos finais | MP4 candidato **existe** (render de 06/12/2026 pela Fila do Studio): conferir geometria/fps/áudio já medidos e as 4 ressalvas visuais; demais arquivos íntegros e com hash verificado | [04-mp4-candidato.status.md](04-mp4-candidato.status.md); [`quadros-amostra/`](quadros-amostra/); [10-hashes.sha256](10-hashes.sha256) | ☐ |
| 8 | Publicação não autorizada | Confirmar que nada foi publicado/agendado; publicação só após aprovação explícita registrada abaixo, pelo fluxo autorizado (Postiz/guard) | [13-registro-de-restricoes.md](13-registro-de-restricoes.md) | ☐ |

## Ressalvas do MP4 candidato (render de 06/12/2026)

O arquivo cumpre os critérios técnicos (1080×1920, 30 fps, 25,000 s, H.264, **zero faixas de áudio**, SHA-256 igual ao do manifesto). A inspeção dos 5 quadros em [`quadros-amostra/`](quadros-amostra/) encontrou quatro diferenças em relação ao roteiro aprovado — o render veio do adaptador `local-pipeline-render` (concat FFmpeg + títulos), não da composição HTML do Studio:

1. **Sem cabeçalho de marca** `MARCA SALAO` + badge → pesa no item 2.
2. **Sem sublines; CTA sem `marcasalao.com.br`** → pesa no item 5.
3. **Cena 4 ilegível** (cartão escuro mínimo, sem tipografia de status) → reprova o critério "placas de status na cena 4" do item 3.
4. **Sem movimento** (cortes secos + esvanecido no CTA) → o item 3 cobre áreas seguras/deriva, não animação.

Efeito sobre as decisões abertas: **F-P1** ("Cliente não identificado") **não aparece neste MP4** — o texto está legível só na cena 3; na cena 4 o cartão não é legível. **F-P2** (sino) e **F-P3** (nome da fixture) devem ser reavaliados sobre os quadros, não só sobre as mídias de cena.

## Decisões editoriais pendentes (Fase F, abertas para o titular)

- [ ] **F-P1** — Cartão "Confirmado" exibe "Cliente não identificado" (anomalia de fixture); em peça comercial lê-se como defeito. Correção simples possível no manifesto, se autorizada.
- [ ] **F-P2** — Ícone de sino (notificações) visível no topo da CAP-03; a peça não alega notificação, mas pode ser lido como promessa.
- [ ] **F-P3** — Nome fictício de fixture "Mariana Silva" aparece como profissional (narração e interface).
- [ ] **F-B1** — Recorte de 309 px mantém a coluna de chips de pagamento fora do quadro (guardrail); exibir interface integral é decisão do titular.
- [ ] **P1 identidade** — Confirmar a paleta canônica para vídeo (escura vs petróleo/menta das artes de feed).

## Parecer técnico (sessão autônoma R4)

**GO PARA REVISÃO HUMANA**, com duas ressalvas objetivas:

1. O MP4 candidato **existe desde 06/12/2026** (render do titular pela Fila do Studio, adaptador `local-pipeline-render`) e é VIDEO CLEAN nos números medidos. A versão construída sobre a composição HTML do Studio — com cabeçalho de marca, sublines e movimento — segue dependente do motor de navegador, bloqueado nesta estação (anexo 14, 10 hipóteses refutadas). Todos os sub-gates não-navegador passaram; a verificação integral com navegador passou em 22:41 de 05/12 (composição pré-normalização).
2. As decisões F-P1/F-P2/F-P3 e a pendência de identidade P1 seguem abertas e são humanas.

Base do parecer: gates técnicos verdes (marca, lint, layout, motion, contraste, craft), revisão de 5 dimensões concluída ([11-revisao-tecnica.md](11-revisao-tecnica.md)), única correção elegível (F-P4) aplicada e provada, proveniência íntegra, vídeo 100% owned e VIDEO CLEAN.

## Recomendação editorial (não substitui a decisão comercial)

Sequência sugerida: conferir os 5 quadros de [`quadros-amostra/`](quadros-amostra/) e o MP4 real (áudio zero já medido; falta julgar legibilidade cena a cena, em especial a 4) → decidir se o candidato atual basta ou se a peça deve sair do motor HyperFrames com cabeçalho de marca, sublines e movimento → decidir F-P1/F-P2/F-P3 (se corrigir F-P1, é uma mudança simples no manifesto e na mídia da cena 4) → aprovar/ajustar legendas → decidir identidade P1 → só então avaliar publicação. A recomendação editorial é da sessão autônoma; a decisão comercial é exclusiva do titular.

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
