"""Genera los rótulos y esquemas (PNG transparentes 1080x1920) del reel del río Cautín.

Uso: python3 overlays.py <carpeta_fuentes> <carpeta_salida>
Se dibuja a 2x (2160x3840) y se reduce con LANCZOS para bordes suaves.
"""
import sys
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
K = 2  # factor de supermuestreo
W, H = 1080 * K, 1920 * K

GOLD = (242, 184, 102, 255)
AMBER = (232, 140, 72, 255)
CREAM = (255, 244, 227, 255)
SOFT = (255, 244, 227, 200)
PANEL = (14, 20, 18, 195)
LINE = (255, 244, 227, 120)
WATER = (120, 190, 210, 230)
RED = (235, 110, 80, 255)
GREEN = (150, 205, 130, 255)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size * K)


BOLD = lambda s: F("Poppins-Bold.ttf", s)
SEMI = lambda s: F("Poppins-SemiBold.ttf", s)
REG = lambda s: F("Poppins-Regular.ttf", s)
LIGHT = lambda s: F("Poppins-Light.ttf", s)
SERIF = lambda s: F("DMSerifDisplay-Regular.ttf", s)
SERIF_I = lambda s: F("DMSerifDisplay-Italic.ttf", s)


def k(*v):
    return tuple(int(x * K) for x in v)


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def scrim(img, top=900, strength=170):
    """Degradado oscuro inferior para legibilidad."""
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        t = (y - top * K) / (H - top * K)
        g.putpixel((0, y), int(max(0, min(1, t)) ** 1.2 * strength))
    g = g.resize((W, H))
    layer = Image.new("RGBA", (W, H), (8, 10, 12, 255))
    layer.putalpha(g)
    img.alpha_composite(layer)
    t2 = Image.new("L", (1, H), 0)
    for y in range(H):
        t = 1 - y / (820 * K)
        t2.putpixel((0, y), int(max(0, t) ** 1.3 * 165))
    l2 = Image.new("RGBA", (W, H), (8, 10, 12, 255))
    l2.putalpha(t2.resize((W, H)))
    img.alpha_composite(l2)


def shadow_text(img, xy, text, font, fill=CREAM, anchor="la", blur=10, spacing=0, align="left"):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.multiline_text((xy[0], xy[1] + 4 * K), text, font=font, fill=(0, 0, 0, 170),
                     anchor=anchor, spacing=spacing * K, align=align)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * K / 2))
    img.alpha_composite(sh)
    ImageDraw.Draw(img).multiline_text(xy, text, font=font, fill=fill, anchor=anchor,
                                       spacing=spacing * K, align=align)


def wrap(text, font, maxw):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw * K:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return "\n".join(lines)


def panel(img, box, radius=34, fill=PANEL, outline=(255, 244, 227, 40)):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(k(*box), radius=radius * K, fill=fill,
                                            outline=outline, width=2 * K)
    img.alpha_composite(layer)


def chip(img, x, y, text):
    d = ImageDraw.Draw(img)
    f = SEMI(26)
    tw = d.textlength(text, font=f) / K
    d.rounded_rectangle(k(x, y, x + tw + 44, y + 54), radius=27 * K, fill=GOLD)
    d.text(k(x + 22, y + 27), text, font=f, fill=(25, 22, 18, 255), anchor="lm")


def header(img, num, label, title, y=230):
    chip(img, 80, y, f"{num} · {label}")
    shadow_text(img, k(80, y + 80), title, SERIF(76), spacing=4)


def body(img, text, y, size=34, maxw=900, fill=CREAM):
    t = wrap(text, REG(size), maxw)
    shadow_text(img, k(80, y), t, REG(size), fill=fill, spacing=12)
    n = t.count("\n") + 1
    return y + n * (size * 1.5 + 0)


def source(img, text, y=1440):
    t = wrap(text, LIGHT(21), 900)
    shadow_text(img, k(80, y), t, LIGHT(21), fill=SOFT, spacing=6, blur=6)


