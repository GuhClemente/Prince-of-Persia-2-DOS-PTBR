# Ouve as falas finais (pcm/*.wav) com o Whisper e compara com o roteiro; mostra f0. uso: confere.py K N [id ...]
import sys, os, difflib, wave, warnings
warnings.filterwarnings('ignore')
import numpy as np, whisper, parselmouth
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); from audicao import norm; import gerar as G
k, n, so = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]; m = whisper.load_model('medium')
for x in [x for x in G.le() if not so or x[0] in so][k::n]:
    p = f'{B}/pcm/{x[0]}.wav'
    if not os.path.exists(p): print('falta', x[0]); continue
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.uint8) / 128. - 1; f = parselmouth.Sound(a, 11111).to_pitch(pitch_floor=60, pitch_ceiling=600).selected_array['frequency']; f = f[f > 0]
    y = np.interp(np.arange(0, len(a), 11111 / 16000), np.arange(len(a)), a).astype(np.float32)
    t = m.transcribe(y, language='pt', temperature=0, condition_on_previous_text=False, initial_prompt='Pérsia, Sultão, Princesa, Príncipe, Vizir, Jaffar.')['text'].strip()
    s = difflib.SequenceMatcher(None, norm(x[3]), norm(t)).ratio(); print(x[0], x[1], 'f0', round(float(np.median(f))) if len(f) else 0, 'sim', round(s, 2), '' if s > .97 else f'<<< {x[3]} | ouvi: {t}')

