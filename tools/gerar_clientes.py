#!/usr/bin/env python3
"""Gera o link próprio de cada cliente (pasta/<cliente>/) a partir do index.html do produto.

Cada pasta tem o mesmo app, com o nome, a logo e os ícones do cliente.
Rode sempre que mudar o index.html:  python3 tools/gerar_clientes.py
Requer ffmpeg para gerar os ícones.
"""
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
base = open('index.html', encoding='utf-8').read()
clientes = json.load(open('clientes.json', encoding='utf-8'))

def troca(txt, padrao, novo):
    novo_txt, n = re.subn(padrao, lambda m: novo, txt, count=1)
    if n != 1:
        sys.exit(f'Padrão não encontrado no index.html: {padrao}')
    return novo_txt

def icone(src, dst, lado):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf',
                    f'scale={lado}:{lado}:force_original_aspect_ratio=decrease,pad={lado}:{lado}:(ow-iw)/2:(oh-ih)/2:color=black',
                    dst], check=True)

for c in clientes:
    pasta = c['pasta']
    if not re.fullmatch(r'[a-z0-9-]+', pasta):
        sys.exit(f'Nome de pasta inválido: {pasta}')
    os.makedirs(pasta, exist_ok=True)
    for lado, nome in [(180, 'icon-180.png'), (192, 'icon-192.png'), (512, 'icon-512.png'), (48, 'favicon-48.png'), (512, 'logo.png')]:
        icone(c['logo'], f'{pasta}/{nome}', lado)
    manifest = {
        'id': './', 'name': c['nome'], 'short_name': c.get('nome_curto', c['nome']),
        'description': c.get('frase', ''), 'start_url': './', 'scope': './', 'display': 'standalone',
        'background_color': c.get('cor', '#0f0f0f'), 'theme_color': c.get('cor', '#0f0f0f'),
        'icons': [
            {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
    }
    json.dump(manifest, open(f'{pasta}/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    marca = {'nome': c['nome'], 'logo': f'{pasta}/logo.png', 'frase': c.get('frase', ''), 'servicos': c.get('servicos', [])}
    html = base
    html = troca(html, r'<head>', '<head>\n<base href="../">\n<script>window.MARCA_CLIENTE=' + json.dumps(marca, ensure_ascii=False).replace('<', '\\u003c') + ';</script>')
    html = troca(html, r'<title>[^<]*</title>', f'<title>{c["nome"]}</title>')
    html = troca(html, r'<meta name="apple-mobile-web-app-title" content="[^"]*">', f'<meta name="apple-mobile-web-app-title" content="{c.get("nome_curto", c["nome"])}">')
    html = troca(html, r'<link rel="apple-touch-icon" href="[^"]*">', f'<link rel="apple-touch-icon" href="{pasta}/icon-180.png">')
    html = troca(html, r'<link rel="icon" type="image/png" href="[^"]*">', f'<link rel="icon" type="image/png" href="{pasta}/favicon-48.png">')
    html = troca(html, r'<link rel="manifest" href="[^"]*">', f'<link rel="manifest" href="{pasta}/manifest.json">')
    html = troca(html, r'<head>', '<head>\n<!-- Gerado por tools/gerar_clientes.py: não edite este arquivo, edite o index.html da raiz -->')
    open(f'{pasta}/index.html', 'w', encoding='utf-8').write(html)
    print(f'ok: {pasta}/')
