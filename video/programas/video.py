# Monta o video. uso: video.py cena NOME... | video.py junta | video.py previa NOME...
from arte import *
import re, shutil
from concurrent.futures import ProcessPoolExecutor
from narra import T, nrm
D = 'C:/Users/SEU_USUARIO/Videos/Prince of Persia 2 PT-BR/'; P = D + 'partes/'; os.makedirs(P, exist_ok=True); W, H, FPS = 1920, 1080, 30
TV = json.load(open(D + 'voz/tempos.json', encoding='utf-8')); TJ = json.load(open(S + 'tempos_jogo.json')); INI, FIM = .45, .6
def cue(k, p, n=0):   # segundo em que a palavra (ou comeco dela) e dita
    q = [a for w, a, b in TV[k]['pal'] if any(x.startswith(p) for x in nrm(w))]
    if len(q) <= n: raise SystemExit(f'{k}: nao achei "{p}" {n}: ' + ' '.join(w for w, a, b in TV[k]['pal']))
    return q[n] + INI - .1
@functools.lru_cache(None)
def orn(): a = img('NIS.DAT', 25001); pal = shap.paleta({id: d[1:] for t, id, p, m, f, d in le(G + 'NIS.DAT')[3] if t == 'PALT'}[25001]) if any(t == 'PALT' and id == 25001 for t, id, *_ in le(G + 'NIS.DAT')[3]) else None; return quadros('n9', 14, .1)[0]
def base(faixa=True):
    I = fundo(W, H)
    if faixa: o = Image.fromarray(orn()[3:29]).resize((960, 78), Image.NEAREST); o = Image.fromarray((np.asarray(o) * .62).astype(np.uint8)); I.paste(o, (0, H - 78)); I.paste(o, (960, H - 78)); ImageDraw.Draw(I).line((0, H - 80, W, H - 80), fill=OURO, width=3)
    return I
