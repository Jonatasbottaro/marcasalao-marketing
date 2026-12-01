# Receitas do pipeline

## Sequência comum

1. Validar o `VideoRequest` e o manifesto do projeto.
2. Registrar a direção criativa em `direcao-de-cenas.md`.
3. Gerar `storyboard.json` com `beatPlan` contínuo.
4. Compor HTML e sidecars `.motion.json`.
5. Executar marca, lint/check e motion.
6. Renderizar com o wrapper local, somente vídeo e `-an`.
7. Executar `verify-delivery.py` sobre a entrega final.
8. Colher revisão visual e comercial humana antes de qualquer publicação.

## Reel / Short

- Geometria de referência: 1080×1920, 30 fps.
- Perfil do pedido: `instagram-reels-video`, `facebook-reels-video` ou `youtube-shorts`.
- Cenas curtas; hook, demonstração e CTA.
- Manter elementos essenciais fora das áreas de interface da plataforma.
- Entrega: MP4 limpo, PNGs de prova e TXT de narração em `04-legendas/`.

## Post quadrado

- Geometria de referência: 1080×1080.
- Um foco por cena; hierarquia badge → headline → subline.
- Não simular botão clicável na imagem.
- Entrega: MP4 limpo quando houver motion, PNGs e TXT de narração.

## Horizontal / carrossel

- Horizontal de referência: 1920×1080.
- Carrossel 1:1 ou 4:5 deve respeitar o perfil efetivamente autorizado no manifesto.
- Não reutilizar enquadramento vertical sem revisar crop e áreas seguras.
- Entrega: artefatos do perfil, provas PNG e roteiro externo.

## Evidências técnicas

Registre comando, perfil, duração esperada/medida, geometria, fps, contagem de streams e resultado dos gates. Guarde logs necessários em `.workspace/logs/<tarefa>/`, dentro da raiz. Essas evidências comprovam apenas os casos executados.
