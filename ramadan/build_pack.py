#!/usr/bin/env python3
"""NOVARYS - Pack Ramadan (FR + EN). Genere les PDF avec reportlab.
Usage: python3 build_pack.py  -> ramadan-pack-fr.pdf, ramadan-pack-en.pdf
Contenu 100 % original : recettes traditionnelles redigees ici, motifs zellige traces par code.
"""
import math
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Flowable, Table, TableStyle, KeepTogether)
from reportlab.lib.styles import ParagraphStyle

D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("S", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SB", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("F", D + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("FB", D + "DejaVuSerif-Bold.ttf"))

GREEN = colors.HexColor("#0f5b4a")
GOLD = colors.HexColor("#c8962e")
CREAM = colors.HexColor("#fbf5e6")
W, H = A4

# ---------------------------------------------------------------- contenu
T = {
 "fr": {
  "title": "Pack Ramadan", "sub": "Recettes · Coloriages Zellige · Planner 30 jours",
  "brand": "NOVARYS", "lang": "fr",
  "intro_h": "Bienvenue",
  "intro": ["Ce pack réunit trois outils pour un Ramadan serein : <b>8 recettes traditionnelles</b> pour la rupture du jeûne et le s'hoor, <b>6 pages à colorier</b> inspirées des motifs zellige, et un <b>planner de 30 jours</b> à remplir à la main.",
            "Les quantités sont données pour 4 à 6 personnes, à ajuster selon votre foyer. Les temps sont indicatifs. Les recettes sont des versions familiales classiques : adaptez épices et sel à votre goût.",
            "Imprimez en A4, ou remplissez sur tablette avec un stylet. Usage personnel."],
  "rec_h": "Recettes", "ing": "Ingrédients", "steps": "Préparation",
  "col_h": "Coloriages Zellige", "col_t": "Prenez un moment, un crayon, et un thé. Coloriez à votre rythme.",
  "plan_h": "Planner Ramadan — 30 jours",
  "plan_intro": "Mon intention pour ce Ramadan :",
  "day": "Jour", "iftar": "Menu de l'iftar", "suhoor": "Menu du s'hoor", "quran": "Lecture / pages",
  "deed": "Bonne action du jour", "water": "Eau (verres)", "grat": "Gratitude",
  "end_h": "Merci", "end": "Ramadan Moubarak. Que ces pages vous accompagnent durant ce mois.",
  "disc": "Document de loisir et d'organisation. Les recettes ne remplacent pas un avis médical (diabète, allergies, grossesse : demandez conseil).",
 },
 "en": {
  "title": "Ramadan Pack", "sub": "Recipes · Zellige Coloring Pages · 30-Day Planner",
  "brand": "NOVARYS", "lang": "en",
  "intro_h": "Welcome",
  "intro": ["This pack brings three tools for a calm Ramadan: <b>8 traditional recipes</b> for iftar and suhoor, <b>6 coloring pages</b> inspired by zellige tilework, and a <b>30-day planner</b> to fill in by hand.",
            "Quantities serve 4 to 6 people; adjust to your household. Times are approximate. These are classic family-style versions: adapt spices and salt to taste.",
            "Print on A4, or fill in on a tablet with a stylus. Personal use."],
  "rec_h": "Recipes", "ing": "Ingredients", "steps": "Method",
  "col_h": "Zellige Coloring Pages", "col_t": "Take a quiet moment, a pencil and a cup of tea. Color at your own pace.",
  "plan_h": "Ramadan Planner — 30 Days",
  "plan_intro": "My intention for this Ramadan:",
  "day": "Day", "iftar": "Iftar menu", "suhoor": "Suhoor menu", "quran": "Reading / pages",
  "deed": "Good deed of the day", "water": "Water (glasses)", "grat": "Gratitude",
  "end_h": "Thank you", "end": "Ramadan Mubarak. May these pages accompany you through the month.",
  "disc": "Leisure and organization document. Recipes are not medical advice (diabetes, allergies, pregnancy: ask your doctor).",
 },
}

R = {
 "fr": [
  ("Harira", "Soupe de rupture", "45 min",
   ["1 oignon, 2 tomates mûres (ou 400 g en boîte)", "100 g de lentilles, 100 g de pois chiches cuits", "200 g de bœuf ou agneau en petits dés (facultatif)", "1 branche de céleri, ½ bouquet de coriandre et persil", "1 c. à soupe de concentré de tomate", "2 c. à soupe de farine délayée dans 150 ml d'eau froide", "50 g de vermicelles fins", "gingembre, curcuma, poivre, cannelle, sel, jus de citron"],
   ["Faites revenir l'oignon haché avec la viande, les épices et un peu d'huile. Ajoutez tomates mixées, concentré, céleri, herbes hachées et 1,5 l d'eau.", "Portez à ébullition, ajoutez les lentilles, cuisez environ 25 min.", "Ajoutez les pois chiches, puis versez la farine délayée en remuant sans cesse. Laissez épaissir 5 min.", "Ajoutez les vermicelles, cuisez 3 min. Rectifiez le sel, servez avec citron et dattes."]),
  ("Dattes et lait", "Rupture traditionnelle", "5 min",
   ["7 à 9 dattes (Medjool ou autre)", "1 verre de lait ou de lben, froid ou tiède", "Facultatif : amandes entières, un peu de fleur d'oranger"],
   ["Rompez le jeûne avec les dattes et un verre de lait ou d'eau.", "Pour une version gourmande : dénoyautez les dattes et glissez une amande à l'intérieur."]),
  ("Msemen", "Crêpes feuilletées", "1 h 15 (dont repos)",
   ["500 g de farine, 100 g de semoule fine", "1 c. à café de sel, 1 c. à café de sucre", "environ 300 ml d'eau tiède", "huile et beurre fondu pour étaler et cuire"],
   ["Pétrissez farine, semoule, sel, sucre et eau 10 min jusqu'à une pâte souple. Formez des boules, huilez, laissez reposer 20 min.", "Sur plan huilé, étalez finement chaque boule, badigeonnez de beurre, pliez en carré.", "Aplatissez légèrement et cuisez à la poêle chaude 2 à 3 min par face, jusqu'à dorure.", "Servez au miel et beurre, ou avec du fromage."]),
  ("Tajine de poulet, olives et citron confit", "Plat principal", "1 h 15",
   ["1 poulet découpé (ou 6 cuisses)", "2 oignons, 3 gousses d'ail", "1 pincée de safran, 1 c. à café de gingembre, 1 c. à café de curcuma", "½ bouquet de coriandre et persil", "1 citron confit, 150 g d'olives", "4 c. à soupe d'huile d'olive, sel, poivre"],
   ["Mélangez oignons émincés, ail, épices, herbes et huile au fond du plat. Posez le poulet, ajoutez 200 ml d'eau.", "Couvrez et laissez mijoter à feu doux environ 50 min en retournant à mi-cuisson.", "Ajoutez olives et quartiers de citron confit rincé, cuisez 10 min. La sauce doit être courte et onctueuse."]),
  ("Briouates aux amandes", "Pâtisserie", "50 min",
   ["250 g d'amandes mondées, mixées finement", "100 g de sucre, 50 g de beurre fondu", "1 c. à soupe d'eau de fleur d'oranger, 1 c. à café de cannelle", "10 feuilles de brick ou de warka", "huile de friture, miel liquide"],
   ["Mélangez amandes, sucre, beurre, fleur d'oranger et cannelle en une pâte ferme.", "Coupez chaque feuille en bandes, déposez une cuillère de farce, pliez en triangle.", "Faites frire 1 à 2 min par face à feu moyen, jusqu'à dorure.", "Plongez aussitôt dans le miel tiède, égouttez."]),
  ("Chebakia", "Pâtisserie au miel", "1 h 30",
   ["500 g de farine, 1 c. à café de levure de boulanger", "1 œuf, 50 g de beurre fondu", "1 c. à café d'anis moulu, 1 c. à café de cannelle, 1 pincée de safran", "2 c. à soupe de graines de sésame grillées", "environ 150 ml d'eau tiède + eau de fleur d'oranger", "huile de friture, 300 g de miel, sésame pour décorer"],
   ["Pétrissez tous les ingrédients en une pâte souple, repos 30 min.", "Étalez finement, découpez des rectangles, entaillez-les et pliez en rosace.", "Faites frire jusqu'à dorure, puis plongez dans le miel chaud 1 min.", "Égouttez, saupoudrez de sésame, laissez sécher sur grille."]),
  ("Sellou", "Douceur de s'hoor", "40 min",
   ["500 g de farine grillée à sec au four ou à la poêle", "250 g d'amandes grillées et mixées", "100 g de graines de sésame grillées", "150 g de beurre fondu, 150 g de sucre glace", "1 c. à café d'anis moulu, 1 c. à café de cannelle"],
   ["Mélangez à sec farine tiédie, amandes, sésame, sucre glace et épices.", "Versez le beurre fondu progressivement en malaxant pour obtenir une texture sableuse qui se tient.", "Pressez en boules ou gardez en poudre. Se conserve plusieurs jours en boîte hermétique."]),
  ("Salade d'oranges à la cannelle", "Fraîcheur", "10 min",
   ["4 oranges", "1 c. à café de cannelle", "1 c. à soupe d'eau de fleur d'oranger", "1 c. à soupe de miel ou sucre (facultatif)"],
   ["Pelez les oranges à vif, coupez en rondelles fines.", "Arrosez de fleur d'oranger et de miel, saupoudrez de cannelle. Servez frais."]),
 ],
 "en": [
  ("Harira", "Breaking-the-fast soup", "45 min",
   ["1 onion, 2 ripe tomatoes (or 400 g canned)", "100 g lentils, 100 g cooked chickpeas", "200 g diced beef or lamb (optional)", "1 celery stalk, ½ bunch each cilantro and parsley", "1 tbsp tomato paste", "2 tbsp flour whisked into 150 ml cold water", "50 g fine vermicelli", "ginger, turmeric, pepper, cinnamon, salt, lemon juice"],
   ["Sauté chopped onion with the meat, spices and a little oil. Add blended tomatoes, paste, celery, chopped herbs and 1.5 L water.", "Bring to a boil, add the lentils, and cook about 25 min.", "Add chickpeas, then pour in the flour slurry while stirring constantly. Simmer 5 min until thickened.", "Add the vermicelli, cook 3 min. Adjust salt and serve with lemon and dates."]),
  ("Dates and Milk", "Traditional first bite", "5 min",
   ["7 to 9 dates (Medjool or other)", "1 glass milk or buttermilk, cold or warm", "Optional: whole almonds, a little orange blossom water"],
   ["Break the fast with dates and a glass of milk or water.", "For a treat: pit the dates and tuck an almond inside each."]),
  ("Msemen", "Layered flatbread", "1 h 15 (incl. resting)",
   ["500 g flour, 100 g fine semolina", "1 tsp salt, 1 tsp sugar", "about 300 ml warm water", "oil and melted butter for spreading and cooking"],
   ["Knead flour, semolina, salt, sugar and water 10 min to a soft dough. Shape into balls, oil them, rest 20 min.", "On an oiled surface, stretch each ball thin, brush with butter and fold into a square.", "Flatten slightly and cook in a hot pan 2 to 3 min per side until golden.", "Serve with honey and butter, or with cheese."]),
  ("Chicken Tagine with Olives and Preserved Lemon", "Main dish", "1 h 15",
   ["1 chicken cut into pieces (or 6 thighs)", "2 onions, 3 garlic cloves", "1 pinch saffron, 1 tsp ginger, 1 tsp turmeric", "½ bunch each cilantro and parsley", "1 preserved lemon, 150 g olives", "4 tbsp olive oil, salt, pepper"],
   ["Combine sliced onions, garlic, spices, herbs and oil in the pot. Add the chicken and 200 ml water.", "Cover and simmer gently about 50 min, turning halfway.", "Add olives and rinsed preserved-lemon wedges, cook 10 min. The sauce should be short and silky."]),
  ("Almond Briouats", "Pastry", "50 min",
   ["250 g blanched almonds, finely ground", "100 g sugar, 50 g melted butter", "1 tbsp orange blossom water, 1 tsp cinnamon", "10 sheets brick or warka pastry", "frying oil, liquid honey"],
   ["Mix almonds, sugar, butter, orange blossom and cinnamon into a firm paste.", "Cut each sheet into strips, place a spoonful of filling, fold into triangles.", "Fry 1 to 2 min per side on medium heat until golden.", "Dip at once in warm honey, drain."]),
  ("Chebakia", "Honey pastry", "1 h 30",
   ["500 g flour, 1 tsp baker's yeast", "1 egg, 50 g melted butter", "1 tsp ground anise, 1 tsp cinnamon, 1 pinch saffron", "2 tbsp toasted sesame seeds", "about 150 ml warm water + orange blossom water", "frying oil, 300 g honey, sesame to finish"],
   ["Knead everything into a soft dough, rest 30 min.", "Roll thin, cut rectangles, slit them and fold into rosettes.", "Fry until golden, then dip in hot honey for 1 min.", "Drain, sprinkle with sesame, dry on a rack."]),
  ("Sellou", "Suhoor sweet", "40 min",
   ["500 g flour, dry-toasted in the oven or a pan", "250 g toasted ground almonds", "100 g toasted sesame seeds", "150 g melted butter, 150 g powdered sugar", "1 tsp ground anise, 1 tsp cinnamon"],
   ["Mix lukewarm flour, almonds, sesame, sugar and spices.", "Add the melted butter gradually, working to a sandy texture that holds together.", "Press into balls or keep loose. Keeps several days in an airtight tin."]),
  ("Cinnamon Orange Salad", "Fresh finish", "10 min",
   ["4 oranges", "1 tsp cinnamon", "1 tbsp orange blossom water", "1 tbsp honey or sugar (optional)"],
   ["Peel the oranges to the flesh and slice into thin rounds.", "Drizzle with orange blossom water and honey, dust with cinnamon. Serve chilled."]),
 ],
}

# ---------------------------------------------------------------- styles
def st(name, **k):
    base = dict(fontName="S", fontSize=10.5, leading=15, textColor=colors.HexColor("#222222"))
    base.update(k)
    return ParagraphStyle(name, **base)

H1 = st("h1", fontName="FB", fontSize=24, leading=30, textColor=GREEN, spaceAfter=10)
H2 = st("h2", fontName="FB", fontSize=17, leading=22, textColor=GREEN, spaceAfter=2)
TAG = st("tag", fontSize=9, textColor=GOLD, spaceAfter=8)
H3 = st("h3", fontName="SB", fontSize=10.5, textColor=GREEN, spaceBefore=8, spaceAfter=3)
BODY = st("body", spaceAfter=6)
BUL = st("bul", leftIndent=12, bulletIndent=0, spaceAfter=2)
NUM = st("num", leftIndent=16, bulletIndent=0, spaceAfter=4)

# ---------------------------------------------------------------- motifs zellige
def star(c, cx, cy, r, n, inner=0.5, rot=0):
    pts = []
    for i in range(2 * n):
        a = rot + math.pi * i / n
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    p = c.beginPath()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.drawPath(p, stroke=1, fill=0)

def polygon(c, cx, cy, r, n, rot=0):
    p = c.beginPath()
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close()
    c.drawPath(p, stroke=1, fill=0)

def petals(c, cx, cy, r, n, w=0.45):
    for i in range(n):
        a = 2 * math.pi * i / n
        x0, y0 = cx + r * 0.18 * math.cos(a), cy + r * 0.18 * math.sin(a)
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        nx, ny = -math.sin(a), math.cos(a)
        k = r * w * 0.5
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        p = c.beginPath()
        p.moveTo(x0, y0)
        p.curveTo(mx + nx * k * 1.6, my + ny * k * 1.6, mx + nx * k * 1.6, my + ny * k * 1.6, x1, y1)
        p.curveTo(mx - nx * k * 1.6, my - ny * k * 1.6, mx - nx * k * 1.6, my - ny * k * 1.6, x0, y0)
        c.drawPath(p, stroke=1, fill=0)

def pat_rosette8(c, s):
    cx = cy = s / 2
    for r, n, ro in [(0.48, 8, 0), (0.40, 8, math.pi / 8), (0.30, 16, 0)]:
        star(c, cx, cy, s * r, n, 0.55, ro)
    petals(c, cx, cy, s * 0.22, 8)
    polygon(c, cx, cy, s * 0.07, 8)
    for i in range(8):
        a = 2 * math.pi * i / 8 + math.pi / 8
        polygon(c, cx + s * 0.42 * math.cos(a), cy + s * 0.42 * math.sin(a), s * 0.04, 4, a)

def pat_star12(c, s):
    cx = cy = s / 2
    star(c, cx, cy, s * 0.48, 12, 0.62)
    star(c, cx, cy, s * 0.36, 12, 0.62, math.pi / 12)
    star(c, cx, cy, s * 0.24, 6, 0.5)
    polygon(c, cx, cy, s * 0.46, 12)
    petals(c, cx, cy, s * 0.15, 6)
    c.circle(cx, cy, s * 0.04, stroke=1, fill=0)

def pat_grid(c, s):
    n = 3
    cell = s / n
    for i in range(n):
        for j in range(n):
            cx, cy = cell * (i + 0.5), cell * (j + 0.5)
            star(c, cx, cy, cell * 0.46, 8, 0.45)
            polygon(c, cx, cy, cell * 0.12, 8, math.pi / 8)
            polygon(c, cell * i, cell * j, cell * 0.14, 4, math.pi / 4)
    c.rect(0, 0, s, s, stroke=1, fill=0)

def pat_hex(c, s):
    r = s * 0.115
    dx, dy = r * math.sqrt(3), r * 1.5
    row = 0
    y = r
    while y < s - r * 0.2:
        x = r * 0.87 + (dx / 2 if row % 2 else 0)
        while x < s - r * 0.5:
            polygon(c, x, y, r * 0.98, 6, math.pi / 6)
            star(c, x, y, r * 0.7, 6, 0.55, math.pi / 6)
            x += dx
        y += dy
        row += 1

def pat_rings(c, s):
    cx = cy = s / 2
    for r in (0.48, 0.40, 0.32):
        c.circle(cx, cy, s * r, stroke=1, fill=0)
    for i in range(12):
        a = 2 * math.pi * i / 12
        c.circle(cx + s * 0.40 * math.cos(a), cy + s * 0.40 * math.sin(a), s * 0.08, stroke=1, fill=0)
    star(c, cx, cy, s * 0.30, 10, 0.55)
    petals(c, cx, cy, s * 0.17, 10)
    c.circle(cx, cy, s * 0.03, stroke=1, fill=0)

def pat_nested(c, s):
    cx = cy = s / 2
    for k, r in enumerate([0.48, 0.40, 0.32, 0.24, 0.16, 0.08]):
        polygon(c, cx, cy, s * r * 1.05, 4, math.pi / 4 if k % 2 == 0 else 0)
        star(c, cx, cy, s * r, 8, 0.7, math.pi / 8 * (k % 2))
    petals(c, cx, cy, s * 0.07, 8)

PATTERNS = [pat_rosette8, pat_star12, pat_grid, pat_hex, pat_rings, pat_nested]

class Motif(Flowable):
    def __init__(self, fn, size):
        super().__init__()
        self.fn, self.size = fn, size
        self.width = self.height = size
    def draw(self):
        c = self.canv
        c.setLineWidth(1.6)
        c.setStrokeColor(colors.black)
        c.setLineJoin(1)
        self.fn(c, self.size)

class Lines(Flowable):
    """lignes d'ecriture"""
    def __init__(self, n, w, gap=7 * mm):
        super().__init__()
        self.n, self.w, self.gap = n, w, gap
        self.width, self.height = w, n * gap
    def draw(self):
        c = self.canv
        c.setStrokeColor(colors.HexColor("#bbbbbb"))
        c.setLineWidth(0.6)
        for i in range(self.n):
            y = self.height - (i + 1) * self.gap + 2 * mm
            c.line(0, y, self.w, y)

# ---------------------------------------------------------------- pages
def page_bg(c, doc):
    c.saveState()
    if doc.page > 1:
        c.setFillColor(GOLD)
        c.rect(15 * mm, H - 12 * mm, W - 30 * mm, 0.8, stroke=0, fill=1)
        c.setFont("S", 8)
        c.setFillColor(colors.HexColor("#777777"))
        c.drawString(15 * mm, 8 * mm, doc._brand)
        c.drawRightString(W - 15 * mm, 8 * mm, str(doc.page))
    c.restoreState()

def cover(c, doc):
    c.saveState()
    c.setFillColor(GREEN)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(12 * mm, 12 * mm, W - 24 * mm, H - 24 * mm, stroke=1, fill=0)
    c.rect(16 * mm, 16 * mm, W - 32 * mm, H - 32 * mm, stroke=1, fill=0)
    c.translate(W / 2 - 60 * mm, H / 2 - 85 * mm)
    c.setLineWidth(1.4)
    pat_rosette8(c, 120 * mm)
    c.restoreState()
    t = doc._t
    c.saveState()
    c.setFillColor(colors.white); c.setFont("FB", 40)
    c.drawCentredString(W / 2, H - 48 * mm, t["title"])
    c.setFillColor(GOLD); c.setFont("S", 13)
    c.drawCentredString(W / 2, H - 60 * mm, t["sub"])
    c.setFillColor(colors.white); c.setFont("SB", 15)
    c.drawCentredString(W / 2, 30 * mm, t["brand"])
    c.restoreState()

def build(lang):
    t = T[lang]
    out = f"ramadan-pack-{lang}.pdf"
    doc = BaseDocTemplate(out, pagesize=A4, title=t["title"] + " — NOVARYS", author="NOVARYS",
                          leftMargin=18 * mm, rightMargin=18 * mm, topMargin=20 * mm, bottomMargin=16 * mm)
    doc._t = t
    doc._brand = f"NOVARYS · {t['title']}"
    fr = Frame(18 * mm, 16 * mm, W - 36 * mm, H - 36 * mm, id="f")
    cv = Frame(0, 0, 1, 1, id="cv")
    doc.addPageTemplates([PageTemplate(id="cover", frames=[cv], onPage=cover, autoNextPageTemplate="main"),
                          PageTemplate(id="main", frames=[fr], onPage=page_bg)])
    S = []
    # Couverture : texte dessine en onPage -> ici page vide + on dessine le texte via flowable
    class CoverText(Flowable):
        def __init__(self): super().__init__(); self.width = self.height = 1
        def draw(self):
            c = self.canv
            c.setFillColor(colors.white)
            c.setFont("FB", 40)
            c.drawCentredString(W / 2, H - 48 * mm, t["title"])
            c.setFillColor(GOLD)
            c.setFont("S", 13)
            c.drawCentredString(W / 2, H - 60 * mm, t["sub"])
            c.setFillColor(colors.white)
            c.setFont("SB", 15)
            c.drawCentredString(W / 2, 30 * mm, t["brand"])
    S += [Spacer(1, 1), PageBreak()]
    S += [Paragraph(t["intro_h"], H1)]
    S += [Paragraph(p, BODY) for p in t["intro"]]
    S += [Spacer(1, 6 * mm)]
    toc = [(t["rec_h"], f"8"), (t["col_h"], "6"), (t["plan_h"], "30")]
    tb = Table([[Paragraph(a, st("tc", fontName="SB")), Paragraph(b, st("tcb", alignment=2))] for a, b in toc],
               colWidths=[120 * mm, 40 * mm])
    tb.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.5, GOLD), ("TOPPADDING", (0, 0), (-1, -1), 6)]))
    S += [tb, Spacer(1, 8 * mm), Paragraph(t["disc"], st("d", fontSize=8.5, textColor=colors.HexColor("#666666"))), PageBreak()]
    # recettes
    S += [Paragraph(t["rec_h"], H1)]
    for i, (name, tag, tm, ing, steps) in enumerate(R[lang]):
        blk = [Paragraph(name, H2), Paragraph(f"{tag} · {tm}", TAG), Paragraph(t["ing"], H3)]
        blk += [Paragraph(x, BUL, bulletText="•") for x in ing]
        blk += [Paragraph(t["steps"], H3)]
        blk += [Paragraph(x, NUM, bulletText=f"{k+1}.") for k, x in enumerate(steps)]
        blk += [Spacer(1, 8 * mm)]
        S += [KeepTogether(blk)]
        if i % 2 == 1 and i < len(R[lang]) - 1:
            S += [PageBreak()]
    S += [PageBreak()]
    # coloriages
    for i, fn in enumerate(PATTERNS):
        S += [Paragraph(f"{t['col_h']} — {i+1}/6", H2), Paragraph(t["col_t"], TAG), Spacer(1, 4 * mm),
              Motif(fn, W - 40 * mm), PageBreak()]
    # planner
    S += [Paragraph(t["plan_h"], H1), Paragraph(t["plan_intro"], BODY), Lines(4, W - 36 * mm), Spacer(1, 6 * mm),
          Paragraph("☐ " * 3 + "  " + t["quran"], BODY), PageBreak()]
    def day(d):
        rows = [[Paragraph(f"<b>{t['day']} {d}</b>", st("dd", fontName="SB", fontSize=12, textColor=colors.white)), ""],
                [Paragraph(t["iftar"], st("l", fontSize=9)), ""],
                [Paragraph(t["suhoor"], st("l2", fontSize=9)), ""],
                [Paragraph(t["quran"], st("l3", fontSize=9)), ""],
                [Paragraph(t["deed"], st("l4", fontSize=9)), ""],
                [Paragraph(t["water"], st("l5", fontSize=9)), "☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐"],
                [Paragraph(t["grat"], st("l6", fontSize=9)), ""]]
        tb = Table(rows, colWidths=[42 * mm, W - 36 * mm - 42 * mm], rowHeights=[9 * mm] + [13 * mm] * 6)
        tb.setStyle(TableStyle([("SPAN", (0, 0), (1, 0)), ("BACKGROUND", (0, 0), (-1, 0), GREEN),
                                ("GRID", (0, 1), (-1, -1), 0.5, colors.HexColor("#c9c0a8")),
                                ("BACKGROUND", (0, 1), (0, -1), CREAM), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                ("FONTNAME", (1, 5), (1, 5), "S"), ("FONTSIZE", (1, 5), (1, 5), 12)]))
        return tb
    for d in range(1, 31, 2):
        S += [day(d), Spacer(1, 10 * mm), day(d + 1), PageBreak()]
    S += [Paragraph(t["end_h"], H1), Paragraph(t["end"], BODY), Spacer(1, 6 * mm),
          Paragraph(t["disc"], st("d2", fontSize=8.5, textColor=colors.HexColor("#666666")))]
    doc.build(S)
    return out

if __name__ == "__main__":
    for l in ("fr", "en"):
        print(build(l))
