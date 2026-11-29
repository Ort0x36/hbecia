# HB - Hamburgueria e Cia · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - Logo em vetor em `assets-src/logo.py` (`selo()`): selo redondo com "HAMBURGUERIA" em arco (Roboto Slab 800 em curvas), "HB" (Alfa Slab One em curvas), "& CIA." e os dois raios, redesenhado do logo do Instagram. Fontes em `assets-src/fontes-logo/` (OFL/Apache).
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. Na versão final: `551126923466` (confirmar com a HB).
- Ideia principal: **a comanda da HB**, tirada do post "HB do Seu Jeito". Burgers da casa com quantidade e ponto, HB do Seu Jeito (pão, ponto, queijo, extras), porções e bebida, retirada, entrega ou salão (com número de pessoas), horário só dentro do horário da casa (hora de São Paulo). A comanda de papel se imprime ao vivo e a mensagem sai pronta para o WhatsApp (`texto()`); também dá para copiar o texto.
- Status "aberto agora" e tabela de horário com `America/Sao_Paulo`. Para testar: `?t=19:10&d=5` (d: 0 = domingo).
- Fontes da página: Anton (títulos grandes), Spline Sans (texto), Permanent Marker (2 ou 3 notas curtas, como a letra manuscrita laranja das artes da casa).
- Fotos (`img/`):
  - `hero-hb.jpg`: foto do Guia do Hambúrguer (@guiadohamburguer, 26/06/2026) de um burger da HB;
  - `hb01`, `hb07`, `hb15`, `hb22`, `hb41`, `mix`, `fritas`, `pink`: quadros dos reels do Guia do Hambúrguer gravados na HB, recortados sem pessoas e sem o texto;
  - `160g.jpg`, `seu-jeito.jpg`, `cliente-google.jpg`: recortes dos posts da HB (14/11, 13/11 e 20/11/2026), sem o texto;
  - `salao.jpg`: foto do salão na ficha da HB no Google.
  Nenhuma criança, nenhum banco de imagem. Só para a prévia: na versão final, pedir autorização ou fotos da casa.
