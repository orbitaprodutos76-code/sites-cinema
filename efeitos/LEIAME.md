# Efeitos de site

Trinta efeitos em movimento, cada um isolado, em código nosso. A referência é só o movimento; nenhuma imagem, marca ou código de terceiros. `three.min.js` é a biblioteca Three.js r128 (licença MIT).

- `fx.js`: pedra, letras (NOITE), papel, relevo (LUZ). São os quatro que o senhor salvou.
- `fx2.js`: desenho em duas dimensões e texto que vira página. `fx4.js`: luz, vidro e cortes. `fx3.js`: 3D leve.
- `dados.js`: nomes, minuto no vídeo, descrição e nota. `base.html`: a página. `build.py` junta tudo em `../saida/`.
- Cada efeito devolve `draw(p, t, m)`: andamento de 0 a 1, tempo em segundos, ponteiro ou nulo.
- Testar um efeito: `python3 -m http.server 8123` nesta pasta e `node shot.js <efeitos> 640 360 0,.5,1`.
