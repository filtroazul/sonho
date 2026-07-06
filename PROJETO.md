# encontro — projeto (fonte de verdade)

> sonho em aquarela. site-presente, iPhone-first (retrato), arquivo único (`index.html`, canvas 2D).
> **LER ISTO PRIMEIRO.** o motor já roda com quadros rotulados no lugar da arte. conforme você
> for fazendo os grids/fundos no ChatGPT, é só salvar em `img/` com o nome certo — encaixa sozinho.

## como testar
abrir `index.html` no navegador (ou Safari do iPhone). segurar a tela = dirigir. no campo, botões ◀ ▶ = andar.

---

## a história (fases)
1. **start** — tela "um sonho que eu tive com você" + botão *começar*.
2. **estrada (drive)** — carro **vermelho** cruzando da direita p/ esquerda; dá pra ver **2 meninas + pai (moreno)** dentro. usuário **segura pra dirigir** (só segue em frente). legenda flutua.
3. **transição** — fade branco de sonho.
4. **chegada** — carro estaciona em frente à **casa** no campo de **girassóis**. família desce; **meninas entram na casa**; **pai fica**.
5. **campo (a pé)** — usuário controla o pai (◀ ▶). girassóis balançam na brisa, pó de sonho no ar, **legendas flutuam**. mais à frente **ela** aparece — vestido azul-escuro esvoaçando.
6. **aproximação** — bloco de texto sobre ela. você chega perto, **ela se vira** pra você (grid). bloco final (o mais emocionante).

---

## ASSETS a fazer no ChatGPT
salvar tudo em `encontro/img/`. estilo: **aquarela de sonho, colorida, traço bonito**. grids = todos os frames numa **única linha horizontal**, fundo **transparente** (PNG), personagem centralizado, mesmo tamanho de célula.

### fundos (aquarela larga, PNG, ~2000×1400, podem repetir na horizontal)
| arquivo | o que é |
|---|---|
| `img/estrada.png` | estrada de campo ao entardecer/sonho, horizonte, céu suave |
| `img/campo.png` | **casa bonita no meio do campo de girassóis** (o coração da cena) |
| `img/ceu.png` | (opcional) céu separado p/ parallax |

### grids (folha 1 linha, PNG transparente) — nº de frames / fps já configurados no código
| arquivo | frames | célula (fw×fh) | o que anima |
|---|---|---|---|
| `img/carro.png` | 4 | 640×340 | carro vermelho de perfil, **rodas girando**, dá pra ver 2 meninas + pai moreno pelas janelas |
| `img/familia.png` | 6 | 320×360 | pai + 2 meninas **descendo do carro** |
| `img/meninas_anda.png` | 6 | 240×300 | as 2 meninas **andando** (vão pra casa) |
| `img/pai_anda.png` | 8 | 200×330 | pai andando de **perfil** (ciclo de caminhada) |
| `img/pai_parado.png` | 2 | 200×330 | pai parado (respiro leve) |
| `img/girassol.png` | 1 | 140×230 | um girassol (o código balança ele no vento) |
| `img/ela_idle.png` | 6 | 220×380 | **ela** de frente/¾, morena, cabelos longos, **vestido azul-escuro esvoaçando** ao vento |
| `img/ela_vira.png` | 6 | 220×380 | **ela virando** de costas→pra você (última pose = te encarando) |

> os números (frames/célula/fps) estão no topo do `index.html`, objeto **`ASSETS`**. se seu grid sair com outro tamanho, é só ajustar lá.

### áudio
- `img/`? não — `encontro/musica.mp3` (opcional). sem ele, toca um colchão sonoro sintetizado.

---

## TEXTOS (rascunho meu, no teu tom — **troque à vontade**)
ficam no `index.html`: `CAPTIONS` (linhas curtas que flutuam) e `BLOCOS` (passagens longas).

**tom (regra):** minúsculo, íntimo, sutil (ela não gosta de direto), alusão literária ligada a
ela e bem contextualizada, nada genérico, SEM TRAVESSÃO (—) e sem "ia slop". referências do
workspace: aquarela (Chagall/Platão), encontro-de-almas (anima/heliotropismo/girassol), e a
ref Azur Lira (lar=sensação, "quase sonho", reencontro após desencontros).

**legendas flutuantes (CAPTIONS) — agora mais DESTACADAS (maiores, creme, faixa escura atrás):**
- estrada: *"um sonho."* / *"um sonho que talvez ninguém mais tenha o privilégio de ter."*
- chegada: *"lar, no fim das contas, nunca foi um lugar. é essa vontade boba de querer voltar todo dia."*
- campo1: *"o vento daqui parece saber teu nome antes de mim."*
- campo2: *"cada girassol virou a cabeça. mas juro que não é o sol que eles procuram."*

**bloco quando ela aparece (BLOCOS.ela):**
> e então, no fim do campo, você. de vestido azul, daquele azul que o céu só tem coragem de vestir quando o dia se despede. o vento te rascunha e te apaga mil vezes por segundo, e mesmo assim nenhuma versão sua sai errada.

