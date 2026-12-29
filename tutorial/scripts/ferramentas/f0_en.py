# Tom (f0), volume e fundo das falas originais
import glob, os, wave, numpy as np, parselmouth
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/trabalho/vozes_en'
for p in sorted(glob.glob(B + '/NISD_*.wav')) + [B + f'/DIGI_{i}.wav' for i in (10032, 10038, 10600)]:
    w = wave.open(p); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.uint8) / 128. - 1; h = r // 100
    e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1)); f = np.array([0])
    if len(x) > r * .3: f = parselmouth.Sound(x, r).to_pitch(pitch_floor=60, pitch_ceiling=500).selected_array['frequency']; f = f[f > 0]
    on = np.flatnonzero(e > e.max() * .05)
    print(os.path.basename(p)[:-4], 'dur', round(len(x) / r, 2), 'ini', on[0] / 100, 'fim', on[-1] / 100, 'f0', round(float(np.median(f))) if len(f) else 0, 'p10-90', np.percentile(f, [10, 90]).round() if len(f) else '', 'rms fala', round(20 * np.log10(np.sqrt(np.mean(e[e > e.max() * .15] ** 2)))), 'chao', round(20 * np.log10(np.percentile(e, 5) + 1e-5)))
