# TXT4: u16 letras; 2 bits = largura-5; cada letra: 4 bits (1..15 = tabela) ou 0000 + largura bits (8 bits = codigo direto)
import struct, os
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/original/PPersia2/'
TAB=open(G+'PRINCE.EXE','rb').read()[0x3f340:0x3f440]
def abre(d):
    n=struct.unpack_from('<H',d)[0]; b=''.join(f'{x:08b}' for x in d[2:]); w=5+int(b[:2],2); p=2; o=bytearray()
    while len(o)<n:
        v=int(b[p:p+4],2); p+=4
        if v: o.append(TAB[v]); continue
        v=int(b[p:p+w],2); p+=w; o.append(v if w==8 else TAB[v])
    return bytes(o)
def fecha(t):   # sempre 8 bits: aceita qualquer letra
    b='11'
    for c in t:
        i=TAB.find(bytes([c]),1,16); b+=f'{i:04b}' if i>0 else '0000'+f'{c:08b}'
    b+='0'*(-len(b)%8); return struct.pack('<H',len(t))+bytes(int(b[i:i+8],2) for i in range(0,len(b),8))+b'\0'
if __name__=='__main__':
    from dat import le
    for t,id,pos,tam,f,d in le(G+'PRINCE.DAT')[3]:
        if t=='TXT4': x=abre(d[1:]); assert abre(fecha(x))==x; print(id,repr(x.decode('latin1')))

