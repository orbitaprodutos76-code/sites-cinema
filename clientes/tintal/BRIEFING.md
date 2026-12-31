# Tintal: site modelo de empresa de pintura (EUA, em inglês)

Marca inventada, para mostrar a prospects e trocar pelo nome do cliente.

## Fazer para outro cliente
1. Copie esta pasta para `clientes/<slug>/`.
2. Edite **só** `abertura/cliente.js`: nome curto, nome completo, logo, telefone, WhatsApp, cidade e promessas.
3. Rode `node gerar.js` (uns 40 segundos). Ele regrava o vídeo do celular, as imagens, o relevo e as gotas, e monta a pasta `pronto/`, que é a que vai para o ar.
   - Na primeira vez no PC: `npm install && npx playwright install chromium`.
   - Mudou só telefone, cidade ou promessas: `node gerar.js --so-montar`.

- **Nome curto:** de 2 a 9 letras; acento e espaço saem sozinhos. Se não servir, a abertura usa a primeira palavra do nome completo que couber. O completo vai no menu, no título da aba e no rodapé.
- **Quebra no celular:** com 5 letras ou mais, o nome vai em duas linhas (SIL / VA, BRUSH / WORK).
- **Cena do rolo no computador:** nome com L começa na letra L; sem L, a tinta desce e faz a curva.
- **Rodapé:** o aviso de amostra da Cinematic Sites é fixo. Com telefone de verdade, ele passa a dizer que não é o site oficial da empresa.
- **Promessas:** começam neutras. Só entra licença, seguro ou garantia que o cliente confirmou.

- **Conceito:** a tinta do nome pinta a casa. A pessoa pinta com o cursor e escolhe a cor.
- **Paleta:** branco quente, azul `#1a3bd0` no comando, apoio em verde `#1c5a47`, terracota `#b9563a` e ocre `#dfa32a`. **Uma cor de tinta por vez.** Seis cores juntas foi testado e reprovado (pouco profissional).
- **Fonte:** Archivo (uma família só).
- **Ordem das cenas:** abertura, linha de tinta, troca de cor, partes da casa, dentro de casa com as cinco qualidades, antes e depois, perguntas, orçamento.
- **Regra de vida:** nada parado e quase tudo responde ao mouse ou ao dedo. Sem interação, a tinta brinca sozinha.
- **Celular nunca roda a tinta completa ao vivo.** A primeira versão travou num celular real. Celular e tablet usam vídeo na queda da tinta e, depois, `toque.js`: relevo das letras já pronto e uma passada só por quadro. Sem placa de vídeo, `leve.js` usa imagens prontas. O computador usa `tinta.js` e `linha.js` e cai sozinho para a leve se ficar lento.
- **Já reprovado:** seis cores juntas, nome em fita de pintor, primeira tela com tinta que segue o dedo ou o mouse, casa solta depois do formulário.
- **Primeira tela é vitrine:** só bonita, sem brincadeira. A pessoa escolhe a cor e pronto.
- **Celular simples usa `camadas.js`** (Moto G05 abria tudo parado): o mesmo filme feito com imagens prontas, sem placa de vídeo e sem depender de vídeo. Entra sozinho em Android com até 4 GB, em placa fraca, quando o desenho ao vivo passa do tempo ou quando o aparelho derruba a placa. `#camadas` no endereço força esse modo; `#vivo` força o outro. Peças: `fontes/camadas.py` e `fontes/camadas.js`. Conferir com `fontes/fita.js`.
- **Animações desligadas no aparelho:** o site respeita e mostra o botão "Play the animation".
- **Passada curta também troca de cena** (antes voltava para trás).
- **A casa inteira só aparece na abertura e na troca de cor.** Nas partes a câmera está na varanda; no antes e depois, num canto da fachada; perguntas e orçamento não têm casa.
- **Rolos presos à rolagem** (cenas 2 e 5): o rolo segue o dedo, nos dois sentidos, com velocidade máxima para a passada de polegar não atropelar. As outras cenas do celular continuam no tempo delas.
- **Cena 5:** rolo largo, uma passada só, revela cinco qualidades. São exemplo: trocar pelas reais do cliente (o rodapé avisa). Rolo em `fontes/rolo_largo.py`, parede em `fontes/camadas.py`.
- **Todo celular em pé usa as camadas a partir da cena 2.** O forte só tem a tinta ao vivo na abertura.
- **Letra aumentada no aparelho:** título e texto ficam em fluxo (`.topo`). Conferir com 1,3x.
- **Palco único** (`abertura/palco.js`): cor, partes, dentro, antes e perguntas acontecem na mesma tela, em plano-sequência. A casa fica parada; a tinta cai, cobre e escorre, e a câmera entra pela porta.
- **Reprovado:** onda de tinta em imagem passando entre as cenas. Travava no celular e ficou com cara de PowerPoint.
- **Linha de tinta:** caminho com cantos marcados (aprovado), faixa grossa com textura e respingos; o texto fica sempre dentro dela. Rolo com cabo de madeira, pontas redondas e peso na curva.
- **No celular, cada passada de dedo para numa cena** e a animação roda inteira no tempo dela (classe `passo`). Presa à rolagem, a passada de polegar atropelava tudo: 0,4 s por animação. Conferir com `fontes/toque.js` e `fontes/corrida.js`.
- **Rolagem:** só uma tela desenha por vez, e ela congela enquanto está só entrando ou saindo. A nitidez é escolhida antes e nunca muda com a página em movimento. Medir com `fontes/rolar.js`.
- **Foto da casa em alta:** `fontes/nitida.py` amplia e `fontes/ativos2.py` gera as texturas.
- **Sempre à vista:** botão de orçamento e WhatsApp.

## Pastas
- `abertura/`: o site modelo completo, com as oito cenas funcionando (abrir por servidor local).
- `storyboard/`: as oito cenas em imagem.
- `fontes/`: imagens de origem e scripts que geram os quadros.

## TODO
- Correções do senhor nas animações.
- Montar o site em Astro a partir de `template/`.
- Contato: fica em `abertura/cliente.js`. Sem número, o WhatsApp abre com a mensagem pronta e a pessoa escolhe para quem mandar. O telefone (407) 555-0134 é fictício.
- Conferir num Moto G05 e num iPhone de verdade.
- Fotos, avaliações, licença e garantia: só do cliente real. No site modelo, a cena de avaliações virou "Good questions".
