# formato DAT do Prince 2: u32 pos do indice, u16 tamanho; indice: u16 n, n x (tag 4 invertida, u16 desl); sub-indice: u16 n, n x (u16 id, u32 pos, u16 tam, 3 flags)
import struct
def le(p):
    b=open(p,'rb').read(); o,s=struct.unpack_from('<IH',b); I=b[o:o+s]; n=struct.unpack_from('<H',I)[0]; R=[]
    for i in range(n):
        t,d=struct.unpack_from('<4sH',I,2+6*i); m=struct.unpack_from('<H',I,d)[0]
        for k in range(m):
            id,pos,tam,f=struct.unpack_from('<HIH3s',I,d+2+11*k); R.append((t[::-1].decode('latin1'),id,pos,tam,f,b[pos:pos+tam+1]))
    return b,o,s,R
if __name__=='__main__':
    import sys,glob,os,collections
    for p in sorted(glob.glob(sys.argv[1]+'/*.DAT')):
        b,o,s,_=le(p) if os.path.getsize(p)>100 else (b'',0,0,[])
        if not b: continue
        R=_; print('##',os.path.basename(p),len(b),'indice',o,s,'soma ok',o+s==len(b),'cheio',sum(r[3]+1 for r in R)+6+s==len(b))
        C=collections.OrderedDict()
        for r in R: C.setdefault(r[0],[]).append(r)
        for t,L in C.items(): print('  ',repr(t),len(L),'ids',[r[1] for r in L][:14],'tam',[r[3] for r in L][:10],'fl',set(r[4].hex() for r in L),'chk',collections.Counter((sum(r[5]))&255 for r in L).most_common(3))
