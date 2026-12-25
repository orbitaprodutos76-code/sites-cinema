# Cachorro feito em código: onde parou

Parado por ordem em 25/12/2026, porque o roteiro novo não tem cachorro. **A prova não terminou.** São testes, não as quatro imagens pedidas.

**O que existe**
- `teste_em_pe_ampliado.jpg`: em pé, bolinha entre as patas, olhando para nós. Três vezes a escala do filme, 24 amostras.
- `teste_correndo_frente_ampliado.jpg` e `teste_correndo_lado_ampliado.jpg`: três vezes a escala, 16 amostras, ainda com ruído.
- Deitado na varanda: a pose existe, só vista em argila. Não foi renderizada no quintal.
- PNG transparente com sombra separada: o código está pronto, nunca foi rodado.

**Parece boneco?**
- Em pé, na escala do filme (cerca de 300 px de altura em 1080): passa por cachorro. Corpo, pelo, orelha e peso convencem.
- Ampliado três vezes, o rosto ainda entrega: a boca é escura e com falhas na borda, e a transição do focinho branco para a testa é reta demais.
- Correndo, o borrão está exagerado para a escala e esconde o corpo. Não dá para julgar por essas duas.

**Tempo medido**
- Montar o cachorro com 600 mil fios: 55 a 65 s por quadro. É a parte cara, e dá para guardar entre quadros.
- Render só do recorte ampliado: 140 s em pé (24 amostras), 18 e 36 s correndo (16 amostras).
- Quadro inteiro em 540, 16 amostras, com 400 mil fios: 24 s de render, 78 s no total.

Nada foi baixado: esqueleto, músculo, pelo, olho e nariz saem de `cachorro.py`, `escultura.py` e `pelo.py`.
