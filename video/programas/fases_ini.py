from arte import *
from concurrent.futures import ThreadPoolExecutor
def f(i):
    q=quadros('l%d'%i,10,18.4,5); b=(q.mean((1,2,3))>12); mv=[int((abs(q[k].astype(int)-q[k-5])>20).sum()) if k>4 else 0 for k in range(len(q))]
    k=next((k for k in range(len(b)) if b[k:k+15].all()),None); return i,None if k is None else 10+k/5,''.join('#' if x else '.' for x in b),q
R_=list(ThreadPoolExecutor(3).map(f,range(2,15)))
W=Image.new('RGB',(1920,13*150))
for n,(i,t,s,q) in enumerate(R_):
    print(i,t,s)
    for j in range(9):
        k=int(((t or 15)+.4+j*1.0-10)*5)
        if k<len(q): W.paste(tela(q[k],150),(j*204,n*150))
W.save(S+'mapa.png'); json.dump({r[0]:r[1] for r in R_},open(S+'fase_ini.json','w'))
