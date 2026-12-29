# Ouve os trechos do jogo dentro do video pronto
import whisper, wave, numpy as np, json
from scipy.signal import resample_poly
P = 'C:/Users/SEU_USUARIO/Videos/Prince of Persia 2 PT-BR/partes/'; w = wave.open(P + 'som.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).mean(1) / 32768; x = resample_poly(x, 1, 3).astype('f4')
I = json.load(open(P + 'inicio.json')); K = list(I); m = whisper.load_model('small', device='cuda')
for k in ('j_pt', 'r1', 'r2'): print(k, m.transcribe(x[int(I[k] * 16000):int(I[K[K.index(k) + 1]] * 16000)], language='pt')['text'])