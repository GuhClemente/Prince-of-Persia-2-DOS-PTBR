# Gera em trabalho/jogo/ os .DAT (e o PRINCE.EXE, quando existir textos_exe.py) em portugues. uso: traduz.py
import os, struct, glob
from dat import le
import acentos, txt4, som, textos_pt as T
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = B + '/original/PPersia2/'; O = B + '/trabalho/jogo/'; os.makedirs(O, exist_ok=True)
def grava(arq, muda):
    """muda = {(tag, id): dados sem a soma}. Guarda a ordem e as marcas do original"""
    b, o, s, R = le(G + arq); novo = b[:6]; onde = []; falta = dict(muda)
    for t, id, pos, tam, f, d in R:   # a ordem no indice nao e a ordem no arquivo; tanto faz para o jogo
        x = falta.pop((t, id), None)
        if x is None: x = d[1:]
        assert len(x) < 65536, (t, id, len(x)); onde.append((len(novo), len(x))); novo += bytes([(255 - sum(x)) & 255]) + x
    assert not falta, falta.keys()
    I = bytearray(b[o:o + s]); n = struct.unpack_from('<H', I)[0]; k = 0
    for i in range(n):
        d = struct.unpack_from('<4sH', I, 2 + 6 * i)[1]; m = struct.unpack_from('<H', I, d)[0]
        for j in range(m): struct.pack_into('<IH', I, d + 4 + 11 * j, *onde[k]); k += 1
    novo = struct.pack('<IH', len(novo), s) + novo[6:] + bytes(I); open(O + arq, 'wb').write(novo)
    N = le(O + arq)[3]; assert len(N) == len(R) and all(sum(r[5]) & 255 == 255 for r in N); print(arq, len(b), '->', len(novo))
def strl(L): return bytes([len(L)]) + b''.join(x.replace('|', '\r').encode('cp850') + b'\0' for x in L)
def fontes_pt(): F = {id: d[1:] for t, id, pos, tam, f, d in le(G + 'PRINCE.DAT')[3] if t == 'FONT'}; return F, {id: acentos.refaz(id, F) for id in F}
if __name__ == '__main__':
    F0, F = fontes_pt()
    P = {('FONT', i): d for i, d in F.items()}; P.update({('TXT4', i): txt4.fecha(x.encode('cp850')) for i, x in T.TXT4.items()}); grava('PRINCE.DAT', P)
    im = {'NIS.DAT': {}, 'TRANS.DAT': {}}
    if os.path.exists(B + '/ferramentas/imagens.py'): import imagens; im = imagens.faz()
    for arq, X in (('NIS.DAT', T.NIS), ('TRANS.DAT', T.TRANS)):
        M = {('STRL', i): strl(L) for i, L in X.items()}
        for t, id, pos, tam, f, d in le(G + arq)[3]:
            if t == 'STRL': assert id in X and len(X[id]) == d[1], (id, d[1])
        for L in X.values():
            for x in L:
                for y in x.split('|'):
                    w = acentos.largura(F, 10, y)
                    if w > 276: print('  largo', w, y)
        M.update(im[arq]); grava(arq, M)
    pt = B + '/dub/pcm/'; S = {('\0SND', int(os.path.basename(p)[:-3])): som.fecha(11000, open(p, 'rb').read()) for p in glob.glob(pt + '*.u8')}
    if S: grava('NISDIGI.DAT', S)
    if os.path.exists(B + '/ferramentas/textos_exe.py'): import textos_exe; textos_exe.faz(G, O)
