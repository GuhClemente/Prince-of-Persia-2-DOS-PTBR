# Tutorial.md -> Tutorial.pdf
import markdown, re, os, base64, sys
from playwright.sync_api import sync_playwright
T = 'D:/0dos/Prince of Persia 2 PT-BR/tutorial/'; m = open(T + 'Tutorial.md', encoding='utf-8').read(); corpo = m.split('\n## 1.', 1)[1]
h = markdown.markdown('## 1.' + corpo, extensions=['tables', 'fenced_code', 'sane_lists']); n = [0]
def tit(x): n[0] += 1; return f'<h2 id="s{n[0]}">{x[1]}</h2>'
h = re.sub(r'<h2>(.*?)</h2>', tit, h); sec = re.findall(r'<h2 id="(s\d+)">(.*?)</h2>', h); h = re.sub(r'<p>(<img[^>]*>)</p>', r'<figure>\1</figure>', h); ind = ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in sec)
css = '''@page{size:A4;margin:18mm 17mm 18mm}@page capa{margin:0}*{box-sizing:border-box}body{font:10.6pt/1.5 "Segoe UI";color:#2a1a1c;margin:0}
.capa{page:capa;height:296mm;background:linear-gradient(#4a0f1a,#14070e);color:#f4ece0;padding:26mm 20mm;break-after:page;position:relative}.capa h1{font:700 33pt/1.12 Bahnschrift;color:#fff2a5;margin:0 0 7mm}.capa p{font-size:14pt;margin:0 0 4mm}.capa img{width:100%;margin:12mm 0;border:2px solid #ebb446}.capa .pe{position:absolute;bottom:20mm;color:#ebb446;font:600 13pt Bahnschrift}
.ind{break-after:page}.ind h2{break-before:auto}.ind ol{list-style:none;padding:0;columns:1}.ind li{padding:1.7mm 0;border-bottom:1px solid #e6d8cc}.ind a{color:#7a1220;text-decoration:none;font:600 11.5pt Bahnschrift}
h2{font:700 19pt Bahnschrift;color:#7a1220;border-bottom:3px solid #d9a13c;padding-bottom:1.5mm;margin:9mm 0 4mm;break-after:avoid}h3{font:700 13pt Bahnschrift;color:#a83a20;margin:6mm 0 2mm;break-after:avoid}p{margin:0 0 3mm;orphans:3;widows:3}figure{margin:4mm 0 5mm;break-inside:avoid;text-align:center}figure img{max-width:100%;max-height:118mm;border-radius:2mm}
table{border-collapse:collapse;width:100%;margin:2mm 0 5mm;font-size:9.6pt}th{background:#7a1220;color:#fff2a5;text-align:left;font-family:Bahnschrift}td,th{padding:1.6mm 2.4mm;border-bottom:1px solid #e0cfc2;vertical-align:top}tr{break-inside:avoid}thead{display:table-header-group}tr:nth-child(even) td{background:#faf4ec}
code{font-family:"Cascadia Mono",Consolas;font-size:.88em;background:#f4e9dd;padding:.2mm 1mm;border-radius:1mm;overflow-wrap:anywhere}pre{background:#1d1016;color:#f8eed8;padding:3.5mm 4mm;border-radius:2mm;break-inside:avoid;white-space:pre-wrap;line-height:1.45}pre code{background:none;padding:0;color:inherit;font-size:9pt}blockquote{margin:3mm 0;padding:2.5mm 4mm;background:#fff6dc;border-left:4px solid #d9a13c;break-inside:avoid}blockquote p{margin:0}li{margin-bottom:1mm}a{color:#7a1220}'''
doc = f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Como traduzir e dublar um jogo de MS-DOS</title><style>{css}</style></head><body><div class="capa"><h1>Como traduzir e dublar um jogo de MS-DOS</h1><p>Tutorial avançado, com scripts</p><p>Estudo de caso: Prince of Persia 2 em português do Brasil</p><img src="imagens/01_antes_e_depois.png"><div class="pe">Tradução por @GuhClemente</div></div><div class="ind"><h2>Neste tutorial</h2><ol>{ind}</ol></div>{h}</body></html>'
open(T + '_t.html', 'w', encoding='utf-8').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); g = b.new_page(); g.goto('file:///' + (T + '_t.html').replace(' ', '%20')); g.wait_for_load_state('networkidle'); g.pdf(path=T + 'Tutorial.pdf', prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template='<span></span>', footer_template='<div style="width:100%;font:8px Segoe UI;color:#9a7f74;text-align:center"><span class="pageNumber"></span></div>', outline=True, tagged=True); b.close()
os.remove(T + '_t.html')
import fitz; from PIL import Image
S = 'C:/gravacoes/'; d = fitz.open(T + 'Tutorial.pdf'); L = []
for g in d: x = g.get_pixmap(dpi=62); L.append(Image.frombytes('RGB', (x.width, x.height), x.samples))
w, z = L[0].size; c = 7; s = Image.new('RGB', (c * (w + 6), -(-len(L) // c) * (z + 6)), 'gray'); [s.paste(p, (i % c * (w + 6), i // c * (z + 6))) for i, p in enumerate(L)]; s.save(S + 'pdf.png'); print(len(L), 'paginas', os.path.getsize(T + 'Tutorial.pdf') // 1024, 'KB')