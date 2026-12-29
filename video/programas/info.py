import json,numpy as np,sys
from narra import T,nrm
S='C:/gravacoes/'
TV=json.load(open('../voz/tempos.json',encoding='utf-8'))
for k in T: print(k,TV[k]['dur'],TV[k]['arq'],len(T[k].split()),len(TV[k]['pal']),'|',T[k])
x=np.fromfile(S+'grav/s_ab_pt_t/som.s16','<i2').reshape(-1,2)/32768.
print(len(x)/48000)
for a in range(200,330,5): s=x[a*48000:(a+5)*48000]; print(a,round(20*np.log10(np.sqrt((s**2).mean())+1e-9),1),round(abs(s).max(),2),end=' ; ')
