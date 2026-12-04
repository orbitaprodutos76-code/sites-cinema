# Como os vídeos do portfólio foram feitos (para refazer ou fazer de outro cliente)

1. **Gravar o site quadro a quadro** (relógio falso do Playwright, 60 fps exatos, sem travada):
   `node captura.js <URL> <largura> <altura> <segundos> <pasta> planos/<plano>.json [escala]`
   - O plano diz quando rolar a página (`rolagem`), cliques (`eventos`), JS antes de gravar (`antes`), JS antes de carregar (`init`) e `fps`.
   - Os arquivos do repositório são servidos em `http://site.local/` (rota interna, sem servidor).
   - Sem placa de vídeo, 3D pesado custa ~20 s por quadro em 1080p: grave em 720p a 30 fps e amplie.
2. **Montar o trailer** (`comp.html` + `grava.js`): o roteiro em `roteiros/*.json` define as cenas (`clipe`, `card` = letreiro, `vitrine` = notebook + celular), com tempos ajustados às batidas da música.
3. **Codificar** (`monta.sh roteiro saida.mp4 musica.wav`): H.264, CRF 17, 60 fps, cor levemente reforçada, AAC 192k.

Músicas e licenças: `../LICENCAS.md`. Trechos usados: Epical Drums 02 a partir de 0:08 (Lord) e Epical Drums 05 a partir de 0:00 (Body Gym), normalizados a -14 LUFS.
Os caminhos absolutos dentro dos scripts apontam para a pasta temporária da sessão onde foram feitos; ajuste antes de rodar de novo.
