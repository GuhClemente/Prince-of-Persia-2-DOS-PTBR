# Gera as falas PT-BR (Fish s2.1-pro-free, so o gratuito) em dub/tts/. Rodar de novo so faz o que falta. uso: gerar.py K N [id id ...]
import sys, os, re, time, json, hashlib
B = os.path.dirname(os.path.abspath(__file__)); OUT = B + '/tts'
# Codigo (32 letras e numeros) da voz de cada personagem na Fish Audio. Escolha com a audicao.py
VOZ = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/vozes.json', encoding='utf-8'))['elenco']
PRON = [('Jaffar', 'Djafár'), ('Grão-Vizir', 'Grão Vizir'), ('até mim...', 'até mim.')]
def le():
    return [l.rstrip('\n').split('|') for l in open(B + '/roteiro_ptbr.txt', encoding='utf-8') if l.strip() and l[0] != '#']
def nome(c, q, e, t): return f"{c}_{hashlib.md5((VOZ[q] + e + t).encode()).hexdigest()[:6]}"
def falado(e, t):
    for a, b in PRON: t = t.replace(a, b)
    return e + ' ' + t
def voz(q):
    if len(VOZ[q]) != 32: raise SystemExit('Falta o codigo da voz de ' + q + ' em dub/vozes.json')
    return VOZ[q]
if __name__ == '__main__':
    from fish_free import falar, SemGratis
    k, n, so = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]; V = {q: voz(q) for q in VOZ}; f = 0
    for x in [x for x in le() if not so or x[0] in so][k::n]:
        p = f'{OUT}/{nome(*x)}.mp3'
        if os.path.exists(p): continue
        for tent in (1, 2):
            try: falar(falado(x[2], x[3]), p, V[x[1]]); f += 1; break
            except SemGratis as err:
                print(x[0], str(err)[:140])
                if tent == 2 or not re.match(r's2.1-pro-free falhou: 5\d\d', str(err)): raise SystemExit(1)   # nunca cai no modelo pago
                time.sleep(3)
    print('parte', k, 'feitas', f)
