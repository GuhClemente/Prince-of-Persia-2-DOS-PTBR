# SHAP (sem a soma): u16 altura, u16 largura, u8 ?, u8 info (bits 4-6 = profundidade-1, 0-3 = metodo), dados
# metodo: 0 simples, 1/2 RLE (linha/coluna), 3/4 LZG (linha/coluna)
import struct
def rle(d, n):
    o = bytearray(); i = 0
    while len(o) < n and i < len(d):
        c = d[i]; i += 1
        if c < 128: o += d[i:i + c + 1]; i += c + 1
        else: o += d[i:i + 1] * (256 - c); i += 1
    return bytes(o[:n])
def lzg(d, n):
    J = bytearray(1024); j = 1024 - 66; o = bytearray(); i = 0
    while len(o) < n and i < len(d):
        m = d[i]; i += 1
        for k in range(8):
            if len(o) >= n or i >= len(d): break
            if m >> k & 1: J[j] = d[i]; o.append(d[i]); i += 1; j = (j + 1) & 1023
            else:
                if i + 1 >= len(d): i = len(d); break
                a = d[i] << 8 | d[i + 1]; i += 2; p = a & 1023; t = (a >> 10) + 3
                for _ in range(t):
                    if len(o) >= n: break
                    J[j] = J[p]; o.append(J[p]); j = (j + 1) & 1023; p = (p + 1) & 1023
    lzg.usado = i; return bytes(o)
def blocos(d):   # varios blocos: u16 tamanho aberto + LZG
    b = b''; i = 0
    while i + 2 < len(d):
        T = struct.unpack_from('<H', d, i)[0]; b += lzg(d[i + 2:], T); i += 2 + lzg.usado
    return b
def abre(d):
    h, w, z, f = struct.unpack_from('<HHBB', d); bp = (f >> 4 & 7) + 1; m = f & 15; L = (w * bp + 7) // 8; n = L * h
    if h == 0 or w == 0: return h, w, z, f, b''
    if f == 0xf3:   # 256 cores: u16 tamanho aberto, LZG, e cada linha = u16 bytes + trechos (c<128: c+1 pontos; senao repete (c&127)+1 vezes)
        b = blocos(d[6:]); i = 0; o = bytearray()
        for y in range(h):
            q = struct.unpack_from('<H', b, i)[0]; i += 2; e = i + q; L = bytearray()
            while i < e:
                c = b[i]; i += 1
                if c < 128: L += b[i:i + c + 1]; i += c + 1
                else: L += b[i:i + 1] * ((c & 127) + 1); i += 1
            if len(L) != w: return h, w, z, f, None
            o += L
        return h, w, z, f, bytes(o)
    p = d[6:]; p = p[:n] if m == 0 else rle(p, n) if m in (1, 2) else lzg(p, n) if m in (3, 4) else None
    if p is None: return h, w, z, f, None
    if m in (2, 4): p = bytes(p[x * h + y] if x * h + y < len(p) else 0 for y in range(h) for x in range(L))
    if bp < 8: p = bytes((p[y * L + x * bp // 8] >> (8 - bp - x * bp % 8)) & ((1 << bp) - 1) if y * L + x * bp // 8 < len(p) else 0 for y in range(h) for x in range(w))
    return h, w, z, f, p
def paleta(d):
    P = [min(255, v * 255 // 63) for v in d[:768]]; return P + [0] * (768 - len(P))
if __name__ == '__main__':
    import os, sys, glob, collections
    from PIL import Image, ImageDraw
    from dat import le
    B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = B + '/trabalho/imagens_en'; os.makedirs(O, exist_ok=True)
    CINZA = sum(([((i * 37) % 200) + 55 if i else 0] * 3 for i in range(256)), [])
    for a in sys.argv[1:]:
        R = le(B + '/original/PPersia2/' + a)[3]; PL = {id: d[1:] for t, id, pos, tam, f, d in R if t == 'PALT'}; I = []; C = collections.Counter()
        for t, id, pos, tam, f, d in R:
            if t != 'SHAP' or tam < 7: continue
            h, w, z, fl, p = abre(d[1:]); C[hex(fl), z] += 1
            if not p or len(p) != h * w: print('erro', a, id, h, w, hex(fl), len(p or b'')); continue
            im = Image.frombytes('P', (w, h), p); k = max([q for q in PL if q <= id] or [0]); im.putpalette(paleta(PL[k]) if k and fl >> 4 & 7 == 7 else CINZA); I.append((id, im.convert('RGB')))
        x = y = al = 0; W = Image.new('RGB', (1600, 9000), (60, 0, 60)); D = ImageDraw.Draw(W)
        for id, im in I:
            if x + max(im.width, 34) > 1600: x = 0; y += al + 12; al = 0
            D.text((x, y), str(id), fill=(255, 255, 0)); W.paste(im, (x, y + 11)); x += max(im.width, 34) + 3; al = max(al, im.height)
        W.crop((0, 0, 1600, y + al + 12)).save(f'{O}/{a[:-4]}.png'); print(a, len(I), 'altura', y + al, C)
