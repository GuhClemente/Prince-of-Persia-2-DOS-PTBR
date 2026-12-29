# Telas com texto em portugues, montadas com as letras das telas originais. faz() devolve {arquivo: {('SHAP', id): dados sem a soma}}
import struct, os
import numpy as np
from PIL import Image
import shap
from dat import le
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = B + '/original/PPersia2/'
def fecha_lzg(d):   # inverso de shap.lzg: janela de 1024, copia de 3 a 66
    J = bytearray(1024); j = 1024 - 66; o = bytearray(); i = 0; n = len(d)
    while i < n:
        k0 = len(o); o.append(0)
        for k in range(8):
            if i >= n: break
            mt, mp = 0, 0
            for p in range(1024):
                if J[p] != d[i]: continue
                t = 0; esc = {}
                while t < 66 and i + t < n:   # simula o abridor, que escreve na janela enquanto le
                    q = (p + t) & 1023; v = esc.get(q, J[q])
                    if v != d[i + t]: break
                    esc[(j + t) & 1023] = v; t += 1
                if t > mt: mt, mp = t, p
                if t == 66: break
            if mt >= 3: a = (mt - 3) << 10 | mp; o += bytes([a >> 8, a & 255]); t = mt
            else: o[k0] |= 1 << k; o.append(d[i]); t = 1
            for v in d[i:i + t]: J[j] = v; j = (j + 1) & 1023
            i += t
    return bytes(o)
def linha(L):   # trechos: c<128 = c+1 pontos; senao repete (c&127)+1 vezes
    o = b''; i = 0; s = b''
    while i < len(L):
        t = 1
        while i + t < len(L) and t < 128 and L[i + t] == L[i]: t += 1
        if t >= 3:
            if s: o += bytes([len(s) - 1]) + s; s = b''
            o += bytes([127 + t, L[i]]); i += t
        else:
            s += L[i:i + 1]; i += 1
            if len(s) == 128: o += bytes([127]) + s; s = b''
    if s: o += bytes([len(s) - 1]) + s
    return struct.pack('<H', len(o)) + o
def fecha(a):
    b = b''.join(linha(r.tobytes()) for r in a); assert len(b) < 8192, len(b)
    d = struct.pack('<HHBB', *a.shape, 1, 0xf3) + struct.pack('<H', len(b)) + fecha_lzg(b)
    assert shap.abre(d)[4] == a.tobytes(); return d
