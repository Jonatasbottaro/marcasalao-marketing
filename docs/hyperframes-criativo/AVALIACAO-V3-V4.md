# Avaliação V3 × V4 — HF-004

**Data:** 28/11/2026. **Método:** inspeção de frames reais de HF-003.6 e HF-004.
**Escala:** 0 = inadequado; 1 = risco alto; 2 = fraco; 3 = aceitável com ressalvas;
4 = bom; 5 = atende plenamente ao critério. As notas são julgamento visual do agente,
não métrica automatizada nem aprovação humana.

## 1. Evidência comparada

- 20 frames: 0, 2, 6, 10, 14, 16,6, 16,8, 18, 22 e 23,9 s nos dois vídeos.
- 10 pranchas lado a lado e um contact sheet.
- Diretório local: `.workspace/tmp/hf004/comparison-hf0036-hf004/`.
- HF-003.6 é baseline histórico; não deve ser tratado como versão aprovada para reuso.

## 2. Quadro comparativo

| Critério | HF-003.6 | HF-004 | Leitura |
|---|---:|---:|---|
| Conformidade de UI financeira proibida | 0 | 5 | v3 expõe valores, pagamento e status financeiros; v4 usa cinco recortes seguros |
| Clareza da identidade de vídeo | 2 | 4 | v3 usa acentos teal e identidade demonstrativa ambígua; v4 adota paleta escura/amarela |
| Legibilidade do texto editorial | 2 | 4 | v4 tem headlines maiores e hierarquia mais consistente; ainda exige revisão em tela pequena |
| Prova do produto sem excesso de UI | 2 | 4 | v4 aproxima agenda, horário, detalhe e status; alguns recortes ficam pequenos |
| Continuidade de motion | 2 | 4 | v4 usa pan/zoom, foco e handoff; o baseline estático não realiza a intenção de câmera |
| CTA e encerramento | 3 | 4 | v4 tem wordmark e URL textual com hold; evitar aparência de botão |
| Zero áudio / VIDEO CLEAN | NE | 5 | ffprobe do v4 confirma uma stream de vídeo e zero áudio; áudio do v3 não foi avaliado |

`NE` = não avaliado por falta de evidência suficiente. Não há nota geral: os critérios
têm naturezas diferentes e a aprovação permanece humana.

## 3. Ganhos concretos do v4

1. **Contenção de risco:** remove da tela as áreas financeiras e de cobrança presentes
   no baseline. A melhoria principal é compliance, não apenas estética.
2. **Narrativa mais dirigida:** contexto → horário → detalhe → status → CTA, com cinco
   slots contíguos e seis tempos editoriais.
3. **Motion funcional:** typewriter, máscara, pan, push-in e foco aproximam a prova.
4. **Marca consistente:** header, paleta, tipografia e CTA mais próximos do contrato.
5. **Handoff interno:** a cena de agendamentos separa serviço/profissional/horário de
   status sem criar um sexto slot no host.

## 4. Riscos residuais

- **Tipografia:** Arimo é desvio temporário; Arial bold continua normativa.
- **Identidade demonstrativa:** referências a Studio Bella/Meu Salão na interface podem
  confundir a marca comercial. A decisão MKT-BRAND-001 permite demonstração fiel, mas a
  revisão editorial precisa confirmar o enquadramento.
- **Escala das capturas:** os recortes seguros priorizam compliance; em alguns frames a
  UI fica pequena. Validar legibilidade no celular, não só na prancha.
- **Transição 16 s:** revisar 16,6 e 16,8 s para ausência de vazio, duplicação ou corte.
- **Hook:** o destaque e a janela de produto disputam atenção; confirmar se a mensagem
  é lida antes do movimento.
- **Aprovação:** nenhuma nota acima registra aceite estético, editorial ou comercial.

## 5. Critérios de aceite humano

- [ ] Identidade Marca Salão inequívoca; demonstração de produto não vira claim de outra marca.
- [ ] Texto legível em 1080×1920 e em preview móvel.
- [ ] Nenhuma informação financeira, cobrança ou dado sensível visível.
- [ ] Motion fluido, sem saltos, vazios ou elementos cortados nos holds.
- [ ] CTA adequado e sem aparência de botão clicável.
- [ ] Aprovação estética, editorial e comercial registradas com revisor/data.

Até o preenchimento, HF-004 é rascunho interno. Ver [EVIDENCIAS.md](EVIDENCIAS.md) para
hashes e relatórios; [GUARDRAILS-VISUAIS.md](GUARDRAILS-VISUAIS.md) para os limites.
