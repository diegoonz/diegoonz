"""Motor mínimo de pixel art -> SVG: una rejilla de colores que se guarda como trazados (sin fuentes ni imágenes externas)."""
import json, pathlib
AQUI = pathlib.Path(__file__).parent
U = json.loads((AQUI / "umbra.json").read_text())
# Paleta de Pliego / Umbra
C = dict(fondo="#1D2430", sup="#262F3F", linea="#364256", texto="#EEF1F6", suave="#A9B4C6", ambar="#FFB84A", tinta="#1B1F2A",
         noche="#0B0F24", capaosc="#141A36", capa="#232C5E", luz="#3B4A9A", brillo="#5A6FD0", cian="#7DF6FF", cianosc="#2BB8D9", rojo="#E0283F")
F = {}
for linea in """A 01110 10001 10001 11111 10001 10001 10001|B 11110 10001 10001 11110 10001 10001 11110|C 01111 10000 10000 10000 10000 10000 01111|D 11110 10001 10001 10001 10001 10001 11110|E 11111 10000 10000 11110 10000 10000 11111|F 11111 10000 10000 11110 10000 10000 10000|G 01111 10000 10000 10011 10001 10001 01111|H 10001 10001 10001 11111 10001 10001 10001|I 11111 00100 00100 00100 00100 00100 11111|J 00111 00010 00010 00010 00010 10010 01100|K 10001 10010 10100 11000 10100 10010 10001|L 10000 10000 10000 10000 10000 10000 11111|M 10001 11011 10101 10101 10001 10001 10001|N 10001 11001 10101 10101 10011 10001 10001|O 01110 10001 10001 10001 10001 10001 01110|P 11110 10001 10001 11110 10000 10000 10000|Q 01110 10001 10001 10001 10101 10010 01101|R 11110 10001 10001 11110 10100 10010 10001|S 01111 10000 10000 01110 00001 00001 11110|T 11111 00100 00100 00100 00100 00100 00100|U 10001 10001 10001 10001 10001 10001 01110|V 10001 10001 10001 10001 10001 01010 00100|W 10001 10001 10001 10101 10101 11011 10001|X 10001 10001 01010 00100 01010 10001 10001|Y 10001 10001 01010 00100 00100 00100 00100|Z 11111 00001 00010 00100 01000 10000 11111|0 01110 10001 10011 10101 11001 10001 01110|2 01110 10001 00001 00110 01000 10000 11111|7 11111 00001 00010 00100 01000 01000 01000|8 01110 10001 10001 01110 10001 10001 01110|# 01010 01010 11111 01010 11111 01010 01010|& 01100 10010 10100 01000 10101 10010 01101|. 00000 00000 00000 00000 00000 01100 01100|, 00000 00000 00000 00000 00110 00100 01000|> 01000 00100 00010 00001 00010 00100 01000""".split("|"):
    k, *f = linea.split(); F[k] = f
F[" "] = ["00000"] * 7

class Lienzo:
    def __init__(s, w, h): s.w, s.h, s.p = w, h, {}
    def px(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h: s.p[x, y] = c
    def rect(s, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w): s.px(i, j, c)
    def caja(s, x, y, w, h, fondo, borde):
        s.rect(x + 1, y, w - 2, h, borde); s.rect(x, y + 1, w, h - 2, borde); s.rect(x + 1, y + 1, w - 2, h - 2, fondo)
    def texto(s, t, x, y, c, e=1, c2=None):
        for ch in t:
            acento = ch in "ÁÉÍÓÚ"; g = F["AEIOU"["ÁÉÍÓÚ".index(ch)] if acento else ch]
            for j, fila in enumerate(g):
                for i, b in enumerate(fila):
                    if b == "1": s.rect(x + i * e, y + j * e, e, e, c2 if c2 and j > 3 else c)
            if acento: s.rect(x + 3 * e, y - 2 * e, e, e, c); s.rect(x + 2 * e, y - 2 * e + e // 2, e, e - e // 2, c)
            x += 6 * e
        return x
    def sprite(s, filas, x, y, espejo=False):
        for j, f in enumerate(filas):
            for i, ch in enumerate(f):
                if ch != ".": s.px(x + (4 - i if espejo else i), y + j, U["Paleta"][ch])
    def imagen(s, im, x, y):
        for j in range(im.height):
            for i in range(im.width):
                r, g, b, a = im.getpixel((i, j))
                if a > 127: s.px(x + i, y + j, f"#{r:02X}{g:02X}{b:02X}")
    def contorno(s, c, diag=True):
        n = [(1,0),(-1,0),(0,1),(0,-1)] + ([(1,1),(-1,1),(1,-1),(-1,-1)] if diag else [])
        for (x, y) in list(s.p):
            for a, b in n:
                if (x + a, y + b) not in s.p: s.px(x + a, y + b, c)
    def pega(s, o, x=0, y=0):
        for (i, j), c in o.p.items(): s.px(x + i, y + j, c)
    def svg(s):
        """Agrupa por color y une píxeles seguidos en tramos horizontales."""
        g = {}
        for j in range(s.h):
            i = 0
            while i < s.w:
                c = s.p.get((i, j)); k = i
                while i < s.w and s.p.get((i, j)) == c: i += 1
                if c: g.setdefault(c, []).append(f"M{k} {j}h{i-k}v1h{k-i}z")
        return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in g.items())

QUIETO = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
def guardar(ruta, w, h, cuerpo, titulo, escala, css=""):
    st = f"<style>{css}{QUIETO}</style>" if css else ""
    pathlib.Path(ruta).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*escala}" height="{h*escala}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" aria-label="{titulo}"><title>{titulo}</title>{st}{cuerpo}</svg>', encoding="utf-8")