def save(img, name):
    img.resize((1080, 1920), Image.LANCZOS).save(os.path.join(OUT, name))


# ---------------------------------------------------------------- 01 Título
img = canvas()
scrim(img, top=700, strength=190)
shadow_text(img, k(540, 1010), "Río", SERIF_I(120), fill=GOLD, anchor="ms")
d = ImageDraw.Draw(img)
f = BOLD(150)
txt = "CAUTÍN"
# tracking manual
spacing = 14
widths = [d.textlength(c, font=f) for c in txt]
total = sum(widths) + spacing * K * (len(txt) - 1)
x = W / 2 - total / 2
for c, w in zip(txt, widths):
    shadow_text(img, (x, 1180 * K), c, f, anchor="ls", blur=16)
    x += w + spacing * K
d = ImageDraw.Draw(img)
d.line(k(400, 1230, 680, 1230), fill=GOLD, width=3 * K)
shadow_text(img, k(540, 1300), "Su desarrollo natural\ny cómo evitar su impacto ecológico",
            REG(36), anchor="ma", spacing=10, align="center")
shadow_text(img, k(540, 1440), "LA ARAUCANÍA · CHILE", SEMI(24), fill=GOLD, anchor="ma")
save(img, "o1_titulo.png")

# ---------------------------------------------------------------- 02 Nacimiento + perfil
img = canvas()
scrim(img, top=500, strength=200)
header(img, "01", "NACIMIENTO", "Nace en la\ncordillera de Las Raíces")
body(img, "A unos 1.850 m s.n.m., en la falda del volcán Lonquimay, "
          "y desciende hacia el valle central y la costa.", 530, size=32)
panel(img, (60, 760, 1020, 1390))
d = ImageDraw.Draw(img)
shadow_text(img, k(100, 795), "PERFIL LONGITUDINAL (esquema)", SEMI(22), fill=GOLD, blur=4)
# eje: oeste (mar) a la izquierda, este (Andes) a la derecha
x0, x1, ybase, ytop = 110, 970, 1300, 880
pts = [(x0, ybase), (300, ybase - 18), (440, ybase - 35), (560, ybase - 60),
       (690, ybase - 120), (800, ybase - 230), (880, ybase - 330), (930, ybase - 420)]
# relleno del relieve
poly = [k(*p) for p in pts] + [k(930, ybase), k(x0, ybase)]
layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
ImageDraw.Draw(layer).polygon(poly, fill=(242, 184, 102, 70))
img.alpha_composite(layer)
d = ImageDraw.Draw(img)
d.line([k(*p) for p in pts], fill=WATER, width=7 * K, joint="curve")
d.line(k(x0, ybase, 950, ybase), fill=LINE, width=2 * K)
marks = [(pts[0], "Océano\nPacífico", "ma"), (pts[1], "Río\nImperial", "ma"),
         (pts[2], "Nueva\nImperial", "ma"), (pts[3], "Temuco", "ma"),
         (pts[4], "Lautaro", "ma"), (pts[5], "Curacautín", "ma")]
for (px, py), lab, an in marks:
    d.ellipse(k(px - 9, py - 9, px + 9, py + 9), fill=CREAM)
    d.multiline_text(k(px, ybase + 14), lab, font=REG(19), fill=SOFT, anchor="ma",
                     align="center", spacing=2 * K)
    d.line(k(px, py + 10, px, ybase), fill=(255, 244, 227, 60), width=1 * K)
px, py = pts[-1]
d.polygon([k(px - 34, py + 30), k(px, py - 40), k(px + 34, py + 30)], fill=CREAM)
d.text(k(px - 10, py - 60), "Volcán Lonquimay\n~1.850 m", font=SEMI(20), fill=GOLD,
       anchor="rs", align="right")
