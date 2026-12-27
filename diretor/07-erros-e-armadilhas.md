# 07. Erros e armadilhas

## Erros meus com o senhor (os que mais custaram)
| Data | O que fiz | O que aconteceu | Nunca mais |
|---|---|---|---|
| 11/12 | Animei a arte do cliente como foto com texto | *"Eu não quero que você pegue a imagem. Eu quero que você pegue o que tem dentro da imagem, melhore, amplie e coloque em outros ângulos."* | Recriar, nunca colar a foto |
| 11/12 | Três objetos 3D girando em fundo azul | *"a mesma coisa que qualquer mula com o claude code na mao faria"* | História antes de efeito |
| 12/12 | Letra imitando escrita à mão | reprovada | Só letra reta ou serifa |
| 13/12 | Som sintetizado em código | *"os sons eu nao gostei"* | Gravação real, com ok antes |
| 14/12 | Montei roteiro sem ele subir o esforço | *"não quero nada feito as pressas"* | Tarefa pesada: avisar e esperar |
| 20–21/12 | Site de guincho apressado, caminhão desenhado | nota 4 | Sem desenho simples |
| 23/12 | Levei "cinematic" ao pé da letra: claquete e estúdio | zero | Cinema é efeito e emoção |
| 25/12 | Aceitei câmera parada porque o briefing pedia | *"assisti enojado"* | Discordar na hora, por escrito |
| 25/12 | Aprovou 8 imagens; tratei como filme aprovado | parede amarela por 5 s, *"isso nao e nosso padrão"* | **Imagem aprovada não é filme aprovado.** Rascunho em movimento primeiro |
| 25/12 | Criei história nova para vídeo que já existia | *"Não criar uma nova história"* | Melhorar o que ele já gosta |
| 26/12 | Rascunho do voo, com câmera em 4 vaivéns | ele disse a outro chat que os dois vídeos estão longe do que queria | Um gesto de câmera por filme |
| sempre | Nota alta demais para o meu trabalho | ver arquivo 03 | Nota minha menos 3 |
| sempre | Prazo otimista | furou três vezes | Faixa, medido ou conta |

## Armadilhas do Blender e da nuvem
- **Tarefa de fundo morre em 2 h**, e a máquina pode sumir. Lotes de 8 min, commit e envio a cada bloco.
- **GitHub recusa arquivo acima de 100 MB.** Os blocos foram para `libx264 -preset slow -crf 14`, e o filme juntado para crf 16.
- **Poly Haven e ambientCG são bloqueados** na nuvem. Tudo é feito em código ou com arquivo do repositório.
- **A API do Blender muda.** Consulte `dir()` e os valores aceitos na versão instalada antes de escrever.
- **Chão em alturas diferentes:** o jardim novo do Mundo se Dobra fica 60 cm abaixo da rua. Se misturar os dois mundos, aparece degrau.
- **Camada cortada pela própria janela:** a nuvem de palha apareceu com borda reta. Rode `bordas.py`.
- **Poeira que some de uma vez:** apague aos poucos.
- **Semente fixa por quadro.** Sem isso a grama cintila.
- **Mistura de seco e verde por touceira, nunca por pixel**, e em luz linear, antes da cor. Por pixel vira cortina.
- **Touceira girada 180 graus** mostrou o lado errado: limite a rotação.
- **Gota:** apareceu com tampa preta no pescoço; depois parecia gema de ovo, depois enfeite de Natal. O que resolveu: reflexo do céu cinza, sem linha reta de horizonte, contorno que oscila, rabicho curto.
- **Fita crepe parecia pano**, depois vara dura. Precisa de espessura fina, cola clara, aderência que segura e solta aos poucos.
- **Tinta em círculo perfeito** denuncia o computador. Ela tem que descer com peso e desviar das peças.
- **Guidão do cortador** parecia mão cortada em sombra. Olhe a silhueta sozinha.
- **O N de NEW parecia R** na grama. Teste a letra de longe, em miniatura.
- **Amarelo no sol vira pêssego.** Há correção em `pintura-15s/filme.py` (`ombro` e `amarelo`).
- **Verde puxa para verde-limão** com sol forte. Meça contra a prova.
- **Rascunho e final com movimento diferente** não servem. O mesmo arquivo de movimento manda nos dois.

## Armadilhas do PC (3,8 GB de memória)
- Remotion e mundo 3D juntos não cabem na memória. Solução: mundo em quadros PNG, textos em outra camada, ffmpeg junta (`camadas.mjs`).
- ProRes falhou. Use sequência de PNG.
- Sem placa de vídeo: WebGL só com `--gl=swangle`, um processo por vez.
- Tirar foto e renderizar ao mesmo tempo dá quadro preto.
- **Cor muda entre PNG e MP4** se não converter bt601 cheio para bt709 de TV.
- Um intervalo de animação com início igual ao fim quebrou o quadro 528 a 600. Confira intervalos vazios.
- Disco enche rápido. Hoje há 12 GB livres. Veja o que é antes de apagar e só mexa nas pastas do projeto.
- O computador dorme e para a fila. O pedido para mantê-lo acordado foi negado uma vez.

## Armadilhas de trabalho
- Sessão da nuvem não abre pelo PC quando o Remote Control está ligado: precisou do celular dele.
- Cópia parcial do repositório trava em `git log` e `git ls-tree -l`. Use o endereço direto dos arquivos.
- Pergunta de múltipla escolha tem que deixar marcar mais de uma. Esqueci e ele reclamou.
- Mandar prévia por link do Netlify no celular foi sofrido. Arquivo único em HTML funcionou melhor.
- Site mandado como arquivo perdeu fontes e efeitos no celular do cliente. Teste no celular antes.
- Correção de cliente chegou depois do final pronto. Peça e confira nome, telefone e logo **antes** do render.
