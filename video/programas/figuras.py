# Figuras do tutorial (PNG) em tutorial/imagens
from arte import *
import parselmouth
O = R + 'tutorial/imagens/'; os.makedirs(O, exist_ok=True); LG = 1600
def base(h, t, sub=''):
    I = fundo(LG, h); poe(I, jogo(t, 3), 50, 34); d = ImageDraw.Draw(I)
    if sub: d.text((52, 104), sub, font=ft('t', 28), fill=CZ)
    return I, d
def f1():
    I, d = base(1000, 'Antes e depois', 'As mesmas cenas, no jogo original e na versão em português'); T = json.load(open(S + 'tempos_jogo.json'))
    for k, (a, b) in enumerate((('27005', '27005'), ('27021', '27021'), ('27015', '27015'))):
        for j, n in enumerate(('ab_en', 'ab_pt')): t = T[n][a][0] + min(1.4, T[n][a][1] * .6) + (2 if a == '27015' else 0); poe(I, moldura(quadro(n, t, 360)), 50 + k * 505, 190 + j * 430)
    d.text((52, 152), 'ORIGINAL', font=ft('b', 26), fill=OURO); d.text((52, 582), 'PORTUGUÊS', font=ft('b', 26), fill=OURO); I.save(O + '01_antes_e_depois.png')