**bloco final, ela virando (BLOCOS.vira)** — alusão a Ovídio (a moça que virou girassol seguindo o sol; ela fez o contrário) + o recado do Iagho (futuro que supera os capítulos dolorosos, vitórias, lutas que ninguém viu):
> morena, de cabelos longos que o campo inteiro tenta imitar e não consegue.
> ovídio conta de uma moça que, de tanto mirar a luz, virou girassol... você fez diferente. carregou noite atrás de noite nas costas e ainda assim escolheu abrir virada pra frente...
> eu sei dos capítulos que doeram, os que ninguém leu, os que só você atravessou no escuro. por isso te faço um pedido quase de reza: que o teu amanhã fique tão bonito que envergonhe cada um deles...
> e se um dia parecer sonho bom demais pra ser verdade, lembra de agora. um sonho. e você, no meio dele, se virando pra mim.
> (texto integral no index.html, objeto BLOCOS)

---

## ⚠️ transparência dos grids
o ChatGPT exporta o "fundo transparente" como um **xadrez desenhado, RGB sem alpha**.
antes de usar, recortar o fundo (flood-fill nas bordas). script pronto: `_transp.py`
(mira xadrez CLARO: luminância alta). se o xadrez vier ESCURO (como o `girassois.png`),
recortar por **baixa saturação** (`sat<24`) em vez de luminância. `carro.png` e `girassois.png`
já recortados; originais em `img/*_src.png`.

## ✅ feito
- [x] `carro.png` (8 frames, pai+2 crianças, 8-bit) — recortado e ligado
- [x] `horizonte.png` (6 frames animados: sol/nuvens/capim) — vira o FUNDO animado (cobre a tela)
- [x] `girassois.png` (folha de 6 variantes) — recortado, aparado e ligado (sorteadas pelo campo, aterradas via bgY, balançam no vento)
- [x] `pai_anda.png` (8f, perfil olhando p/ ESQUERDA — código espelha p/ direita) — recortado e ligado. o "pai parado" REAPROVEITA um frame do pai_anda + respiro (o pai_parado gerado veio borrado/fundo cinza, foi descartado)
- [x] `campo.png` (campo de girassóis, opaco, largo 1983×793) — FUNDO que rola em parallax (`drawScrollBG`); não precisa tilear (imagem larga cobre a caminhada curta)
- [x] `chale.png` (sprite) — recortado limpo mesmo vindo em fundo cinza+brilho (o contorno preto sólido segurou o flood-fill). fica no início da caminhada e rola pra fora (parallax > fundo). o "pai_parado" borrado NÃO funcionou pq não tinha contorno; o chalé funcionou pq TINHA.
- [x] `ela_idle.png` (12f, vestido azul esvoaçando) + `ela_vira.png` (12f, de costas→de frente) — vieram em **fundo magenta chapado** (melhor jeito!), chroma-key removeu 100% limpo. ligadas: ela aparece no fim do campo, e ao chegar perto vira pra você + texto final.
- [x] `familia.png` (6f, crianças descendo do carro) + `meninas_anda.png` (6f, crianças andando pra casa) — magenta, cortadas e ligadas. chegada COMPLETA: carro para → crianças descem → andam e entram na casa → pai fica e parte pro campo.

## ✅✅ HISTÓRIA COMPLETA DE PONTA A PONTA
todos os grids feitos. fluxo inteiro rodando e verificado (estrada→chegada→campo→ela→vira→texto final).

## notas de layout (importante)
- **palco retrato**: o `resize()` prende tudo num retângulo retrato (aspecto clamp 0.42–0.60)
  centralizado. no PC = coluna centralizada c/ fundo escuro nas laterais (NÃO esticar o fundo
  retrato numa tela larga — era isso que deixava o horizonte cortado/ampliado feio).
- **grude no chão**: personagens sentam na estrada via `bgY(ROAD_FRAC)` (mapeia a fração
  vertical do frame do horizonte -> y na tela), não numa fração fixa de `H`. assim fica certo
  em qualquer proporção. usar o mesmo pra pai/meninas/ela/girassóis quando as artes chegarem.
- sprite do carro foi APARADO (sem vazio transparente) -> âncora = base nas rodas.

## 🔴 pendências / próximos passos
- [ ] `campo.png` — casa+girassóis (hoje o horizonte é usado como fundo temporário nas cenas a pé)
- [ ] ao colocar pai/meninas/ela: ancorar com `bgY(ROAD_FRAC)` (como o carro) pra não flutuar
- [ ] grids restantes: família descendo, crianças andando, pai andando/parado, ela idle, ela vira, girassol
- [ ] revisar/reescrever os textos (são rascunho)
- [ ] `musica.mp3` (opcional)
- [ ] ajuste fino de timing/escala depois que a arte real entrar

## notas de motor (pra referência)
- fases no `S.phase`: `start → drive → chegada → campo → campo2 → fim`.
- distâncias-gatilho no campo: `D_ELA` (ela aparece/bloco) e o passo extra até ela virar. mexer no topo do script.
- placeholder = quadro tracejado com o rótulo do asset; some sozinho quando o PNG existir.
