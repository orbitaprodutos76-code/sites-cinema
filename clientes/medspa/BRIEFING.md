# Med spa ("A Capa"): site modelo, em inglês, para os EUA

Marca inventada. É um molde: nome e logo mudam muitas vezes. O pedido original está em `PROMPT.md`.

**01/01/2027: a versão da seda em 3D foi reprovada** ("não parece profissional", "fraco", "muito 3D"). Regra que fica: **fotografia real, zero 3D**. A versão antiga está no histórico do git.

## Fazer para outro cliente
1. Copie esta pasta para `clientes/<slug>/`.
2. Edite **só** `abertura/cliente.js`: nome curto, nome completo, logo, telefone, WhatsApp, cidade, tratamentos e promessas.
3. Rode `node gerar.js`. É instantâneo e não precisa instalar nada além do Node. Monta a pasta `pronto/`, que vai para o ar.
- **Nome da capa:** até 14 letras, com espaço e acento. O tamanho se ajusta sozinho.
- **Logo na capa:** `logoNaCapa:true`. Precisa ser claro e ter fundo transparente (SVG ou PNG).
- **Tratamento novo:** `{nome:'Brows',texto:'...',foto:'fotos/brows.webp'}`. Sem foto, usa uma genérica.

## Ideia
Capa de revista: o nome da clínica é o título da capa e a cliente passa na frente dele. A luz de janela liga todas as fotos.

## Visual
- Café `#1e1714`, rosé `#e8c4b8`, rosé bem claro `#f6e9e2`. Champanhe `#c9a36a` só nos botões.
- Bodoni Moda nos títulos, Instrument Sans no resto.
- Todas as fotos passam por `fontes/fotos.py`: nada fica mais frio que bege.

## Fotos
Banco gratuito Pexels, números 6663585 (capa), 6663568, 6663374, 6663360, 6663567, 6663578, 6663592, 6663596, 5069609 e 7581577. São modelos, não clientes: o rodapé avisa.
**TODO antes de vender:** trocar pelas fotos do próprio cliente quando houver, conferir a licença na página de cada foto, e confirmar com ele os textos da primeira visita (preço por escrito, começar no mesmo dia).

## Etapas
- [x] 1. Visual parado: seis cenas, com fotos reais.
- [ ] 2. Capa animada, com aprovação no celular do senhor.
- [ ] 3. Movimento no resto do site.
- [ ] 4. Pente-fino.

## Conferir
`node fontes/telas.js <pasta>` fotografa o site em seis tamanhos (precisa do playwright). `fontes/capa.py` e `fontes/fotos.py` tratam as fotos originais (pasta `g/`, `pip install opencv-python-headless`).
