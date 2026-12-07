# Clientes

**Regra: todo site que criarmos mora aqui.** Nada fica só no PC, só num chat ou só num link do claude.ai.

Um diretório por cliente: `clientes/<slug>/`. Cada um tem um `BRIEFING.md` com dados da empresa, decisões, status e links.
Sites novos começam copiando `template/` (Astro). Os sites antigos, importados dos links do claude.ai, são HTML puro e abrem direto no navegador.

| Pasta | O que é | Status | Link publicado |
|---|---|---|---|
| `brasa-e-massa/` | Pizzaria a lenha (amostra para prospecção), Mineiros-GO | Amostra pronta | https://claude.ai/artifact/2akWtvhVaNkD3zvdu1WoMd |
| `forno-da-praca/` | Pizzaria (amostra) | Amostra pronta | https://claude.ai/artifact/QCHLnD3w3MxnxPpBX1gTX6 |
| `garimpados/shop/` | Garimpados Shop: vitrine streetwear de afiliados | **Importação incompleta** (ver BRIEFING) | https://claude.ai/artifact/CjEtxTL8PNBczB5P8AD6hQ |
| `garimpados/arara/` | Arara Garimpados (vitrine em arara) | Importado | https://claude.ai/artifact/1QrC3epavudKLUwbgAZ1Xq |
| `garimpados/provador-3d/` | Provador 3D (corpo + roupas em WebGL) | Importado | https://claude.ai/artifact/6vg9p3GsxTTYjffMhSwnzz |
| `garimpados/garimpos-do-chefe/` | Garimpos do Chefe (primeira versão da vitrine) | Importado | https://claude.ai/artifact/JFA8yjPDts7dWc8D78aerx |
| `fernanda-melo/` | Barbearia Fernanda Melo | Site completo v1 em aprovação (topo aprovado) | https://claude.ai/artifact/2VGMNqR3EGJL4pEGDk979n |
| `body-gym/` | Body Gym Academia (Mineiros-GO) | v9: site v8 + abertura acertada para celular (30/11) · abertura isolada: https://claude.ai/artifact/SiZfdtPofuUnTWTvBvRoEq | https://claude.ai/artifact/YbigACjfUkiwTn5zf8DWVZ |
| `body-gym-video/` | Reel do Douglas (Body Gym + PRETTO Consultoria) | versão nuvem v1: finais PRETTO e Body Gym, aguardando nota | https://claude.ai/artifact/N2zmXDJPuRB7ar9kTwRmdL |
| `lord-lumberjack/` | Barbearia Lord Lumberjack, Mineiros-GO | Abertura aprovada · site v6 em revisão | v7 (miolo novo): https://claude.ai/artifact/HBdrVruznsgLp9kYS2qgoG |

Peça ao Claude: *"novo site para <empresa>"*.
| `amostra-lanchonete/` | Chapa 77 (nome inventado), amostra de lanchonete PT/EN | Em produção: falta o lanche 3D escaneado | https://claude.ai/artifact/7gMyaqK1AnkHxHzCf8tja1 |
| `chapa-77-en/` | Chapa 77 em inglês, amostra para hamburguerias dos EUA (pedido por formulário + telefone, US$) | Amostra pronta | https://claude.ai/artifact/ReFKVgFBdvsDN5eRQbwVwS |
| `amostra-barbearia/` | Barbearia Irmão Nilton (nome confirmado), amostra de barbearia clássica, Mineiros-GO; serve para qualquer barbearia (dados no `CONFIG`) | Amostra pronta, fotos de banco (TODO) | https://claude.ai/artifact/3dtMvYPUGMNwXk8PnQSips |
| `amostra-academia/` | Aresta Academia (nome fictício), amostra genérica de academia para outras cidades (Jataí, Rio Verde…); papel claro + verde-limão + P&B, visual oposto ao da Body Gym; dados no `CONFIG` | Amostra pronta, fotos de banco (TODO) | https://claude.ai/artifact/UY3VQY6J9ezgirJ33JJPaR |
| `amostra-bunker-barbershop/` | Bunker Barbershop, Deerfield Beach FL (dono brasileiro), amostra EN a partir da `amostra-barbearia`; contadores que contam de verdade | Amostra pronta, aguardando nota | sem link (Artifact não publica marca real; prints em `prints/`) |
| `amostra-pao-brasil-bakery/` | Pão Brasil Bakery, Framingham MA (donos mineiros), amostra EN a partir da `chapa-77-en`; telefone à vista, balança do self-service | Amostra pronta, aguardando nota | sem link (Artifact não publica marca real; prints em `prints/`) |
| `amostra-restaurante-brasil/` | Restaurante Brasil, Pompano Beach + Boca Raton FL, amostra EN a partir da `chapa-77-en`; cardápio com fotos, buffet do dia e pedido para retirada | Amostra pronta, aguardando nota | sem link (Artifact não publica marca real; prints em `prints/`) |
| `previa-silvao/` | Silvão Barbearia, Rio Verde-GO (2 unidades; Barbara, gerente, pediu exemplo em 07/12); base amostra-barbearia em preto + ouro da logo, dados reais do Trinks | Prévia pronta, aguardando nota · vídeo 15 s + prints em `prints/` | sem link público ainda (ver `previas/README.md`) |
