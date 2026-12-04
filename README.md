# SOS Gestão

Aplicativo de gestão para prestadores de serviço (manutenção, reparos, elétrica, hidráulica, pintura, montagem e afins). Funciona no navegador do celular e pode ser adicionado à tela de início como um app.

Link: https://obedesjr.github.io/sos-gestao/

## O que o app faz
- Orçamentos e ordens de serviço em PDF com a marca do cliente, enviados pelo WhatsApp.
- Catálogo de serviços com preço padrão.
- Fotos de antes e depois em cada ordem de serviço.
- Finanças da empresa e pessoais, contas a pagar e a receber, parcelas e retiradas.
- Relatórios na tela e em PDF: faturamento, lucro, ticket médio, serviços e clientes que mais faturam.
- Histórico de clientes: quem deve, quem sumiu, anotações e fotos.
- Posts prontos para o Instagram (feed e story) com temas de cores.
- Login por celular ou e-mail, dados na nuvem (Supabase) e backup.
- Emergência (telefones oficiais e orientações), segurança e Política de Privacidade (LGPD).

## Link próprio de cada cliente
Cada cliente pode ter um link com o nome, a logo e o ícone dele na tela de início do celular, por exemplo `https://obedesjr.github.io/sos-gestao/sosreparos/`.
1. Coloque a logo em `clientes/<pasta>/` e acrescente o cliente em `clientes.json`.
2. Rode `python3 tools/gerar_clientes.py` (precisa de ffmpeg).
3. Faça commit da pasta gerada.

Sempre que o `index.html` mudar, rode o gerador de novo para os clientes receberem a atualização.

## Para cada cliente novo
1. O cliente abre o link e cria a conta (celular ou e-mail).
2. Em **Mais → Minha empresa**, coloca nome, logo, telefone, CNPJ/CPF, PIX e condições.
3. Em **Mais → Catálogo de serviços**, cadastra os serviços com preço.

Para conhecer o app sem dados reais: **Mais → Dados de teste**.

## Tecnologia
Página única (`index.html`) hospedada no GitHub Pages, com dados no Supabase (tabela `sos_app_data` e armazenamento `sos-fotos`, protegidos por RLS).

Usa [html2pdf.js](https://github.com/eKoopmans/html2pdf.js) 0.10.1 e [supabase-js](https://github.com/supabase/supabase-js) 2.119.0 (licença MIT).
