# Ouve a narracao do video pronto e compara com o texto
import warnings; warnings.filterwarnings('ignore')
import whisper, wave, numpy as np, json, difflib
from narra import T, nrm
from scipy.signal import resample_poly
P = 'C:/Users/SEU_USUARIO/Videos/Prince of Persia 2 PT-BR/partes/'
w = wave.open(P + 'som.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).mean(1) / 32768; x = resample_poly(x, 1, 3).astype('f4')
ini = json.load(open(P + 'inicio.json')); K = list(ini); m = whisper.load_model('small', device='cuda')
for i, k in enumerate(K):
    if k not in T: continue
    a = int(ini[k] * 16000); b = int((ini[K[i + 1]] if i + 1 < len(K) else len(x) / 16000) * 16000)
    r = m.transcribe(x[a:b], language='pt', fp16=True)['text']
    A = ''.join(''.join(nrm(p)) for p in T[k].split()); B = ''.join(''.join(nrm(p)) for p in r.split()); s = difflib.SequenceMatcher(None, A, B, False).ratio(); print(k, round(s, 3), r if s < .95 else '')
