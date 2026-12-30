# Como traduzir um jogo de MS-DOS

**Estudo de caso: Prince of Persia 2: The Shadow and the Flame (1993) em português do Brasil**

Tradução por @GuhClemente

Este é um tutorial avançado. Ele mostra o caminho inteiro, do arquivo fechado ao jogo em português, com os scripts que fizeram o trabalho. Os números e os exemplos são reais, inclusive os erros.

![Antes e depois](imagens/01_antes_e_depois.png)

## 1. O que você vai fazer

| Parte | O que muda | Quantidade |
|---|---|---|
| Legendas das cenas | `NIS.DAT` e `TRANS.DAT` | 6 blocos de legendas |
| Menus e créditos | `PRINCE.DAT` | 37 textos |
| Mensagens do programa | `PRINCE.EXE` | 51 mensagens |
| Fontes | `PRINCE.DAT` | 5 fontes, com acentos e @ novos |
| Telas desenhadas | `NIS.DAT` e `TRANS.DAT` | 4 telas e 3 letras iniciais |

O caminho, com o programa de cada etapa:

1. **Abrir** os arquivos: `dat.py`, `textos.py`, `shap.py`
2. **Traduzir** os textos: `textos_pt.py`, `textos_exe.py`
3. **Desenhar** acentos e telas: `acentos.py`, `imagens.py`
4. **Fechar** o jogo: `traduz.py`, `instala.py`
5. **Testar** tudo: `grava.py`

> Este tutorial cobre textos, letras e imagens. A dublagem não faz parte dele.

### O que você precisa saber

- Usar o terminal e rodar um programa em Python.
- Ler números em hexadecimal. Não precisa saber programar em Assembly.

### O que você precisa ter

- Python 3.10 ou mais novo. O `ffmpeg` só é usado nos testes.
- A **sua** cópia do jogo. Ela não vem no pacote.

```
pip install -r requirements.txt
```

## 2. Duas regras antes de começar

1. **Nunca altere o original.** Copie o jogo para `original/PPersia2` e deixe lá. Os scripts só leem essa pasta.
2. **Não publique o jogo.** Compartilhe os seus scripts, textos e imagens de explicação. O jogo pertence aos donos dele.

Para conferir se a sua cópia é a mesma deste tutorial:

```
python ferramentas/prepara.py
```

Se aparecer `DIFERENTE`, o método continua valendo, mas os endereços do `PRINCE.EXE` podem mudar.

## 3. Descobrir onde está cada coisa

O primeiro passo não é traduzir. É descobrir qual arquivo guarda o quê. Três pistas resolvem quase tudo:

- **O nome.** `NISDIGI.DAT` junta "NIS", as cenas, com "DIGI", som digital.
- **O tamanho.** Voz ocupa muito espaço. Texto ocupa pouco.
- **As palavras.** Procure uma frase que você viu no jogo. Se ela aparece, o texto está aberto. Se não aparece, está comprimido ou é um desenho.

| Arquivo | Conteúdo |
|---|---|
| `PRINCE.EXE` | programa e mensagens da barra de baixo |
| `PRINCE.DAT` | fontes, menus, créditos, recordes |
| `NIS.DAT` | imagens e legendas das cenas |
| `TRANS.DAT` | título e a cena da mãe do Príncipe |
| `NISDIGI.DAT` | sons das cenas |
| `DIGISND.DAT` | efeitos de som da ação |

## 4. O formato .DAT

![Arquivo DAT](imagens/02_arquivo_dat.png)

Todos os `.DAT` do jogo usam a mesma estrutura. Entendeu um, entendeu todos. Os números são gravados com o byte menor primeiro.

**Cabeçalho, 6 bytes**

| Tamanho | Significado |
|---|---|
| 4 bytes | posição do índice |
| 2 bytes | tamanho do índice |

**Índice, no fim do arquivo**

| Tamanho | Significado |
|---|---|
| 2 bytes | quantos tipos existem |
| 6 bytes por tipo | nome de 4 letras, escrito ao contrário, e onde começa a lista dele |

**Lista de cada tipo:** 2 bytes com a quantidade e, depois, 11 bytes por item:

| Tamanho | Significado |
|---|---|
| 2 bytes | número do item |
| 4 bytes | posição no arquivo |
| 2 bytes | tamanho |
| 3 bytes | marcas, que devem ser mantidas |

**Cada item** começa com um byte de conferência. A soma de todos os bytes do item, dividida por 256, precisa deixar resto 255. Por isso o gravador calcula assim:

```python
conferencia = (255 - sum(dados)) & 255
item = bytes([conferencia]) + dados
```

O tamanho que está no índice não conta esse primeiro byte. É um erro fácil de cometer.

| Tipo | O que é |
|---|---|
| `STRL` | lista de legendas |
| `TXT4` | texto comprimido |
| `FONT` | fonte |
| `SHAP` | imagem |
| `PALT` | paleta de cores |
| `SND` | som |

O leitor está em `ferramentas/dat.py`, com menos de 30 linhas. O gravador é a função `grava`, em `ferramentas/traduz.py`. Ele refaz o arquivo inteiro e o índice, e por isso uma legenda pode crescer.

