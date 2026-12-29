# Novas tomadas para falas pouco claras: gera N, mede com Whisper (ja com o tratamento a 11 kHz) e fica com a melhor. uso: retoma.py N id id ...
import sys, os, shutil, difflib, warnings, subprocess
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
import numpy as np, whisper, parselmouth
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); from audicao import norm; import gerar as G
from fish_free import falar
n = int(sys.argv[1]); L = [x for x in G.le() if x[0] in sys.argv[2:]]; os.makedirs(B + '/tomadas', exist_ok=True); J = []
for x in L:
    for k in range(n): J.append((x, f'{B}/tomadas/{G.nome(*x)}_{k}.mp3'))
V = {q: G.voz(q) for q in G.VOZ}
with ThreadPoolExecutor(5) as E: list(E.map(lambda j: os.path.exists(j[1]) or falar(G.falado(j[0][2], j[0][3]), j[1], V[j[0][1]]), J))
m = whisper.load_model('medium')
for x in L:
    R = []
    for y, p in J:
        if y is not x: continue
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '11111', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
        f = parselmouth.Sound(a, 11111).to_pitch(pitch_floor=60, pitch_ceiling=600).selected_array['frequency']; f = f[f > 0]
        t = m.transcribe(np.interp(np.arange(0, len(a), 11111 / 16000), np.arange(len(a)), a).astype(np.float32), language='pt', temperature=0, condition_on_previous_text=False)['text'].strip()
        R.append((round(difflib.SequenceMatcher(None, norm(x[3]), norm(t)).ratio(), 2), round(float(np.median(f))) if len(f) else 0, t, p))
    b = max(R, key=lambda r: (r[0], r[1] if x[1] == 'mae' else 0)); shutil.copy(b[3], f'{B}/tts/{G.nome(*x)}.mp3'); print(x[0], '->', b[:3], [(r[0], r[1]) for r in R], flush=True)
