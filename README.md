# Prince of Persia 2 (MS-DOS) em português do Brasil

![Capa](video/capa_1.png)

Como traduzi e dublei *Prince of Persia 2: The Shadow and the Flame*, de 1993: textos, acentos, telas desenhadas e 56 falas.

**Tradução por [@GuhClemente](https://youtube.com/@GuhClemente)**

> O jogo **não** está aqui. Use a sua própria cópia.

## Quero jogar em português

Você precisa do seu próprio *Prince of Persia 2* de MS-DOS, na versão original em inglês. O pacote traz os textos e as vozes prontos e monta uma cópia traduzida. O seu original não muda.

### No PC, com o Karamelo

1. Baixe o [Karamelo Emulador](https://karamelo-emu.com), grátis, e o [pacote para Karamelo](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince2_PTBR_Karamelo.zip).
2. Extraia o pacote numa pasta.
3. Arraste o zip (ou a pasta) do seu jogo para cima de `Montar.bat`.
4. Copie o arquivo criado, `Prince of Persia 2 PT-BR.zip`, para a pasta `roms\DOS` do Karamelo.
5. Abra o jogo pelo menu, em MS-DOS.

No Linux e no macOS, no lugar do passo 3: `python3 monta.py pasta_ou_zip_do_jogo` (ainda não testado nesses sistemas).

### No MiSTer FPGA

1. O jogo original já precisa funcionar no core ao486, num disco `.vhd` dentro de `games/AO486`.
2. Baixe o [pacote para MiSTer](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR/raw/main/pacotes/Prince2_PTBR_MiSTer.zip) e extraia.
3. Copie `Prince2_PTBR.sh` para a pasta `Scripts` do cartão.
4. No MiSTer, abra Scripts e rode `Prince2_PTBR`.
5. Abra o jogo em `_DOS Games`, `Prince of Persia 2 PT-BR`.

Se aparecer "outra versão ou já modificado", a sua cópia não é a mesma usada na tradução, e nada é alterado.

## Quero ver como foi feito

- [Tutorial em PDF](tutorial/Tutorial.pdf) ou [para ler aqui mesmo](tutorial/Tutorial.md)
- [Baixar só o tutorial e os scripts (zip)](tutorial.zip)
- [Vídeo: como foi feito](video/Prince%20of%20Persia%202%20em%20portugues%20-%20como%20foi%20feito.mp4) (5min25)

## O que tem em cada pasta

| Pasta | Conteúdo |
|---|---|
| `pacotes` | tradução pronta para aplicar na sua cópia |
| `tutorial` | tutorial, imagens e scripts para traduzir e dublar a sua cópia |
| `video` | vídeo, legendas, capas e descrição |
| `video/programas` | programas que montaram o vídeo |
| `video/voz` | narração do vídeo |
| `video/partes` | cenas separadas do vídeo |

## Refazer a tradução você mesmo

Só para quem quer estudar ou mudar a tradução. Para jogar, use os pacotes acima.

Copie o jogo para `tutorial/scripts/original/PPersia2`. Depois, dentro de `tutorial/scripts`:

```
pip install -r requirements.txt
python ferramentas/prepara.py
python ferramentas/traduz.py
python ferramentas/instala.py
```

Isso traduz os textos. Para a dublagem, siga a parte 16 do tutorial: é preciso ter o `ffmpeg`, uma conta na Fish Audio e escolher as vozes.

Os programas do vídeo estão aqui para estudo. Eles dependem de gravações do jogo e de pastas do meu computador, então não rodam sem ajustes.

## Avisos

- As vozes em português e a narração foram feitas com inteligência artificial.
- *Prince of Persia 2*, suas imagens, músicas e marcas pertencem aos seus respectivos donos. Este projeto é de fã e não tem ligação com eles.

## Outros projetos

[Karamelo Emulador](https://karamelo-emu.com), grátis ([código](https://github.com/GuhClemente/Karamelo)).