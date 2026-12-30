"""Genera todas las imágenes pixel art del perfil. Uso: python generar.py -> ../assets/*.svg"""
import random, math
from pixel import *
import sprite_diego as SD
OUT = AQUI.parent / "assets"; OUT.mkdir(exist_ok=True)

def g(clase, *lz, extra=""): return f'<g class="{clase}"{extra}>' + "".join(l.svg() for l in lz) + "</g>"

def robot(l, x, y):
    """Robot propio: ayudante de las automatizaciones."""
    l.rect(x+6, y, 2, 2, C["ambar"]); l.rect(x+6, y+2, 2, 2, C["suave"])
    l.caja(x, y+4, 14, 10, C["suave"], C["tinta"]); l.rect(x+2, y+6, 10, 6, C["noche"])
    l.rect(x+4, y+8, 2, 2, C["cian"]); l.rect(x+8, y+8, 2, 2, C["cian"])
    l.caja(x+2, y+14, 10, 7, C["linea"], C["tinta"]); l.rect(x+6, y+16, 2, 2, C["ambar"])
    l.rect(x+3, y+21, 3, 2, C["tinta"]); l.rect(x+8, y+21, 3, 2, C["tinta"])

def pino(l, x, y, n, c1, c2):
    for k in range(n):
        a = 1 + (k % 4) + k // 3
        for i in range(-a, a + 1): l.px(x + i, y + k, c1 if i < 0 else c2)
    l.rect(x - 1, y + n, 2, 2, c2)

