# Manual Pratico - Video Studio Marca Salao

## Como abrir o Video Studio
1. Abra o terminal na raiz do projeto.
2. Execute: `python tools/video_studio.py --port 8765`
3. Abra no navegador: `http://127.0.0.1:8765`

## Como criar uma campanha
1. Na aba **Trabalhos & Projetos**, clique em **Criar novo trabalho**.
2. Escolha o projeto (ex.: Marca Salao) e o modelo.
3. Na aba **Planejamento**, preencha o briefing e importe/aplique a sugestao criativa.

## Como gerar ou importar imagens
1. Aba **Mídias** → crie uma ancora visual e um pedido de imagem.
2. Escolha o provedor: **Importacao manual**, **Simulador** (teste) ou **Google Gemini** (requer GEMINI_API_KEY).
3. Clique em **Gerar** e depois **Selecionar** o candidato.

## Como criar um post (Carrossel)
1. Aba **Carrosséis** → selecione o projeto e o destino.
2. Edite os cards (titulo, corpo, midia).
3. Clique em **Salvar trabalho** e depois **Exportar**.

## Como montar um Reel
1. Aba **Vídeos** → selecione o projeto e os destinos (9:16).
2. Edite as cenas (duracao, legenda, narracao, titulo).
3. Salve e exporte. Para modo VIDEO CLEAN, use `--clean` na CLI (branch feat/ns001-studio-bella-v2).

## Como salvar e retomar
- Clique em **Salvar trabalho** (canto superior direito).
- Feche o navegador e o servidor; ao reabrir, o trabalho esta na lista **Trabalhos recentes**.

## Como revisar
1. Aba **Revisão & Entrega**.
2. Confira as pecas exportadas e os textos por canal.
3. Aprove cada peca (`approved_for_local_delivery`).

## Como exportar o ZIP
1. Na aba **Revisão & Entrega**, secao **Montar e baixar pacote ZIP**.
2. Selecione as pecas aprovadas e clique em **Gerar ZIP de entrega**.

## Como identificar falhas
- O painel mostra **Última tentativa** (failed/interrupted) separada da **Última entrega válida**.
- Erros aparecem inline; a entrega anterior fica preservada.

## Como encerrar corretamente
- Feche o navegador.
- No terminal, pressione `Ctrl+C` para encerrar o servidor.
