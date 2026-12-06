# 12 · Checklist de aprovação humana — R4

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026). Nenhum item abaixo pode ser marcado pela sessão autônoma: todos exigem revisão humana real. Aprovação técnica ou merge de código **não** equivale a aprovação editorial/comercial nem autorização de publicação.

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
| 7 | Arquivos finais | MP4 candidato **pendente de render pelo titular** (bloqueio documentado, procedimento de 1 clique pronto); demais arquivos íntegros e com hash verificado | [04-mp4-candidato.status.md](04-mp4-candidato.status.md); [10-hashes.sha256](10-hashes.sha256) | ☐ |
| 8 | Publicação não autorizada | Confirmar que nada foi publicado/agendado; publicação só após aprovação explícita registrada abaixo, pelo fluxo autorizado (Postiz/guard) | [13-registro-de-restricoes.md](13-registro-de-restricoes.md) | ☐ |

## Decisões editoriais pendentes (Fase F, abertas para o titular)

- [ ] **F-P1** — Cartão "Confirmado" exibe "Cliente não identificado" (anomalia de fixture); em peça comercial lê-se como defeito. Correção simples possível no manifesto, se autorizada.
- [ ] **F-P2** — Ícone de sino (notificações) visível no topo da CAP-03; a peça não alega notificação, mas pode ser lido como promessa.
- [ ] **F-P3** — Nome fictício de fixture "Mariana Silva" aparece como profissional (narração e interface).
- [ ] **F-B1** — Recorte de 309 px mantém a coluna de chips de pagamento fora do quadro (guardrail); exibir interface integral é decisão do titular.
- [ ] **P1 identidade** — Confirmar a paleta canônica para vídeo (escura vs petróleo/menta das artes de feed).

## Parecer técnico (sessão autônoma R4)

**GO PARA REVISÃO HUMANA**, com duas ressalvas objetivas:

1. O MP4 final ainda não existe — o render depende do titular (bloqueio de navegador da estação, documentado com 10 hipóteses refutadas no anexo 14). Todos os sub-gates não-navegador passaram; a verificação integral com navegador passou em 22:41 (pré-normalização).
2. As decisões F-P1/F-P2/F-P3 e a pendência de identidade P1 seguem abertas e são humanas.

Base do parecer: gates técnicos verdes (marca, lint, layout, motion, contraste, craft), revisão de 5 dimensões concluída ([11-revisao-tecnica.md](11-revisao-tecnica.md)), única correção elegível (F-P4) aplicada e provada, proveniência íntegra, vídeo 100% owned e VIDEO CLEAN.

## Recomendação editorial (não substitui a decisão comercial)

Sequência sugerida: render de 1 clique → conferência A2–A5 do MP4 real (áudio zero, legibilidade, áreas seguras na interface real) → decidir F-P1/F-P2/F-P3 (se corrigir F-P1, é uma mudança simples no manifesto e na mídia da cena 4) → aprovar/ajustar legendas → decidir identidade P1 → só então avaliar publicação. A recomendação editorial é da sessão autônoma; a decisão comercial é exclusiva do titular.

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