# ---------- 1. Banner ----------
def banner():
    W, H = 340, 130; random.seed(7)
    f = Lienzo(W, H)
    tonos = [C["noche"], "#10152E", C["capaosc"], "#1B2348", C["capa"], "#2B3670"]
    for y in range(H):
        t = y / 102 * 5; k = min(int(t), 4); q = t - k
        for x in range(W):
            sube = q > .72 and (x + y) % 2 == 0 or q > .9 and (x + y) % 4 != 1
            f.px(x, y, tonos[min(k + sube, 5)])
    mx, my, R = 214, 22, 11                                   # luna
    for y in range(-R-6, R+7):
        for x in range(-R-6, R+7):
            d = math.hypot(x + .5, y + .5)
            if d < R: f.px(mx+x, my+y, C["texto"] if x + y < 7 else "#C3CBE8")
            elif d < R + 5 and (x + y) % 2 == 0: f.px(mx+x, my+y, C["luz"])
    f.rect(mx-5, my-3, 3, 3, "#C3CBE8"); f.rect(mx+2, my+2, 2, 2, "#C3CBE8"); f.rect(mx-1, my-7, 2, 1, "#C3CBE8")
    def loma(base, amp, per, fase, c, brillo):
        for x in range(W):
            y0 = int(base + amp * math.sin(x / per + fase) + amp * .4 * math.sin(x / per * 2.3))
            for y in range(max(y0, 0), H): f.px(x, y, brillo if y - y0 < 2 else c)
    loma(92, 7, 34, 1.2, "#4A568F", "#6271AE")
    for x, y, n in [(180, 80, 13), (192, 84, 10), (330, 76, 15), (318, 83, 10), (206, 84, 9)]: pino(f, x, y, n, "#2B3670", "#1B2348")
    loma(105, 2, 40, .3, "#A9B3DB", "#DDE3F6")
    for _ in range(26):
        x, y = random.randrange(W), random.randrange(113, H - 1); f.rect(x, y, random.randrange(4, 14), 1, "#C3CBEA")
    # estrellas en dos grupos que parpadean
    E1, E2 = Lienzo(W, H), Lienzo(W, H)
    for k in range(46):
        x, y = random.randrange(W), random.randrange(2, 66)
        if math.hypot(x-mx, y-my) < 20 or (8 < x < 206 and 3 < y < 95): 
            if not (y < 6): continue
        l = E1 if k % 2 else E2; l.px(x, y, C["texto"])
        if k % 5 == 0:
            for a, b in ((1,0),(-1,0),(0,1),(0,-1)): l.px(x+a, y+b, C["brillo"])
    # nombre
    n = Lienzo(W, H)
    n.texto("DIEGO", 12, 9, "#FFFFFF", 4, "#C9C6F2"); n.texto("GONZÁLEZ", 12, 55, "#FFFFFF", 4, "#C9C6F2")
    s = Lienzo(W, H)
    for (x, y) in n.p: s.px(x, y + 2, C["brillo"])
    s.pega(n); s.contorno(C["noche"]); 
    for (x, y) in list(s.p):
        if (x, y + 1) not in s.p: s.px(x, y + 1, C["noche"])
    t = Lienzo(W, H); t.texto("AI AUTOMATION, WEB & DESKTOP", 13, 91, C["ambar"]); t.contorno(C["noche"])
    # etiquetas de lenguajes sobre la nieve
    x = 12
    for i, e in enumerate(["PYTHON", "JAVA", "C#", "JS", "CSS", "PHP", "N8N"]):
        w = len(e) * 6 + 7; t.caja(x, 110, w, 13, C["capa"], C["noche"]); t.rect(x+1, 111, 2, 11, C["cian"] if i % 2 else C["ambar"])
        t.texto(e, x + 5, 113, C["texto"]); x += w + 2
    # Umbra flotando
    u = Lienzo(W, H); u.sprite(U["Cuerpo"], 219, 56); u.sprite(U["Mano"], 214, 76); u.sprite(U["Mano"], 249, 76, True)
    ab, ce = Lienzo(W, H), Lienzo(W, H); ab.sprite(U["OjosFeliz"], 219, 56); ab.sprite(U["Sonrisa"], 219, 56); ce.sprite(U["OjosDormido"], 219, 56); ce.sprite(U["Sonrisa"], 219, 56)
    som = Lienzo(W, H); som.rect(224, 110, 22, 2, "#7F8BC0"); som.rect(228, 109, 14, 4, "#7F8BC0")
    # Diego saluda: cuerpo quieto y brazo en dos posturas
    X, Y = 266, H - 72
    cuerpo, sal = SD.dibujar("reposo"), SD.dibujar("saludar"); par = SD.dibujar("reposo", "cerrada", True)
    c = Lienzo(W, H); c.imagen(cuerpo, X, Y)
    p = Lienzo(W, H)
    for i in range(SD.ANCHO):
        for j in range(20, 28):
            if par.getpixel((i, j)) != cuerpo.getpixel((i, j)): r, gg, b, _ = par.getpixel((i, j)); p.px(X+i, Y+j, f"#{r:02X}{gg:02X}{b:02X}")
    def brazo(dx):
        l = Lienzo(W, H)
        for i in range(48, SD.ANCHO):
            for j in range(24, 72):
                v = sal.getpixel((i, j))
                if v[3] and (j < 45 and i > 48 or v != cuerpo.getpixel((i, j))): l.px(X+i+(dx if j < 45 else 0), Y+j, "#%02X%02X%02X" % v[:3])
        return l
    rb = Lienzo(W, H); robot(rb, 250, 98)
    css = """.a{animation:t 3s steps(2) infinite}.b{animation:t 4.2s steps(2) -1.4s infinite}@keyframes t{0%,60%{opacity:1}61%,100%{opacity:.25}}
.u{animation:f 2.4s steps(1) infinite}@keyframes f{0%,100%{transform:none}25%{transform:translateY(-1px)}50%{transform:translateY(-2px)}75%{transform:translateY(-1px)}}
.o1{animation:o1 4.4s steps(1) infinite}.o2{opacity:0;animation:o2 4.4s steps(1) infinite}@keyframes o1{0%,100%{opacity:1}94%{opacity:0}98%{opacity:1}}@keyframes o2{0%,100%{opacity:0}94%{opacity:1}98%{opacity:0}}
.m1{animation:m1 4s steps(1) infinite}.m2{opacity:0;animation:m2 4s steps(1) infinite}@keyframes m1{0%,100%{opacity:1}10%{opacity:0}20%{opacity:1}30%{opacity:0}40%{opacity:1}}@keyframes m2{0%,100%{opacity:0}10%{opacity:1}20%{opacity:0}30%{opacity:1}40%{opacity:0}}
.d{opacity:0;animation:o2 5.2s steps(1) infinite}.r{animation:f 1.6s steps(1) infinite}"""
    cuerpo_svg = f.svg() + g("a", E1) + g("b", E2) + s.svg() + t.svg() + som.svg() + g("u", u) [:-4] + g("o1", ab) + g("o2", ce) + "</g>" + g("r", rb) + c.svg() + g("d", p) + g("m1", brazo(0)) + g("m2", brazo(2))
    guardar(OUT / "banner.svg", W, H, cuerpo_svg, "Pixel-art banner: Diego González, AI automation, web and desktop. Diego waves next to Umbra, his desktop pet.", 4, css)

