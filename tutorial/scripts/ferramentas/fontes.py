import sys,os,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dat import le
from PIL import Image,ImageDraw
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/original/PPersia2/'
def fonte(d):  # d sem a soma
    a,b=d[0],d[1]; H=struct.unpack_from('<4h',d,2); n=b-a+1; off=struct.unpack_from(f'<{n}H',d,10); g={}
    for i,o in enumerate(off):
        h,w,f=struct.unpack_from('<3H',d,o); bw=(w+7)//8; g[a+i]=(h,w,f,[d[o+6+r*bw:o+6+(r+1)*bw] for r in range(h)])
    return a,b,H,g
def png(g):
    I=Image.new('RGB',(16*60,-(-(max(g)+1)//16)*50),(40,40,60)); D=ImageDraw.Draw(I)
    for c,(h,w,f,R) in g.items():
        x0,y0=c%16*60+2,c//16*50+12; D.text((x0,y0-12),'%02x'%c,fill=(255,200,0))
        for y,r in enumerate(R):
            for x in range(w):
                D.rectangle([x0+x*2,y0+y*2,x0+x*2+1,y0+y*2+1],fill=(255,255,255) if r[x//8]>>(7-x%8)&1 else (0,0,0))
    return I
if __name__=='__main__':
    for t,id,pos,tam,f,d in le(G+'PRINCE.DAT')[3]:
        if t=='FONT':
            a,b,H,g=fonte(d[1:]); print(id,a,b,H,'flags',set(v[2] for v in g.values()),'alt',set(v[0] for v in g.values())); png(g).save(sys.argv[1]+f'/fonte{id}.png')
