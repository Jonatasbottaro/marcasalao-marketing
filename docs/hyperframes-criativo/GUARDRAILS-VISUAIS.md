# Guardrails Visuais — HF-004

**Data:** 28/11/2026. **Aplicação:** Reel v4, post 4:5 e cards.
**Natureza:** gate técnico de marca; não equivale a aprovação estética ou comercial.

## 1. Fonte de verdade

Ordem de precedência: contrato normativo e decisões documentadas → JSONs de marca →
guardrails visuais → preferência do operador. Não editar a regra para fazer a peça passar.

- `tenants/marca-salao/frame.md`
- `tenants/marca-salao/brand-kit.json`
- `tenants/marca-salao/guardrails.json`
- [MKT-BRAND-001](../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md)
- [MKT-VIDEO-002](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md)

## 2. Marca e composição

**Obrigatório**

- Paleta escura `#121620` / `#222C40`, amarelo `#F5C107`, azul `#4F8CFF`, verde
  `#28B463`, textos `#F5F7FA` / `#B4C0D2`.
- Header `MARCA SALAO` e badge `AGENDAMENTO ONLINE`, com fundo `#0E121C`.
- Tipografia normativa Arial bold. Arimo local é desvio temporário sujeito a revisão.
- Hierarquia clara: badge, headline, subline e prova visual; um foco dominante por cena.
- CTA textual “Conheça o Marca Salão”; URL sem simulação de botão clicável.
- Identidade de produto fiel; não confundir Marca Salão, Meu Salão e Studio Bella.

**Proibido**

- Identidade teal/menta da arte estática no vídeo; troca de nome ou wordmark inventado.
- Cards financeiros, totais, cobrança, pagamento, “a pagar”, checkout ou cartão.
- Botões de WhatsApp, SMS ou telefone; promessas de recursos inexistentes.
- Símbolos/ícones que façam promessa que o texto ou a tela não comprova.
- Reduzir o texto até ilegibilidade para acomodar a UI ou um crop ornamental.

## 3. Claims

Não usar como benefício comprovado: “automático”, “automatizado”, “24h”, “WhatsApp”,
“SMS”, “lembrete”, “redução de faltas”, “zero faltas”, “no-show”, “aumento de
faturamento”, “garantia de faturamento” ou “agenda sempre cheia”.

O termo “Meu Salão” pode aparecer como identificação fiel da interface de
experiência/PWA na demonstração autorizada, conforme MKT-BRAND-001. Isso não autoriza
usá-lo como nome, CTA ou claim comercial da Marca Salão. O gate técnico atual aceita
o uso demonstrado; a revisão editorial deve confirmar que não gera ambiguidade.

## 4. UI e safe zone

- Reel vertical: 1080×1920; conteúdo essencial em `y 288–1248`, `x 120–888`.
- Abaixo de `y=840`, limite direito 780; reservar a coluna de controles da plataforma.
- Não usar exceção de layout para esconder texto cortado ou informação ilegível.
- O header pode ficar acima de `y=288` por design; o CTA e a prova não.
- Validar em frames reais, especialmente 0, 4, 8, 12, 16, 16,6, 16,8, 18 e 23,9 s.

## 5. Proveniência e privacidade

- Usar somente mídia autorizada com origem, hash e revisão registrados.
- No v4, os cinco recortes aprovados estão em `assets/provenance.json`.
- Captura completa e recortes iniciais rejeitados permanecem bloqueados.
- Não inserir nomes, telefones, valores ou dados de clientes reais em cards/demos.
- Não tratar `agentVisualInspection=passed` como aprovação humana.
- Não contornar o validador de proveniência com outro caminho de upload ou mídia repetida.

## 6. Motion e legibilidade

- Nenhum texto essencial pode entrar/sair parcialmente no hold final.
- Não animar o wrapper `.clip` do host; mover somente a câmera interna.
- Evitar saltos de layout, transições conflitantes e foco que esconda a informação.
- A mão entre as fases de agendamento não deve criar frame duplicado ou vazio.
- Filmes não podem depender de randomização, relógio ou estado de rede.

## 7. VIDEO CLEAN

- Zero faixas de áudio; `-an` na exportação.
- Sem narração, música, efeitos ou áudio original preservado.
- Sem legendas narrativas queimadas e sem SRT por padrão.
- Manter textos gráficos editoriais legíveis; a política não exige apagá-los.
- Entregar narração PT-BR separada em texto/TXT, por cena e tempo.
- Warning `film_silent` é esperado e não deve ser “corrigido” adicionando áudio.

## 8. Gate e liberação

Resultado técnico registrado do v4: `ok=true`, `technicalOnly=true`,
`humanReviewRequired=true`. Aprovações visual, editorial e commercial: `false`.

Um gate verde autoriza apenas a revisão. Publicação/agendamento exigem aprovação humana
explícita e registro de linhagem da mídia. A inspeção de pixels e a revisão de claims
continuam obrigatórias mesmo quando lint, contraste e motion passam.
