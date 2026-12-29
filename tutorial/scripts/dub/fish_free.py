# Voz sintetica pela Fish Audio, so com o modelo gratuito. Se ele falhar, para: nunca troca sozinho para um modelo pago.
# A chave vem da variavel de ambiente FISH_API_KEY. Nunca escreva a chave dentro de um arquivo que voce vai publicar.
import os, requests
URL = 'https://api.fish.audio/v1/tts'; MODELO = 's2.1-pro-free'
class SemGratis(RuntimeError): pass
def falar(texto, saida, voz):
    chave = os.environ.get('FISH_API_KEY')
    if not chave: raise SystemExit('Defina a chave antes: $env:FISH_API_KEY = "sua_chave"')
    r = requests.post(URL, headers={'Authorization': 'Bearer ' + chave, 'model': MODELO}, json={'text': texto, 'reference_id': voz, 'format': 'mp3'}, timeout=120)
    if r.status_code != 200 or not r.content: raise SemGratis('%s falhou: %d %s' % (MODELO, r.status_code, r.text[:200]))
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True); open(saida, 'wb').write(r.content); return saida
