# Som 28005 (pesadelo no navio): o original e uma colagem com eco de falas da abertura. Refaz igual com as falas em portugues. Rodar depois do mixar.py
import numpy as np, wave
from mixar import B, SR, CAB, OUT, orig, ativo, limita
def fala(i, a=0, b=None): x = np.frombuffer(open(f'{OUT}/{i}.u8', 'rb').read(), np.uint8) / 128. - 1; x = x[int(a * SR):int(b * SR) if b else None].copy(); n = min(300, len(x)); x[-n:] *= np.linspace(1, 0, n); return x / ativo(x)[2]
def corta(i):   # primeira frase (ate a primeira pausa)
    x = fala(i); h = SR // 100; e = np.array([np.sqrt(np.mean(x[k:k + h] ** 2)) for k in range(0, len(x) - h, h)]); q = [k for k in range(40, len(e) - 8) if e[k:k + 8].max() < .12]; return (q[0] + 4) / 100 if q else None
o = orig(28005); r = ativo(o)[2]; z = np.zeros(int(4.6 * SR))
for t, x, g in ((0, fala('27024', 0, corta('27024')), 1), (.95, fala('27023'), .8), (2.75, fala('27021', 0, None)[-int(1.3 * SR):], 1)):
    i = int(t * SR); y = np.zeros(len(z)); y[i:i + len(x)] = x[:len(z) - i]
    for d, k in ((0, 1), (.12, .45), (.25, .3), (.4, .18)): n = int(d * SR); z[n:] += g * k * y[:len(z) - n]
z = limita(z / ativo(z)[2] * r); n = 800; z[-n:] *= np.linspace(1, 0, n); q = np.clip(np.round(z * 127 + 128), 0, 255).astype(np.uint8).tobytes(); open(OUT + '/28005.u8', 'wb').write(q)
w = wave.open(OUT + '/28005.wav', 'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(CAB); w.writeframes(q); w.close()
print('28005 en', round(len(o) / SR, 2), 'pt', round(len(z) / SR, 2), 'dB', round(20 * np.log10(r), 1), round(20 * np.log10(ativo(z)[2]), 1), 'pico', round(float(np.abs(z).max()), 2), 'corte da 27024', corta('27024'))
