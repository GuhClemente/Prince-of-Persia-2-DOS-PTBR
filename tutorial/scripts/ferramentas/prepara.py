# Confere se a copia do jogo em original/PPersia2 e a mesma versao usada no tutorial. uso: prepara.py
import os, hashlib
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = B + '/original/PPersia2/'
MD5 = {
 "PRINCE.EXE": "bc1134d147bdd6b6f23702d06489b4da",
 "PRINCE.DAT": "6b304016ff691deb331901bb5cad95b9",
 "NIS.DAT": "82b9b94a17a6c3aec927657f5277a4a1",
 "NISDIGI.DAT": "48ab6c7e846bd40c57e7292f74fa501c",
 "TRANS.DAT": "05038dc713a4ac8c93171305565d75d3",
 "DIGISND.DAT": "6e84b43eb28068f6aeae39a586cc2f88"
}
ok = True
for f, m in MD5.items():
    if not os.path.exists(G + f): print('FALTA   ', f); ok = False; continue
    x = hashlib.md5(open(G + f, 'rb').read()).hexdigest(); print('igual   ' if x == m else 'DIFERENTE', f); ok &= x == m
print('Tudo certo, pode seguir.' if ok else 'Atencao: em outra versao do jogo os enderecos de textos_exe.py e txt4.py podem mudar.')
