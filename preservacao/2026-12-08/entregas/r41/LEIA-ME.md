# LEIA-ME — R4.1 Candidato C — Motion Comercial

Missão autônoma R4.1: refinar o Candidato B (motor Studio/HyperFrames, 25s, 5 cenas) em uma versão com motion design comercial elevado, mantendo identidade, técnica e política VIDEO CLEAN. Este pacote é uma **proposta para avaliação humana** — nada foi publicado, agendado ou mesclado.

## O que comparar

1. Abra `02-candidato-c/candidato-c.mp4` (a proposta) e `01-candidato-b/candidato-b.mp4` (referência) lado a lado.
2. Use `05-comparativo/comparativo-b-c-painel.png` para uma leitura rápida frame a frame (t = 2, 8, 13, 18, 23 s).
3. Leia `05-comparativo/comparativo-b-c.md`: 11 critérios técnicos/editoriais + 7 metas qualitativas, cada nota justificada com evidência concreta. A meta de criatividade (8) **não foi atingida** — nota 7 declarada honestamente, com justificativa.
4. Consulte `04-roteiro/storyboard-r41-candidato-c.md` para entender as intenções de movimento por cena e `04-roteiro/ressalvas-identidade-r41.md` para os limites assumidos na reinterpretação da captura.
5. Verifique integridade com `sha256sum -c 07-hashes.sha256`.

## O que mudou em relação ao B

- Captura da agenda ampliada e reenquadrada (ocupação de tela mensurada por fração de pixels luma>60: ex. t=2s 3,1%→16,2%; t=18s 2,4%→14,3%).
- Revelações tipográficas com stagger por linha e entradas +0,35s/scene-relative, completas ≤+1,0s.
- Destaque de região (highlight scale) na linha "Ana Souza" na cena 2.
- CTA reescalonada com pílula amarela dominante + subline de categoria (o domínio já existia no B como texto cinza; o C aumenta escala e hierarquia).
- Batida de respiro ~0,7s entre cenas mantida (intencional e consistente).
- 144 tweens, 0 dead zones, apenas transform/opacity (sem animação de layout).

## O que NÃO mudou

- Duração (25s), resolução (1080×1920@30), política sem áudio, narração por cena em TXT separado.
- Dados do produto, textos editoriais aprovados, paleta/tipografia canônicas (gate validate-brand exit 0).
- Capturas são de ambiente de demonstração com marcação; nenhuma captura falsificada.

## Pendências conhecidas

- Aprovação visual, editorial e comercial: **pendentes do titular**. Nenhum teste técnico substitui essa revisão.
