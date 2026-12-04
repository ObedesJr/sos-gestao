# SOS Gestão

- O app inteiro está em `index.html` (raiz). É o produto SOS Gestão.
- Cada cliente tem um link próprio em uma pasta (ex.: `sosreparos/`), com nome, logo e ícones dele.
  Essas pastas são GERADAS: nunca edite `*/index.html` à mão.
- Depois de qualquer mudança no `index.html`, rode `python3 tools/gerar_clientes.py` e faça commit das pastas geradas junto.
- Cliente novo: acrescente uma entrada em `clientes.json` (pasta, nome, frase, serviços, logo em `clientes/<pasta>/`) e rode o gerador.
- Publicação: push na branch `main` (GitHub Pages).
