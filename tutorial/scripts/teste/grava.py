# Roda o jogo sem janela no motor de MS-DOS do Karamelo (dosbox_pure), aperta teclas sozinho e grava video, som e fotos.
# uso: grava.py PASTA_DO_JOGO SAIDA "ARGUMENTOS DO PRINCE" "acoes"        acoes: w60 = espera 60 quadros (1 s) | k13 = aperta Enter | k275,30 = segura a seta direita por 30 quadros | f = foto
# teclas: 13 Enter, 27 Esc, 32 espaco, 9 Tab, 273 cima, 274 baixo, 275 direita, 276 esquerda, 308 Alt (d308 k111 u308 = Alt+O)
# O nucleo vem da variavel DOSBOX_PURE (caminho do dosbox_pure.dll ou .so; ele fica na pasta cores do Karamelo)
import ctypes as C, os, sys, struct, subprocess, zipfile, time
import numpy as np
from PIL import Image
jogo, S, args, acoes = sys.argv[1:5]; S = os.path.abspath(S); os.makedirs(S, exist_ok=True); arq = S + '/jogo.zip'
with zipfile.ZipFile(arq, 'w') as z:
    for r, _, F in os.walk(jogo):
        for f in F:
            n = os.path.relpath(os.path.join(r, f), jogo)
            if all(len(p.partition('.')[0]) <= 8 and len(p.partition('.')[2]) <= 3 and p[0] != '.' for p in n.replace('\\', '/').split('/')): z.write(os.path.join(r, f), n)
    z.writestr('GRAVA.BAT', '@echo off\r\nPRINCE.EXE ' + args + '\r\n'); z.writestr('AUTOBOOT.DBP', 'C:\\GRAVA.BAT\r\n0')
L = C.CDLL(os.path.abspath(os.environ['DOSBOX_PURE'])); quadro = [None]; som = []; tecla = [None]; seg = {}
OPC = {b'dosbox_pure_force60fps': b'true', b'dosbox_pure_sblaster_conf': b'A220 I5 D1 H5'}; KBT = C.CFUNCTYPE(None, C.c_bool, C.c_uint, C.c_uint32, C.c_uint16)
@C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p)
def ambiente(c, d):
    c &= 0xffff
    if c in (9, 31): C.cast(d, C.POINTER(C.c_char_p))[0] = S.encode(); return True
    if c == 10: return C.cast(d, C.POINTER(C.c_int))[0] == 1
    if c == 15:
        p = C.cast(d, C.POINTER(C.c_char_p))
        if p[0] in OPC: p[1] = OPC[p[0]]; return True
        return False
    if c == 12: tecla[0] = C.cast(d, C.POINTER(KBT))[0]; return True
    if c == 3: C.cast(d, C.POINTER(C.c_bool))[0] = True; return True
    return False
@C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t)
def video(p, w, h, passo):
    if p and p != 0xffffffffffffffff: quadro[0] = np.frombuffer(C.string_at(p, h * passo), np.uint8).reshape(h, passo)[:, :w * 4].reshape(h, w, 4)[:, :, 2::-1]
@C.CFUNCTYPE(None, C.c_int16, C.c_int16)
def amostra(l, r): som.append(struct.pack('<hh', l, r))
@C.CFUNCTYPE(C.c_size_t, C.c_void_p, C.c_size_t)
def amostras(p, k): som.append(C.string_at(p, k * 4)); return k
le_ctrl = C.CFUNCTYPE(None)(lambda: None); estado = C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)(lambda a, b, c, d: int((b & 255) == 3 and d in seg))
L.retro_set_environment(ambiente); L.retro_set_video_refresh(video); L.retro_set_audio_sample(amostra); L.retro_set_audio_sample_batch(amostras); L.retro_set_input_poll(le_ctrl); L.retro_set_input_state(estado)
class GI(C.Structure): _fields_ = [('path', C.c_char_p), ('data', C.c_void_p), ('size', C.c_size_t), ('meta', C.c_char_p)]
class AV(C.Structure): _fields_ = [('g', C.c_uint * 4), ('a', C.c_float), ('_', C.c_float), ('fps', C.c_double), ('sr', C.c_double)]
L.retro_load_game.restype = C.c_bool; L.retro_init(); assert L.retro_load_game(C.byref(GI(arq.encode(), None, 0, None))), 'o nucleo nao abriu o jogo'
av = AV(); L.retro_get_system_av_info(C.byref(av)); pcm = open(S + '/som.s16', 'wb'); fotos = []; n = 0; t = time.time()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '640x400', '-r', str(av.fps), '-i', '-', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', S + '/mudo.mkv'], stdin=subprocess.PIPE)
def roda(q):
    global n, t
    for _ in range(q):
        L.retro_run(); f = quadro[0]; n += 1
        if f is None: f = np.zeros((400, 640, 3), np.uint8)
        ff.stdin.write((f.repeat(2, 0).repeat(2, 1) if f.shape[:2] == (200, 320) else np.asarray(Image.fromarray(f).resize((640, 400)))).tobytes()); pcm.write(b''.join(som)); som.clear()
        t += 1 / av.fps; d = t - time.time()   # tempo real: o jogo mede o tempo pelo relogio
        if d > 0: time.sleep(d)
        elif d < -.05: t -= d
def aperta(k, v):
    seg[k] = 1
    if not v: del seg[k]
    if tecla[0]: tecla[0](bool(v), k, 0, 0)
for a in acoes.split():
    c, r = a[0], a[1:]
    if c == 'w': roda(int(r))
    elif c == 'k': k, _, m = r.partition(','); aperta(int(k), 1); roda(int(m or 6)); aperta(int(k), 0); roda(4)
    elif c in 'du': aperta(int(r), c == 'd'); roda(2)
    elif c == 'f': fotos.append(Image.fromarray(np.ascontiguousarray(quadro[0])).resize((640, 480), Image.NEAREST)); fotos[-1].save(f'{S}/foto{len(fotos):02d}.png')
ff.stdin.close(); ff.wait(); pcm.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', S + '/mudo.mkv', '-f', 's16le', '-ar', str(int(av.sr)), '-ac', '2', '-i', S + '/som.s16', '-vf', 'scale=1440:1080:flags=neighbor,setsar=1,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', S + '/video.mp4'], check=True)
for f in ('mudo.mkv', 'som.s16', 'jogo.zip'):
    try: os.remove(S + '/' + f)
    except OSError: pass
print(round(n / av.fps, 1), 'segundos,', len(fotos), 'fotos em', S, flush=True); os._exit(0)