d.text(k(500, 905), "flujo hacia el oeste (mar)", font=LIGHT(20), fill=SOFT)
source(img, "Fuentes: MMA (2017) «Cuenca del río Imperial»; Meteored (2025) "
            "«Siguiendo el curso del río Cautín». Esquema sin escala.", 1420)
save(img, "o2_nacimiento.png")

# ---------------------------------------------------------------- 03 Ficha
img = canvas()
scrim(img, top=500, strength=200)
header(img, "02", "RECORRIDO", "Un río que une\ncordillera y mar")
cards = [("~174 km", "Longitud"), ("~3.100 km²", "Cuenca propia"),
         ("~214 m³/s", "Caudal medio\n(est. Almagro)"), ("Pluvio-nival", "Régimen: lluvias\ny deshielo")]
for i, (big, small) in enumerate(cards):
    cx = 60 + (i % 2) * 490
    cy = 520 + (i // 2) * 290
    panel(img, (cx, cy, cx + 470, cy + 260))
    d = ImageDraw.Draw(img)
    d.text(k(cx + 36, cy + 50), big, font=BOLD(58 if len(big) < 10 else 50), fill=GOLD)
    d.multiline_text(k(cx + 36, cy + 145), small, font=REG(26), fill=CREAM, spacing=4 * K)
panel(img, (60, 1110, 1020, 1350))
d = ImageDraw.Draw(img)
flow = ["Lonquimay", "Curacautín", "Lautaro", "Temuco", "+ Cholchol", "R. Imperial", "Pacífico"]
y = 1200
xs = [110 + i * 140 for i in range(len(flow))]
d.line(k(xs[0], y, xs[-1], y), fill=WATER, width=6 * K)
for x_, lab in zip(xs, flow):
    d.ellipse(k(x_ - 11, y - 11, x_ + 11, y + 11), fill=CREAM if "+" not in lab else GOLD)
    d.text(k(x_, y + 30), lab, font=REG(19), fill=SOFT, anchor="ma")
d.text(k(100, 1135), "Se une al Cholchol y forma el río Imperial (cuenca ~12.700 km²)",
       font=SEMI(22), fill=GOLD)
source(img, "Fuentes: DGA, estación Cautín en Almagro (vía Wikipedia, «Cautín River»); "
            "EcuRed «Río Cautín»; MMA (2017) «Cuenca del río Imperial». Cifras aproximadas.", 1390)
save(img, "o3_ficha.png")

# ---------------------------------------------------------------- 04 Desarrollo natural (corte)
img = canvas()
scrim(img, top=450, strength=210)
header(img, "03", "DESARROLLO NATURAL", "Un cauce vivo\nque se reinventa")
body(img, "El río transporta grava y sedimentos: forma barras e islas que cambian con cada "
          "crecida. Ese mosaico es hábitat y amortigua las inundaciones.", 530, size=31)
panel(img, (60, 790, 1020, 1380))
d = ImageDraw.Draw(img)
d.text(k(100, 825), "CORTE TRANSVERSAL (esquema)", font=SEMI(22), fill=GOLD)
g = 1250  # nivel suelo base
# terreno
terrain = [(80, 1040), (230, 1050), (300, 1120), (420, 1135), (470, 1180), (520, 1235),
           (640, 1245), (700, 1200), (760, 1150), (800, 1140), (850, 1080), (1000, 1060),
           (1000, 1340), (80, 1340)]
layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)
ld.polygon([k(*p) for p in terrain], fill=(120, 95, 70, 200))
# agua cauce activo
ld.polygon([k(*p) for p in [(480, 1190), (700, 1200), (640, 1245), (520, 1235)]], fill=WATER)
ld.rectangle(k(482, 1190, 700, 1200), fill=WATER)
# barra de grava
for i in range(40):
    import random
    random.seed(i)
    gx = 720 + random.random() * 120
    gy = 1150 + random.random() * 30 + (gx - 720) * -0.05
    ld.ellipse(k(gx, gy, gx + 9, gy + 7), fill=(215, 205, 185, 230))
