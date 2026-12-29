# Som digital: 01/81, u16 taxa, tipo (08 = 8 bits simples, ff = compactado), u16 tamanho, 4 bytes. Compactado: u16 amostras, 1a amostra,
# depois diferencas: 3 bits = largura-2; cada diferenca com sinal; o valor mais negativo = trocar largura (mais 3 bits)
import struct, wave
def abre(d):
    tx, tp, n = struct.unpack_from('<HBH', d, 1)
    if tp == 8: return tx, d[10:10 + n]
    n, v = struct.unpack_from('<HB', d, 10); o = bytearray([v]); D = d[13:] + bytes(4); q = 0
    def le(k):
        nonlocal q
        i = q >> 3; x = int.from_bytes(D[i:i + 4].ljust(4, bytes(1)), 'big'); r = (x >> (32 - (q & 7) - k)) & ((1 << k) - 1); q += k; return r
    w = le(3) + 2
    while len(o) < n:
        x = le(w)
        if x == 1 << (w - 1): w = le(3) + 2; continue
        if x >> (w - 1): x -= 1 << w
        v = (v + x) & 255; o.append(v)
    return tx, bytes(o)
def fecha(tx, pcm):
    assert len(pcm) < 65536, len(pcm); return struct.pack('<BHBHI', 1, tx, 8, len(pcm), 0) + pcm
def wav(p, tx, pcm):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(tx); w.writeframes(pcm); w.close()
if __name__ == '__main__':
    import os, sys
    from dat import le as L
    B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = B + '/trabalho/vozes_en'; os.makedirs(O, exist_ok=True)
    m = open(sys.argv[1], 'rb').read() if len(sys.argv) > 1 else b''; ok = []
    for a in ('NISDIGI.DAT', 'DIGISND.DAT'):
        for t, id, pos, tam, f, d in L(B + '/original/PPersia2/' + a)[3]:
            tx, p = abre(d[1:]); wav(f'{O}/{a[:4]}_{id}.wav', tx, p)
            if d[4] == 0xff and m.find(struct.pack('<BHBH', 1, tx, 8, len(p)) + bytes(4) + p) >= 0: ok.append(id)
    print('iguais a memoria do jogo', ok)