class Cena:
    def __init__(s, k, dur=None, faixa=True): s.k = k; s.dur = dur or TV[k]['dur'] + INI + FIM; s.b = base(faixa); s.e = []; s.v = []
    def põe(s, p, x, y, t=0, ate=None, dy=24): s.e.append([p.convert('RGBA'), int(x), int(y), t, ate, dy]); return s
    def txt(s, t, x, y, n=34, cor=BR, f='t', em=0, ate=None, anc='la', dy=24):
        g = ft(f, n); b = g.getbbox(t, anchor='ls'); L = Image.new('RGBA', (b[2] - b[0] + 8, int(n * 1.5))); ImageDraw.Draw(L).text((4 - b[0], int(n * 1.05)), t, font=g, fill=(*cor, 255), anchor='ls'); x -= {'l': 0, 'm': L.width // 2, 'r': L.width}[anc[0]]; return s.põe(L, x, y, em, ate, dy)
    def tit(s, t, x=80, y=52, esc=4, em=0): return s.põe(jogo(t, esc, not re.search(r'\d', t)), x, y, em)
    def cx(s, x, y, w, h, em=0, ate=None, cor=ESC, bd=OURO): L = Image.new('RGBA', (w, h)); ImageDraw.Draw(L).rounded_rectangle((1, 1, w - 2, h - 2), 16, fill=(*cor, 255), outline=(*bd, 255), width=3); return s.põe(L, x, y, em, ate)
    def vid(s, n, t, x, y, h, em=0, ate=None, vel=1.): s.v.append([n, t, int(x), int(y), h, em, ate]); return s
    def quadro_em(s, t, C):   # um quadro solto (previa)
        return s.roda(lambda im: C.append(im), [int(t * FPS)])
    def roda(s, sai, quais=None):
        V = []
        for n, t, x, y, h, em, ate in s.v: d = min(s.dur, ate or 1e9) - em; V.append((quadros(n, t, d + .1), x, y, h, int(em * FPS), int((ate or 1e9) * FPS)))
        N = int(round(s.dur * FPS)); fixo = s.b.copy(); vivos = sorted(s.e, key=lambda e: e[3]); X = min(8, N)
        for i in (quais or range(N)):
            t = i / FPS; F = fixo.copy() if not quais else s.b.copy()
            for q, x, y, h, a, z in V:
                if a <= i < z and len(q): w = h * 4 // 3; ImageDraw.Draw(F).rectangle((x - 5, y - 5, x + w + 4, y + h + 4), fill=OURO); F.paste(tela(q[min(i - a, len(q) - 1)], h), (x, y))
            for e in list(vivos):
                p, x, y, em, ate, dy = e
                if t < em: continue
                u = min(1, (t - em) / .35) if em > 0 else 1; o = 1 - (1 - u) ** 3; al = o
                if ate: al *= min(1, max(0, (ate - t) / .25))
                if al <= 0: continue
                m = p.getchannel('A') if al >= 1 else p.getchannel('A').point(lambda v, al=al: int(v * al)); F.paste(p, (x, int(y + dy * (1 - o))), m)
                if not quais and u >= 1 and not ate and e is vivos[0] and not any(i < z and x < vx + vh * 4 // 3 and x + p.width > vx and y < vy + vh and y + p.height > vy for _, vx, vy, vh, _, z in V): fixo.paste(p, (x, y), p); vivos.remove(e)
            sai(F)
def cod(L, w, n=24, cor=None):   # janela de codigo
    h = 30 + len(L) * int(n * 1.5) + 20; I = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(I); d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(12, 8, 16, 255), outline=(110, 70, 60, 255), width=2)
    for i, l in enumerate(L):
        c = BR
        if isinstance(l, tuple): l, c = l
        d.text((26, 24 + i * int(n * 1.5)), l, font=ft('c', n), fill=(*c, 255))
    return I
AZL = (120, 200, 255)
def c_abre():
    c = Cena('abre'); c.vid('ab_pt', 222, 80, 190, 690); c.tit('Prince of Persia 2', 1080, 210, 4); c.põe(jogo('em português', 5), 1080, 320, cue('abre', 'agora')); a = cue('abre', 'passo')
    for i, (t, w) in enumerate((('textos e legendas', 'passo'), ('letras com acento', 'como'), ('telas desenhadas', 'tradução'), ('vozes e elenco', 'dublagem'))): e = cue('abre', w); c.cx(1084, 506 + i * 72, 26, 26, e, cor=OURO); c.txt(t, 1130, 492 + i * 72, 42, BR, 'b', em=e)
    c.txt('PDF, documentação e scripts na descrição', 1080, 820, 34, OURO, 'b', em=cue('abre', 'tutorial')); return c
def c_mapa():
    c = Cena('mapa'); c.tit('O tamanho do trabalho'); L = (('NIS.DAT', 'legendas das cenas', 'legendas'), ('PRINCE.DAT', 'menus, créditos e a fonte', 'menus'), ('TRANS.DAT', 'título e aparição da mãe', 'telas'), ('NISDIGI.DAT', 'as falas', 'falas'), ('PRINCE.EXE', 'mensagens do programa', 'cinco'))
    a = cue('mapa', 'cinco')
    for i, (f, d, w) in enumerate(L): y = 190 + i * 116; c.cx(80, y, 860, 98, a + i * .22); c.txt(f, 112, y + 24, 38, OURO, 'c', em=a + i * .22); c.txt(d, 420, y + 27, 34, BR, em=cue('mapa', w) if w != 'cinco' else a + 1)
    e = cue('mapa', 'voz'); c.põe(jogo('56', 14, False), 1090, 200, e); c.txt('falas', 1090, 440, 54, BR, 'b', em=e); e = cue('mapa', 'quatro'); c.põe(jogo('4', 14, False), 1480, 200, e); c.txt('personagens', 1480, 440, 54, BR, 'b', em=e)
    e = cue('mapa', 'regra'); c.cx(1060, 590, 780, 190, e, cor=VINHO); c.txt('REGRA Nº 1', 1100, 616, 36, OURO, 'b', em=e); c.txt('nunca mexer no original', 1100, 682, 50, BR, 'b', em=cue('mapa', 'nunca')); return c
def c_dat():
    c = Cena('dat'); c.tit('Um arquivo .DAT por dentro'); c.vid('l10', 74.6, 500, 190, 690, .01, cue('dat', 'estante') - .05); x = 80; a = cue('dat', 'estante'); y = 200
    for i, (t, w, k) in enumerate((('Cabeçalho', 230, (110, 60, 130)), ('Item 1', 270, VINHO), ('Item 2', 390, VINHO), ('...', 130, ESC), ('Item N', 290, VINHO), ('Índice', 440, (40, 90, 110)))): e = a + i * .15 if i < 5 else cue('dat', 'índice'); c.cx(x, y, w - 12, 160, e, cor=k); c.txt(t, x + w / 2 - 6, y + 50, 40, BR, 'b', em=e, anc='m'); x += w
    e = cue('dat', 'tipo', 1); c.põe(cod([('tipo    número   posição   tamanho', OURO), 'STRL    26000    12424         61' if False else IDX], 1000, 32), 830, 400, e)
    b = [r for r in le(G + 'NIS.DAT')[3] if r[0] == 'STRL' and r[1] == 26000][0][5][:16]; e = cue('dat', 'byte'); c.txt('dentro do item', 80, 580, 36, OURO, 'b', em=e)
    for j, v in enumerate(b): c.txt(f'{v:02x}', 80 + j * 88, 640, 48, VM if j == 0 else AZL if j == 1 else BR, 'c', em=e); (j > 1) and c.txt(chr(v) if 32 <= v < 127 else '·', 94 + j * 88, 712, 44, CZ, 'c', em=e + .3)
    c.txt('byte de conferência', 80, 790, 36, VM, 'b', em=e + .5); e = cue('dat', 'refazer'); c.txt('soma de todos os bytes ÷ 256 = resto 255', 80, 850, 44, BR, 'b', em=e); return c
r_ = [r for r in le(G + 'NIS.DAT')[3] if r[0] == 'STRL' and r[1] == 26000][0]; IDX = f'STRL    {r_[1]}    {r_[2]:<9} {r_[3]}'
def corte(p, w, h): a = Image.open(p).convert('RGB'); q, z = a.size; return a.crop((int(q * .12), int(z * .55), int(q * .88), z)).resize((w, h), Image.LANCZOS)
def c_texto():
    c = Cena('texto'); c.tit('Textos: o que cabe e o que não cabe'); b = cue('texto', 'mensagens'); z = cue('texto', 'pegadinha')
    c.põe(cod([('# legendas das cenas (NIS.DAT)', CZ), ('"...who climbed the palace wall to see her."', AZL), ('"...que escalou o muro do palácio', CREME), (' para vê-la."', CREME)], 900, 28), 80, 180, cue('texto', 'textos')); c.txt('pode crescer', 80, 420, 40, VD, 'b', em=cue('texto', 'crescer'))
    c.põe(cod([('# mensagens do PRINCE.EXE', CZ), ('PRESS KEY TO CONTINUE   21 letras', AZL), ('APERTE UMA TECLA        16 letras', CREME)], 900, 28), 80, 520, b); c.txt('nunca maior que o original', 80, 720, 40, VM, 'b', em=cue('texto', 'nunca'))
    c.vid('n6', TJ['n6']['31002'][0], 1040, 190, 600, .2, z); a = moldura(corte(S + 'd1/msg/g004.png', 800, 357), 5); c.põe(a, 1030, 180, z + .2); c.txt('SEM MÚSICA perdeu o Ú', 1035, 556, 40, VM, 'b', em=cue('texto', 'apaga')); a = moldura(corte(S + 'r2/msg/g003.png', 800, 357).crop((0, 230, 800, 357)), 5); e = cue('texto', 'trilha'); c.põe(a, 1030, 650, e); c.txt('SEM TRILHA não usa acento', 1035, 800, 40, VD, 'b', em=e); return c
def c_acento():
    c = Cena('acento'); c.tit('A fonte não tinha acentos'); c.vid('ab_en', TJ['ab_en']['27002'][0] - .6, 500, 190, 690, .01, cue('acento', 'letra', 1) - .05); E = 30; q = [('letra original', jogo('a', E, sombra=False), cue('acento', 'letra', 1)), ('+ acento', jogo('ã', E, sombra=False), cue('acento', 'acento', 1) if len([1 for w, *_ in TV['acento']['pal'] if nrm(w) and nrm(w)[0].startswith('acento')]) > 1 else cue('acento', 'desenhado')), ('+ sombra', jogo('ã', E), cue('acento', 'sombra'))]
    for k, (t, p, e) in enumerate(q): x = 120 + k * 590; c.põe(p, x, 190 + 520 - p.height, e); c.txt(t, x + p.width / 2, 740, 42, OURO, 'b', em=e, anc='m')
    c.põe(jogo('áàâãç éê í óôõ ú ÃÇÉÕ', 4), 120, 850, cue('acento', 'til') if any(nrm(w)[:1] == ['til'] for w, *_ in TV['acento']['pal']) else cue('acento', 'largo')); c.põe(jogo('@GuhClemente', 4), 1130, 850, cue('acento', 'arroba')); return c
def c_imagem():
    c = Cena('imagem'); c.tit('Quando a letra é um desenho'); c.vid('ab_pt', 104, 500, 190, 690, .01, cue('imagem', 'título') - .05); a = pinta(img('TRANS.DAT', 25313), TIT, 4); b = pinta(img('TRANS.DAT', 25313, False), TIT, 4); e = cue('imagem', 'título'); c.txt('original', 100, 180, 36, OURO, 'b', em=e); c.põe(a, 70, 230, e); e = cue('imagem', 'viraram'); c.txt('português', 1040, 180, 36, OURO, 'b', em=e); c.põe(b, 1010, 230, e)
    so = img('TRANS.DAT', 25313, False); e = cue('imagem', 'nasceu'); c.txt('C', 200, 640, 60, CREME, 'b', em=e); c.txt('= um O sem o lado direito', 270, 650, 46, BR, em=e); e = cue('imagem', 'encostado'); c.txt('b', 200, 740, 60, CREME, 'b', em=e - 1.2); c.txt('= um l com um o encostado', 270, 750, 46, BR, em=e - 1.2); c.vid('ab_pt', 110, 1240, 590, 330, cue('imagem', 'faltava')); return c
def c_voz():
    c = Cena('voz'); c.tit('As vozes originais'); c.vid('ab_pt', TJ['ab_pt']['27022'][0], 500, 190, 690, .01, cue('voz', 'original') - .05); e = cue('voz', 'original'); c.txt('8 bits', 80, 170, 50, OURO, 'b', em=e); c.txt('11 mil amostras por segundo', 280, 174, 44, BR, em=e + 1.2); e = cue('voz', 'extraída'); c.txt('"Guards! Seize him! Seize him!"', 80, 256, 38, AZL, em=e); c.põe(onda(R + 'trabalho/vozes_en/NISD_27021.wav', 1760, 190, AZL), 80, 310, e); z = cue('voz', 'elenco')
    for i, (w, t) in enumerate((('duração', '2,9 s'), ('volume', '-14,5 dB'), ('tom', 'grave ou agudo'))): c.txt(w, 80 + i * 560, 530, 36, OURO, 'b', em=cue('voz', w)); c.txt(t, 80 + i * 560, 574, 44, BR, em=cue('voz', w))
    q = json.load(open(S + 'tons.json')); X = lambda f: 420 + (f - 60) / 320 * 1380; I = Image.new('RGBA', (1920, 330)); d = ImageDraw.Draw(I)
    for k, (w, t, co) in enumerate((('narrador', 'Narrador', OURO), ('jaffar', 'Jaffar', VM), ('mae', 'Mãe do Príncipe', (190, 150, 255)), ('princesa', 'Princesa', AZL))):
        y = 24 + k * 70; d.text((80, y - 2), t, font=ft('b', 36), fill=(*co, 255)); d.line((420, y + 20, 1800, y + 20), fill=(90, 50, 60, 255), width=2)
        for f in q[w]: x = X(f); d.ellipse((x - 12, y + 8, x + 12, y + 32), fill=(*co, 255), outline=(*FUNDO, 255), width=2)
    d.text((420, 292), 'voz grave', font=ft('t', 26), fill=(*CZ, 255)); d.text((1800, 292), 'voz aguda', font=ft('t', 26), fill=(*CZ, 255), anchor='ra'); c.põe(I, 0, 650, z); return c
def c_mix():
    c = Cena('mix'); c.tit('Da voz pronta à voz no jogo'); c.vid('n10', TJ['n10']['29004'][0], 500, 190, 690, .01, cue('mix', 'silêncio') - .05); L = (('silencio', 'corta o silêncio das pontas', 'silêncio'), ('', 'iguala o volume ao original', 'volume'), ('', 'eco de fantasma na mãe do Príncipe', 'eco'), ('', 'no máximo 5,85 segundos', 'teto'), ('', 'ouve de novo e confere', 'programa'))
    for i, (_, t, w) in enumerate(L): e = cue('mix', w); y = 190 + i * 104; c.põe(jogo(str(i + 1), 5, False), 90, y - 14, e); c.txt(t, 170, y, 44, BR, 'b', em=e)
    a = cue('mix', 'volume'); c.txt('original', 1010, 180, 32, AZL, 'b', em=a); c.põe(onda(R + 'trabalho/vozes_en/NISD_31004.wav', 830, 160, AZL, 5.5), 1010, 225, a); c.txt('português', 1010, 400, 32, OURO, 'b', em=a); c.põe(onda(R + 'dub/pcm/31004.wav', 830, 160, OURO, 5.5), 1010, 445, a + .3); e = cue('mix', 'confere')
    c.põe(cod([('27021 jaffar    clareza 1.0', VD), ('27022 princesa  clareza 1.0', VD), ('28002 narrador  clareza 1.0', VD), ('31005 mãe       clareza 1.0', VD)], 830, 34), 1010, 660, e); return c
def c_natural():
    c = Cena('natural'); c.tit('Tradução boa ninguém percebe'); c.vid('l6', 16.5, 500, 190, 690, .01, cue('natural', 'dizia') - .05); c.txt('antes', 90, 180, 36, CZ, 'b', em=cue('natural', 'dizia')); c.txt('depois', 1010, 180, 36, OURO, 'b', em=cue('natural', 'dizia')); r = cue('natural', 'revisto')
    L = (('TECLA PARA CONTINUAR', 'APERTE UMA TECLA', cue('natural', 'dizia'), r), ('Prendam-no!', 'Prendam esse homem!', cue('natural', 'prendam'), cue('natural', 'prendam', 1)), ('Não o machuquem!', 'Não façam mal a ele!', cue('natural', 'vinte') if any('vinte' in nrm(w) for w, *_ in TV['natural']['pal']) else cue('natural', '29'), None), ('com tanta estranheza?', 'desse jeito?', None, None), ('Ora, certa manhã...', 'Numa bela manhã...', None, None)); u = 0
    for i, (a, b, x, y) in enumerate(L): x = x if x else u + .5; y = y if y else x + .25; u = x; Y = 245 + i * 125; c.cx(80, Y, 880, 104, x); c.txt(a, 115, Y + 24, 42, CZ, em=x); c.cx(1000, Y, 840, 104, y, cor=VINHO); c.txt(b, 1035, Y + 24, 42, CREME, 'b', em=y)
    c.põe(jogo('29 falas regravadas', 4, False), 960, 890, cue('natural', 'regravadas')); return c
def c_teste():
    c = Cena('teste'); c.tit('O jogo testado por um robô'); z = cue('teste', 'fotos', 1); hh = 222; a = cue('teste', 'cenas')
    c.vid('menu', 17.6, 80, 190, 690, .2, a); c.põe(cod([('# grava.py aperta as teclas', CZ), 'd308 k111 u308   Alt+O, opções', 'k9               Tab', 'k13              Enter', 'f                tira a foto'], 800, 30), 1050, 300, cue('teste', 'aperta'), a)
    for i in range(1, 15): x, y = 90 + (i - 1) % 5 * 352, 150 + (i - 1) // 5 * 262; c.vid('l%d' % i if i > 1 else 'ab_pt', INIF[i] if i > 1 else 235, x, y, hh, a + .05 * i, z)
    a = moldura(corte(S + 'r1/n9/g003.png', 1280, 571), 6); c.põe(a, 314, 170, z + .1); c.txt('"Nal como chegou"', 960, 790, 60, VM, 'b', em=cue('teste', 'chegou') - .8, anc='m'); c.txt('certo: "Tal como chegou"', 960, 880, 48, VD, 'b', em=cue('teste', 'trocada'), anc='m'); return c
def c_mister():
    c = Cena('mister'); c.tit('No MiSTer e no PC'); import glob; p = sorted(glob.glob(S + 'mister3/**/*prince2*.png', recursive=True))[3]; c.põe(moldura(foto(p, 600)), 80, 200, cue('mister', 'vai')); c.txt('foto da tela tirada no próprio MiSTer', 86, 830, 32, CZ, em=cue('mister', 'vai')); e = cue('mister', 'também'); c.vid('ab_pt', 236, 1000, 206, 600, e); e = cue('mister', 'karamelo') if any('karamelo' in nrm(w) for w, *_ in TV['mister']['pal']) else cue('mister', 'motor') + .8; c.txt('Karamelo Emulador, grátis: karamelo-emu.com', 1000, 830, 32, OURO, 'b', em=e); return c
def c_result(): c = Cena('result'); c.põe(jogo('Olha como ficou', 8), 330, 440, cue('result', 'olha')); return c
def c_fim():
    c = Cena('fim', TV['fim']['dur'] + 9); c.tit('Tutorial avançado, na descrição'); e = cue('fim', 'tutorial')
    for i, (n, w) in enumerate((('01_antes_e_depois', 'tutorial'), ('02_arquivo_dat', 'documentação'), ('05_som_das_falas', 'scripts'))): p = Image.open(f'{R}tutorial/imagens/{n}.png').convert('RGB'); p = p.resize((560, 560 * p.height // p.width), Image.LANCZOS).crop((0, 0, 560, 300)); c.põe(moldura(p, 4), 80 + i * 600, 190, cue('fim', w))
    e = cue('fim', 'só'); c.txt('O jogo não vem no pacote: use a sua própria cópia', 80, 530, 40, BR, em=e); e = cue('fim', 'qual'); c.põe(jogo('Qual jogo você quer em português?', 4), 80, 630, e); e = cue('fim', 'inscreve'); c.põe(jogo('@GuhClemente', 6), 80, 780, e); c.txt('youtube.com/@GuhClemente', 1140, 800, 44, OURO, 'b', em=e); return c
def cheia(n, t, d, rot): # trecho do jogo em tela cheia
    c = Cena(None, d, False); o = Image.fromarray(orn()[29:122, 0:39]).resize((240, 1080), Image.NEAREST); c.b.paste(o, (0, 0)); c.b.paste(o.transpose(Image.FLIP_LEFT_RIGHT), (1680, 0)); c.v.append([n, t, 240, 0, 1080, 0, None])
    if rot: q = ft('b', 40); w = int(q.getlength(rot)) + 60; L = Image.new('RGBA', (w, 70)); g = ImageDraw.Draw(L); g.rounded_rectangle((0, 0, w - 1, 69), 12, fill=(*FUNDO, 235), outline=(*OURO, 255), width=3); g.text((30, 12), rot, font=q, fill=(*OURO, 255)); c.põe(L, 270, 26, .01, 3.2, 0)
    return c
q = TJ['ab_pt']; r = TJ['ab_en']; m = TJ['n6']
Z_ = lambda T, k: T[k][0] + T[k][1] + .7
CLIPE = {'j_en': ('ab_en', r['27020'][0] - .5, 6.2, 'ORIGINAL, 1993'), 'j_pt': ('ab_pt', q['27020'][0] - .5, 6.9, 'EM PORTUGUÊS'), 'r1': ('ab_pt', q['27019'][0] - .4, Z_(q, '27026') - q['27019'][0] + .4, None), 'r2': ('n6', m['31001'][0] - .5, Z_(m, '31006') - m['31001'][0] + .5, None), 'r3': ('ab_pt', 222, 13, None), 'r4': ('ab_pt', 303, 6, None)}
ORDEM = ['j_en', 'j_pt', 'abre', 'mapa', 'dat', 'texto', 'acento', 'imagem', 'voz', 'mix', 'natural', 'teste', 'mister', 'result', 'r1', 'r2', 'r3', 'r4', 'fim']
def cena(k): return cheia(*CLIPE[k][:1], *CLIPE[k][1:]) if k in CLIPE else globals()['c_' + k]()
def faz(k):
    c = cena(k); N = int(round(c.dur * FPS)); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-threads', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', P + k + '.mp4'], stdin=subprocess.PIPE); c.roda(lambda F: ff.stdin.write(F.tobytes())); ff.stdin.close(); ff.wait(); return k, N
def previa(k):
    c = cena(k); o = []; [c.quadro_em(c.dur * x, o) for x in ((.3, .62, .97) if k not in CLIPE else (.5,))]; return k, [i.resize((640, 360), Image.LANCZOS) for i in o]
if __name__ == '__main__':
    K = sys.argv[2:] or ORDEM
    with ProcessPoolExecutor(4) as e:
        if sys.argv[1] == 'cena': [print(*x, flush=True) for x in e.map(faz, K)]
        if sys.argv[1] == 'previa':
            Z = list(e.map(previa, K)); s = Image.new('RGB', (1920, 360 * len(Z)))
            for i, (k, L) in enumerate(Z): [s.paste(p, (640 * j, 360 * i)) for j, p in enumerate(L)]
            s.save(S + 'previa.png'); print(sum(cena(k).dur for k in K))