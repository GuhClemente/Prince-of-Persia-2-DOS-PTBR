# Transcreve os sons originais (trabalho/vozes_en) com o Whisper medium. uso: ouve_en.py K N
import whisper, glob, os, sys, wave, warnings
import numpy as np
warnings.filterwarnings('ignore')
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/trabalho/vozes_en'
k, n = int(sys.argv[1]), int(sys.argv[2]); m = whisper.load_model('medium')
P = sorted(glob.glob(B + '/NISD_*.wav')) + [B + f'/DIGI_{i}.wav' for i in (10032, 10038, 10047, 10049, 10054, 10600, 65534)]
for p in P[k::n]:
    w = wave.open(p); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.uint8).astype(np.float32) / 128 - 1
    y = np.interp(np.arange(0, len(x), r / 16000), np.arange(len(x)), x).astype(np.float32)
    t = m.transcribe(y, language='en', temperature=0, condition_on_previous_text=False); s = t['segments']
    print(os.path.basename(p)[:-4], round(len(x) / r, 2), 's pico', round(float(abs(x).max()), 2), 'semfala', round(s[0]['no_speech_prob'], 2) if s else '-', t['text'], flush=True)