# ---------- 2. Flujo de automatización ----------
def flujo():
    W, H = 138, 112
    f = Lienzo(W, H); f.caja(0, 0, W, H, C["fondo"], C["linea"])
    for y in range(8, H-4, 8):
        for x in range(8, W-4, 8): f.px(x, y, C["linea"])
    ruta = [(38, 27), (68, 27), (68, 44)], [(68, 76), (68, 92), (94, 92)]
    for r in ruta:
        for (a, b), (c, d) in zip(r, r[1:]): f.rect(min(a,c), min(b,d), abs(a-c)+1 if a != c else 1, abs(b-d)+1 if b != d else 1, C["brillo"])
    def nodo(x, y, w, h, borde): l = Lienzo(W, H); l.caja(x, y, w, h, C["sup"], borde); return l
    f.pega(nodo(10, 16, 28, 22, C["linea"])); f.pega(nodo(47, 42, 43, 36, C["linea"])); f.pega(nodo(94, 80, 28, 22, C["linea"]))
    # reloj
    f.caja(18, 21, 12, 12, C["texto"], C["tinta"]); f.rect(23, 23, 2, 5, C["tinta"]); f.rect(23, 26, 5, 2, C["rojo"])
    # sobre de aviso con visto bueno
    f.caja(101, 86, 14, 10, C["texto"], C["tinta"])
    for i in range(6): f.px(102+i, 87+i//1 if i < 5 else 91, C["tinta"]); f.px(113-i, 87+i if i < 5 else 91, C["tinta"])
    f.texto("TRIGGER", 10, 6, C["ambar"]); f.texto("AI AGENT", 80, 33, C["cian"]); f.texto("NOTIFY", 96, 70, C["ambar"])
    f.sprite(U["Cuerpo"], 52, 45)
    des, con = Lienzo(W, H), Lienzo(W, H); des.sprite(U["OjosDormido"], 52, 45); con.sprite(U["Ojos"], 52, 45)
    ok = Lienzo(W, H)
    for i in range(3): ok.rect(113+i, 96+i, 2, 2, "#4ADE80")
    for i in range(5): ok.rect(116+i, 98-i, 2, 2, "#4ADE80")
    ok.contorno(C["tinta"])
    def marco(x, y, w, h, c):
        l = nodo(x, y, w, h, c); l.p = {k: v for k, v in l.p.items() if v == c}; return l
    s1, s2 = Lienzo(W, H), Lienzo(W, H)
    s1.rect(37, 26, 3, 3, C["cian"]); s2.rect(67, 77, 3, 3, C["cian"])
    css = """.n1{opacity:0;animation:a 5s steps(1) infinite}@keyframes a{0%{opacity:1}14%,100%{opacity:0}}
.n2{opacity:0;animation:b 5s steps(1) infinite}@keyframes b{0%{opacity:0}30%{opacity:1}54%,100%{opacity:0}}
.z{animation:z 5s steps(1) infinite}@keyframes z{0%{opacity:1}30%{opacity:0}54%,100%{opacity:1}}
.n3{opacity:0;animation:c 5s steps(1) infinite}@keyframes c{0%{opacity:0}72%{opacity:1}100%{opacity:1}}
.s1{opacity:0;animation:p 5s linear infinite}@keyframes p{0%,10%{opacity:0;transform:none}11%{opacity:1;transform:none}21%{transform:translate(30px,0)}29%{opacity:1;transform:translate(30px,16px)}30%,100%{opacity:0;transform:translate(30px,16px)}}
.s2{opacity:0;animation:q 5s linear infinite}@keyframes q{0%,53%{opacity:0;transform:none}54%{opacity:1;transform:none}62%{transform:translate(0,14px)}71%{opacity:1;transform:translate(25px,14px)}72%,100%{opacity:0;transform:translate(25px,14px)}}"""
    guardar(OUT / "automation-flow.svg", W, H, f.svg() + g("z", des) + g("n1", marco(10,16,28,22,C["ambar"])) + g("n2", marco(47,42,43,36,C["cian"]), con) + g("n3", marco(94,80,28,22,"#4ADE80"), ok) + g("s1", s1) + g("s2", s2),
            "Animated automation flow: a trigger wakes up an AI agent, which sends a notification", 3, css)

# ---------- 3. Etiquetas y botones ----------
def etiqueta(nombre, txt, tira, fondo=C["capa"], tinta=C["texto"], titulo=None):
    w = len(txt) * 6 + 10; l = Lienzo(w, 15); l.caja(0, 0, w, 15, fondo, C["noche"] if fondo != C["ambar"] else "#B07A22"); 
    if tira: l.rect(1, 1, 2, 13, tira)
    l.texto(txt, 6, 4, tinta); guardar(OUT / f"{nombre}.svg", w, 15, l.svg(), titulo or txt, 2)
def etiquetas():
    A, W, D, J = C["ambar"], C["cian"], "#A7B5FF", C["suave"]
    for n, t, c, tt in [("python","PYTHON",A,"Python"),("n8n","N8N",A,"n8n"),("claude","CLAUDE",A,"Claude"),("docker","DOCKER",A,"Docker"),
        ("javascript","JAVASCRIPT",W,"JavaScript"),("html","HTML",W,"HTML"),("css","CSS",W,"CSS"),("php","PHP",W,"PHP"),("nodejs","NODE.JS",W,"Node.js"),("sql","SQL",W,"SQL"),
        ("csharp","C#",D,"C#"),("dotnet",".NET",D,".NET"),("wpf","WPF",D,"WPF"),("java","JAVA",J,"Java")]: etiqueta("tech-"+n, t, c, titulo=tt)
    etiqueta("btn-linkedin", "LINKEDIN", None, C["ambar"], C["tinta"], "LinkedIn"); etiqueta("btn-email", "EMAIL", None, C["capa"], C["texto"], "Email")

banner(); flujo(); etiquetas()
