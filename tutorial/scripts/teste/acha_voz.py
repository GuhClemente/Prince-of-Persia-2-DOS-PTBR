# Procura cada fala (PT e EN) dentro do som gravado do jogo. uso: acha_voz.py som.wav [id ...]
import sys, os, wave, glob, numpy as np
from scipy.signal import fftconvolve, resample_poly, butter, sosfilt
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = open(sys.argv[1], 'rb').read()[44:]; x = np.frombuffer(b[:len(b) // 4 * 4], '<i2').reshape(-1, 2).astype(float).mean(1) / 32768; x = resample_poly(x, 110, 441)
F = butter(4, [300, 4000], 'band', fs=11000, output='sos'); X = sosfilt(F, x); E = np.concatenate([[0], np.cumsum(X ** 2)])
TX = float(os.environ.get('TX', '11111'))   # taxa real da Sound Blaster
def corr(p):
    w = wave.open(p); y = np.frombuffer(w.readframes(w.getnframes()), np.uint8) / 128. - 1; y = np.interp(np.arange(0, len(y), TX / 11000), np.arange(len(y)), y); y = sosfilt(F, y); n = min(len(y), 16500)
    if len(X) < n: return 0, 0
    y = y[:n]; c = fftconvolve(X, y[::-1], 'valid') / np.sqrt((E[n:] - E[:-n] + 1e-6) * (y ** 2).sum()); i = int(np.argmax(np.abs(c))); return abs(c[i]), i / 11000
ids = sys.argv[2:] or sorted(os.path.basename(p)[:-4] for p in glob.glob(B + '/dub/pcm/*.wav')); R = []
for i in ids:
    e = corr(f'{B}/trabalho/vozes_en/NISD_{i}.wav'); p = f'{B}/dub/pcm/{i}.wav'; q = corr(p) if os.path.exists(p) else (0, 0)
    if max(e[0], q[0]) > .3 or sys.argv[2:]: R.append((max(q, e)[1], i, 'PT %.2f em %.1fs' % q, 'EN %.2f em %.1fs' % e))
for r in sorted(R): print(*r[1:])
print('pico do som', round(float(np.abs(np.frombuffer(b[:len(b) // 4 * 4], '<i2')).max() / 32768), 3), 'segundos', round(len(x) / 11000, 1))
