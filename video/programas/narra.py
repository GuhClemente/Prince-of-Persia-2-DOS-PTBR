# Narracao do video. T = legenda limpa; a voz recebe as emocoes e a pronuncia. uso: narra.py [chave ...]
import sys, os, re, json, subprocess, difflib, warnings; warnings.filterwarnings('ignore')
import numpy as np
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; VOZ = '98829894c10249a3bc3918f20d718858'; TOM = 3   # Andre, brasileiro
N = {
'abre': '[excited] Esse aqui é o Prince of Persia 2, de 1993. E agora, ele fala português do Brasil! [confident] Nesse vídeo, eu abro o jogo por dentro e te mostro, passo a passo, como a tradução e a dublagem foram feitas. E o tutorial completo, com os scripts, tá na descrição.',
'mapa': '[confident] Primeiro, o tamanho do trabalho. São cinco arquivos pra mudar. Neles ficam as legendas, os menus, os créditos, as telas desenhadas e as falas. Só de voz, são cinquenta e seis falas, com quatro personagens. [serious] E a regra número um: nunca mexer no original. A gente faz tudo numa cópia.',
'dat': '[curious] O jogo guarda quase tudo em arquivos com final DAT. Cada um é tipo uma estante. No fim tem um índice, que diz o tipo de cada item, o número, onde ele começa e o tamanho. [confident] E cada item tem um byte de conferência. Trocou um texto? Aí você precisa refazer essa conta, e o índice inteiro também.',
'texto': '[confident] Com a estante aberta, os textos aparecem. Nas cenas, a legenda pode crescer. Já as mensagens de dentro do programa têm limite: nunca podem ficar maiores que o original, senão elas invadem o texto seguinte. [amused] E tem uma pegadinha: a barra de baixo da tela apaga qualquer letra com acento. O jeito foi trocar a palavra música por trilha.',
'acento': '[curious] E os acentos? A fonte do jogo não tinha nenhum. Cada letra acentuada foi montada com a letra original, mais um acento desenhado ponto por ponto. São duas camadas: o corpo claro, e a sombra laranja por cima. Se o acento for fininho demais, a sombra cobre tudo. Por isso o til ficou mais largo. [amused] Até a arroba da assinatura eu tive que desenhar.',
'imagem': '[confident] Tem palavra que não é texto, é desenho. O título, por exemplo. O jeito foi recortar as letras que já existiam e montar as palavras novas. As letras de The Shadow and the Flame viraram A Sombra e a Chama. [amused] Faltava a letra C? Ela nasceu de um O cortado. E o B é um L com um O encostado.',
'voz': '[excited] Agora, a parte mais divertida: as vozes! [confident] O som original tem só oito bits, e onze mil amostras por segundo. Cada fala foi extraída, transcrita e medida: duração, volume e tom. Depois veio o elenco. Várias vozes de inteligência artificial leram a mesma frase, e ficou quem combinava com o personagem e dava pra entender bem.',
'mix': '[confident] Só que voz pronta ainda não é voz no jogo. Cada fala perde o silêncio das pontas e fica com o mesmo volume da original. A mãe do Príncipe ganha um eco de fantasma. O jogo espera a fala acabar, então ninguém precisa falar correndo. Só tem um teto: menos de seis segundos por fala. No fim, um programa ouve tudo de novo e confere se dá pra entender.',
'natural': '[serious] E a maior lição não foi técnica. A primeira versão dizia: tecla para continuar. [amused] Ninguém fala assim! [confident] Aí o texto inteiro foi revisto. Prendam-no virou prendam esse homem. Vinte e nove falas foram regravadas. Tradução boa é aquela que ninguém percebe.',
'teste': '[confident] Depois, vem o teste. Um emulador abre o jogo sozinho, aperta as teclas e tira fotos. Foi assim com as cenas, os menus, a morte e o começo das quatorze fases. [surprised] E valeu a pena! Numa das fotos apareceu: Nal como chegou. Era a letra T, trocada por um N. Se eu não olhasse cena por cena, esse erro ia parar no jogo final.',
'mister': '[confident] Pra fechar, o jogo vira um disco e vai pro MiSTer, um aparelho que recria computadores e videogames antigos. Ele também roda no PC, no motor de MS-DOS do Karamelo, o meu emulador gratuito.',
'result': '[excited] Chega de conversa. Olha só como ficou!',
'fim': '[confident] O tutorial avançado tem PDF, documentação e todos os scripts. Só não tem o jogo: você precisa usar a sua própria cópia. [curious] E aí, qual jogo você quer ver em português? Escreve nos comentários! [excited] Se você curtiu, se inscreve no canal. Até a próxima!'}
T = {k: re.sub(r'\[[^\]]*\] ?', '', v) for k, v in N.items()}
PRON = [('MS-DOS', 'emiésse dós'), ('final DAT', 'final dát'), ('MiSTer', 'Míster'), ('PDF', 'pê dê éfe'), ('de 1993', 'de mil novecentos e noventa e três'), ('a letra C?', 'a letra cê?'), ('E o B é um L com', 'E o bê é um éle com'), ('um O cortado', 'um ó cortado'), ('um O encostado', 'um ó encostado'), ('A letra T, trocada por um N', 'a letra tê, trocada por um êne'), ('a letra T, trocada por um N', 'a letra tê, trocada por um êne'), ('no PC', 'no pê cê'), ('Prendam-no virou', 'Prêndam-no virou')]
def fala(t):
    for a, b in PRON: t = t.replace(a, b)
    return t
def pcm(p, r=16000): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(r), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
nrm = lambda s: re.sub(r'[^\w ]', ' ', s.lower()).split()
if __name__ == '__main__':
    sys.path[:0] = [r'D:\ghidra-projects\Zeroigar-PTBR\dub', r'D:\0dos\Detector de sotaque']; from fish_free import falar; from sotaque import mede, LIMITE
    K = sys.argv[1:] or list(N); C = [(k, i) for k in K for i in range(TOM)]
    with ThreadPoolExecutor(5) as E: list(E.map(lambda c: os.path.exists(f'{D}voz/{c[0]}_{c[1]}.mp3') or falar(fala(N[c[0]]), f'{D}voz/{c[0]}_{c[1]}.mp3', VOZ), C))
    import whisper; m = whisper.load_model('medium', device='cuda'); P = D + 'voz/tempos.json'; J = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}; tot = 0
    for k in K:
        R = []
        for i in range(TOM):
            x = pcm(f'{D}voz/{k}_{i}.mp3'); r = m.transcribe(x, language='pt', temperature=0, word_timestamps=True, condition_on_previous_text=False, initial_prompt='Prince of Persia 2, MS-DOS, MiSTer, Karamelo, PDF, DAT.')
            pt = float(mede(x)[0].max()); R.append((difflib.SequenceMatcher(None, ''.join(nrm(T[k])), ''.join(nrm(r['text'])), False).ratio() - max(0, pt - .05) * 3, i, len(x) / 16000, r['text'].strip() + ' | PT %.2f' % pt, [(w['word'].strip(), round(w['start'], 2), round(w['end'], 2)) for s in r['segments'] for w in s['words']]))
        b = max(R); J[k] = dict(arq=f'{k}_{b[1]}.mp3', dur=round(b[2], 2), pal=b[4]); tot += b[2]; print(k, 'pior PT', b[3][-4:], 'tomada', b[1], round(b[0], 2), round(b[2], 1), 's', '' if b[0] > .97 else b[3], flush=True)
    json.dump(J, open(P, 'w', encoding='utf-8'), ensure_ascii=False); print('total', round(tot))