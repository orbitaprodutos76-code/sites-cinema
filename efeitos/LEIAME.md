# Efeitos de site (em construção)

Biblioteca de efeitos em movimento, cada um isolado, feitos em código nosso. A referência é só o movimento; nenhuma imagem, marca ou código de terceiros.

- `fx.js`: os 4 mantidos são `pedra`, `letras` (NOITE), `papel` e `relevo` (LUZ). Os outros deste arquivo foram reprovados e saem da página.
- `fx2.js`: massa (texto vira página), traco, atras, laco, ingresso, mundos, rasgo, dianoite, tema, rastro, comercial, quadro, neve.
- `fx4.js`: mergulho, tunel, lente, vidro, cortes, detalhes.
- `fx3.js` (3D): carga, estrada, blocos, corrente, roda, camadas, predio. Escritos, ainda sem conferência visual.
- Total: 4 + 26 = 30.
- Testar: `python3 -m http.server 8123` nesta pasta e `node shot.js <efeitos> 640 360 <andamentos>`.
- Cada efeito devolve `draw(p, t, m)`: andamento de 0 a 1, tempo em segundos, ponteiro ou nulo.