img.alpha_composite(layer)
d = ImageDraw.Draw(img)


def tree(x, y, s=1.0):
    d.rectangle(k(x - 4 * s, y - 40 * s, x + 4 * s, y), fill=(90, 70, 50, 255))
    d.ellipse(k(x - 32 * s, y - 110 * s, x + 32 * s, y - 30 * s), fill=(110, 160, 90, 240))


for tx, ty, s in [(110, 1045, 1.1), (170, 1048, 0.9), (230, 1052, 1.0), (880, 1075, 1.0),
                  (940, 1062, 1.15), (990, 1060, 0.8)]:
    tree(tx, ty, s)
# línea de crecida
for xx in range(280, 880, 30):
    d.line(k(xx, 1110, xx + 16, 1110), fill=GOLD, width=3 * K)
labels = [(330, 975, "Bosque\nribereño"), (380, 1150, "Llanura de\ninundación"),
          (590, 1265, "Cauce activo"), (790, 1100, "Barra de\ngrava"),
          (300, 1150, "")]
d.text(k(285, 1100), "nivel de crecida", font=LIGHT(18), fill=GOLD, anchor="ls")
for x_, y_, lab in labels:
    if lab:
        d.multiline_text(k(x_, y_), lab, font=SEMI(20), fill=CREAM, anchor="ma",
                         align="center", spacing=2 * K)
source(img, "Basado en conceptos de geomorfología fluvial de ríos de grava (cauces "
            "trenzados y llanuras de inundación). Esquema ilustrativo.", 1410)
save(img, "o4_desarrollo.png")

# ---------------------------------------------------------------- 05 Vida
img = canvas()
scrim(img, top=450, strength=210)
header(img, "04", "VIDA EN EL RÍO", "Una cadena que\ndepende del agua")
body(img, "Agua limpia, oxigenada y un caudal continuo sostienen a toda la comunidad del río.",
     530, size=31)
nodes = [("Bosque ribereño", "sombra, hojas y refugio"),
         ("Insectos acuáticos", "base del alimento"),
         ("Peces nativos", "perca trucha, bagre, puyes"),
         ("Aves acuáticas", "yecos, garzas y patos")]
y = 700
for i, (a, b) in enumerate(nodes):
    panel(img, (120, y, 960, y + 135))
    d = ImageDraw.Draw(img)
    d.ellipse(k(150, y + 32, 220, y + 102), fill=GOLD)
    d.text(k(185, y + 67), str(i + 1), font=BOLD(34), fill=(25, 22, 18, 255), anchor="mm")
    d.text(k(250, y + 28), a, font=SEMI(34), fill=CREAM)
    d.text(k(250, y + 80), b, font=REG(24), fill=SOFT)
    if i < len(nodes) - 1:
        d.polygon([k(525, y + 145), k(555, y + 145), k(540, y + 168)], fill=GOLD)
    y += 175
source(img, "Fauna citada en la cuenca del Imperial: MMA (2017); peces nativos de "
            "Chile centro-sur: Percichthys trucha, Trichomycterus areolatus, Galaxias spp.", 1420)
save(img, "o5_vida.png")


# ---------------------------------------------------------------- 06 Amenazas
def rows(img, items, icon_fill, glyph, y=560, h=180):
    for title, desc in items:
        panel(img, (60, y, 1020, y + h - 22))
        d = ImageDraw.Draw(img)
        d.ellipse(k(95, y + 35, 175, y + 115), fill=icon_fill)
        d.text(k(135, y + 75), glyph, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44 * K), fill=(25, 22, 18, 255), anchor="mm")
        d.text(k(205, y + 28), title, font=SEMI(32), fill=CREAM)
        d.multiline_text(k(205, y + 80), wrap(desc, REG(24), 780), font=REG(24), fill=SOFT,
                         spacing=4 * K)
        y += h