> **Dica:** antes de mudar qualquer coisa, grave o arquivo sem mudar nada e teste no jogo. Se ele abre, o gravador está certo. Só depois comece a traduzir.

## 5. Textos

Para listar todos os textos do jogo:

```
python ferramentas/textos.py > textos.txt
```

### 5.1 Legendas (STRL)

O primeiro byte diz quantas legendas existem. Cada uma termina com o byte `00`. O byte `0d` muda de linha.

- O sinal `<` aparece na tela como abre aspas. O sinal `>` aparece como `ø`.
- A primeira letra de algumas cenas é uma imagem enfeitada. Ela tem lugar fixo. Os espaços no começo da legenda empurram o texto para o lado dela.
- Cada espaço move o texto 2 pontos, porque a linha é centralizada.
- Uma linha pode ter até uns 276 pontos de largura. O `traduz.py` avisa quando passa.

### 5.2 Textos comprimidos (TXT4)

Os menus usam uma compressão simples. As 15 letras mais comuns gastam 4 bits. As outras gastam 4 bits zerados mais o código da letra. A tabela das letras comuns fica dentro do `PRINCE.EXE`.

Aqui há um truque útil: o gravador não precisa comprimir tão bem quanto o original. O `txt4.py` escreve toda letra incomum com 8 bits. O arquivo fica um pouco maior, e o jogo aceita qualquer letra, inclusive as acentuadas.

### 5.3 Mensagens do programa

As mensagens dentro do `PRINCE.EXE` têm **tamanho máximo**. Um texto maior que o original invade o próximo.

| Original | Limite | Português | Usou |
|---|---|---|---|
| PRESS KEY TO CONTINUE | 21 | APERTE UMA TECLA | 16 |
| GAME PAUSED | 11 | PAUSA | 5 |
| %d MINUTES LEFT | 15 | FALTAM %d MIN. | 14 |

O `textos_exe.py` protege você de três jeitos: confere se o texto antigo está mesmo naquele endereço, recusa texto maior e recusa se o `%d` sumiu.

**A barra de baixo tem um defeito para nós:** ela apaga qualquer letra com acento. "SEM MÚSICA" aparece como "SEM MSICA". A solução foi escolher palavras sem acento: "SEM TRILHA".

## 6. Fontes e acentos

![Acentos](imagens/03_acentos.png)

A fonte do jogo não tem ã, ç, é nem @. O `acentos.py` cria essas letras a partir das que existem.

Cada letra tem altura, largura e linhas de pontos ligados ou desligados. As fontes 10 e 12 são o corpo da letra. As fontes 11 e 13 são a sombra, desenhada por cima em outra cor. A sombra marca o último ponto de cada traço horizontal.

A receita:

1. Copie os pontos da letra base.
2. Some os pontos do acento.
3. Nas maiúsculas, tire uma ou duas linhas do meio da letra, para sobrar espaço em cima.
4. No `í`, tire o pingo antes.
5. Repita na fonte da sombra, marcando só o fim de cada traço.

> **Armadilha:** um acento com traço de 1 ou 2 pontos some, porque a sombra cobre tudo. O primeiro til ficou borrado por isso. O definitivo tem traços de 4 pontos.

## 7. Palavras que são desenhos

![Letras desenhadas](imagens/04_letras_desenhadas.png)

O título e as telas de abertura não são texto. São imagens do tipo `SHAP`.

- O cabeçalho traz altura, largura e um byte com o método de compressão.
- As telas em 256 cores usam o método `f3`: cada linha é resumida em trechos repetidos, e o resultado passa por uma compressão LZ com janela de 1.024 bytes.

O `shap.py` abre e o `imagens.py` grava. A função `fecha` sempre abre de novo o que gravou e compara. Se um ponto sair diferente, ela para.

Para montar as palavras em português:

- **A Sombra e a Chama:** letras de "The Shadow and the Flame". O `C` é um `O` sem o lado direito. O `b` é um `l` com um `o` encostado.
- **uma obra de:** letras de "a game by", "presents" e "Jordan".
- **Iniciais N e M:** o `N` foi desenhado; o `M` já existia em outra cena.

## 8. Traduzir sem parecer tradução

A primeira versão deste trabalho estava correta e dura. Ela foi refeita:

| Primeira versão | Versão final |
|---|---|
| TECLA PARA CONTINUAR | APERTE UMA TECLA |
| Prendam-no! | Prendam esse homem! |
| Não o machuquem! | Não façam mal a ele! |
| por que me olha com tanta estranheza? | por que me olha desse jeito? |
| Isso não agradou ao Grão-Vizir | Quem não gostou foi Jaffar |
| Ora, certa manhã | Numa bela manhã |

Como evitar esse retrabalho:

1. Traduza olhando o inglês.
2. **Feche o inglês** e leia tudo em voz alta.
3. Onde você tropeçar, reescreva.
4. Só então feche o jogo.

## 9. Fechar o jogo

```
python ferramentas/traduz.py
python ferramentas/instala.py
```

