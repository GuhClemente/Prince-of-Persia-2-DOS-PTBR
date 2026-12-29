# Capas 1280x720
from arte import *
def capa(n, topo, meio, cor):
    I = Image.new('RGB', (1280, 720)); q = quadros('ab_pt', json.load(open(S + 'tempos_jogo.json'))['ab_pt']['27021'][0] + 1.2, .1)[0][8:123]; b = Image.fromarray(q).resize((1280, 920), Image.NEAREST).resize((1280, 552), Image.LANCZOS); I.paste(b, (0, 0))
    a = np.asarray(I).astype(float); y = np.linspace(0, 1, 720)[:, None, None]; a *= 1 - np.clip((y - .68) * 9, 0, .95); I = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(I)
    p = jogo(topo, 5, not any(c.isdigit() for c in topo)); f = min(1, 1180 / p.width); p = p.resize((int(p.width * f), int(p.height * f)), Image.NEAREST); poe(I, p, 640, 508, True)
    d.text((640, 652), meio, font=ft('b', 104), fill=cor, stroke_width=8, stroke_fill=(20, 6, 10), anchor='mm'); I.save(f'C:/Users/SEU_USUARIO/Videos/Prince of Persia 2 PT-BR/capa_{n}.png')
capa(1, 'Prince of Persia 2', 'DUBLADO EM PT-BR', (255, 226, 90)); capa(2, 'Como traduzi e dublei', 'PRINCE OF PERSIA 2', (255, 226, 90))
s = Image.new('RGB', (1280, 360)); [s.paste(Image.open(f'../capa_{i + 1}.png').resize((640, 360)), (640 * i, 0)) for i in (0, 1)]; s.save(S + 'capas.png')