def f2():
    I, d = base(860, 'Um arquivo .DAT por dentro', 'Os itens vêm primeiro; o índice fica no fim'); x = 60; y = 190
    for t, s, w, c in (('Cabeçalho', '6 bytes', 200, (110, 60, 130)), ('Item 1', 'soma + dados', 250, VINHO), ('Item 2', 'soma + dados', 330, VINHO), ('...', '', 110, ESC), ('Item N', 'soma + dados', 250, VINHO), ('Índice', 'tipo, número, posição, tamanho', 330, (40, 90, 110))):
        d.rounded_rectangle((x, y, x + w - 10, y + 150), 12, fill=c, outline=OURO, width=3); d.text((x + w / 2 - 5, y + 55), t, font=ft('b', 32), fill=BR, anchor='mm'); d.text((x + w / 2 - 5, y + 102), s, font=ft('t', 20), fill=CZ, anchor='mm'); x += w
    d.line((160, y + 160, 160, y + 200, 1360, y + 200, 1360, y + 165), fill=OURO, width=4); d.polygon([(1348, y + 176), (1372, y + 176), (1360, y + 156)], fill=OURO); d.text((760, y + 226), 'o cabeçalho diz onde o índice começa', font=ft('t', 24), fill=OURO, anchor='mm')
    b = open(G + 'NIS.DAT', 'rb').read(); r = [r for r in le(G + 'NIS.DAT')[3] if r[0] == 'STRL' and r[1] == 26000][0]; e = r[5][:48]; d.text((60, 490), f'Item real: STRL 26000, na posição {r[2]:,} do NIS.DAT'.replace(',', '.'), font=ft('b', 28), fill=OURO)
    for i in range(0, 48, 16):
        for j, v in enumerate(e[i:i + 16]): k = i + j; c = VM if k == 0 else (120, 200, 255) if k == 1 else BR; d.text((60 + j * 62, 545 + i // 16 * 46), f'{v:02x}', font=ft('c', 30), fill=c); d.text((1090 + j * 27, 545 + i // 16 * 46), chr(v) if 32 <= v < 127 else '·', font=ft('c', 30), fill=c)
    d.text((60, 710), 'vermelho = byte de conferência: a soma de todos os bytes do item, dividida por 256, deixa resto 255', font=ft('t', 26), fill=VM); d.text((60, 750), 'azul = quantas legendas há neste item (3)', font=ft('t', 26), fill=(120, 200, 255)); d.text((60, 790), 'cada legenda termina com o byte 00; o byte 0d muda de linha; o sinal < vira aspas na tela', font=ft('t', 26), fill=BR); I.save(O + '02_arquivo_dat.png')
def f3():
    I, d = base(900, 'Como nasce um acento', 'A fonte tem duas camadas, e as duas precisam do acento'); E = 26
    ps = [('letra original', jogo('a', E, sombra=False)), ('+ til', jogo('ã', E, sombra=False)), ('sombra por cima', jogo('ã', E))]
    for k, (t, p) in enumerate(ps): x = 110 + k * 500; poe(I, p, x, 170 + (460 - p.height)); d.text((x + p.width / 2, 660), t, font=ft('b', 30), fill=OURO, anchor='mm')
    poe(I, jogo('áàâãç éê í óôõ ú ÁÃÇÉÕ @', 3), 110, 730); d.text((112, 820), 'Todos desenhados: a fonte de 1993 não tinha acentos em português nem a arroba', font=ft('t', 28), fill=CZ); I.save(O + '03_acentos.png')
def f4():
    I, d = base(1010, 'Quando a letra é um desenho', 'As palavras em português usam só as letras que já existiam')
    a = img('TRANS.DAT', 25313); b = img('TRANS.DAT', 25313, False); poe(I, pinta(a, TIT, 4), 40, 200); poe(I, pinta(b, TIT, 4), 800, 200); d.text((60, 160), 'original', font=ft('b', 28), fill=OURO); d.text((820, 160), 'português', font=ft('b', 28), fill=OURO)
    c = {14: CREME, 15: LARANJA, 13: ESC}; poe(I, pinta(img('NIS.DAT', 27005), c, 4), 60, 590); poe(I, pinta(img('NIS.DAT', 27005, False), c, 4), 820, 590)
    d.text((60, 830), 'C = um O cortado do lado direito', font=ft('t', 30), fill=BR); d.text((60, 876), 'b = um l com um o encostado', font=ft('t', 30), fill=BR); d.text((60, 922), 'uma obra de = letras de "a game by", "presents" e "Jordan"', font=ft('t', 30), fill=BR); I.save(O + '04_letras_desenhadas.png')
def f5():
    I, d = base(930, 'A mesma fala, nas duas línguas', 'Mesmo volume; a duração muda, porque o jogo espera a fala acabar'); y = 190
    for t, p, c, x in (('original', R + 'trabalho/vozes_en/NISD_27001.wav', (120, 200, 255), '"In ancient Persia there lived a Sultan who had an only daughter..."'), ('português', R + 'dub/pcm/27001.wav', OURO, '"Na antiga Pérsia, vivia um Sultão que tinha uma única filha..."')):
        d.text((60, y), t, font=ft('b', 30), fill=c); d.text((230, y + 2), x, font=ft('t', 28), fill=BR); poe(I, onda(p, 1480, 260, c, 5.5), 60, y + 50); y += 345
    for s in range(6): d.text((60 + s * 1480 / 5.5, 880), f'{s} s', font=ft('t', 24), fill=CZ)
    I.save(O + '05_som_das_falas.png')
def tons():
    q = {}
    for l in open(R + 'dub/roteiro_ptbr.txt', encoding='utf-8'):
        if l[0] == '#' or not l.strip(): continue
        i, w = l.split('|')[:2]; v = wave.open(f'{R}dub/pcm/{i}.wav'); x = np.frombuffer(v.readframes(v.getnframes()), np.uint8) / 128. - 1; f = parselmouth.Sound(x, 11111).to_pitch(pitch_floor=60, pitch_ceiling=600).selected_array['frequency']; q.setdefault(w, []).append(float(np.median(f[f > 0])))
    return q
def f6():
    q = tons(); json.dump(q, open(S + 'tons.json', 'w')); I, d = base(820, 'Quatro personagens, quatro tons', 'Cada ponto é uma fala. Quanto mais à direita, mais aguda a voz'); X = lambda f: 330 + (f - 60) / 360 * 1180
    for f in range(100, 401, 100): d.line((X(f), 180, X(f), 700), fill=(80, 40, 52), width=2); d.text((X(f), 730), f'{f} Hz', font=ft('t', 26), fill=CZ, anchor='mm')
    for k, (w, t, c) in enumerate((('narrador', 'Narrador', OURO), ('jaffar', 'Jaffar', VM), ('mae', 'Mãe do Príncipe', (190, 150, 255)), ('princesa', 'Princesa', (120, 200, 255)))):
        y = 240 + k * 125; d.text((60, y - 18), t, font=ft('b', 32), fill=c); d.text((60, y + 20), f'{len(q[w])} falas', font=ft('t', 24), fill=CZ)
        for i, f in enumerate(q[w]): x = X(f); z = y + (i * 7 % 5 - 2) * 11; d.ellipse((x - 11, z - 11, x + 11, z + 11), fill=c, outline=FUNDO, width=2)
    I.save(O + '06_tom_das_vozes.png'); print({k: (len(v), round(min(v)), round(float(np.median(v))), round(max(v))) for k, v in q.items()})
def f7():
    I, d = base(1180, 'Erros reais que as fotos pegaram', 'Todos apareceram nos testes e foram corrigidos'); L = [(S + 'd1/msg/g004.png', 'A barra de baixo apaga letras com acento', 'SEM MÚSICA virou SEM MSICA. Solução: SEM TRILHA', 1), (S + 'd1/morte/g003.png', 'Tradução dura', 'TECLA PARA CONTINUAR virou APERTE UMA TECLA', 1), (S + 'r1/n9/g003.png', 'Imagem trocada', 'O T virou N: "Nal como chegou". Solução: outro número', 1), (S + 'd1/msg/g006.png', 'Mais um acento apagado', 'NÃO HÁ JOYSTICK virou NO H JOYSTICK. Solução: SEM JOYSTICK', 1)]
    for k, (p, t, s, z) in enumerate(L):
        a = Image.open(p).convert('RGB'); w, h = a.size; a = a.crop((int(w * .12), int(h * .55), int(w * .88), h)); a = a.resize((740, 740 * a.height // a.width * 1), Image.LANCZOS).crop((0, 0, 740, 330)) if False else a.resize((740, 330), Image.LANCZOS); x, y = 50 + k % 2 * 770, 170 + k // 2 * 500; poe(I, moldura(a, 5), x, y); d.text((x, y + 356), t, font=ft('b', 30), fill=OURO); d.text((x, y + 398), s, font=ft('t', 24), fill=BR)
    I.save(O + '07_erros_reais.png')
def f8():
    I, d = base(1150, 'As quatorze fases', 'Todas abertas uma por uma, com o Príncipe em cena')
    for i in range(1, 15):
        q = tela(quadros('l%d' % i, INIF[i] + 2, .1)[0], 222) if i > 1 else quadro('ab_pt', 225, 222); x, y = 46 + (i - 1) % 5 * 304, 170 + (i - 1) // 5 * 310; poe(I, moldura(q, 3), x, y + 0); d.text((x, y + 236), f'Fase {i}', font=ft('b', 24), fill=OURO)
    I.save(O + '08_quatorze_fases.png')
def f9():
    I, d = base(700, 'O caminho inteiro', 'Cada etapa tem o seu script'); P = [('1', 'Abrir', 'dat.py  textos.py', 'shap.py  som.py'), ('2', 'Traduzir', 'textos_pt.py', 'textos_exe.py'), ('3', 'Desenhar', 'acentos.py', 'imagens.py'), ('4', 'Gravar', 'gerar.py', 'audicao.py'), ('5', 'Encaixar', 'mixar.py', 'confere.py'), ('6', 'Fechar', 'traduz.py', 'instala.py'), ('7', 'Testar', 'grava.py', 'acha_voz.py')]
    for k, (n, t, a, b) in enumerate(P):
        x, y = 50 + k % 4 * 385, 180 + k // 4 * 250; d.rounded_rectangle((x, y, x + 345, y + 200), 14, fill=ESC, outline=OURO, width=3); poe(I, jogo(n, 4, False), x + 24, y + 14); d.text((x + 80, y + 30), t, font=ft('b', 38), fill=BR); d.text((x + 24, y + 104), a, font=ft('c', 23), fill=CZ); d.text((x + 24, y + 142), b, font=ft('c', 23), fill=CZ)
        if k % 4 < 3 and k < 6: d.polygon([(x + 352, y + 84), (x + 352, y + 116), (x + 376, y + 100)], fill=OURO)
    I.save(O + '09_caminho.png')
if __name__ == '__main__':
    for f in (f1, f2, f3, f4, f5, f6, f7, f8, f9):
        if len(sys.argv) < 2 or f.__name__ in sys.argv:
            try: f()
            except Exception as e: print(f.__name__, repr(e)[:300])
    import glob; L = sorted(glob.glob(O + '*.png')); H = [Image.open(p).convert('RGB') for p in L]; s = Image.new('RGB', (1800, 1500)); x = y = m = 0
    for h in H:
        h = h.resize((596, 596 * h.height // h.width), Image.LANCZOS)
        if x > 1300: x = 0; y += m + 6; m = 0
        s.paste(h, (x, y)); x += 602; m = max(m, h.height)
    s.save(S + 'figs.png')