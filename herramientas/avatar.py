"""Avatar DG en pixel art: morado Umbra con halo negro y rojo sangre. Uso: python avatar.py -> ../assets/avatar-dg.png"""
import math
from PIL import Image
from pixel import *
N = 72; c = N / 2
l = Lienzo(N, N)
for y in range(N):
    for x in range(N):
        r = math.hypot(x + .5 - c, y + .5 - c); luz = math.hypot(x - 24, y - 20)
        if r >= 33.4: k = "#8F1424" if (x + y) % 2 or r > 34.4 else "#B01A2E"   # rojo sangre
        elif r >= 29.6: k = "#05040A"                                            # halo negro
        elif r >= 28.4: k = "#8F1424"                                            # filo rojo
        else:
            t = luz / 13; n = min(int(t), 3); n += (t - n > .6 and (x + y) % 2 == 0) and n < 3
            k = ["#4A35A0", "#3D2B88", "#312270", "#261A5A"][n]
        l.px(x, y, k)
for x, y in [(20, 18), (50, 16), (56, 47), (18, 53), (36, 11), (45, 60)]: l.px(x, y, C["cian"] if x % 4 else "#B9A8FF")
t = Lienzo(N, N); t.texto("DG", 14, 22, "#E4DBFF", 4, "#A58BFF")
s = Lienzo(N, N)
for (x, y) in t.p: s.px(x, y + 2, "#6A4FD0")
s.pega(t); s.contorno("#0B0718")
l.pega(s)
im = Image.new("RGB", (N, N))
for (x, y), k in l.p.items(): im.putpixel((x, y), tuple(int(k[i:i+2], 16) for i in (1, 3, 5)))
im.resize((N * 12, N * 12), 0).save(AQUI.parent / "assets" / "avatar-dg.png", optimize=True)