img = canvas()
scrim(img, top=400, strength=215)
header(img, "05", "AMENAZAS", "Lo que pone en\nriesgo al Cautín")
rows(img, [("Extracción de áridos sin control", "Altera el cauce, aumenta la turbidez y la erosión de riberas."),
           ("Descargas y basura", "Aguas servidas, plásticos y microbasurales en las orillas."),
           ("Especies exóticas invasoras", "Desplazan a la flora nativa ribereña."),
           ("Tala y relleno de riberas", "Se pierde sombra, refugio y estabilidad del suelo.")],
     RED, "!")
source(img, "Fuentes: SMA–SNIFA, fiscalizaciones a extracción de áridos en el río Cautín "
            "(Temuco); SEA, evaluaciones de proyectos de áridos; MMA (2017).", 1300)
save(img, "o6_amenazas.png")

# ---------------------------------------------------------------- 07 Soluciones
img = canvas()
scrim(img, top=400, strength=215)
header(img, "06", "CÓMO EVITAR EL IMPACTO", "Acciones que\nsí funcionan")
rows(img, [("Respeta la franja ribereña", "No intervengas orillas, barras ni vegetación nativa."),
           ("Llévate tu basura", "Nada al río: ni plásticos, ni escombros, ni aceites."),
           ("Denuncia y participa", "Extracciones o descargas irregulares: denuncia en la SMA."),
           ("Reforesta con nativas", "Canelo, maqui, temu y pitra protegen la ribera.")],
     GREEN, "✓")
source(img, "Denuncias ambientales: Superintendencia del Medio Ambiente (portal SNIFA / "
            "denuncia ciudadana). Gestión de cuenca: DGA (2021) Plan Estratégico de Gestión "
            "Hídrica, cuenca del río Imperial.", 1300)
save(img, "o7_soluciones.png")

# ---------------------------------------------------------------- 08 Cierre
img = canvas()
scrim(img, top=500, strength=225)
shadow_text(img, k(540, 900), "Cuidar el Cautín", SERIF(92), anchor="ms")
shadow_text(img, k(540, 1010), "es cuidar nuestra agua.", SERIF_I(80), fill=GOLD, anchor="ms")
d = ImageDraw.Draw(img)
d.line(k(440, 1070, 640, 1070), fill=GOLD, width=3 * K)
src = ("FUENTES\n"
       "MMA (2017) Cuenca del río Imperial · DGA (2021) Plan Estratégico de Gestión "
       "Hídrica cuenca río Imperial · SMA–SNIFA, fiscalizaciones de áridos río Cautín · "
       "SEA, evaluación ambiental · EcuRed y Wikipedia «Río Cautín»")
shadow_text(img, k(540, 1120), wrap(src, LIGHT(22), 860), LIGHT(22), fill=SOFT,
            anchor="ma", spacing=8, blur=6, align="center")
shadow_text(img, k(540, 1400), "#RíoCautín  #LaAraucanía  #CuidemosElAgua", SEMI(26),
            fill=GOLD, anchor="ma")
save(img, "o8_cierre.png")

# ---------------------------------------------------------------- Capa atardecer (luz cálida)
sun = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
px = sun.load()
import math
for y in range(1920):
    for x in range(0, 1080):
        # luz cálida desde la esquina superior derecha
        dx, dy = (x - 900) / 1080, (y - 150) / 1920
        dist = math.sqrt(dx * dx * 1.0 + dy * dy * 2.2)
        a = max(0.0, 1 - dist / 0.75) ** 2
        top = max(0.0, 1 - y / 1100) ** 1.6
        alpha = min(255, int(255 * (0.55 * a + 0.35 * top)))
        px[x, y] = (255, int(150 + 40 * a), int(70 + 30 * a), alpha)
sun.save(os.path.join(OUT, "sunset_light.png"))
print("overlays ok")