O primeiro cria os arquivos traduzidos em `trabalho/jogo`. O segundo junta com uma cópia do original em `pronto/PPersia2_PTBR`.

## 10. Testar tudo

![Fases](imagens/08_quatorze_fases.png)

Cuidado com a fase 10: aberta direto pelo atalho, ela aparece com cores erradas, também no jogo original. Abra a fase 9 e aperte Alt+N para ver o templo vermelho de verdade.

Jogar tudo à mão a cada mudança é inviável. O jogo tem atalhos de teste:

| Comando | O que faz |
|---|---|
| `PRINCE YIPPEEYAHOO LEVEL1` até `LEVEL14` | abre a fase |
| `PRINCE YIPPEEYAHOO NIS1` até `NIS11` | toca a cena |
| `PRINCE YIPPEEYAHOO TREE1` até `TREE9` | árvore da tela de morte; a 9 mostra "Fim" |
| Alt+N, dentro do jogo | pula a fase |

O `teste/grava.py` abre o jogo sem janela, aperta as teclas sozinho e grava vídeo, som e fotos. Ele usa o motor de MS-DOS que vem no Karamelo:

```powershell
$env:DOSBOX_PURE = "C:\Karamelo\cores\dosbox_pure.dll"
python teste/grava.py pronto/PPersia2_PTBR saida "YIPPEEYAHOO NIS9" "w1100 f w300 f"
```

`w1100` espera 1.100 quadros, a 60 por segundo. `f` tira uma foto. `k13` aperta Enter.

### Lista de testes

- Abertura inteira, até os créditos
- Todas as cenas, com fotos de cada legenda
- As 14 fases abrindo e o personagem andando
- Opções, salvar, carregar, pausa, som e música
- Morte e avisos de tempo
- Final e Hall da Fama

## 11. Erros reais e como foram resolvidos

![Erros](imagens/07_erros_reais.png)

| Sintoma | Causa | Solução |
|---|---|---|
| Letra some na barra de baixo | essa fonte não tem acentos | usar palavras sem acento |
| Inicial em cima do texto | a imagem tem lugar fixo | mais espaços no começo da legenda |
| "Nal como chegou" | a inicial trocada foi a de outra cena | conferir o número de cada imagem |
| Til borrado | traço curto demais para a sombra | redesenhar com 4 pontos |
| Título da coluna passa da caixa | "Tempo" é mais largo que "Time" | trocar por "Min." |
| Som lento no teste | emuladores demais ao mesmo tempo | rodar menos de cada vez |

## 12. Receita completa

Com a sua cópia do jogo em `original/PPersia2`:

```powershell
pip install -r requirements.txt
python ferramentas/prepara.py
python ferramentas/traduz.py
python ferramentas/instala.py
```

As falas continuam as do seu jogo original.

## 13. Jogar

**No PC:** abra a pasta `pronto/PPersia2_PTBR` em um emulador de MS-DOS, como o motor do [Karamelo](https://karamelo-emu.com) ou o DOSBox, e rode `PRINCE`.

**No MiSTer:** o núcleo ao486 precisa de um disco virtual com o MS-DOS e o jogo dentro. Guarde a versão em português em um disco separado do original. Assim, um nunca estraga o outro.

## 14. Levar a ideia para outro jogo

Os scripts servem para este jogo. O método serve para quase todos:

1. Procure uma frase conhecida nos arquivos.
2. Ache o índice: uma sequência de números que cresce e aponta para dentro do arquivo.
3. Escreva um leitor que percorra o arquivo inteiro sem sobrar nem faltar byte.
4. Escreva o gravador e teste sem mudar nada.
5. Troque **uma** palavra e veja no jogo.
6. Faça uma cena inteira antes de fazer todas.
7. Só então faça o resto.

## 15. O que este trabalho não cobre

- Nenhuma fase foi jogada até o fim com a versão em português.
- As mensagens de erro de disco, impressora e memória foram traduzidas, mas não apareceram nos testes.
- O programa `SETUP.EXE` continua em inglês. Não é preciso usá-lo.
- As vozes: a dublagem está pronta nos pacotes, mas não é explicada aqui.
- Os endereços do `PRINCE.EXE` valem para a versão conferida pelo `prepara.py`.

## Os scripts

| Arquivo | Para que serve |
|---|---|
| `ferramentas/prepara.py` | confere a versão do jogo |
| `ferramentas/dat.py` | abre os arquivos `.DAT` |
| `ferramentas/textos.py` | lista os textos originais |
| `ferramentas/txt4.py` | abre e fecha os textos comprimidos |
| `ferramentas/fontes.py`, `acentos.py` | leem a fonte e criam os acentos |
| `ferramentas/shap.py`, `imagens.py` | abrem e criam as imagens |
| `ferramentas/textos_pt.py`, `textos_exe.py` | a tradução |
| `ferramentas/traduz.py`, `instala.py` | montam o jogo em português |
| `teste/grava.py` | testa o jogo sozinho |

Prince of Persia 2 pertence aos seus respectivos donos. Este material não inclui o jogo e não tem ligação com os donos da marca.
