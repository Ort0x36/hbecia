"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from logo import selo
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Permanent+Marker&family=Spline+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#1B1A18;color:#F1EBE0;font-family:'Spline Sans',sans-serif;position:relative}}
body::before{{content:"";position:absolute;inset:0;background:radial-gradient(50% 70% at 82% 50%, rgba(210,81,43,.35), transparent 70%)}}
.esq{{position:absolute;left:64px;top:56px;width:640px}}
.marca{{display:flex;align-items:center;gap:22px}}
.marca svg{{width:120px;height:120px}}
.marca b{{font-family:Anton;font-weight:400;font-size:64px;line-height:1;letter-spacing:.01em;display:block}}
.marca small{{font-size:24px;font-weight:500;opacity:.85}}
h1{{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:96px;line-height:.92;margin-top:40px}}
h1 span{{color:#E8754F}}
h1 i{{display:inline-block;width:18px;height:18px;background:#E7A93A;margin-left:6px}}
.selos{{display:flex;gap:12px;margin-top:34px;flex-wrap:wrap}}
.selos div{{background:#F1EBE0;color:#1B1A18;font-weight:700;font-size:23px;padding:10px 18px;border-radius:999px}}
.selos div.l{{background:#D2512B;color:#fff}}
.foto{{position:absolute;right:-40px;top:55px;width:520px;height:520px;border-radius:50%;overflow:hidden;border:8px solid #34312B}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 38%}}
.mao{{position:absolute;right:300px;bottom:28px;font-family:'Permanent Marker';color:#E7A93A;font-size:30px;transform:rotate(-4deg)}}
</style></head><body>
<div class="esq"><div class="marca">{selo()}<div><b>HB - Hamburgueria e Cia</b><small>Belenzinho · Alto da Mooca · São Paulo</small></div></div>
<h1>Sua fome<br><span>acaba aqui</span><i></i></h1>
<div class="selos"><div class="l">Selo Guia do Hambúrguer</div><div>Nota 4,4 no Google</div><div>160 g in natura</div></div></div>
<div class="foto"><img src="{IMG}/hero-hb.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