def faz():
    S = {(q, i): d[1:] for q in ('NIS', 'TRANS') for t, i, p, m, f, d in le(G + q + '.DAT')[3] if t == 'SHAP'}
    def im(q, i): h, w, z, f, p = shap.abre(S[q, i]); return np.frombuffer(p, np.uint8).reshape(h, w)
    br, jo, po, so, fim0 = im('NIS', 27004), im('NIS', 27005), im('TRANS', 25312), im('TRANS', 25313), im('NIS', 26015)
    # "Broderbund Software apresenta"
    a = br.copy(); a[46:] = 0; let = jo[4:11, 45:56]; t = br[46:58, 23:94]; x = 16
    a[47:54, x:x + 11] = let; a[46:58, x + 11:x + 11 + t.shape[1]] = t; a[47:54, x + 11 + t.shape[1]:x + 22 + t.shape[1]] = let; apres = a
    # "uma obra de Jordan Mechner"
    a = jo.copy(); a[:16] = 0
    def baixa(r): return np.delete(r, (len(r) - 5, len(r) - 3), 0)
    pec = [(baixa(br[5:14, 85:98]), 4), (jo[4:15, 80:94], 4), (jo[4:11, 45:56], 4), None, (baixa(jo[33:42, 11:23]), 4), (jo[0:11, 107:117], 0), (br[47:54, 34:43], 4), (jo[4:11, 45:56], 4), None, (baixa(br[1:14, 114:125]), 0), (jo[4:15, 94:104], 4)]; x = 22
    for p in pec:
        if p is None: x += 7; continue
        r, y = p; a[y:y + len(r), x:x + r.shape[1]] = np.where(r > 0, r, a[y:y + len(r), x:x + r.shape[1]]); x += r.shape[1] + 1
    game = a
    # letra manuscrita: (imagem, colunas, linhas, linha de base)
    from scipy import ndimage as nd
    comp = {}
    for n, z in (('p', po), ('s', so)): comp[n] = nd.label(z == 207, np.ones((3, 3)))[0]
    def pega(n, ks, base):
        m = np.isin(comp[n], ks); ys, xs = np.where(m); return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], ys.min() - base
    L = {'A': pega('s', [10], 70), 'S': pega('s', [2], 28), 'o': pega('s', [6], 28), 'm': pega('s', [15], 70), 'l': pega('s', [12], 70), 'r': pega('p', [14], 33),
         'a': pega('s', [16], 70), 'e': pega('s', [18], 70), 'h': pega('s', [3], 28), 'F': pega('s', [11], 70), 'i': pega('p', [6, 15], 33)}
    O, oy = pega('p', [5], 33); C = O.copy(); C[8:20, 24:] = 0; C[5:, 30:] = 0; C[8:, 22:][:9] = 0; L['C'] = C[:, :31], oy
    l, ly = L['l']; o, y1 = L['o']; b = np.zeros((max(len(l), y1 - ly + len(o)), 13), bool); b[:len(l), :l.shape[1]] |= l; b[y1 - ly:y1 - ly + len(o), 1:1 + o.shape[1]] |= o; L['b'] = b, ly
    def frase(a, base, t, x, kern={}):
        for i, c in enumerate(t):
            if c == ' ': x += 9; continue
            m, y = L[c]; h, w = m.shape; a[base + y:base + y + h, x:x + w] |= m; x += w + 1 + kern.get(t[i:i + 2], 0)
        return x
    def sombra(m, c, s): r = np.zeros(m.shape, np.uint8); q = np.zeros_like(m); q[1:, 1:] = m[:-1, :-1]; r[q] = s; r[m] = c; return r
    m = np.zeros(so.shape, bool); f1 = frase(m, 28, 'A Sombra', 22, {'A ': -4}); f2 = frase(m, 70, 'e a Chama', 34, {'Ch': 0}); tit = sombra(m, 207, 144); print('   titulo ate', f1, f2)
    # "Fim": as mesmas letras, 1,75 vez maiores
    m = np.zeros((36, 60), bool); f3 = frase(m, 29, 'Fim', 1, {'Fi': -2, 'im': 2}); E = 1.75
    g = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((int(60 * E), int(36 * E)), Image.BICUBIC).convert('L'), float); g = nd.gaussian_filter(g, .8) > 118
    ys, xs = np.where(g); g = g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; a = np.zeros(fim0.shape, np.uint8); M = np.zeros(a.shape, bool); y, x = 1, (179 - g.shape[1]) // 2; M[y:y + g.shape[0], x:x + g.shape[1]] = g[:54]
    for dx, dy in ((3, 2), (3, 1), (2, 2), (2, 1), (1, 1)): q = np.zeros_like(M); q[dy:, dx:] = M[:-dy, :-dx]; a[q] = 255
    q = np.zeros_like(M); q[:, 1:] = M[:, :-1]; a[M] = 7; a[M & ~q] = 2; q = np.zeros_like(M); q[:, :-1] = M[:, 1:]; a[M & ~q] = 5
    N = ['.###ss0.........###ss0', '#####ss0.......###ss0.', '#s0##ss0.......##ss0..', '.s.###ss0......##ss0..', '...###ss0.....##ss0...', '...####ss0....##ss0...', '..##s###ss0...##ss0...', '..##s.##ss0..##ss0....',
         '..##ss###ss0.##ss0....', '.##ss0.###ss0##ss0....', '.##ss0..##ss##ss0.....', '.##ss0..###s##ss0.....', '##ss0....#####ss0.....', '##ss0....####ss0......', '#ss0......##ss0.......']
    ini = np.array([[{'0': 0, '.': 10, '#': 14, 's': 15}[c] for c in r] for r in N], np.uint8)
    return {'NIS.DAT': {('SHAP', 27004): fecha(apres), ('SHAP', 27005): fecha(game), ('SHAP', 26015): fecha(a), ('SHAP', 25004): fecha(ini), ('SHAP', 25003): fecha(ini), ('SHAP', 25007): S['NIS', 25006]}, 'TRANS.DAT': {('SHAP', 25313): fecha(tit)}}
if __name__ == '__main__':
    R = faz(); W = Image.new('RGB', (1010, 1130), (90, 90, 120)); y = 4; COR = {14: (255, 242, 165), 15: (206, 68, 40), 13: (109, 12, 28), 255: (0, 0, 0), 207: (230, 180, 60), 144: (90, 90, 90), 7: (129, 32, 8), 2: (125, 80, 246), 5: (238, 133, 109), 10: (60, 60, 160)}
    for q in R:
        for k, d in R[q].items():
            h, w, z, f, p = shap.abre(d); I = Image.new('RGB', (w, h)); I.putdata([COR.get(c, (90, 90, 120)) for c in p]); W.paste(I.resize((w * 4, h * 4), 0), (4, y)) if h > 20 else W.paste(I.resize((w * 4, h * 4), 0), (840, 10 + 90 * (k[1] - 25004) // 3)); y += h * 4 + 6 if h > 20 else 0; print(q, k[1], h, w, len(d), 'era', len(shap.abre(d)[4]))
    W.save(B + '/trabalho/imagens_pt.png')
