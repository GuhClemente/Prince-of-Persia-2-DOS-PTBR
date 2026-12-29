# Tutorial: Prince of Persia 2 em português

Tradução por @GuhClemente

| O que | Para quê |
|---|---|
| `Tutorial.pdf` | leia primeiro |
| `Tutorial.md` | o mesmo texto, para copiar comandos |
| `imagens` | as figuras do tutorial |
| `scripts` | os programas usados |

## Começo rápido

1. Copie o seu jogo para `scripts/original/PPersia2`.
2. Abra o terminal na pasta `scripts`.
3. Instale o que falta: `pip install -r requirements.txt`. O `ffmpeg` é instalado à parte.
4. Confira o jogo: `python ferramentas/prepara.py`.
5. Só textos: `python ferramentas/traduz.py` e depois `python ferramentas/instala.py`.
6. Com vozes: siga a parte 16 do tutorial.

O resultado sai em `scripts/pronto/PPersia2_PTBR`. O original não é alterado.

## O que não vem no pacote

- O jogo.
- Os áudios da dublagem e os códigos das vozes. Escolha vozes que você pode usar e preencha `scripts/dub/vozes.json`.
- A chave da Fish Audio. Ela vai na variável `FISH_API_KEY`.

O Whisper baixa o modelo dele na primeira vez.

Prince of Persia 2 pertence aos seus respectivos donos. Este material não tem ligação com eles.