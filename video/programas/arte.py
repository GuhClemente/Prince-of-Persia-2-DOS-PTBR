# Pecas de desenho comuns as figuras e ao video: letra do jogo, cores, quadros das gravacoes
import sys, os, json, subprocess, functools, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = 'D:/0dos/Prince of Persia 2 PT-BR/'; S = 'C:/gravacoes/'; sys.path.insert(0, R + 'ferramentas')
import acentos, traduz, shap; from dat import le; from fontes import fonte
G = R + 'original/PPersia2/'; CREME, LARANJA, OURO, VINHO, ESC, FUNDO = (255, 242, 165), (206, 68, 40), (235, 180, 70), (134, 14, 22), (62, 8, 16), (24, 10, 18); BR, CZ = (244, 236, 224), (190, 172, 160); VD, VM = (120, 220, 140), (255, 96, 84)
W0 = 'C:/Windows/Fonts/'
@functools.lru_cache(None)
def ft(q, n):
    f = ImageFont.truetype(W0 + {'t': 'bahnschrift.ttf', 'b': 'bahnschrift.ttf', 'c': 'CascadiaMono.ttf'}[q], n)
    if q == 'b': f.set_variation_by_name('Bold')
    return f
_, FT = traduz.fontes_pt(); GL = {i: fonte(FT[i])[3] for i in FT}; HD = {i: fonte(FT[i])[2] for i in FT}
def jogo(t, esc=4, grande=True, sombra=True, cor=CREME, cs=LARANJA):   # texto com a letra do jogo, em RGBA
    a, b = (12, 13) if grande else (10, 11); L = [(np.array(acentos.mat(GL[a][c]), bool), np.array(acentos.mat(GL[b][c]), bool)) if GL[a][c][1] else (np.zeros((1, 6), bool),) * 2 for c in t.encode('cp850')]; h = max(len(m) for m, _ in L); w = sum(m.shape[1] for m, _ in L); C = np.zeros((h, w), bool); Z = C.copy(); x = 0
    for m, s in L: C[:len(m), x:x + m.shape[1]] = m; Z[:len(s), x:x + s.shape[1]] = s; x += m.shape[1]
    o = np.zeros((h + 1, w + 1, 4), np.uint8); q = np.zeros((h + 1, w + 1), bool); q[1:, 1:] = C; o[q] = (*ESC, 255); q[:] = False; q[:h, :w] = C; o[q] = (*cor, 255)
    if sombra: q[:h, :w] = Z & C; o[q] = (*cs, 255)
    ln = np.flatnonzero(o[..., 3].any(1)); o = o[:ln[-1] + 1]; return Image.fromarray(o.repeat(esc, 0).repeat(esc, 1))
def poe(I, p, x, y, cx=False): x -= p.width // 2 if cx else 0; I.paste(p, (int(x), int(y)), p if p.mode == 'RGBA' else None); return x + p.width
@functools.lru_cache(None)
def info(n): return json.load(open(f'{S}grav/s_{n}_t/info.json'))
def quadros(n, t, d, fps=30):   # quadros 320x200 da gravacao
    i = info(n)['segs'][1]; r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t - i[1] / 60):.4f}', '-i', f'{S}grav/s_{n}_t/{i[0]}', '-t', f'{d + .2:.3f}', '-r', str(fps), '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout; return np.frombuffer(r, np.uint8).reshape(-1, 200, 320, 3)[:int(round(d * fps))]
def tela(q, h=600): a = Image.fromarray(q); w = h * 4 // 3; return a.resize((1280, 1000), Image.NEAREST).resize((w, h), Image.LANCZOS)
def quadro(n, t, h=600): return tela(quadros(n, t, .1)[0], h)
def foto(p, h=600): return Image.open(p).convert('RGB').resize((h * 4 // 3, h), Image.LANCZOS)
def moldura(p, b=6, cor=OURO): o = Image.new('RGB', (p.width + 2 * b, p.height + 2 * b), cor); o.paste(p, (b, b)); return o
def onda(caminho, w, h, cor, dur=None):   # desenho do som
    v = wave.open(caminho); x = np.frombuffer(v.readframes(v.getnframes()), np.uint8) / 128. - 1; n = int((dur or len(x) / 11111) * 11111); x = np.pad(x, (0, max(0, n - len(x))))[:n]; I = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(I); e = np.linspace(0, n, w + 1).astype(int)
    for i in range(w): p = x[e[i]:max(e[i] + 1, e[i + 1])]; d.line((i, h / 2 - p.max() * h / 2 - 1, i, h / 2 - p.min() * h / 2 + 1), fill=(*cor, 255))
    return I
def fundo(w, h):
    y = np.linspace(0, 1, h)[:, None, None]; a = np.array((46, 12, 22)) * (1 - y) + np.array((16, 7, 14)) * y; return Image.fromarray(np.broadcast_to(a, (h, w, 3)).astype(np.uint8).copy())
def img(arq, i, orig=True):   # imagem SHAP como matriz
    if orig: d = {(id): d[1:] for t, id, p, m, f, d in le(G + arq)[3] if t == 'SHAP'}[i]
    else: import imagens; d = PT()[arq][('SHAP', i)]
    h, w, z, f, p = shap.abre(d); return np.frombuffer(p, np.uint8).reshape(h, w)
@functools.lru_cache(None)
def PT(): import imagens; return imagens.faz()
def pinta(a, C, e): o = np.zeros((*a.shape, 4), np.uint8); [o.__setitem__(a == k, (*c, 255)) for k, c in C.items()]; return Image.fromarray(o.repeat(e, 0).repeat(e, 1))
TIT = {207: (255, 150, 40), 144: (60, 20, 10)}
INIF = {2:17.5,3:16.2,4:16.6,5:16.2,6:15.8,7:20.0,8:15.6,9:16.2,10:74.6,11:19.6,12:19.6,13:20.8,14:13.4}   # segundo em que cada fase aparece na gravacao
