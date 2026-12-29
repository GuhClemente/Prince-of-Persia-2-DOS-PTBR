# Lista todos os textos do jogo original, com o numero de cada um. uso: textos.py > textos.txt
import sys,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dat import le
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/original/PPersia2/'
for a in ('PRINCE.DAT','NIS.DAT','TRANS.DAT'):
    for t,id,pos,tam,f,d in le(G+a)[3]:
        if t in('TXT4','STRL'): print('##',a,t,id,tam,f.hex(),d[:90].hex() if t=='STRL' and tam<140 else '',repr(d.decode('cp437')) )
for a in ('PRINCE.DAT','NIS.DAT','TRANS.DAT','FINAL.DAT'):
    for t,id,pos,tam,f,d in le(G+a)[3]:
        if 'SCR' in t and id in(26001,26005,29001,25001,4210) or t=='\0\0\0\0' and id<2002 or t=='FONT': print('@@',a,repr(t),id,tam,d[:200].hex(),d[:200])
e=open(G+'PRINCE.EXE','rb').read()
print('EXE',e[:64].hex(),len(e))
for m in re.finditer(rb'[\x20-\x7e\r\n]{5,}',e): 
    s=m[0].decode()
    if re.search('[A-Za-z]{3}',s): print(hex(m.start()),repr(s))
