# Fontes com acentos (codigos da pagina 850) feitos a partir das letras do jogo. 10/12 = corpo da letra; 11/13 = sombra (ultimo ponto de cada trecho); 100 = letra miuda
import struct
from fontes import fonte
AC = {  # tamanho: (acento minuscula, linha), (acento maiuscula, linha)
 10: {'´': (['..##', '.##.', '##..'], 0), '`': (['##..', '.##.', '..##'], 0), '^': (['.##.', '####', '#..#'], 0), '~': (['.####..', '##.####'], 0), ',': (['##.', '.##', '##.'], 11),
      'M´': (['..##', '.##.'], 0), 'M`': (['##..', '.##.'], 0), 'M^': (['.##.', '#..#'], 0), 'M~': (['.####..', '##.####'], 0), 'corta': (4, 7)},
 12: {'´': (['...##', '..###', '.##..'], 1), '`': (['##...', '###..', '..##.'], 1), '^': (['..##..', '.####.', '##..##'], 1), '~': (['.##..#', '######', '#..##.'], 1), ',': (['##.', '.##', '###'], 14),
      'M´': (['...##', '..##.', '.##..'], 0), 'M`': (['##...', '.##..', '..##.'], 0), 'M^': (['..##..', '.####.', '##..##'], 0), 'M~': (['.##..#', '#..##.'], 0), 'corta': (4, 6, 11)},
 100: {'´': (['.#', '#.'], 0), '`': (['#.', '.#'], 0), '^': (['.#.', '#.#'], 0), '~': (['.##', '##.'], 0), ',': (['.#', '#.'], 6),
       'M´': (['.#'], 0), 'M`': (['#.'], 0), 'M^': (['.#.'], 0), 'M~': (['###'], 0), 'corta': ()}}
AC[11] = AC[10]; AC[13] = AC[12]
LISTA = 'áa´ àa` âa^ ãa~ ée´ êe^ íi´ óo´ ôo^ õo~ úu´ üu^ çc, ÁA´ ÀA` ÂA^ ÃA~ ÉE´ ÊE^ ÍI´ ÓO´ ÔO^ ÕO~ ÚU´ ÇC,'.split()
def mat(g): h, w, f, R = g; return [[R[y][x // 8] >> (7 - x % 8) & 1 for x in range(w)] for y in range(h)]
def pac(m):
    h, w = len(m), len(m[0]); bw = (w + 7) // 8; o = struct.pack('<3H', h, w, 0)
    for r in m: o += int(''.join(map(str, r)).ljust(bw * 8, '0'), 2).to_bytes(bw, 'big')
    return o
def letra(id, corpo, sombra, ac):
    """corpo e sombra = matrizes da letra base; devolve a matriz com acento da fonte id"""
    c, s = [r[:] for r in corpo], [r[:] for r in sombra]; T = AC[id]; H = len(c); lin = [y for y in range(H) if any(c[y])]
    mai = ac[0] == 'M'; k = ac if ac != 'M,' else ','
    if ac == '´i':       # tira o pingo
        k = '´'; n = 4 if id < 100 else 1
        for y in range(n): c[y] = [0] * len(c[0]); s[y] = [0] * len(c[0])
        lin = [y for y in lin if y >= n]
    if mai and k != ',':
        for y in sorted((lin[0] + d - 1 for d in T['corta']), reverse=True):
            for m in (c, s): del m[y]; m.insert(0, [0] * len(m[0]))
    D, y0 = T[k]; xs = [x for r in c for x in range(len(r)) if r[x]]; a, b = min(xs), max(xs); L = len(D[0])
    if len(c[0]) < L + (1 if id < 100 else 0):   # i miudo: alarga
        for m in (c, s):
            for r in m: r += [0] * (L + 1 - len(r))
    x0 = max(0, min(len(c[0]) - L, a + (b - a + 1 - L + 1) // 2)); novo = s if id in (11, 13) else c
    for i, r in enumerate(D):
        for j, p in enumerate(r):
            y = y0 + i
            if p == '#' and y < len(novo) and (id not in (11, 13) or j + 1 == L or r[j + 1] != '#'): novo[y][x0 + j] = 1
    return novo
ARROBA = {10: (1, """....########....
..###......###..
.###........###.
.###..#####.###.
.###.###.##.###.
.###.##..##.###.
.###.###.##.###.
.###..########..
.###............
..###......##...
....#######....."""), 12: (1, """......#########......
....####.....####....
...###.........####..
..###...........###..
.####...######..###..
.####..###.###..###..
.####.###..###..###..
.####.###..###..###..
.####.###..###.####..
.####..####.######...
..####...............
...####......###.....
.....#########.......""")}
def arroba(id, H):   # a fonte do jogo nao tem "@"
    n = {11: 10, 13: 12}.get(id, id); y0, s = ARROBA[n]; L = s.split(); w = len(L[0]); assert all(len(r) == w for r in L); m = [[0] * w for _ in range(H)]
    for y, r in enumerate(L):
        for x in range(w):
            if r[x] != '#': continue
            fim = r.find('.', x) - x if '.' in r[x:] else w - x; ini = x - r.rfind('.', 0, x) - 1   # pontos que faltam / que ja passaram no trecho
            m[y0 + y][x] = int(id == n or fim == 1 or (id == 13 and fim == 2 and ini >= 2))
    return m
def refaz(id, F):
    """F = {id: dados sem a soma}; devolve a fonte id com os acentos"""
    a, b, H, g = fonte(F[id]); par = {10: 10, 11: 10, 12: 12, 13: 12, 100: 100}[id]; G = fonte(F[par])[3]; N = {k: pac(mat(v)) if v[0] and v[1] else struct.pack('<3H', *v[:3]) for k, v in g.items()}
    for x in LISTA:
        novo, base, ac = x; M = base.isupper(); q = 'M' + ac if M else ac
        if base == 'i': q = '´i'
        N[novo.encode('cp850')[0]] = pac(letra(id, mat(G[ord(base)]), mat(g[ord(base)]), q))
    if id != 100: N[ord('@')] = pac(arroba(id, len(mat(g[ord('G')]))))
    z = max(max(N), b); vazio = N.get(0x23, struct.pack('<3H', 0, 0, 0)) if id != 100 else struct.pack('<3H', 0, 0, 0); n = z - a + 1
    off = []; corpo = b''; ini = 10 + 2 * n
    for c in range(a, z + 1): off.append(ini + len(corpo)); corpo += N.get(c, vazio)
    return bytes([a, z]) + struct.pack('<4h', *H) + struct.pack(f'<{n}H', *off) + corpo
def largura(F, id, t):
    H, g = fonte(F[id])[2:]; return sum(g[c][1] + H[3] for c in t.encode('cp850') if c in g) - H[3]
