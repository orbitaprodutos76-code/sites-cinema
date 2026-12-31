# Med spa ("A Seda"): site modelo, em inglês, para os EUA

Marca inventada. Já nasce como molde: troca-se nome e logo muitas vezes. Pedido completo em `PROMPT.md`.

## Fazer para outro cliente
1. Copie esta pasta para `clientes/<slug>/`.
2. Edite **só** `abertura/cliente.js`: nome curto, nome completo, logo, telefone, WhatsApp, cidade, tratamentos e promessas.
3. Rode `node gerar.js` (uns 3 segundos). Ele esculpe o nome na seda e monta a pasta `pronto/`, que vai para o ar.
   - Na primeira vez no PC: `npm install && npx playwright install chromium`. Não precisa de programa 3D.
   - Mudou só telefone, cidade ou promessas: `node gerar.js --so-montar`.
- **Logo na seda:** `logoNaSeda:true` esculpe o logo no lugar do nome. Precisa de fundo transparente (SVG ou PNG).
- **Nome curto:** de 2 a 9 letras. O completo vai no menu, na aba e no rodapé.

## Como funciona
A seda foi rendida uma vez no Blender, **sem nome** (`base/seda-*.webp`), com o relevo dela guardado (`base/normais-*.webp`) e a posição do letreiro (`base/cenas.json`). `relevo.js` calcula volume, sombra e brilho das letras com a mesma luz. A animação da etapa 2 tem que seguir isso: vídeo da seda sem nome, nome esculpido por cima.

## Visual
- Café `#1e1714` no fundo, rosé `#e8c4b8` na seda e nos textos, champanhe `#c9a36a` só em luz e botão (letra café).
- Bodoni Moda nos títulos, Instrument Sans no resto.
- Reprovado por mim no caminho: laço de fita (cara de embalagem de presente). O botão prende a seda, como uma joia.
- Texto rosé nunca fica em cima da seda.

## Etapas
- [x] 1. Três imagens paradas e três nomes: OSELIA, MORANE, SELUNE.
- [ ] 2. Cena 1 animada, com aprovação no celular do senhor.
- [ ] 3. Site completo, seis cenas.
- [ ] 4. Pente-fino.

## Fontes
`fontes/dobras.py` simula o tecido, `molda.py` ilumina a seda do nome, `sala.py` e `feixe.py` fazem as outras cenas, `grau.py` dá o acabamento. Rodam com `pip install bpy`.
