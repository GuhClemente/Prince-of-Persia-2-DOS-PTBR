# Prince of Persia 2 (MS-DOS) em português do Brasil

![Capa](video/capa_1.png)

Como traduzi e dublei *Prince of Persia 2: The Shadow and the Flame*, de 1993: textos, acentos, telas desenhadas e 56 falas.

**Tradução por [@GuhClemente](https://youtube.com/@GuhClemente)**

> O jogo **não** está aqui. Use a sua própria cópia.

## Comece por aqui

- [Tutorial em PDF](tutorial/Tutorial.pdf) ou [para ler aqui mesmo](tutorial/Tutorial.md)
- [Baixar só o tutorial e os scripts (zip)](tutorial.zip)
- [Vídeo: como foi feito](video/Prince%20of%20Persia%202%20em%20portugues%20-%20como%20foi%20feito.mp4) (5min25)

## O que tem em cada pasta

| Pasta | Conteúdo |
|---|---|
| `tutorial` | tutorial, imagens e scripts para traduzir e dublar a sua cópia |
| `video` | vídeo, legendas, capas e descrição |
| `video/programas` | programas que montaram o vídeo |
| `video/voz` | narração do vídeo |
| `video/partes` | cenas separadas do vídeo |

## Traduzir a sua cópia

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