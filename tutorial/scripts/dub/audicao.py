# Audicao (Fish s2.1-pro-free, so o gratuito). uso: audicao.py gera K N | audicao.py mede
import sys, os, json, re, subprocess, difflib, warnings, unicodedata
warnings.filterwarnings('ignore')
B = os.path.dirname(os.path.abspath(__file__)); O = B + '/audicao'; os.makedirs(O, exist_ok=True)
CAND = json.load(open(B + '/vozes.json', encoding='utf-8'))['candidatas']
C = {'narrador': ('[calm][storytelling] Na antiga Pérsia, vivia um Sultão que tinha uma única filha... bem... por onze dias.'),
     'jaffar': ('[angry][shouting] Guardas! Prendam esse homem! [confident][calm] Não se preocupe, querida. Ele não vai longe.'),
     'princesa': ('[sad] Querido pai, meu coração está partido. [scared][shouting] Não façam mal a ele!'),
     'mae': ('[sad][mysterious] Eu morri ao lado dele. Só você se salvou, meu filho. Vingue seus pais!')}
J = [(q, i, t) for q, t in C.items() for i in CAND[q]]
def norm(s): s = re.sub(r'\[[^\]]*\]', '', s).lower(); return re.sub(r'\W+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))).strip()
if __name__ == '__main__':
    if sys.argv[1] == 'gera':
        from fish_free import falar, SemGratis
        for q, i, t in J[int(sys.argv[2])::int(sys.argv[3])]:
            p = f'{O}/{q}_{i}.mp3'
            if os.path.exists(p): continue
            try: falar(t, p, i)
            except SemGratis as e:
                print(q, i, str(e)[:140])
                if not re.search(r' 40[04]', str(e)): raise SystemExit(1)
    else:
        import numpy as np, whisper, parselmouth
        m = whisper.load_model('medium')
        for q, i, t in J:
            p = f'{O}/{q}_{i}.mp3'
            if not os.path.exists(p): continue
            x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
            f = parselmouth.Sound(x.astype(float), 16000).to_pitch(pitch_floor=60, pitch_ceiling=500).selected_array['frequency']; f = f[f > 0]; X = m.transcribe(x, language='pt', temperature=0, condition_on_previous_text=False)['text']
            print(q, i, '', 'f0', round(float(np.median(f))), 'var', round(float(np.std(12 * np.log2(f / np.median(f)))), 1), 'clar', round(difflib.SequenceMatcher(None, norm(t), norm(X)).ratio(), 2), 's', round(len(x) / 16000, 1), X[:80])
