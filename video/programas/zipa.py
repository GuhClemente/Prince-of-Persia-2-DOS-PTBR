import zipfile,os,sys,re
K,Z=sys.argv[1:]; n=0
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    for r,ds,F in os.walk(K):
        ds[:]=[d for d in ds if d!='__pycache__']
        for f in F:
            p=os.path.join(r,f); a=os.path.relpath(p,K).replace(os.sep,'/'); b=open(p,'rb').read(); z.write(p,'Tutorial Prince of Persia 2 PT-BR/'+a); n+=1
            if re.search(rb'(?i)users[\\/]seu_usuario|sk-|api_key\s*=\s*["\'][0-9a-f]{20}|bearer [0-9a-f]{12}',b) and not f.endswith(('png','pdf')): print('SUSPEITO',a)
            if f.lower().endswith(('.dat','.exe','.wav','.mp3','.vhd')): print('NAO DEVIA',a)
print(n,'arquivos',os.path.getsize(Z)//1024,'KB',zipfile.ZipFile(Z).testzip())
