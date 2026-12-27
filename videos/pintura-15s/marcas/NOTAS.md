# As marcas do filho: rascunho em movimento

**REPROVADO em 27/12:** o dono não gostou da maquete nem de ter recomeçado do zero. Ver `../gota/ORDEM.md`.

15 s, 9:16, uma tomada só. Serve para julgar história, câmera e animação. **Não é a imagem final.**

| Tempo | O que acontece |
|---|---|
| 0 a 2,1 s | A sombra do menino cresce dos 3 aos 6 anos; a mãe risca cada marca no batente |
| 2,1 a 3,3 s | A fita azul cobre as marcas |
| 3,3 a 4,2 s | O balde com o nome do cliente cai no banquinho |
| 4,4 a 8,1 s | A câmera sobe presa ao rolo, vira no alto e desce com ele. A tinta só existe onde ele passou |
| 7,9 a 8,9 s | A fita agarra, cede e solta. As marcas estão lá |
| 8,2 a 11 s | O menino, com 7, volta, fica na ponta do pé, a mãe risca o 7, ele comemora |
| 11 a 12,9 s | Um recuo só: o quarto vira uma casa de boneca numa mesa |
| 12,3 a 15 s | O rolo gigante pinta o nome; telefone e "Free estimate" na base |

## Arquivos
- `movimento_marcas.py`: todo o tempo, em segundos. Rodar sozinho mostra a velocidade da câmera.
- `sombras.py`: as poses das duas sombras. `cena.py`: a cena. `folha.py`: quadros lado a lado.
- Trocar de cliente: `props.json` (nome, telefone, serviço, chamada). `NOME="..."` no ambiente testa outro nome.

## Rodar
`python cena.py PASTA 480 12 12 0-179` (pasta, largura, amostras, quadros por segundo, quadros). Precisa de Python 3.13 e `bpy==5.3.1`. Quadro pronto é pulado.
