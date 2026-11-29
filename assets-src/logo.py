"""Logo da HB - Hamburgueria e Cia em vetor (SVG), redesenhado a partir do selo do Instagram @hbecia_br.
Letras convertidas em curvas: Alfa Slab One (HB) e Roboto Slab 800 (HAMBURGUERIA / & CIA.), licença OFL/Apache,
em assets-src/fontes-logo/. Uso: from logo import selo  ->  string <svg>."""
import math, pathlib, functools
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer

F = pathlib.Path(__file__).resolve().parent / "fontes-logo"


@functools.lru_cache(None)
def fonte(nome):
    if nome == "slab":
        f = TTFont(str(F / "RobotoSlab%5Bwght%5D.ttf"))
        return instancer.instantiateVariableFont(f, {"wght": 800})
    return TTFont(str(F / "AlfaSlabOne-Regular.ttf"))


def r1(s):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m.group())).rstrip("0").rstrip("."), s)


def glifo(f, ch, tf):
    gs = f.getGlyphSet(); nome = f.getBestCmap()[ord(ch)]
    pen = SVGPathPen(gs); gs[nome].draw(TransformPen(pen, tf))
    return pen.getCommands(), gs[nome].width


def texto_reto(nome, txt, cx, base, alt, track=0):
    """texto centrado em cx, linha de base em base, altura de maiúscula = alt"""
    f = fonte(nome); cap = f["OS/2"].sCapHeight or 700; s = alt / cap
    gs = f.getGlyphSet(); cm = f.getBestCmap()
    larg = sum(gs[cm[ord(c)]].width for c in txt) * s + track * (len(txt) - 1)
    x = cx - larg / 2; d = ""
    for c in txt:
        cmd, w = glifo(f, c, (s, 0, 0, -s, x, base)); d += cmd; x += w * s + track
    return d


def texto_arco(nome, txt, cx, cy, r, alt, topo=True, track=0):
    """texto em arco: topo=True lê por cima (sentido horário), False lê por baixo, de pé"""
    f = fonte(nome); cap = f["OS/2"].sCapHeight or 700; s = alt / cap
    gs = f.getGlyphSet(); cm = f.getBestCmap()
    ws = [gs[cm[ord(c)]].width * s for c in txt]
    tot = sum(ws) + track * (len(txt) - 1)
    ang_tot = tot / r; d = ""
    a = -ang_tot / 2
    for c, w in zip(txt, ws):
        meio = a + (w / 2) / r
        if topo:
            th = -math.pi / 2 + meio
            px, py = cx + r * math.cos(th), cy + r * math.sin(th)
            rot = th + math.pi / 2
        else:
            th = math.pi / 2 - meio
            px, py = cx + r * math.cos(th), cy + r * math.sin(th)
            rot = th - math.pi / 2
        co, si = math.cos(rot), math.sin(rot)
        # glifo: origem no meio da base, y para cima -> girar
        ox = -w / 2
        tf = (s * co, s * si, s * si, -s * co, px + ox * co, py + ox * si)
        cmd, _ = glifo(f, c, tf); d += cmd
        a += (w + track) / r
    return d


def raio(x, y, esc=1, esp=False):
    k = -1 if esp else 1
    pts = [(0, -11), (2.6 * k, -2), (1 * k, -1.6), (1.6 * k, 11), (-2.2 * k, 1.2), (-0.6 * k, 1)]
    return "M" + " L".join("%.1f %.1f" % (x + px * esc, y + py * esc) for px, py in pts) + "Z"


def selo(fundo="#222220", tinta="#FFFFFF", aria=True, extra=""):
    cx = cy = 100
    fd_cor = fundo or "#222220"
    hb = r1(texto_reto("alfa", "HB", 100, 126, 51, track=-1.5))
    topo = r1(texto_arco("slab", "HAMBURGUERIA", cx, cy, 68, 14.5, topo=True, track=0.9))
    baixo = r1(texto_arco("slab", "& CIA.", cx, cy, 82, 11.5, topo=False, track=1.6))
    rr = raio(24.5, 100, 1.0) + raio(175.5, 100, 1.0, esp=True)
    a = 'aria-hidden="true"' if aria else 'role="img" aria-label="HB Hamburgueria e Cia"'
    fd = '<circle cx="100" cy="100" r="99" style="fill:%s"/>' % fundo if fundo else ""
    corte = ('<path d="%s" style="fill:none;stroke:%s;stroke-width:6;stroke-linejoin:round"/>' % (hb, fd_cor)) if fundo else ""
    return ('<svg viewBox="0 0 200 200" %s%s>%s'
            '<circle cx="100" cy="100" r="92.5" style="fill:none;stroke:%s;stroke-width:2.6"/>'
            '<circle cx="100" cy="100" r="56" style="fill:none;stroke:%s;stroke-width:2.6"/>'
            '<path d="%s" style="fill:%s"/><path d="%s" style="fill:%s"/>'
            '<path d="%s" style="fill:%s"/>%s<path d="%s" style="fill:%s"/></svg>') % (
        a, extra, fd, tinta, tinta, topo, tinta, baixo, tinta, rr, tinta, corte, hb, tinta)


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.svg"
    out.write_text(selo().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    print(out, len(selo()) // 1024, "KB")
