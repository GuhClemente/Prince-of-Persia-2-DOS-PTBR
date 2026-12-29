# Trata as falas (corta silencio, iguala volume ao original, efeito da mae) e grava dub/pcm/<id>.u8 (8 bits, 11000 Hz) e .wav para ouvir.
# O jogo espera a fala acabar, entao a duracao e livre ate 5,9 s (o tamanho cabe em 16 bits). uso: mixar.py [id ...]
import sys, os, subprocess, wave
import numpy as np
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); import gerar as G
SR = 11111;   # taxa que a placa realmente usa
CAB = 11000; TMAX = 5.85; OUT = B + '/pcm'; os.makedirs(OUT, exist_ok=True)
FX = {'mae': ',aecho=0.85:0.7:70|130|210:0.28|0.18|0.1'}   # o original tem eco de aparicao
def ff(p, af): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def orig(c):
    w = wave.open(f'{B}/../trabalho/vozes_en/NISD_{c}.wav'); return np.frombuffer(w.readframes(w.getnframes()), np.uint8).astype(float) / 128 - 1
def ativo(x, th=.02):
    h = SR // 100; e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1)); on = np.flatnonzero(e > max(e.max() * th, 1e-4)); v = e[e > e.max() * .15]
    return max(0, on[0] * h - h), min(len(x), (on[-1] + 4) * h), float(np.sqrt(np.mean(v ** 2)))
def limita(y, teto=.95, k=.7): m = np.abs(y); return np.sign(y) * np.where(m > k, k + (teto - k) * np.tanh((m - k) / (teto - k)), m)
if __name__ == '__main__':
    for x in G.le():
        if sys.argv[1:] and x[0] not in sys.argv[1:]: continue
        p = f'{B}/tts/{G.nome(*x)}.mp3'
        if not os.path.exists(p): print('falta', x[0]); continue
        o = orig(x[0]); ro = ativo(o)[2]; base = 'highpass=f=70'; a, b, _ = ativo(ff(p, base)); d = (b - a) / SR; cauda = .25 if x[1] == 'mae' else 0
        v = max(1, d / (TMAX - cauda - .1))
        y = ff(p, f'{base},atrim={a / SR:.4f}:{b / SR:.4f},asetpts=N/SR/TB' + (f',atempo={v:.4f}' if v > 1.004 else '') + f',acompressor=threshold=-22dB:ratio=2.5:attack=6:release=90,apad=pad_dur={cauda + .05}' + FX.get(x[1], ''))
        y = limita(y / ativo(y)[2] * ro)[:int(TMAX * SR)]
        n = min(len(y), 440); y[-n:] *= np.linspace(1, 0, n)      # termina em silencio, sem estalo
        q = np.clip(np.round(y * 127 + 128), 0, 255).astype(np.uint8).tobytes(); open(f'{OUT}/{x[0]}.u8', 'wb').write(q)
        w = wave.open(f'{OUT}/{x[0]}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(CAB); w.writeframes(q); w.close()
        print(x[0], x[1], 'en', round(len(o) / SR, 2), 'pt', round(len(y) / SR, 2), 'acel', round(v, 2), 'dB en/pt', round(20 * np.log10(ro), 1), round(20 * np.log10(ativo(y)[2]), 1), 'pico', round(float(np.abs(y).max()), 2), 'cortes', int((np.abs(y) > .94).sum()))

