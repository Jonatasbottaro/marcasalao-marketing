# Handoff — Operação Resultado 04 — NS-001

Data: 24/11/2026. Natureza: consolidação técnica e evidência local. Nenhuma publicação, agendamento, rascunho externo, anúncio, merge, deploy ou alteração de site foi realizado.

## Raiz e Git

- `<RAIZ>` real: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Branch: `main`; HEAD local e remoto: `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`.
- Produção: `5412db4ec10396f54c3f797a4fc36be416b7dd94`, já integrada à `main` pelo merge `7e9c41c`.
- PR editorial #32: fechado e mesclado; merge commit `103b67ee3435147bea771cb72fe58ec49666f99d`.
- Não existe PR dependente da branch de produção; nenhum PR novo foi criado para evitar duplicação.
- Nenhum commit, push ou merge nesta operação. A `main` não foi alterada.
- A exclusão local `.workspace/` foi restaurada em `.git/info/exclude`; o `.gitignore` versionado não foi alterado.

## Evidências de CI e testes

- CI run `45462249227`, SHA `5412db4`: Ubuntu e Windows com conclusão `success`. Os artefatos do run são provas sintéticas NS-001/NS-002, não os MP4s finais.
- Platform local: 1.017 testes; 1.010 passaram, 0 falharam, 7 ignorados; 19.191,867 ms. Node local `v26.13.1` está fora do intervalo declarado pelo projeto; o CI oficial usa Node 22.
- Python com `REQUIRE_RENDER=1`: 45 testes, todos passaram, nenhum ignorado; 309,507 s. FFmpeg/FFprobe real `9.1-essentials_build-www.gyan.dev`; Python local `3.15.2` difere do CI 3.12.
- Os arquivos relevantes de `tools/render_local.py`, testes, validador local e workflow são idênticos entre `5412db4` e o HEAD testado.

## TC-01

- 9:16: `Fontsize=40`, `MarginV=270`, margens horizontais 40.
- 16:9: `Fontsize=22`, `MarginV=152`, margens horizontais 71.
- Estilo legado `SUBTITLE_STYLE` preservado.
- Cue aprovado de duas linhas renderizado em 9:16 ocupou `y=1577..1642`, dentro da faixa segura `1550..1650`.
- Vídeo 1:1 é rejeitado pelo contrato; 9:16 e 16:9 são suportados. Carrossel 1:1 usa outro caminho.
- Uma legenda artificial muito extensa renderizou cinco linhas em 9:16 e duas em 16:9. Isso não afeta a NS-001: seus nove cues já têm quebras manuais, no máximo duas linhas e até 45 caracteres por linha.
- Nenhuma correção de código foi feita e nenhum vídeo foi regravado.

## Pacote final e mídia

- O destino preparado é `.workspace/archives/ns001-resultado02/`.
- Ao consolidar este handoff, o destino estava vazio: nenhum ZIP, `review.html`, manifesto ou MP4 final foi disponibilizado nesta raiz.
- Portanto, não foi possível validar o ZIP, os hashes do pacote, os links relativos do `review.html`, os três MP4s, o FFprobe final nem a inspeção visual da peça.
- O SHA-256 documentado esperado para cada MP4 final é `78017b98a6f3268b0b25dec7c64106b809a5192360e3acd3a4457b35f2e7816d`; isso é referência documental, não verificação local nesta operação.
- SRT final conferido contra as cenas aprovadas: 9 cues, 47,0 s, máximo de duas linhas por cue e 45 caracteres por linha. SHA-256: `d75d62d385b1b08e93cf3c81f74fdc53354765c7196dc0f3827aa33c5b0260cb`.
- Narração separada SHA-256: `e317ff64a0ffef01de27a4e72883f3c977cd19a544303dd71a65da391d7fbf2c`.

## Aprovação e pendências

- O registro de aprovação corrobora produção da peça de revisão, não publicação.
- A resposta original da sessão de aprovação não está disponível no GitHub.
- Revisão humana do titular, decisão 7 (CTA/destino/bio/UTM), nome público oficial e coerência do destino continuam pendentes.
- Nada foi publicado, agendado ou enviado a rascunho externo.

## Métricas reais desta operação

- Novos renders de campanha: 0.
- Retrabalhos de campanha: 0.
- Novas chamadas de geração de mídia: 0.
- Intervenções humanas: 1 (o titular escolheu trazer o pacote para esta raiz).
- Bloqueio principal: pacote final ainda ausente no destino preparado.
- Detalhes em `metrics.json` e `tc01-evidence.json`.

## Limpeza e estado final

- Arquivos permanentes adicionados ao Git: nenhum.
- Arquivos versionados alterados: nenhum.
- Arquivos mantidos somente em `.workspace/`: `.workspace/logs/ns001-resultado04/` (esta evidência) e `.workspace/archives/ns001-resultado02/` (destino vazio).
- Worktrees criadas ou removidas: nenhuma; a worktree existente é somente a raiz principal e foi preservada.
- Ferramenta portátil usada: FFmpeg/FFprobe 9.1 em `.workspace/tools/ffmpeg/`, removida ao final.
- Temporários removidos: `platform/node_modules`, `platform/dist`, cache npm interno, `.workspace/tmp/ns001-resultado04`, assets/staging de teste, `.workspace/studio` criado pelos testes e caches Python criados pela operação.
- `.workspace/clones/salao02` e `.workspace/tmp/ns001-resultado05` não foram tocados.
- `git status --short`: vazio.
- `git worktree list --porcelain`: somente a raiz principal.

## Exceção do harness

O Qoder gravou automaticamente transcripts de comandos em `C:/Users/Usuario/AppData/Local/Temp/qoder-cli/...`; uma consulta WebFetch anterior também salvou página em `C:/Users/Usuario/.qoder/tmp/...`. Esses caminhos são gerados pelo harness, não foram usados como evidência do projeto e não podem ser redirecionados ou removidos pelo agente sem violar a regra de não escrever fora da raiz.

Confirmação: nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`, exceto os temporários automáticos do harness declarados acima.

## Próximo passo

Disponibilizar o ZIP ou a pasta `entrega-v1` em `.workspace/archives/ns001-resultado02/`. Sem isso, as tarefas de validação do pacote e inspeção visual permanecem bloqueadas; a revisão humana e a decisão 7 continuam pendentes.
