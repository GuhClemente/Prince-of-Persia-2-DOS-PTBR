# Junta as cenas, monta o som, as legendas e os capitulos
from video import *
import difflib
SR = 48000; NOME = 'Prince of Persia 2 em portugues - como foi feito'
def wav48(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, '<f4').reshape(-1, 2).copy()
def rms(x): b = x[:len(x) // 4800 * 4800].reshape(-1, 4800, 2); e = np.sqrt((b ** 2).mean((1, 2))); return np.sqrt((e[e > e.max() * .1] ** 2).mean())
def jogo_som(n, t, d): x = np.fromfile(f'{S}grav/s_{n}_t/som.s16', '<i2', offset=int(t * SR) * 4, count=int(d * SR) * 2).reshape(-1, 2) / 32768.; f = np.ones(len(x)); a = int(.12 * SR); f[:a] = np.linspace(0, 1, a); f[-a:] = np.linspace(1, 0, a); return x * f[:, None]
def tc(t): h = int(t * 1000); return f'{h // 3600000:02}:{h // 60000 % 60:02}:{h // 1000 % 60:02},{h % 1000:03}'
def blocos(k):   # legenda da narracao, com o tempo das palavras
    W = T[k].split(); A = [''.join(nrm(w)) for w in W]; B = [''.join(nrm(w)) for w, a, b in TV[k]['pal']]; t = [None] * len(W)
    for a, b, n in difflib.SequenceMatcher(None, A, B, False).get_matching_blocks():
        for i in range(n): t[a + i] = TV[k]['pal'][b + i][1:]
    c = [i for i, x in enumerate(t) if x]; ini = np.interp(range(len(W)), c, [t[i][0] for i in c]); fim = np.interp(range(len(W)), c, [t[i][1] for i in c]); o = []; g = []
    for i, w in enumerate(W):
        g.append(i); s = ' '.join(W[j] for j in g); prox = len(s) + 1 + (len(W[i + 1]) if i + 1 < len(W) else 99)
        if w[-1] in '.!?' or (w[-1] in ',:' and len(s) > 34) or prox > 74: o.append((ini[g[0]] + INI, fim[i] + INI + .15, s)); g = []
    return o
def quebra(s):
    if len(s) <= 40: return s
    p = [i for i, c in enumerate(s) if c == ' ']; m = min(p, key=lambda i: abs(i - len(s) / 2)); return s[:m] + '\n' + s[m + 1:]
ROT = {l.split('|')[0]: re.sub(r'\[.*?\]', '', l.split('|')[3]).strip() for l in open(R + 'dub/roteiro_ptbr.txt', encoding='utf-8') if l.count('|') >= 3 and l[0] != '#'}
dur = {k: int(round(cena(k).dur * FPS)) / FPS for k in ORDEM}; t0 = 0; ini = {}; tot = sum(dur.values()); M = np.zeros((int(tot * SR) + SR, 2)); fala = np.zeros(len(M), bool); leg = []
for k in ORDEM:
    ini[k] = t0; i = int(t0 * SR)
    if k in CLIPE:
        n, t, d, _ = CLIPE[k]; x = jogo_som(n, t, dur[k]); g = min(.105 / rms(x), 1.2); M[i:i + len(x)] += x * g; print(k, 'ganho', round(g, 2))
        for s, v in TJ[n].items():
            if s in ROT and t <= v[0] < t + dur[k] - .5: leg.append((t0 + v[0] - t, min(t0 + v[0] - t + v[1], t0 + dur[k]), ROT[s]))
    else:
        x = wav48(D + 'voz/' + TV[k]['arq']); x *= .125 / rms(x); a = i + int(INI * SR); M[a:a + len(x)] += x; fala[i:int((t0 + dur[k]) * SR)] = True; leg += [(t0 + a, t0 + b, s) for a, b, s in blocos(k)]
    t0 += dur[k]
c = jogo_som('ab_pt', 280, 36); a = 2 * SR; r = np.linspace(0, 1, a)[:, None]; c[:a] = c[:a] * r + c[-a:] * (1 - r); c = c[:-a]; L = np.resize(c, M.shape) if False else np.tile(c, (len(M) // len(c) + 1, 1))[:len(M)]
e = np.convolve(fala[::480].astype(float), np.ones(60) / 60, 'same'); e = np.interp(np.arange(len(M)), np.arange(len(e)) * 480, e)[:, None]; M += L * e * (.016 / rms(c)); M = M[:int(tot * SR)]
y = M.copy(); lim = .84; p = np.abs(y).max(1); q = np.minimum(1, lim / np.maximum(p, 1e-9)); w = 240; q = np.pad(q, (w, w), mode='edge'); q = np.min(np.lib.stride_tricks.sliding_window_view(q, 2 * w + 1)[:, ::16], 1); q = np.convolve(np.pad(q, 120, mode='edge'), np.ones(241) / 241, 'valid'); y = np.clip(y * q[:, None], -lim, lim); print('limitador agiu em %.2f%%' % (100 * (q < .99).mean()))
w = wave.open(P + 'som.wav', 'wb'); w.setparams((2, 2, SR, 0, 'NONE', '')); w.writeframes((y * 32767).astype('<i2').tobytes()); w.close()
leg.sort(); leg = [(a, min(b, leg[i + 1][0] - .02) if i + 1 < len(leg) else b, s) for i, (a, b, s) in enumerate(leg)]
open(D + NOME + '.srt', 'w', encoding='utf-8').write(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{quebra(s)}\n\n' for i, (a, b, s) in enumerate(leg, 1)))
json.dump(ini, open(P + 'inicio.json', 'w')); CAP = (('j_en', 'O original e a versão em português'), ('mapa', 'O tamanho do trabalho'), ('dat', 'Os arquivos .DAT por dentro'), ('texto', 'Traduzindo os textos'), ('acento', 'Criando os acentos'), ('imagem', 'Palavras que são desenhos'), ('voz', 'As vozes originais e o elenco'), ('mix', 'Encaixando a voz no jogo'), ('natural', 'Tradução natural'), ('teste', 'Testando com um robô'), ('mister', 'No MiSTer e no PC'), ('result', 'O resultado'), ('fim', 'Tutorial completo'))
caps = '\n'.join(f'{int(ini[k]) // 60}:{int(ini[k]) % 60:02} {t}' for k, t in CAP); open(P + 'capitulos.txt', 'w', encoding='utf-8').write(caps); print(caps, '\ntotal', round(tot, 2), 'legendas', len(leg))
if 'mux' in sys.argv:
    open(P + 'lista.txt', 'w').write(''.join(f"file '{k}.mp4'\n" for k in ORDEM)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', P + 'lista.txt', '-i', P + 'som.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', '-shortest', D + NOME + '.mp4'], check=True); print('ok', os.path.getsize(D + NOME + '.mp4') // 1000000, 'MB')