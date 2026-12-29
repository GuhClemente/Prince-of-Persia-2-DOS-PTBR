import subprocess,glob; from PIL import Image,ImageDraw
v=glob.glob('../Prince*.mp4')[0]; S='C:/gravacoes/'
from concurrent.futures import ThreadPoolExecutor
def g(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=384:216','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout; return t,Image.frombytes('RGB',(384,216),r)
L=list(ThreadPoolExecutor(3).map(g,range(3,int(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout))-1,8))); W=Image.new('RGB',(5*384,-(-len(L)//5)*216)); d=ImageDraw.Draw(W)
for i,(t,p) in enumerate(L): W.paste(p,(i%5*384,i//5*216)); d.text((i%5*384+4,i//5*216+4),f'{t//60}:{t%60:02}',fill=(0,255,0),stroke_width=2,stroke_fill=(0,0,0))
W.save(S+'folha.png')
