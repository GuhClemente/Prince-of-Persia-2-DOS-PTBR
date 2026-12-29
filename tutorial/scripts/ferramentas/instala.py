# Junta o jogo original com os arquivos traduzidos em pronto/PPersia2_PTBR. O original nunca e alterado. uso: instala.py
import os, shutil
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = B + '/pronto/PPersia2_PTBR'
if os.path.exists(D): shutil.rmtree(D)
shutil.copytree(B + '/original/PPersia2', D); nomes = {f.upper(): f for f in os.listdir(D)}
if os.path.isdir(D + '/SB16'):   # esta copia do jogo guarda a configuracao da Sound Blaster numa pasta a parte
    for f in os.listdir(D + '/SB16'): shutil.copy(D + '/SB16/' + f, D + '/' + nomes.get(f.upper(), f))
for f in os.listdir(B + '/trabalho/jogo'): shutil.copy(B + '/trabalho/jogo/' + f, D + '/' + nomes[f.upper()]); print('trocado', f)
print('pronto em', D)
