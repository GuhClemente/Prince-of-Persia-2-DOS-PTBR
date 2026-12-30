![Prince of Persia em português do Brasil](imagens/topo.png)

Três versões clássicas de *Prince of Persia* com textos traduzidos e vozes dubladas em português do Brasil.

**Tradução e dublagem por [@GuhClemente](https://youtube.com/@GuhClemente)**

## Baixar

| Jogo | Sistema | Falas dubladas | Download |
|---|---|---|---|
| Prince of Persia | Super Nintendo | 8 | [**Baixar patch**](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince1_SNES_PTBR.zip) |
| Prince of Persia 2 | Super Nintendo | 20 | [**Baixar patch**](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince2_SNES_PTBR.zip) |
| Prince of Persia 2 | MS-DOS, no Karamelo | 56 | [**Baixar patch**](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince2_PTBR_Karamelo.zip) |
| Prince of Persia 2 | MS-DOS, no MiSTer FPGA | 56 | [**Baixar patch**](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince2_PTBR_MiSTer.zip) |

> **O jogo não vem junto.** Você precisa da sua própria cópia, em inglês e sem modificação. O patch cria uma versão em português e não altera o seu original.

## Prince of Persia · Super Nintendo

| ![Abertura](imagens/prince1-snes-1.png) | ![Menu](imagens/prince1-snes-2.png) | ![Primeira fase](imagens/prince1-snes-3.png) |
|---|---|---|

Abertura e final narrados. Menus, avisos, senhas, treinos e créditos em português.

[Ver vídeo](videos/prince1-snes.mp4) (2min51)

## Prince of Persia 2 · Super Nintendo

| ![Sala do trono](imagens/prince2-snes-1.png) | ![Navio](imagens/prince2-snes-2.png) | ![Praia](imagens/prince2-snes-3.png) |
|---|---|---|

Cinco cenas dubladas, com narrador, Príncipe, Princesa e outros personagens. Menus, avisos, senhas e créditos em português.

[Ver vídeo](videos/prince2-snes.mp4) (2min14)

## Prince of Persia 2 · MS-DOS

| ![Guardas](imagens/prince2-dos-1.png) | ![Palácio](imagens/prince2-dos-2.png) | ![Fuga](imagens/prince2-dos-3.png) |
|---|---|---|

Todas as cenas dubladas. Legendas, menus, mensagens, telas desenhadas e créditos em português.

[Ver vídeo: como a tradução foi feita](videos/como-a-traducao-foi-feita.mp4) (4min42)

## Como instalar

<details>
<summary><b>Super Nintendo: Prince 1 e Prince 2</b></summary>

1. Baixe o patch e extraia o zip numa pasta.
2. No Windows, arraste o seu jogo (`.sfc`, `.smc` ou `.zip`, versão USA) para cima de `Montar.bat`.
3. No Linux e no macOS, use `python3 dados/monta.py seu_jogo.sfc`.
4. Copie a **pasta inteira** que foi criada para o emulador ou para `games/SNES` no MiSTer.
5. Abra o arquivo `.sfc`.

As vozes usam o MSU-1. Elas só tocam se todos os arquivos ficarem juntos e com o mesmo nome, num emulador ou aparelho que aceite MSU-1.

Prefere aplicar por conta própria? O arquivo `dados/traducao.bps` funciona em programas de patch BPS, só com os textos.
</details>

<details>
<summary><b>MS-DOS no PC, com o Karamelo</b></summary>

1. Baixe o [Karamelo Emulador](https://karamelo-emu.com), que é grátis, e o patch.
2. Extraia o patch e arraste o zip (ou a pasta) do seu jogo para cima de `Montar.bat`.
3. Copie o arquivo criado, `Prince of Persia 2 PT-BR.zip`, para a pasta `roms\DOS` do Karamelo.
4. Abra o jogo pelo menu, em MS-DOS.
</details>

<details>
<summary><b>MS-DOS no MiSTer FPGA</b></summary>

1. O jogo original já precisa funcionar no core ao486, num disco `.vhd` dentro de `games/AO486`.
2. Baixe o patch, extraia e copie `Prince2_PTBR.sh` para a pasta `Scripts` do cartão.
3. No MiSTer, abra Scripts e rode `Prince2_PTBR`.
4. Abra o jogo em `_DOS Games`, `Prince of Persia 2 PT-BR`.
</details>

Se aparecer que o jogo é outra versão ou já foi modificado, a sua cópia não é a mesma usada na tradução. Nada é alterado.

## O que já foi testado

| Jogo | No emulador | No MiSTer |
|---|---|---|
| Prince of Persia (SNES) | Abertura, menus, início das fases e final | Ainda não |
| Prince of Persia 2 (SNES) | Todas as cenas, menus, início das 13 fases e créditos | Ainda não |
| Prince of Persia 2 (MS-DOS) | Todas as cenas, menus e início das 14 fases | Abre; falta jogar até o fim |

Encontrou um erro? [Conte aqui](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/issues), de preferência com uma foto da tela.

## Aprenda a traduzir

O tutorial mostra, passo a passo, como os textos, os acentos e as telas do Prince 2 de MS-DOS foram traduzidos, com todos os scripts dessa parte.

- [Ler o tutorial](tutorial/Tutorial.md)
- [Baixar em PDF](tutorial/Tutorial.pdf)
- [Baixar tutorial e scripts](tutorial.zip)

## Créditos e avisos

- Tradução e dublagem: [@GuhClemente](https://youtube.com/@GuhClemente)
- As vozes em português foram feitas com inteligência artificial.
- Projeto de fã, grátis e sem fins comerciais. *Prince of Persia*, suas imagens, músicas e marcas pertencem aos seus respectivos donos, que não têm ligação com este trabalho.

Do mesmo autor: [Karamelo Emulador](https://karamelo-emu.com), grátis.