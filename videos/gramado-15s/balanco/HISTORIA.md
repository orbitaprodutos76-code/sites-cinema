# O BALANÇO, 15 s: história e prova do cachorro

Substitui a versão de câmera parada, reprovada pelo dono do projeto: "sem graça, falta movimento de câmera, falta emoção".

**Em uma frase:** o quintal morreu e o cachorro parou de brincar; quando o gramado volta, ele volta junto.
**Sentimento:** saudade, e depois alegria. Todo plano serve a isso. Se um detalhe bonito tirar o olho do cachorro, ele sai.

| Tempo | O que se vê | O que se sente |
|---|---|---|
| 0 a 2 s | A gota já aprovada cai da folha seca, agora sobre uma bolinha de tênis velha, esquecida no assento de um balanço | Alguém brincava aqui |
| 2 a 4,4 s | A câmera está presa no balanço, que começa a se mexer sozinho com o vento. Quintal seco, tudo cinza. O cachorro deitado na porta é a única cor quente. Frase: He remembers. | Solidão |
| 4,4 a 6,2 s | A bolinha cai no mato. O balanço volta e a câmera recua. O cortador cruza ao fundo, o verde nasce atrás dele e corre até nós. O cachorro ergue a cabeça | Esperança |
| 6,2 a 8 s | O balanço avança para a casa enquanto o cachorro corre na nossa direção. Luz dourada, varanda acesa | Alegria |
| 8 a 10 s | A câmera se solta no ponto mais alto. Ele pega a bolinha e vem atrás de nós. Frase: Welcome back. | Alívio |
| 10 a 13 s | Sem corte, a câmera sobe. Ele corre ao lado do nome, e cada letra floresce quando ele passa | Encanto |
| 13 a 15 s | Ele deita ao lado do nome, abanando o rabo. Serviço, telefone, Free estimate | Confiança |

**Regras**
- Do quadro 60 ao 449 é um plano só, sem corte. `referencia/movimento_balanco.py` manda em tudo; `referencia/animatico_balanco.py` é o desenho de conferência.
- O cachorro nunca divide a cena com o cortador por perto: o cortador passa longe, e ele está na varanda.
- Saem SAME HOUSE. e NEW LAWN. As duas frases são texto em 2D.
- Por cliente continua mudando só o nome em flores e os textos.

## Primeira tarefa: provar o cachorro, só em imagem parada
É o maior risco do filme. Se ele parecer boneco, a emoção acaba. Provar antes de gastar com o resto.
- Porte médio, pelo curto a médio cor de mel, focinho e peito mais claros, orelha caída, sem raça óbvia. Uns 55 cm no ombro. Coleira simples, sem texto.
- Corpo com anatomia de verdade: peito fundo, barriga recolhida, cotovelo e jarrete no lugar certo, patas com dedos. Pelo com direção e comprimento variando por região. Olho úmido com brilho, nariz úmido.
- Nada baixado: modelo feito em código. Se concluir que não chega lá assim, diga com clareza. É uma resposta útil.

Quatro imagens a 540x960, 48 amostras, com a grama, a casa e a luz que já existem, na câmera de `movimento_balanco.py`:
1. Quadro 100: deitado na porta, cabeça nas patas, luz cinza.
2. Quadro 218: correndo de frente, com borrão de movimento, luz dourada.
3. Quadro 246: em pé na grama, bolinha entre as patas, olhando para nós. **A mais difícil e a que decide.**
4. Quadro 284: correndo de lado.
Mais um recorte de perto da imagem 3, em 1080, só do cachorro.

Entregar em `videos/gramado-15s/balanco/provas/`, com uma autocrítica curta e honesta e o tempo por quadro. Depois parar.
