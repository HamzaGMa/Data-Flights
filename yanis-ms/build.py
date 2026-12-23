"""Génère le cahier d'exercices MS de Yanis (HTML puis PDF via Playwright)."""
import math, random, subprocess, pathlib

random.seed(7)
OUT = pathlib.Path(__file__).parent
C = {"rouge": "#e63946", "bleu": "#3a86ff", "jaune": "#ffbe0b", "vert": "#2a9d55",
     "orange": "#fb8500", "violet": "#8e44ad", "rose": "#ff8fab", "marron": "#8d5524"}
INK = "#2b2d42"


# ---------- dessins SVG ----------
def shape(kind, x, y, s, fill="none", stroke=INK, sw=3):
    a = f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"'
    if kind == "rond":
        return f'<circle cx="{x}" cy="{y}" r="{s/2}" {a}/>'
    if kind == "carre":
        return f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" rx="3" {a}/>'
    if kind == "triangle":
        h = s * 0.9
        return f'<polygon points="{x},{y-h/2} {x+s/2},{y+h/2} {x-s/2},{y+h/2}" {a}/>'
    if kind == "rectangle":
        return f'<rect x="{x-s*0.7}" y="{y-s*0.35}" width="{s*1.4}" height="{s*0.7}" rx="3" {a}/>'
    if kind == "etoile":
        pts = []
        for i in range(10):
            r = s / 2 if i % 2 == 0 else s / 4.6
            ang = -math.pi / 2 + i * math.pi / 5
            pts.append(f"{x+r*math.cos(ang):.1f},{y+r*math.sin(ang):.1f}")
        return f'<polygon points="{" ".join(pts)}" {a}/>'
    if kind == "coeur":
        k = s / 100
        return (f'<path transform="translate({x-50*k},{y-45*k}) scale({k})" '
                f'd="M50 90 C10 60 0 35 20 18 C35 5 50 15 50 28 C50 15 65 5 80 18 C100 35 90 60 50 90Z" {a}/>')
    raise ValueError(kind)


def apple(x, y, s=40, fill=C["rouge"]):
    return (f'<g><circle cx="{x}" cy="{y}" r="{s/2}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{x} {y-s/2} q2 -10 8 -12" stroke="{C["marron"]}" stroke-width="3" fill="none"/>'
            f'<ellipse cx="{x+9}" cy="{y-s/2-6}" rx="7" ry="3.5" fill="{C["vert"]}" transform="rotate(-25 {x+9} {y-s/2-6})"/></g>')


def ball(x, y, s=34, fill=C["bleu"]):
    return (f'<g><circle cx="{x}" cy="{y}" r="{s/2}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{x-s/2} {y} q{s/2} {-s/3} {s} 0" stroke="#fff" stroke-width="3" fill="none"/></g>')


def fish(x, y, s=40, fill=C["orange"]):
    return (f'<g><ellipse cx="{x}" cy="{y}" rx="{s/2}" ry="{s/3}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<polygon points="{x+s/2-2},{y} {x+s/2+14},{y-11} {x+s/2+14},{y+11}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<circle cx="{x-s/4}" cy="{y-3}" r="3" fill="{INK}"/></g>')


def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def box(x, y, s=46):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="10" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 5"/>'


def dotted_digit(ch, x, y, size=110, solid=False):
    if solid:
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Andika" fill="{INK}" text-anchor="middle">{ch}</text>'
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-family="Andika" fill="none" stroke="#9aa0b4" '
            f'stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" text-anchor="middle">{ch}</text>')


# ---------- pages ----------
pages = []


def page(title, consigne, body, domaine, icon):
    pages.append(f'''<section class="pg"><header><span class="dom">{icon} {domaine}</span><span class="nm">Prénom : <b>Yanis</b> &nbsp; Date : ............</span></header>
<h1>{title}</h1><p class="cons">🗣️ {consigne}</p><div class="body">{body}</div>
<footer><span>Réussi seul</span><i class="sm">😀</i><span>Avec aide</span><i class="sm">🙂</i><span>À revoir</span><i class="sm">😐</i></footer></section>''')


# 1. Formes : colorier selon la forme
items = []
kinds = ["rond", "carre", "triangle", "rectangle"] * 4
random.shuffle(kinds)
for i, k in enumerate(kinds):
    col, row = i % 4, i // 4
    x = 95 + col * 170 + random.randint(-15, 15)
    y = 80 + row * 125 + random.randint(-10, 10)
    items.append(shape(k, x, y, 74 if k != "rectangle" else 70))
legend = "".join(
    shape(k, 60 + i * 170, 40, 44, fill=C[c]) + f'<text x="{92+i*170}" y="48" font-size="22" font-family="Fredoka" fill="{INK}">{lbl}</text>'
    for i, (k, c, lbl) in enumerate([("rond", "rouge", "rouge"), ("carre", "bleu", "bleu"), ("triangle", "jaune", "jaune"), ("rectangle", "vert", "vert")]))
page("Les formes : je colorie", "Colorie les ronds en rouge, les carrés en bleu, les triangles en jaune et les rectangles en vert.",
     svg(700, 80, legend) + svg(700, 560, "".join(items)), "Explorer les formes", "🔷")

# 2. Formes : relier à la forme identique (taille / orientation différentes)
L = ["triangle", "rond", "etoile", "carre", "coeur"]
R = L[:]
random.shuffle(R)
b = ""
for i, k in enumerate(L):
    y = 70 + i * 120
    b += shape(k, 110, y, 80, fill=C[["rouge", "bleu", "jaune", "vert", "rose"][i]]) + f'<circle cx="190" cy="{y}" r="8" fill="{INK}"/>'
for i, k in enumerate(R):
    y = 70 + i * 120
    b += shape(k, 590, y, 56) + f'<circle cx="490" cy="{y}" r="8" fill="{INK}"/>'
page("Les formes : je relie", "Relie chaque forme coloriée à la même forme, même si elle est plus petite.",
     svg(700, 620, b), "Explorer les formes", "🔷")

# 3. Combinaison de couleurs (mélanges)
mix = [("rouge", "jaune", "orange"), ("bleu", "jaune", "vert"), ("rouge", "bleu", "violet"), ("rouge", "blanc", "rose")]
b = ""
for i, (a1, a2, r) in enumerate(mix):
    y = 75 + i * 140
    f2 = "#ffffff" if a2 == "blanc" else C[a2]
    b += (f'<circle cx="90" cy="{y}" r="48" fill="{C[a1]}" stroke="{INK}" stroke-width="3"/>'
          f'<text x="190" y="{y+18}" font-size="56" font-family="Fredoka" text-anchor="middle" fill="{INK}">+</text>'
          f'<circle cx="290" cy="{y}" r="48" fill="{f2}" stroke="{INK}" stroke-width="3"/>'
          f'<text x="390" y="{y+18}" font-size="56" font-family="Fredoka" text-anchor="middle" fill="{INK}">=</text>'
          f'<circle cx="500" cy="{y}" r="48" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'
          f'<text x="600" y="{y+8}" font-size="20" font-family="Fredoka" fill="#9aa0b4">{r} ?</text>')
page("Je mélange les couleurs", "Avec la peinture, mélange les deux couleurs, puis colorie le dernier rond avec la couleur obtenue. Dis son nom.",
     svg(700, 600, b), "Agir et s'exprimer avec les activités artistiques", "🎨")

# 4. Colorie selon le code (poisson fait de formes)
code = {1: "rouge", 2: "bleu", 3: "jaune", 4: "vert"}
b = (f'<ellipse cx="330" cy="300" rx="210" ry="140" fill="none" stroke="{INK}" stroke-width="4"/>'
     f'<polygon points="530,300 660,190 660,410" fill="none" stroke="{INK}" stroke-width="4"/>'
     f'<circle cx="220" cy="260" r="26" fill="none" stroke="{INK}" stroke-width="4"/>'
     f'<polygon points="300,165 360,90 410,170" fill="none" stroke="{INK}" stroke-width="4"/>'
     f'<polygon points="300,435 360,510 410,430" fill="none" stroke="{INK}" stroke-width="4"/>')
for (x, y, n) in [(400, 300, 1), (600, 300, 2), (220, 265, 3), (358, 150, 4), (358, 465, 4)]:
    b += f'<text x="{x}" y="{y+12}" font-size="36" font-family="Fredoka" font-weight="600" text-anchor="middle" fill="{INK}">{n}</text>'
leg = "".join(f'<rect x="{20+i*170}" y="14" width="40" height="40" rx="8" fill="{C[c]}" stroke="{INK}" stroke-width="2"/>'
              f'<text x="{70+i*170}" y="44" font-size="24" font-family="Fredoka" fill="{INK}">{n} = {c}</text>' for i, (n, c) in enumerate(code.items()))
page("Je colorie selon le code", "Regarde le chiffre dans chaque partie et colorie avec la bonne couleur.",
     svg(700, 70, leg) + svg(700, 560, b), "Nombres et couleurs", "🔢")

# 5. Colliers de perles (algorithmes)
rows = [["rouge", "bleu"], ["jaune", "jaune", "vert"], ["rouge", "jaune", "bleu"], ["violet", "orange"], ["bleu", "bleu", "rose", "rose"]]
b = ""
for r, pat in enumerate(rows):
    y = 70 + r * 118
    b += f'<path d="M20 {y} Q350 {y+28} 680 {y}" stroke="{C["marron"]}" stroke-width="3" fill="none"/>'
    for i in range(11):
        x = 45 + i * 61
        yy = y + 28 * (1 - ((x - 350) / 330) ** 2) * 0.95
        shown = i < len(pat) * 2
        fill = C[pat[i % len(pat)]] if shown else "#fff"
        b += f'<circle cx="{x}" cy="{yy:.1f}" r="24" fill="{fill}" stroke="{INK}" stroke-width="2.5" {"" if shown else "stroke-dasharray=\"5 5\""}/>'
page("Les colliers de perles", "Regarde comment les perles se suivent. Continue chaque collier en coloriant les perles vides.",
     svg(700, 610, b), "Algorithmes : suites organisées", "📿")

# 6. Collier de formes et de couleurs
rows = [[("rond", "rouge"), ("carre", "bleu")], [("triangle", "jaune"), ("triangle", "jaune"), ("rond", "vert")],
        [("etoile", "orange"), ("coeur", "rose"), ("carre", "bleu")]]
b = ""
for r, pat in enumerate(rows):
    y = 90 + r * 190
    b += f'<line x1="15" y1="{y}" x2="685" y2="{y}" stroke="{C["marron"]}" stroke-width="3"/>'
    for i in range(9):
        x = 50 + i * 75
        if i < len(pat) * 2:
            k, c = pat[i % len(pat)]
            b += shape(k, x, y, 50, fill=C[c])
        else:
            b += f'<rect x="{x-28}" y="{y-28}" width="56" height="56" rx="10" fill="#fff" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>'
page("Le collier de formes", "Continue le collier : dessine la bonne forme avec la bonne couleur dans chaque case vide.",
     svg(700, 580, b), "Algorithmes : suites organisées", "📿")

# 7. Compter et entourer
b = ""
draws = [apple, ball, fish, apple, ball, fish]
for i, n in enumerate([3, 5, 2, 6, 4, 1]):
    col, row = i % 2, i // 2
    ox, oy = 20 + col * 345, 20 + row * 200
    b += f'<rect x="{ox}" y="{oy}" width="325" height="185" rx="18" fill="#fffaf0" stroke="#f1d9a7" stroke-width="2"/>'
    for j in range(n):
        b += draws[i](ox + 45 + (j % 3) * 70, oy + 50 + (j // 3) * 60, 40)
    for d in range(1, 7):
        b += f'<text x="{ox+30+(d-1)*52}" y="{oy+170}" font-size="30" font-family="Andika" text-anchor="middle" fill="{INK}">{d}</text>'
page("Je compte et j'entoure", "Compte les objets de chaque cadre en les touchant du doigt, puis entoure le bon chiffre.",
     svg(700, 620, b), "Construire les premiers outils pour structurer sa pensée", "🔢")

# 8. Écrire les chiffres
b = ""
for r, d in enumerate("12345"):
    y = 105 + r * 118
    b += dotted_digit(d, 60, y, 100, solid=True) + f'<line x1="10" y1="{y+6}" x2="690" y2="{y+6}" stroke="#d7dbe8" stroke-width="2"/>'
    for i in range(1, 6):
        b += dotted_digit(d, 60 + i * 118, y, 100)
page("J'écris les chiffres", "Repasse sur les pointillés en partant du haut, sans lever le crayon. Dis le nom du chiffre à voix haute.",
     svg(700, 620, b), "Graphisme et écriture des nombres", "✏️")

# 9. Ajouter
b = ""
probs = [(2, 1), (1, 3), (3, 2), (2, 2)]
for i, (a1, a2) in enumerate(probs):
    y = 30 + i * 150
    b += f'<rect x="10" y="{y}" width="680" height="135" rx="18" fill="#f2f7ff" stroke="#cfe0ff" stroke-width="2"/>'
    for j in range(a1):
        b += ball(55 + j * 50, y + 68, 38, C["bleu"])
    b += f'<text x="{60+a1*50+18}" y="{y+86}" font-size="50" font-family="Fredoka" fill="{INK}">+</text>'
    for j in range(a2):
        b += ball(60 + a1 * 50 + 85 + j * 50, y + 68, 38, C["jaune"])
    b += f'<text x="470" y="{y+86}" font-size="50" font-family="Fredoka" fill="{INK}">=</text>' + box(540, y + 40, 56)
page("J'ajoute", "Compte les ballons bleus, ajoute les ballons jaunes. Combien en tout ? Écris ou dessine le nombre dans la case.",
     svg(700, 620, b), "Composer et décomposer les nombres", "➕")

# 10. Enlever / annuler
b = ""
probs = [(4, 1), (5, 2), (3, 3), (6, 2)]
for i, (n, out) in enumerate(probs):
    y = 30 + i * 150
    b += f'<rect x="10" y="{y}" width="680" height="135" rx="18" fill="#fff4f4" stroke="#ffd2d2" stroke-width="2"/>'
    for j in range(n):
        b += apple(50 + j * 62, y + 72, 44)
    b += (f'<text x="440" y="{y+60}" font-size="22" font-family="Fredoka" fill="{INK}">J\'en mange</text>'
          f'<text x="470" y="{y+100}" font-size="44" font-family="Fredoka" font-weight="600" fill="{C["rouge"]}">{out}</text>'
          f'<text x="560" y="{y+60}" font-size="22" font-family="Fredoka" fill="{INK}">Il reste</text>' + box(575, y + 70, 50))
page("J'enlève", "Barre les pommes que l'on mange. Compte celles qui restent et écris le nombre dans la case.",
     svg(700, 620, b), "Composer et décomposer les nombres", "➖")

# 11. Histoire : texte à lire
story = """<div class="story"><h2>Nino, le petit nuage</h2>
<p>Il était une fois un petit nuage tout blanc qui s'appelait <b>Nino</b>. Nino voulait voir des couleurs.</p>
<p>Il passa au-dessus d'un champ de <b style="color:#e6a700">fleurs jaunes</b>. « Comme c'est joli ! » dit Nino.</p>
<p>Puis il vola au-dessus de la <b style="color:#3a86ff">mer bleue</b>. Un poisson orange lui fit coucou.</p>
<p>Le soleil arriva. Il chauffa Nino si fort qu'une petite pluie tomba. Plic, ploc, plic !</p>
<p>Alors, dans le ciel, apparut un grand <b>arc-en-ciel</b> : rouge, orange, jaune, vert, bleu, violet.</p>
<p>« Merci soleil ! » dit Nino. « Maintenant, moi aussi, je suis plein de couleurs. »</p></div>
<div class="qs"><h3>Questions à poser après la lecture</h3><ol>
<li>Comment s'appelle le petit nuage ?</li><li>Que voulait voir Nino ?</li>
<li>Au-dessus de quoi passe-t-il en premier ? Et ensuite ?</li><li>Qui fait coucou à Nino ?</li>
<li>Que se passe-t-il quand le soleil chauffe Nino ?</li><li>Quelles couleurs vois-tu dans l'arc-en-ciel ?</li>
<li>Raconte l'histoire avec tes mots, en t'aidant des images de la page suivante.</li></ol></div>"""
page("L'histoire : j'écoute", "L'adulte lit l'histoire deux fois, lentement, en montrant les gestes. Puis pose les questions.",
     story, "Mobiliser le langage : comprendre un récit", "📖")

# 12. Histoire : remettre dans l'ordre
def cloud(x, y, s=1, fill="#fff"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{fill}" stroke="{INK}" stroke-width="3">'
            f'<path d="M-60 20 a30 30 0 0 1 10 -45 a38 38 0 0 1 70 -5 a28 28 0 0 1 40 30 a22 22 0 0 1 -10 20 z"/>'
            f'<circle cx="-15" cy="0" r="4" fill="{INK}"/><circle cx="15" cy="0" r="4" fill="{INK}"/>'
            f'<path d="M-10 10 q10 8 20 0" fill="none"/></g>')
scenes = []
s1 = cloud(160, 90) + "".join(f'<circle cx="{40+i*45}" cy="230" r="12" fill="{C["jaune"]}" stroke="{INK}" stroke-width="2"/><line x1="{40+i*45}" y1="242" x2="{40+i*45}" y2="270" stroke="{C["vert"]}" stroke-width="4"/>' for i in range(5))
s2 = cloud(160, 80) + f'<rect x="0" y="190" width="320" height="90" fill="{C["bleu"]}" opacity=".8"/>' + fish(170, 230, 50)
s3 = cloud(150, 90) + f'<circle cx="275" cy="55" r="34" fill="{C["jaune"]}" stroke="{INK}" stroke-width="3"/>' + "".join(f'<line x1="{100+i*25}" y1="{140+(i%2)*15}" x2="{94+i*25}" y2="{165+(i%2)*15}" stroke="{C["bleu"]}" stroke-width="4" stroke-linecap="round"/>' for i in range(6))
rain = ["rouge", "orange", "jaune", "vert", "bleu", "violet"]
s4 = "".join(f'<path d="M30 270 A{130-i*13} {130-i*13} 0 0 1 {290} 270" transform="translate({i*13*0},0)" fill="none" stroke="{C[c]}" stroke-width="12"/>' for i, c in enumerate(rain[:1]))
s4 = "".join(f'<path d="M{30+i*12} 270 A{130-i*12} {130-i*12} 0 0 1 {290-i*12} 270" fill="none" stroke="{C[c]}" stroke-width="12"/>' for i, c in enumerate(rain)) + cloud(160, 70, .9)
order = [s3, s1, s4, s2]
b = ""
for i, sc in enumerate(order):
    col, row = i % 2, i // 2
    ox, oy = 15 + col * 345, 15 + row * 320
    b += (f'<g transform="translate({ox},{oy})"><rect width="325" height="300" rx="18" fill="#f7fbff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="10 6"/>'
          f'<g transform="translate(2,0)">{sc}</g>{box(262,236,50)}<text x="20" y="30" font-size="22">✂️</text></g>')
page("L'histoire : je remets dans l'ordre", "Découpe les 4 images, colle-les dans l'ordre de l'histoire et écris 1, 2, 3, 4 dans les cases. Raconte !",
     svg(700, 650, b), "Mobiliser le langage : comprendre un récit", "📖")


# ---------- NOUVELLES PAGES ----------
def star(x, y, s=34, fill=C["jaune"]):
    return shape("etoile", x, y, s, fill=fill, sw=2.5)


def frame(x, y, w, h, fill="#fafbff", stroke="#cfd6ea"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>'


# 13. Groupes de 3 : points
b = ""
counts = [3, 1, 5, 2, 4, 3, 6, 2]
for i, n in enumerate(counts):
    col, row = i % 2, i // 2
    x, y = 15 + col * 345, 10 + row * 152
    b += frame(x, y, 330, 140)
    pts = [(60, 45), (140, 95), (220, 40), (270, 100), (100, 100), (180, 60)]
    random.shuffle(pts)
    for (px, py) in pts[:n]:
        b += f'<circle cx="{x+px}" cy="{y+py}" r="17" fill="{C["rouge"] if row % 2 == 0 else C["bleu"]}" stroke="{INK}" stroke-width="2"/>'
page("Je fais des groupes de 3 (points)", "Dans chaque cadre, il doit y avoir 3 points. S'il en manque, dessine-les. S'il y en a trop, barre ceux qui sont en trop.",
     svg(700, 620, b), "Construire les premiers outils pour structurer sa pensée", "🔢")

# 14. Groupes de 3 : images
b = ""
objs = [(apple, 2), (ball, 4), (fish, 3), (star, 1), (apple, 5), (fish, 2), (ball, 3), (star, 6)]
for i, (f, n) in enumerate(objs):
    col, row = i % 2, i // 2
    x, y = 15 + col * 345, 10 + row * 152
    b += frame(x, y, 330, 140, "#fffaf0", "#ffe0a8")
    for j in range(n):
        cx = x + 45 + (j % 3) * 90 + (25 if j >= 3 else 0)
        cy = y + 45 + (j // 3) * 55
        b += f(cx, cy, 38) if f is not fish else fish(cx - 10, cy, 34)
page("Je fais des groupes de 3 (images)", "Compte les objets de chaque cadre. Il en faut 3 : dessine ceux qui manquent ou barre ceux qui sont en trop. Dis « 1, 2, 3 » en touchant chaque objet.",
     svg(700, 620, b), "Construire les premiers outils pour structurer sa pensée", "🔢")

# 15. Collier : entourer des groupes de 3 perles
b = ""
lines = [9, 6, 7, 12]
for r, n in enumerate(lines):
    y = 80 + r * 150
    b += f'<path d="M20 {y} Q350 {y+35} 680 {y}" stroke="{INK}" stroke-width="2.5" fill="none"/>'
    cols = [C["rouge"], C["jaune"], C["bleu"], C["vert"]]
    for j in range(n):
        x = 50 + j * (600 / max(n - 1, 1))
        yy = y + 35 * (1 - ((x - 350) / 330) ** 2) * 0.5
        b += f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="19" fill="{cols[r]}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<text x="20" y="{y-30}" font-size="20" font-family="Fredoka" fill="{INK}">Collier {r+1} : combien de groupes de 3 ?</text>' + box(600, y - 62, 40)
page("Les colliers : je fais des paquets de 3", "Entoure les perles par paquets de 3. Combien de paquets ? Écris le nombre dans la case. Reste-t-il des perles seules ?",
     svg(700, 620, b), "Composer et décomposer les nombres", "📿")

# 16. Je trouve les chiffres
b = ""
random.seed(11)
grid = [random.choice("12345") for _ in range(48)]
for i, d in enumerate(grid):
    col, row = i % 8, i // 8
    b += f'<text x="{55+col*85}" y="{80+row*88}" font-size="58" font-family="Andika" fill="{INK}" text-anchor="middle">{d}</text>'
leg = "".join(f'<rect x="{30+i*130}" y="560" width="34" height="34" rx="8" fill="{c}" stroke="{INK}" stroke-width="2"/><text x="{74+i*130}" y="588" font-size="28" font-family="Andika" fill="{INK}">{d}</text>'
              for i, (d, c) in enumerate(zip("12345", [C["rouge"], C["bleu"], C["jaune"], C["vert"], C["orange"]])))
page("Je trouve les chiffres", "Entoure chaque chiffre avec sa couleur : 1 en rouge, 2 en bleu, 3 en jaune, 4 en vert, 5 en orange. Combien de 3 as-tu trouvés ?",
     svg(700, 610, b + leg), "Reconnaître les chiffres", "🔎")

# 17. Combien ? je relie au chiffre
b = ""
qty = [4, 2, 5, 1, 3]
order = [3, 1, 5, 2, 4]
for i, n in enumerate(qty):
    y = 60 + i * 115
    for j in range(n):
        b += f'<circle cx="{50+j*45}" cy="{y}" r="16" fill="{C["violet"]}" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="300" cy="{y}" r="7" fill="{INK}"/>'
    b += f'<circle cx="470" cy="{y}" r="7" fill="{INK}"/><text x="580" y="{y+22}" font-size="64" font-family="Andika" fill="{INK}" text-anchor="middle">{order[i]}</text>'
page("Combien ? Je relie", "Compte les points de chaque ligne et relie-les au bon chiffre avec ton crayon.",
     svg(700, 600, b), "Associer quantité et chiffre", "🔗")

# 18. Combinaisons de 2 couleurs puis 3 couleurs (modèle)
def tower(x, y, cols, s=58, empty=False):
    out = ""
    for k, c in enumerate(cols):
        out += f'<rect x="{x}" y="{y+k*s}" width="{s}" height="{s}" rx="8" fill="{"#fff" if empty else C[c]}" stroke="{INK}" stroke-width="2.5"/>'
    return out

import itertools
b = f'<text x="20" y="34" font-size="22" font-family="Fredoka" fill="{INK}">Avec 2 couleurs : 2 façons</text>'
for i, p in enumerate(itertools.permutations(["rouge", "bleu"])):
    b += tower(40 + i * 110, 55, p)
b += f'<text x="20" y="225" font-size="22" font-family="Fredoka" fill="{INK}">Avec 3 couleurs : 6 façons</text>'
names = {"rouge": "R", "vert": "V", "jaune": "J"}
for i, p in enumerate(itertools.permutations(["rouge", "vert", "jaune"])):
    x = 30 + i * 112
    b += tower(x, 250, p, 62)
    b += f'<text x="{x+31}" y="465" font-size="18" font-family="Fredoka" fill="{INK}" text-anchor="middle">{"-".join(names[c] for c in p)}</text>'
b += f'<text x="20" y="520" font-size="18" font-family="Andika" fill="{INK}">Compare deux tours côte à côte : qu\'est-ce qui a changé de place ?</text>'
b += f'<text x="20" y="550" font-size="18" font-family="Andika" fill="{INK}">Montre la tour où le rouge est en haut. Où le jaune est en bas ?</text>'
page("Les combinaisons de couleurs (modèle)", "Regarde toutes les façons de ranger les couleurs. Aucune tour n'est pareille ! Montre-les du doigt une par une et dis les couleurs de haut en bas.",
     svg(700, 580, b), "Explorer des suites organisées", "🎨")

# 19. Combinaisons à faire soi-même
b = f'<text x="20" y="34" font-size="22" font-family="Fredoka" fill="{INK}">Avec rouge, vert, jaune : colorie les 6 tours toutes différentes</text>'
b += tower(30, 55, ["rouge", "vert", "jaune"], 62)
for i in range(1, 6):
    b += tower(30 + i * 112, 55, ["rouge"] * 3, 62, empty=True)
b += f'<text x="20" y="300" font-size="22" font-family="Fredoka" fill="{INK}">Trouve les 2 tours identiques et entoure-les</text>'
sets = [("rouge", "bleu", "jaune"), ("jaune", "bleu", "rouge"), ("bleu", "rouge", "jaune"), ("rouge", "bleu", "jaune"), ("jaune", "rouge", "bleu"), ("bleu", "jaune", "rouge")]
for i, p in enumerate(sets):
    b += tower(30 + i * 112, 320, p, 62)
page("Les combinaisons de couleurs (à toi !)", "La première tour est faite. Colorie les 5 autres, chacune dans un ordre différent. Puis cherche les deux tours pareilles en bas.",
     svg(700, 520, b), "Explorer des suites organisées", "🎨")

# 20. Histoire 2 : Lila (illustrée)
def ladybug(x, y, s=1, dots=3):
    d = [(-14, -8), (14, -8), (0, 14), (-16, 12), (16, 12), (0, -18)][:dots]
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-34" r="14" fill="{INK}"/>'
            f'<line x1="-6" y1="-46" x2="-14" y2="-60" stroke="{INK}" stroke-width="3"/><line x1="6" y1="-46" x2="14" y2="-60" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="-14" cy="-60" r="3.5" fill="{INK}"/><circle cx="14" cy="-60" r="3.5" fill="{INK}"/>'
            f'<circle cx="-5" cy="-36" r="3.5" fill="#fff"/><circle cx="5" cy="-36" r="3.5" fill="#fff"/>'
            f'<ellipse cx="0" cy="0" rx="34" ry="30" fill="{C["rouge"]}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="0" y1="-30" x2="0" y2="30" stroke="{INK}" stroke-width="3"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="6" fill="{INK}"/>' for a, b in d) + '</g>')


def snail(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-55 20 Q-60 0 -40 -2 L40 -2 Q60 0 62 20 Z" fill="#c9e4a6" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="-48" y1="0" x2="-58" y2="-28" stroke="{INK}" stroke-width="3"/><line x1="-38" y1="0" x2="-40" y2="-30" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="-58" cy="-30" r="4" fill="{INK}"/><circle cx="-40" cy="-32" r="4" fill="{INK}"/>'
            f'<circle cx="15" cy="-22" r="32" fill="{C["orange"]}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M15 -22 m-20 0 a20 20 0 1 1 20 20 a12 12 0 1 1 -10 -14" fill="none" stroke="{INK}" stroke-width="3"/></g>')


def strawberry(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 22 C-22 10 -20 -12 0 -12 C20 -12 22 10 0 22Z" fill="{C["rouge"]}" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-10 -12 L0 -22 L10 -12 L4 -14 L0 -8 L-4 -14Z" fill="{C["vert"]}" stroke="{INK}" stroke-width="2"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="1.6" fill="#ffe08a"/>' for a, b in [(-6, -2), (5, 0), (-2, 8), (8, 9), (-8, 8)]) + '</g>')


def wind(x, y):
    return "".join(f'<path d="M{x} {y+i*28} q40 -18 80 0 t80 0 q20 0 20 -14" fill="none" stroke="#7fb3ff" stroke-width="4" stroke-linecap="round"/>' for i in range(3))


grass = lambda w=320, h=280: f'<rect x="0" y="{h-60}" width="{w}" height="60" fill="#d9f2c4"/>' + "".join(f'<path d="M{i} {h-60} l6 -16 l6 16" fill="#9bd36f"/>' for i in range(5, w, 26))
L1 = grass() + ladybug(160, 150, 1.6)
L2 = grass() + ladybug(90, 170, 1.1) + snail(225, 195, 1.1)
L3 = grass() + ladybug(80, 175, 1) + snail(240, 200, 1) + f'<path d="M120 200 l15 -40 h50 l15 40z" fill="#e9c38f" stroke="{INK}" stroke-width="3"/>' + strawberry(145, 165) + strawberry(160, 150) + strawberry(175, 165)
L4 = grass() + wind(20, 40) + ladybug(80, 180, 1) + snail(240, 205, 1) + strawberry(150, 190) + strawberry(185, 195) + strawberry(290, 235, .9)
LILA = [L1, L2, L3, L4]
big = f'<rect width="700" height="300" rx="20" fill="#eef8ff"/><circle cx="640" cy="55" r="34" fill="{C["jaune"]}" stroke="{INK}" stroke-width="3"/>' + f'<g transform="scale(2.18,1.07)">{grass()}</g>' + ladybug(220, 175, 1.7) + snail(470, 215, 1.5) + f'<path d="M320 270 l18 -48 h64 l18 48z" fill="#e9c38f" stroke="{INK}" stroke-width="3"/>' + strawberry(350, 215, 1.2) + strawberry(370, 200, 1.2) + strawberry(390, 215, 1.2)
story2 = f"""<div style="margin-bottom:10px">{svg(700, 300, big)}</div><div class="story" style="font-size:17px"><h2>Lila la coccinelle compte ses points</h2>
<p>Lila est une petite coccinelle <b style="color:#e63946">rouge</b>. Sur son dos, elle a <b>3 points noirs</b> : un, deux, trois.</p>
<p>Un matin, elle rencontre son ami Tom l'escargot. « Lila, tu as combien de points ? » « J'en ai 3 ! »</p>
<p>Ils trouvent un panier de fraises. Lila en prend <b>2</b>, Tom en prend <b>1</b>. « Ensemble, nous en avons 3 ! »</p>
<p>Le vent souffle très fort. Whoooosh ! Une fraise roule dans l'herbe. « Oh non ! Il n'en reste que 2. »</p>
<p>Tom a une idée : « Partageons : une pour toi, une pour moi. » Lila sourit : « Merci Tom, tu es un vrai ami. »</p></div>
<div class="qs"><h3>Questions</h3><ol style="columns:2;font-size:14.5px">
<li>Décris l'image : qui vois-tu ? que font-ils ?</li><li>Combien de points a Lila ? Montre avec tes doigts.</li>
<li>Combien de fraises en tout ? Et après le vent ?</li><li>Comment Tom partage-t-il ?</li><li>Toi, avec qui aimes-tu partager ?</li></ol></div>"""
page("Nouvelle histoire : Lila la coccinelle", "Regarde d'abord l'image et décris-la. Puis l'adulte lit (ou fais écouter l'histoire audio dans l'appli Notre Foyer). Yanis montre les quantités avec ses doigts.",
     story2, "Mobiliser le langage : comprendre un récit", "📖")

b = ""
for i, sc in enumerate([L3, L1, L4, L2]):
    col, row = i % 2, i // 2
    ox, oy = 15 + col * 345, 15 + row * 320
    b += (f'<g transform="translate({ox},{oy})"><rect width="325" height="300" rx="18" fill="#f7fbff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="10 6"/>'
          f'<g transform="translate(2,10)">{sc}</g>{box(262,236,50)}<text x="20" y="30" font-size="22">✂️</text></g>')
page("Lila : je remets dans l'ordre et je raconte", "Découpe les 4 images, remets-les dans l'ordre de l'histoire, écris 1, 2, 3, 4. Puis raconte chaque image avec tes mots.",
     svg(700, 650, b), "Mobiliser le langage : comprendre un récit", "📖")

import json


# ---------- programme ----------
prog = """<section class="pg prog"><div class="cover"><div class="cv-t">Cahier de Yanis</div><div class="cv-s">Moyenne section · Programme d'apprentissage à la maison</div></div>
<p class="intro">Ce cahier suit le <b>programme de l'école maternelle (cycle 1)</b> de l'Éducation nationale, appliqué dans toutes les écoles, dont celles de l'académie de Versailles. Il complète ce que Yanis fait en classe, sans le remplacer. <b>Séances courtes (10 à 15 min)</b>, dans le jeu, quand Yanis est disponible et en forme : on s'arrête dès qu'il est fatigué. On félicite l'effort plus que le résultat.</p>
<table class="pt"><tr><th>Domaine du programme</th><th>Ce qu'on vise en MS</th><th>Pages</th></tr>
<tr><td>🔢 Construire les premiers outils pour structurer sa pensée : nombres</td><td>Dire la suite des nombres jusqu'à 10 et plus ; dénombrer jusqu'à 5-6 ; associer quantité et chiffre ; ajouter un, enlever un ; composer un petit nombre (3 = 2 + 1).</td><td>5, 8, 9, 10, 11</td></tr>
<tr><td>🔷 Explorer formes, grandeurs et suites organisées</td><td>Nommer rond, carré, triangle, rectangle ; trier et reconnaître une forme quelle que soit sa taille ; continuer un algorithme de 2 puis 3 éléments.</td><td>2, 3, 6, 7</td></tr>
<tr><td>🎨 Activités artistiques</td><td>Nommer les couleurs ; découvrir les mélanges (secondaires) ; colorier en respectant les contours.</td><td>4, 5</td></tr>
<tr><td>✏️ Graphisme, écriture</td><td>Tenir le crayon (pince) ; tracer les chiffres 1 à 5 dans le bon sens ; écrire son prénom.</td><td>9</td></tr>
<tr><td>📖 Mobiliser le langage</td><td>Écouter une histoire, répondre à des questions, remettre 4 images dans l'ordre, raconter avec ses mots.</td><td>avec des albums</td></tr></table>
<h3>Planning sur 6 semaines (3 à 4 séances par semaine)</h3>
<table class="pt"><tr><th>Semaine</th><th>Séance A</th><th>Séance B</th><th>Séance C</th><th>Jeu du week-end</th></tr>
<tr><td>1</td><td>Formes : je colorie (p. 2)</td><td>Compter jusqu'à 5 avec des objets</td><td>Lire un album ensemble</td><td>Chasse aux ronds et carrés dans la maison</td></tr>
<tr><td>2</td><td>Formes : je relie (p. 3)</td><td>Je compte et j'entoure (p. 8)</td><td>Raconter l'album avec ses mots</td><td>Jeu de l'oie avec un dé (1 à 3)</td></tr>
<tr><td>3</td><td>Mélange de peinture (p. 4)</td><td>Colliers de perles (p. 6), avec de vraies perles</td><td>Écrire 1, 2, 3 (p. 9)</td><td>Enfiler un vrai collier avec un motif</td></tr>
<tr><td>4</td><td>Colorie selon le code (p. 5)</td><td>J'ajoute (p. 10), avec des jetons</td><td>Écrire 4, 5 (p. 9)</td><td>Mettre la table : 1 assiette par personne</td></tr>
<tr><td>5</td><td>Collier de formes (p. 7)</td><td>J'enlève (p. 11), avec des gâteaux</td><td>Groupes de 3 (cahier 2)</td><td>Bataille de cartes (1 à 6)</td></tr>
<tr><td>6</td><td>Bilan : refaire une page réussie</td><td>Bilan : jeux de nombres</td><td>Choisir une nouvelle histoire</td><td>Fête des réussites 🎉</td></tr></table>
<p class="tip">💡 Toujours manipuler avant d'écrire : jetons, perles, Lego, fruits. Pour chaque page, entourez le smiley en bas : 😀 réussi seul, 🙂 avec aide, 😐 à revoir.</p></section>"""


objectifs = """<section class="pg prog"><h1>🎯 Objectifs officiels de la moyenne section</h1>
<p class="intro">D'après le programme de l'école maternelle (cycle 1) de l'Éducation nationale : BO n°25 du 24 juin 2021, avec les nouveaux programmes de <b>mathématiques</b> et de <b>français</b> (BO n°41 du 31 octobre 2024, en vigueur depuis la rentrée 2025). Ce sont des repères ; chaque enfant avance à son rythme.</p>
<table class="pt"><tr><th style="width:30%">Domaine</th><th>Ce que Yanis apprend en MS</th></tr>
<tr><td>🗣️ Langage oral</td><td>Parler en phrases ; raconter un événement vécu ; comprendre une histoire lue et la reformuler ; apprendre des comptines et des mots nouveaux (vocabulaire du quotidien, des couleurs, des formes) ; frapper les syllabes d'un mot.</td></tr>
<tr><td>✍️ Écrit</td><td>Reconnaître les lettres de son prénom ; écrire son prénom en capitales ; savoir que l'écrit raconte quelque chose ; tenir correctement le crayon ; tracer ronds, traits, ponts, vagues.</td></tr>
<tr><td>🔢 Nombres</td><td>Réciter la suite des nombres au-delà de 10 ; dénombrer une collection jusqu'à 5-6 objets ; constituer une collection d'une quantité donnée ; associer quantité, mot-nombre et chiffre ; reconnaître sans compter 1, 2, 3 ; comparer « plus / moins / autant » ; ajouter ou retirer 1 ; décomposer 3, 4, 5 (3 = 2 + 1).</td></tr>
<tr><td>🔷 Formes et suites</td><td>Reconnaître et nommer rond, carré, triangle, rectangle ; classer, trier, ranger par taille ; reproduire et continuer une suite de 2 ou 3 éléments (algorithme) ; essayer toutes les façons de ranger des objets.</td></tr>
<tr><td>🧭 Espace et temps</td><td>Se repérer : devant/derrière, dessus/dessous, à côté ; avant/après ; les moments de la journée ; les jours de la semaine.</td></tr>
<tr><td>🎨 Arts</td><td>Nommer les couleurs ; découvrir les mélanges ; dessiner un bonhomme ; chanter et écouter de la musique.</td></tr>
<tr><td>🏃 Corps et motricité</td><td>Courir, sauter, lancer, attraper ; s'habiller seul ; découper avec des ciseaux ; enfiler des perles.</td></tr>
<tr><td>🤝 Vivre ensemble</td><td>Attendre son tour, partager, respecter les règles du jeu ; exprimer ses émotions avec des mots.</td></tr>
<tr><td>🌱 Explorer le monde</td><td>Observer animaux et plantes ; les 5 sens ; utiliser des objets simples (tablette, outils).</td></tr></table>
<h3>Où travailler chaque objectif dans ce cahier</h3>
<table class="pt"><tr><th>Objectif</th><th>Pages</th></tr>
<tr><td>Faire des groupes de 3, compléter ou barrer</td><td>12, 13, 14</td></tr>
<tr><td>Reconnaître les chiffres, relier quantité et chiffre</td><td>8, 15, 16</td></tr>
<tr><td>Combinaisons de couleurs (toutes les façons de ranger)</td><td>17, 18</td></tr>
</table></section>"""

css = f"""@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Fredoka,sans-serif;color:{INK}}}
.pg{{width:210mm;height:297mm;padding:12mm 13mm;page-break-after:always;display:flex;flex-direction:column;position:relative;overflow:hidden}}
header{{display:flex;justify-content:space-between;align-items:center;font-size:13px}}
.dom{{background:#eef2ff;color:#4338ca;border-radius:20px;padding:4px 12px;font-weight:600}}
.nm{{color:#555}}h1{{font-size:30px;margin:10px 0 4px;font-weight:600}}
.cons{{background:#fff7e6;border-left:6px solid #ffbe0b;border-radius:10px;padding:10px 14px;font-family:Andika,sans-serif;font-size:15px;margin:6px 0 10px}}
.body{{flex:1;display:flex;flex-direction:column;justify-content:center}}
footer{{display:flex;gap:10px;align-items:center;justify-content:center;font-size:13px;color:#666;border-top:2px dashed #e2e5ef;padding-top:8px}}
.sm{{font-style:normal;font-size:22px;margin-right:14px}}
.story{{font-family:Andika,sans-serif;font-size:19px;line-height:1.6;background:#f4f9ff;border-radius:16px;padding:16px 22px}}
.story h2{{font-family:Fredoka;margin:0 0 6px;color:#3a86ff}}.story p{{margin:6px 0}}
.qs{{font-family:Andika,sans-serif;font-size:16px;margin-top:14px}}.qs h3{{font-family:Fredoka;margin:0 0 4px}}.qs li{{margin:3px 0}}
.cover{{background:linear-gradient(120deg,#ffbe0b,#fb8500 45%,#e63946 70%,#3a86ff);border-radius:20px;color:#fff;padding:26px 28px}}
.cv-t{{font-size:42px;font-weight:600}}.cv-s{{font-size:17px;opacity:.95}}
.intro{{font-family:Andika,sans-serif;font-size:14px;line-height:1.5}}
.pt{{width:100%;border-collapse:collapse;font-family:Andika,sans-serif;font-size:12.5px;margin-bottom:10px}}
.pt th{{background:#eef2ff;text-align:left;padding:6px;font-family:Fredoka}}.pt td{{border-bottom:1px solid #e5e7f0;padding:6px;vertical-align:top}}
.prog h3{{margin:10px 0 6px}}.tip{{font-family:Andika,sans-serif;font-size:13.5px;background:#effaf3;border-radius:10px;padding:10px 12px}}
.pg:not(.prog)::after{{content:counter(p);counter-increment:p;position:absolute;bottom:6mm;right:10mm;font-size:12px;color:#999}}
body{{counter-reset:p 1}}"""

head = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Cahier de Yanis - MS</title>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&family=Andika&display=swap" rel="stylesheet">
<style>{css}</style></head>"""
pages = [p for p in pages if 'comprendre un récit' not in p]
N1 = 10
(OUT / "cahier-yanis-ms.html").write_text(head + f"<body>{prog}{''.join(pages[:N1])}</body></html>", encoding="utf-8")
cover2 = objectifs.replace('<section class="pg prog"><h1>', '<section class="pg prog"><div class="cover" style="margin-bottom:12px"><div class="cv-t">Cahier de Yanis · 2</div><div class="cv-s">La suite du cahier 1 · pages 12 à 18</div></div><h1 style="font-size:22px">', 1)
(OUT / "cahier-yanis-ms-2.html").write_text(head.replace("counter-reset:p 1", "counter-reset:p 11") + f"<body>{cover2}{''.join(pages[N1:N1+7])}</body></html>", encoding="utf-8")
print("ok", N1 + 1, len(pages) - N1 + 1)

# ================= CAHIER 3 =================
N2 = len(pages)


def dots(cx, cy, n, r=14, fill=None, gap=38):
    pos = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
           5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return "".join(f'<circle cx="{cx+a*gap/1.6}" cy="{cy+b*gap/1.6}" r="{r}" fill="{fill or INK}"/>' for a, b in pos)


def die(x, y, n, s=110):
    return f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" rx="18" fill="#fff" stroke="{INK}" stroke-width="3"/>' + dots(x, y, n, s / 11, gap=s * .45)


# 19. Groupes de 4
b = ""
for i, n in enumerate([4, 2, 6, 3, 5, 1, 4, 7]):
    col, row = i % 2, i // 2
    x, y = 15 + col * 345, 10 + row * 152
    b += frame(x, y, 330, 140, "#f4fbf6", "#bfe5cc")
    pts = [(50, 42), (190, 98), (260, 42), (120, 98), (120, 42), (260, 98), (190, 42), (50, 98)]
    for px, py in pts[:n]:
        b += shape("carre", x + px, y + py, 30, fill=C["vert"], sw=2)
page("Je fais des groupes de 4", "Dans chaque cadre il faut 4 carrés. S'il en manque, dessine-les. S'il y en a trop, barre ceux en trop.",
     svg(700, 620, b), "Construire les premiers outils pour structurer sa pensée", "🔢")

# 20. Plus / moins / autant
b = ""
pairs = [(3, 5), (4, 4), (6, 2), (2, 3)]
for i, (a1, a2) in enumerate(pairs):
    y = 15 + i * 150
    b += frame(10, y, 330, 135, "#fff", "#cfd6ea") + frame(360, y, 330, 135, "#fff", "#cfd6ea")
    for j in range(a1):
        b += apple(45 + (j % 4) * 70, y + 45 + (j // 4) * 55, 40)
    for j in range(a2):
        b += ball(395 + (j % 4) * 70, y + 45 + (j // 4) * 55, 38, C["bleu"])
page("Plus, moins ou autant ?", "Compare les deux cadres de chaque ligne. Entoure celui qui a le PLUS d'objets. S'il y en a autant, colorie les deux petits cadres en vert.",
     svg(700, 620, b), "Comparer des quantités", "⚖️")

# 21. Le dé : relier
b = ""
dn = [3, 6, 1, 5, 2, 4]
nums = [5, 1, 4, 6, 3, 2]
for i in range(6):
    y = 50 + i * 95
    b += die(80, y, dn[i], 78) + f'<circle cx="160" cy="{y}" r="7" fill="{INK}"/><circle cx="480" cy="{y}" r="7" fill="{INK}"/>'
    b += f'<text x="580" y="{y+24}" font-size="64" font-family="Andika" fill="{INK}" text-anchor="middle">{nums[i]}</text>'
page("Les points du dé", "Regarde chaque dé : combien de points ? Essaie de voir sans compter un par un. Relie au bon chiffre.",
     svg(700, 600, b), "Reconnaître les quantités", "🎲")

# 22. Décomposer 4 et 5
b = ""
for r, n in enumerate([4, 4, 5, 5, 5]):
    y = 25 + r * 115
    b += f'<text x="20" y="{y+60}" font-size="48" font-family="Andika" fill="{INK}">{n} =</text>'
    for j in range(n):
        b += f'<circle cx="{150+j*70}" cy="{y+45}" r="26" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<text x="{150+n*70}" y="{y+58}" font-size="30" font-family="Andika" fill="{INK}">...  +  ...</text>'
page("Je décompose 4 et 5", "Colorie les ronds avec 2 couleurs (rouge et bleu). Chaque ligne doit être différente ! Puis écris combien de rouges + combien de bleus.",
     svg(700, 600, b), "Composer et décomposer les nombres", "🧩")

# 23. Suites à 3 couleurs (algorithme ABC)
b = ""
seqs = [["rouge", "jaune", "bleu"], ["vert", "vert", "orange"], ["violet", "rose", "jaune"], ["bleu", "rouge", "rouge"]]
for r, sq in enumerate(seqs):
    y = 70 + r * 145
    b += f'<line x1="20" y1="{y}" x2="680" y2="{y}" stroke="{INK}" stroke-width="2.5"/>'
    for j in range(11):
        filled = j < 5
        b += f'<circle cx="{45+j*60}" cy="{y}" r="24" fill="{C[sq[j % 3]] if filled else "#fff"}" stroke="{INK}" stroke-width="2.5"/>'
page("Les suites de 3 couleurs", "Dis les couleurs à voix haute : « rouge, jaune, bleu, rouge… ». Continue chaque collier en coloriant les perles vides.",
     svg(700, 620, b), "Explorer des suites organisées", "📿")

# 24. Combinaisons de 3 formes
b = ""
order0 = ["rond", "carre", "triangle"]
for i in range(6):
    col, row = i % 2, i // 2
    x, y = 20 + col * 345, 20 + row * 195
    b += frame(x, y, 320, 170, "#fff", "#cfd6ea")
    if i == 0:
        for k, sh in enumerate(order0):
            b += shape(sh, x + 70 + k * 90, y + 85, 62, fill=[C["rouge"], C["bleu"], C["jaune"]][k])
    else:
        for k in range(3):
            b += f'<rect x="{x+38+k*90}" y="{y+52}" width="66" height="66" rx="10" fill="none" stroke="#9aa0b4" stroke-width="2.5" stroke-dasharray="7 6"/>'
page("Les combinaisons de formes", "Avec un rond, un carré et un triangle, trouve toutes les façons de les ranger. La première est faite. Dessine les 5 autres, toutes différentes.",
     svg(700, 610, b), "Explorer des suites organisées", "🔷")

# 25. Combinaisons : habiller la tour (2 x 2)
b = f'<text x="20" y="34" font-size="22" font-family="Fredoka" fill="{INK}">En haut : rouge ou bleu · En bas : jaune ou vert</text>'
b += f'<rect x="30" y="60" width="70" height="70" rx="10" fill="{C["rouge"]}" stroke="{INK}" stroke-width="2.5"/><rect x="110" y="60" width="70" height="70" rx="10" fill="{C["bleu"]}" stroke="{INK}" stroke-width="2.5"/>'
b += f'<rect x="230" y="60" width="70" height="70" rx="10" fill="{C["jaune"]}" stroke="{INK}" stroke-width="2.5"/><rect x="310" y="60" width="70" height="70" rx="10" fill="{C["vert"]}" stroke="{INK}" stroke-width="2.5"/>'
for i in range(4):
    x = 40 + i * 165
    b += tower(x, 190, ["rouge", "jaune"], 90, empty=i > 0)
    b += f'<text x="{x+45}" y="400" font-size="24" font-family="Fredoka" fill="{INK}" text-anchor="middle">{i+1}</text>'
b += f'<text x="20" y="460" font-size="18" font-family="Andika" fill="{INK}">Combien de tours différentes as-tu trouvées ? ......</text>'
page("Les tours à 2 étages", "Chaque tour a un étage en haut (rouge ou bleu) et un en bas (jaune ou vert). La première est faite. Colorie les 3 autres : toutes différentes !",
     svg(700, 480, b), "Explorer des suites organisées", "🎨")

# 26. Reproduire sur quadrillage
def grid3(x, y, cells, s=56):
    out = ""
    for k in range(9):
        cx, cy = x + (k % 3) * s, y + (k // 3) * s
        out += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{C[cells[k]] if cells and cells[k] else "#fff"}" stroke="{INK}" stroke-width="2.5"/>'
    return out
models = [["rouge", None, None, None, "bleu", None, None, None, "rouge"], [None, "jaune", None, "jaune", "vert", "jaune", None, "jaune", None], ["bleu", "bleu", "bleu", None, None, None, "rouge", None, "rouge"]]
b = ""
for r, m in enumerate(models):
    y = 15 + r * 200
    b += grid3(60, y, m) + f'<text x="320" y="{y+100}" font-size="50" font-family="Fredoka" fill="{INK}">➜</text>' + grid3(450, y, None)
page("Je reproduis le modèle", "Regarde le quadrillage de gauche. Colorie les mêmes cases, de la même couleur, dans le quadrillage de droite.",
     svg(700, 600, b), "Se repérer dans l'espace", "🧭")

# 27. Écrire 6 et compter jusqu'à 6
b = dotted_digit("6", 60, 110, 100, solid=True) + "".join(dotted_digit("6", 60 + i * 118, 110, 100) for i in range(1, 6))
b += f'<line x1="10" y1="116" x2="690" y2="116" stroke="#d7dbe8" stroke-width="2"/>'
for r, n in enumerate([6, 5, 6]):
    y = 190 + r * 140
    b += frame(10, y, 680, 120, "#fffaf0", "#ffe0a8")
    for j in range(n):
        b += star(60 + j * 80, y + 60, 46)
    b += box(600, y + 32, 56)
page("Le chiffre 6", "Repasse le 6 en partant du haut. Puis compte les étoiles de chaque cadre et écris le nombre dans la case.",
     svg(700, 610, b), "Graphisme et écriture des nombres", "✏️")

# 28. Bilan
bilan = """<table class="pt" style="font-size:15px"><tr><th>Je sais…</th><th>😀</th><th>🙂</th><th>😐</th></tr>""" + "".join(
    f"<tr><td>{t}</td><td></td><td></td><td></td></tr>" for t in [
        "faire des groupes de 3 et de 4", "dire qui a plus, moins ou autant", "reconnaître les points du dé sans compter",
        "décomposer 4 et 5 de plusieurs façons", "continuer une suite de 3 couleurs", "trouver toutes les façons de ranger 3 formes",
        "trouver les 4 tours à 2 étages", "reproduire un modèle sur un quadrillage", "écrire les chiffres de 1 à 6"]) + "</table>"
bilan += '<p class="tip" style="margin-top:14px">🎉 Coloriez le smiley avec Yanis. Ce qui est 😐 se refait avec des objets (jetons, Lego, perles) avant de repasser au papier.</p>'
page("Mon bilan du cahier 3", "L'adulte lit chaque ligne. Yanis montre le smiley qui correspond, puis on le colorie ensemble.",
     bilan, "Bilan", "🏅")

cover3 = """<section class="pg prog"><div class="cover" style="margin-bottom:12px"><div class="cv-t">Cahier de Yanis · 3</div><div class="cv-s">La suite des cahiers 1 et 2 · pages 19 à 28</div></div>
<h3>Ce qu'on travaille dans ce cahier</h3>
<table class="pt"><tr><th>Page</th><th>Exercice</th><th>Objectif MS</th></tr>
<tr><td>19</td><td>Groupes de 4</td><td>Constituer une collection de 4 ; compléter ou retirer</td></tr>
<tr><td>20</td><td>Plus, moins, autant</td><td>Comparer deux collections</td></tr>
<tr><td>21</td><td>Les points du dé</td><td>Reconnaître une quantité sans compter (jusqu'à 6)</td></tr>
<tr><td>22</td><td>Décomposer 4 et 5</td><td>4 = 3 + 1 = 2 + 2 ; 5 = 4 + 1 = 3 + 2</td></tr>
<tr><td>23</td><td>Suites de 3 couleurs</td><td>Continuer un algorithme à 3 éléments</td></tr>
<tr><td>24</td><td>Combinaisons de formes</td><td>Trouver toutes les façons de ranger 3 objets (6 façons)</td></tr>
<tr><td>25</td><td>Tours à 2 étages</td><td>Combiner 2 choix × 2 choix (4 tours)</td></tr>
<tr><td>26</td><td>Reproduire un modèle</td><td>Se repérer sur un quadrillage (dessus, dessous, à côté)</td></tr>
<tr><td>27</td><td>Le chiffre 6</td><td>Écrire 6 ; dénombrer jusqu'à 6</td></tr>
<tr><td>28</td><td>Bilan</td><td>Faire le point avec Yanis</td></tr></table>
<h3>Planning sur 3 semaines</h3>
<table class="pt"><tr><th>Semaine</th><th>Séance A</th><th>Séance B</th><th>Séance C</th><th>Jeu du week-end</th></tr>
<tr><td>7</td><td>Groupes de 4 (p. 19)</td><td>Plus, moins, autant (p. 20)</td><td>Les points du dé (p. 21)</td><td>Jeu de dé : avancer de 1 à 6 cases</td></tr>
<tr><td>8</td><td>Décomposer avec des jetons, puis p. 22</td><td>Suites de couleurs (p. 23)</td><td>Formes à ranger avec de vraies formes, puis p. 24</td><td>Habiller une poupée : 2 hauts × 2 bas</td></tr>
<tr><td>9</td><td>Tours à 2 étages avec des Lego (p. 25)</td><td>Reproduire (p. 26)</td><td>Chiffre 6 (p. 27)</td><td>Bilan (p. 28) et fête 🎉</td></tr></table>
<p class="tip">💡 Toujours manipuler d'abord (jetons, Lego, dé, perles), puis faire la page. Séances courtes : 10 à 15 minutes.</p></section>"""
(OUT / "cahier-yanis-ms-3.html").write_text(head.replace("counter-reset:p 1", "counter-reset:p 18") + f"<body>{cover3}{''.join(pages[N2:])}</body></html>", encoding="utf-8")
print("cahier 3:", len(pages) - N2 + 1, "pages")

# ================= CAHIER 4 : pages 29 à 38 (découper-coller) =================
N3 = len(pages)


def colle(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#9aa0b4" stroke-width="2.5" stroke-dasharray="8 6"/>'
            f'<text x="{x+w/2}" y="{y+h-8}" font-size="12" font-family="Andika" fill="#9aa0b4" text-anchor="middle">colle ici</text>')


def piece(x, y, w, h, inner):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"/>{inner}')


def bande(y, h=40):
    return (f'<line x1="0" y1="{y}" x2="700" y2="{y}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 6"/>'
            f'<text x="10" y="{y+28}" font-size="24">✂️</text><text x="44" y="{y+26}" font-size="16" font-family="Fredoka" fill="{INK}">À découper :</text>')


# 29. Du plus petit au plus grand
b = "".join(colle(20 + i * 134, 20, 124, 150) for i in range(5))
b += f'<text x="20" y="200" font-size="16" font-family="Andika" fill="{INK}">le plus petit ➜</text><text x="680" y="200" font-size="16" font-family="Andika" fill="{INK}" text-anchor="end">➜ le plus grand</text>'
b += bande(250)
for i, s in enumerate([70, 30, 100, 50, 85]):
    b += piece(20 + i * 134, 310, 124, 150, apple(82 + i * 134, 395, s))
page("Découpe et range les pommes", "Découpe les 5 pommes en suivant les pointillés. Colle-les de la plus petite à la plus grande.",
     svg(700, 480, b), "Explorer des formes, des grandeurs", "✂️")

# 30. La quantité sous son chiffre
b = ""
for i in range(5):
    b += dotted_digit(str(i + 1), 82 + i * 134, 80, 80, solid=True) + colle(20 + i * 134, 100, 124, 110)
b += bande(260)
for i, n in enumerate([3, 5, 1, 4, 2]):
    b += piece(20 + i * 134, 320, 124, 110, dots(82 + i * 134, 375, n, 11, C["bleu"], 46))
page("Chaque quantité sous son chiffre", "Découpe les 5 cartes. Compte les points de chaque carte et colle-la sous le bon chiffre.",
     svg(700, 450, b), "Construire les premiers outils pour structurer sa pensée", "✂️")

# 31. Continuer la suite
seq = ["rouge", "jaune", "bleu"] * 2
b = ""
for i in range(9):
    x = 15 + i * 75
    b += (shape("rond", x + 34, 90, 58, fill=C[seq[i]]) if i < 6 else colle(x + 2, 58, 66, 66))
b += f'<text x="20" y="170" font-size="16" font-family="Andika" fill="{INK}">Regarde bien : rouge, jaune, bleu… et après ?</text>'
b += bande(220)
for i, c in enumerate(["bleu", "rouge", "jaune", "vert"]):
    b += piece(40 + i * 160, 290, 66, 66, shape("rond", 73 + i * 160, 323, 52, fill=C[c]))
page("Je continue la suite", "Découpe les ronds. Colle les 3 bons ronds dans les cases vides pour continuer la suite. Attention : un rond ne sert à rien !",
     svg(700, 400, b), "Explorer des suites organisées", "✂️")

# 32. Chaque forme dans son ombre
ks = ["etoile", "coeur", "triangle", "rond"]
b = ""
for i, k in enumerate(ks):
    x = 30 + (i % 2) * 340
    y = 20 + (i // 2) * 150
    b += f'<g opacity=".85">{shape(k, x + 70, y + 65, 90, fill="#3d405b", stroke="#3d405b")}</g>' + colle(x + 160, y + 10, 130, 120)
b += bande(330)
for i, (k, c) in enumerate(zip(["rond", "etoile", "coeur", "triangle"], ["orange", "jaune", "rose", "bleu"])):
    b += piece(25 + i * 168, 390, 150, 140, shape(k, 100 + i * 168, 460, 90, fill=C[c]))
page("Chaque forme et son ombre", "Découpe les 4 formes. Trouve l'ombre de chaque forme et colle la forme dans la case à côté de son ombre.",
     svg(700, 550, b), "Explorer des formes", "✂️")

# 33. Groupes de 5
b = ""
for i, n in enumerate([5, 3, 7, 4, 6, 2]):
    col, row = i % 2, i // 2
    x, y = 15 + col * 345, 10 + row * 190
    b += frame(x, y, 330, 175, "#fff4f7", "#ffd0dc")
    pts = [(55, 50), (165, 50), (275, 50), (110, 125), (220, 125), (55, 125), (275, 125)]
    for px, py in pts[:n]:
        b += shape("coeur", x + px, y + py, 44, fill=C["rose"], sw=2)
page("Je fais des groupes de 5", "Dans chaque cadre il faut 5 cœurs. S'il en manque, dessine-les. S'il y en a trop, barre ceux en trop.",
     svg(700, 580, b), "Construire les premiers outils pour structurer sa pensée", "🔢")


# 34. Décomposer 6 (dominos)
def domino(x, y, a, c, s=90):
    out = f'<rect x="{x}" y="{y}" width="{2*s}" height="{s}" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><line x1="{x+s}" y1="{y+8}" x2="{x+s}" y2="{y+s-8}" stroke="{INK}" stroke-width="2.5"/>'
    if a:
        out += dots(x + s / 2, y + s / 2, a, 8, gap=40)
    if c:
        out += dots(x + 1.5 * s, y + s / 2, c, 8, gap=40)
    return out


b = ""
for r, a in enumerate([5, 4, 3, 2, 1]):
    y = 10 + r * 115
    b += domino(40, y, a, 0) + f'<text x="320" y="{y+60}" font-size="26" font-family="Fredoka" fill="{INK}">{a} + ....... = 6</text>'
page("Les dominos du 6", "Chaque domino doit avoir 6 points en tout. Dessine les points qui manquent dans la case vide, puis écris combien tu en as ajouté.",
     svg(700, 580, b), "Construire les premiers outils pour structurer sa pensée", "🔢")


# 35. Puzzle à reconstituer
def quart(x, y, q, s=150):
    cols = [["rouge", "jaune"], ["bleu", "orange"]]
    r_, c_ = q // 2, q % 2
    o = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{C[cols[r_][c_]]}" opacity=".35"/>'
    cx, cy = x + (s if c_ == 0 else 0), y + (s if r_ == 0 else 0)
    o += f'<clipPath id="q{q}{x}"><rect x="{x}" y="{y}" width="{s}" height="{s}"/></clipPath><g clip-path="url(#q{q}{x})"><circle cx="{cx}" cy="{cy}" r="{s*.75}" fill="none" stroke="{INK}" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="{s*.38}" fill="{C["violet"]}"/></g>'
    return o


b = f'<text x="20" y="25" font-size="16" font-family="Andika" fill="{INK}">Modèle :</text>'
b += "".join(quart(20 + (q % 2) * 60, 35 + (q // 2) * 60, q, 60) for q in range(4))
b += "".join(colle(220 + (q % 2) * 160, 10 + (q // 2) * 160, 150, 150) for q in range(4))
b += bande(345)
for i, q in enumerate([3, 0, 2, 1]):
    b += piece(20 + i * 168, 405, 150, 150, quart(20 + i * 168, 405, q))
page("Je reconstitue le puzzle", "Découpe les 4 morceaux. Regarde le modèle et colle chaque morceau à sa place pour refaire l'image.",
     svg(700, 570, b), "Se repérer dans l'espace", "✂️")

# 36. Le chiffre 7
b = dotted_digit("7", 60, 110, 100, solid=True) + "".join(dotted_digit("7", 60 + i * 118, 110, 100) for i in range(1, 6))
b += f'<line x1="10" y1="116" x2="690" y2="116" stroke="#d7dbe8" stroke-width="2"/>'
for r, n in enumerate([7, 6, 7]):
    y = 190 + r * 140
    b += frame(10, y, 680, 120, "#f3f7ff", "#cfdcff")
    for j in range(n):
        b += ball(55 + j * 72, y + 60, 44)
    b += box(610, y + 32, 56)
page("Le chiffre 7", "Repasse le 7 en partant du haut à gauche. Puis compte les ballons de chaque cadre et écris le nombre dans la case.",
     svg(700, 610, b), "Graphisme et écriture des nombres", "✏️")


# 37. Glaces à 2 boules (combinaisons) — découper-coller
def cone(x, y):
    return f'<polygon points="{x-34},{y} {x+34},{y} {x},{y+90}" fill="#e9c38b" stroke="{INK}" stroke-width="2.5"/>'


parfums = [("fraise", C["rose"]), ("vanille", "#fff3c4"), ("chocolat", C["marron"])]
b = "".join(f'<circle cx="{60+i*150}" cy="30" r="18" fill="{c}" stroke="{INK}" stroke-width="2"/><text x="{86+i*150}" y="37" font-size="18" font-family="Andika" fill="{INK}">{n}</text>' for i, (n, c) in enumerate(parfums))
for i in range(3):
    x = 120 + i * 230
    b += colle(x - 45, 70, 90, 70) + colle(x - 45, 145, 90, 70) + cone(x, 220)
b += bande(345)
for i, (n, c) in enumerate(parfums * 2):
    b += piece(25 + i * 112, 405, 90, 70, f'<circle cx="{70+i*112}" cy="440" r="30" fill="{c}" stroke="{INK}" stroke-width="2.5"/>')
page("Les glaces à 2 boules", "Découpe les 6 boules. Fais 3 glaces avec 2 parfums différents. Il ne faut pas 2 glaces pareilles !",
     svg(700, 510, b), "Explorer des suites organisées", "✂️")

# 38. Bilan
bilan = """<table class="pt" style="font-size:15px"><tr><th>Je sais…</th><th>😀</th><th>🙂</th><th>😐</th></tr>""" + "".join(
    f"<tr><td>{t}</td><td></td><td></td><td></td></tr>" for t in [
        "découper en suivant les pointillés", "coller au bon endroit, sans déborder", "ranger du plus petit au plus grand",
        "associer une quantité et son chiffre (1 à 5)", "continuer une suite et trouver l'intrus", "faire des groupes de 5",
        "trouver les façons de faire 6", "reconstituer un puzzle de 4 morceaux", "écrire les chiffres de 1 à 7"]) + "</table>"
bilan += '<p class="tip" style="margin-top:14px">✂️ Ciseaux à bouts ronds, l\'adulte tient la feuille au début. Bâton de colle : un petit point au dos suffit.</p>'
page("Mon bilan du cahier 4", "L'adulte lit chaque ligne. Yanis montre le smiley qui correspond, puis on le colorie ensemble.",
     bilan, "Bilan", "🏅")

cover4 = """<section class="pg prog"><div class="cover" style="margin-bottom:12px"><div class="cv-t">Cahier de Yanis · 4</div><div class="cv-s">Découper, coller, compter · pages 29 à 38</div></div>
<h3>Ce qu'on travaille dans ce cahier</h3>
<table class="pt"><tr><th>Page</th><th>Exercice</th><th>Objectif MS</th></tr>
<tr><td>29</td><td>✂️ Ranger les pommes</td><td>Comparer et ranger des tailles ; découper</td></tr>
<tr><td>30</td><td>✂️ Quantité sous son chiffre</td><td>Associer une quantité et son chiffre (1 à 5)</td></tr>
<tr><td>31</td><td>✂️ Continuer la suite</td><td>Algorithme à 3 couleurs, repérer l'intrus</td></tr>
<tr><td>32</td><td>✂️ Forme et ombre</td><td>Reconnaître une forme par son contour</td></tr>
<tr><td>33</td><td>Groupes de 5</td><td>Constituer une collection de 5</td></tr>
<tr><td>34</td><td>Dominos du 6</td><td>Décomposer 6 (5+1, 4+2, 3+3…)</td></tr>
<tr><td>35</td><td>✂️ Puzzle</td><td>Se repérer dans l'espace, reproduire un modèle</td></tr>
<tr><td>36</td><td>Le chiffre 7</td><td>Écrire 7 ; dénombrer jusqu'à 7</td></tr>
<tr><td>37</td><td>✂️ Glaces à 2 boules</td><td>Trouver toutes les paires de 3 parfums (3 glaces)</td></tr>
<tr><td>38</td><td>Bilan</td><td>Faire le point avec Yanis</td></tr></table>
<h3>Planning sur 3 semaines</h3>
<table class="pt"><tr><th>Semaine</th><th>Séance A</th><th>Séance B</th><th>Séance C</th><th>Jeu du week-end</th></tr>
<tr><td>10</td><td>Pommes (p. 29)</td><td>Quantités (p. 30)</td><td>Suite (p. 31)</td><td>Découper des images dans un catalogue</td></tr>
<tr><td>11</td><td>Ombres (p. 32)</td><td>Groupes de 5 (p. 33)</td><td>Dominos avec de vrais dominos, puis p. 34</td><td>Puzzle de 12 pièces</td></tr>
<tr><td>12</td><td>Puzzle (p. 35)</td><td>Chiffre 7 (p. 36)</td><td>Glaces avec pâte à modeler, puis p. 37</td><td>Bilan (p. 38) et fête 🎉</td></tr></table>
<p class="tip">💡 Pages ✂️ : imprimer en une face. Découper d'abord la bande du bas, puis les pièces une à une.</p></section>"""
(OUT / "cahier-yanis-ms-4.html").write_text(head.replace("counter-reset:p 1", "counter-reset:p 28") + f"<body>{cover4}{''.join(pages[N3:])}</body></html>", encoding="utf-8")
print("cahier 4:", len(pages) - N3 + 1, "pages")

# ================= CAHIER 5 : pages 39 à 48 (nouveaux types) =================
N4 = len(pages)

# 39. Labyrinthe
random.seed(5)
W, H, S = 9, 7, 70
seen = {(0, 0)}; walls = {(x, y, d) for x in range(W) for y in range(H) for d in "ES"}; st = [(0, 0)]
while st:
    x, y = st[-1]; nb = [(x+dx, y+dy, dx, dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= x+dx < W and 0 <= y+dy < H and (x+dx, y+dy) not in seen]
    if not nb: st.pop(); continue
    nx, ny, dx, dy = random.choice(nb)
    walls.discard((x, y, "E") if dx == 1 else (nx, ny, "E") if dx == -1 else (x, y, "S") if dy == 1 else (nx, ny, "S"))
    seen.add((nx, ny)); st.append((nx, ny))
ox, oy = 35, 20
b = f'<rect x="{ox}" y="{oy}" width="{W*S}" height="{H*S}" fill="#fffaf0" stroke="{INK}" stroke-width="6"/>'
for x, y, d in walls:
    if d == "E" and x < W - 1: b += f'<line x1="{ox+(x+1)*S}" y1="{oy+y*S}" x2="{ox+(x+1)*S}" y2="{oy+(y+1)*S}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if d == "S" and y < H - 1: b += f'<line x1="{ox+x*S}" y1="{oy+(y+1)*S}" x2="{ox+(x+1)*S}" y2="{oy+(y+1)*S}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
b += f'<rect x="{ox-4}" y="{oy+6}" width="10" height="{S-12}" fill="#fffaf0"/><rect x="{ox+W*S-6}" y="{oy+(H-1)*S+6}" width="10" height="{S-12}" fill="#fffaf0"/>'
b += apple(ox + S/2, oy + S/2, 34) + fish(ox + W*S - S/2, oy + (H-.5)*S, 34)
page("Le labyrinthe", "Aide la pomme à trouver le chemin jusqu'au poisson. Avec le doigt d'abord, puis trace au crayon sans toucher les murs.",
     svg(700, 530, b), "Se repérer dans l'espace", "🧭")

# 40. Relier les points 1 à 8
pts = [(350, 40), (470, 190), (640, 200), (510, 320), (560, 500), (350, 400), (140, 500), (190, 320), (60, 200), (230, 190)]
b = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/><text x="{x+14}" y="{y-10}" font-size="30" font-family="Fredoka" fill="{C["bleu"]}">{i+1}</text>' for i, (x, y) in enumerate(pts))
page("Relie les points de 1 à 10", "Pars du 1, puis va au 2, au 3… jusqu'au 10. Reviens au 1. Quel dessin apparaît ? Colorie-le en jaune.",
     svg(700, 540, b), "Construire les premiers outils pour structurer sa pensée", "🔢")

# 41. L'intrus
rows = [("rond", "rond", "carre", "rond"), ("triangle", "etoile", "triangle", "triangle"), ("coeur", "coeur", "coeur", "rond")]
b = ""
for r, row in enumerate(rows):
    y = 90 + r * 170
    b += frame(15, y - 75, 670, 150, "#f4f7ff", "#d4ddff") + "".join(shape(k, 110 + j * 160, y, 90, fill=C[["rouge", "bleu", "rose"][r]]) for j, k in enumerate(row))
b += frame(15, 530, 670, 150, "#f4f7ff", "#d4ddff") + apple(110, 605, 40) + apple(270, 605, 40) + ball(430, 605, 40) + apple(590, 605, 40)
page("Trouve l'intrus", "Sur chaque ligne, un dessin n'est pas comme les autres. Barre-le. Dis pourquoi.",
     svg(700, 690, b), "Explorer des formes, trier", "🔷")

# 42. Symétrie
b = ""
for r, cells in enumerate([[1, 0, 0, 1, 1, 0, 1, 1, 0], [0, 1, 1, 1, 0, 0, 1, 0, 1]]):
    y0 = 20 + r * 280
    for k in range(18):
        cx, cy = 80 + (k % 6) * 75, y0 + (k // 6) * 75
        on = (k % 6) < 3 and cells[(k // 6) * 3 + (k % 6)]
        b += f'<rect x="{cx}" y="{cy}" width="75" height="75" fill="{C["bleu"] if on else "#fff"}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<line x1="305" y1="{y0-12}" x2="305" y2="{y0+237}" stroke="{C["rouge"]}" stroke-width="6" stroke-dasharray="12 8"/>'
page("Le miroir", "Le trait rouge est un miroir. Colorie de l'autre côté les cases qui sont en face, comme dans un miroir.",
     svg(700, 560, b), "Se repérer dans l'espace", "🪞")

# 43. Syllabes
mots = [("chat", 1, cat_ := None), ("pomme", 2, None), ("ballon", 2, None), ("poisson", 2, None), ("soleil", 2, None), ("étoile", 3, None)]
draw = {"chat": lambda x, y: ladybug(x, y, .8) if False else f'<text x="{x}" y="{y+22}" font-size="64" text-anchor="middle">🐱</text>',
        "pomme": lambda x, y: apple(x, y, 50), "ballon": lambda x, y: ball(x, y, 46), "poisson": lambda x, y: fish(x, y, 50),
        "soleil": lambda x, y: f'<text x="{x}" y="{y+22}" font-size="64" text-anchor="middle">☀️</text>', "étoile": lambda x, y: star(x, y, 70)}
b = ""
for i, (m, n, _) in enumerate(mots):
    y = 60 + i * 100
    b += frame(15, y - 45, 670, 90, "#fffaf0", "#ffe0a8") + draw[m](90, y) + f'<text x="170" y="{y+10}" font-size="26" font-family="Andika">{m}</text>'
    b += "".join(box(400 + j * 80, y - 25, 50) for j in range(3))
page("Je frappe les syllabes", "Dis le mot en frappant dans tes mains (pom-me : 2 frappes). Colorie une case par frappe.",
     svg(700, 640, b), "Langage oral : discriminer les sons", "👏")

# 44. Coloriage magique
zones = [("rect", 1), ("tri", 2), ("c1", 3), ("c2", 3), ("door", 4), ("sun", 2)]
b = (f'<rect x="170" y="260" width="360" height="270" fill="#fff" stroke="{INK}" stroke-width="5"/><text x="230" y="420" font-size="44" font-family="Fredoka" fill="#9aa0b4">1</text>'
     f'<polygon points="150,260 350,90 550,260" fill="#fff" stroke="{INK}" stroke-width="5"/><text x="340" y="220" font-size="44" font-family="Fredoka" fill="#9aa0b4">2</text>'
     f'<rect x="210" y="300" width="80" height="80" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="240" y="355" font-size="34" font-family="Fredoka" fill="#9aa0b4">3</text>'
     f'<rect x="410" y="300" width="80" height="80" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="440" y="355" font-size="34" font-family="Fredoka" fill="#9aa0b4">3</text>'
     f'<rect x="310" y="410" width="80" height="120" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="338" y="485" font-size="34" font-family="Fredoka" fill="#9aa0b4">4</text>'
     f'<circle cx="610" cy="80" r="55" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="598" y="94" font-size="38" font-family="Fredoka" fill="#9aa0b4">2</text>')
leg = "".join(f'<rect x="{30+i*170}" y="560" width="40" height="40" rx="8" fill="{c}" stroke="{INK}" stroke-width="2"/><text x="{80+i*170}" y="592" font-size="30" font-family="Fredoka">= {i+1}</text>' for i, c in enumerate([C["orange"], C["rouge"], C["bleu"], C["marron"]]))
page("Le coloriage magique", "Regarde le chiffre dans chaque partie, puis trouve sa couleur en bas. Colorie avec la bonne couleur.",
     svg(700, 620, b + leg), "Reconnaître les chiffres de 1 à 4", "🎨")

# 45. Les différences
def scene(x0, diff):
    o = frame(x0, 10, 330, 330, "#f4fbff", "#cfe3ff") + cloud(x0 + 220, 50, .7) + apple(x0 + 80, 250, 40)
    o += ball(x0 + 200, 260, 42, C["bleu"] if not diff else C["rouge"])
    if not diff: o += star(x0 + 80, 90, 50)
    o += fish(x0 + 170, 140, 36, C["orange"] if not diff else C["violet"])
    return o
page("Les 3 différences", "Regarde bien les 2 images. Trouve les 3 choses qui ne sont pas pareilles. Entoure-les sur l'image de droite.",
     svg(700, 360, scene(10, False) + scene(360, True)), "Observer, comparer", "🔍")

# 46. Dessus / dessous / à côté
b = (f'<rect x="200" y="200" width="300" height="25" rx="6" fill="{C["marron"]}"/><rect x="220" y="225" width="20" height="170" fill="{C["marron"]}"/><rect x="460" y="225" width="20" height="170" fill="{C["marron"]}"/>'
     f'<line x1="20" y1="395" x2="680" y2="395" stroke="{INK}" stroke-width="4"/>')
page("Dessus, dessous, à côté", "Écoute bien. Dessine une pomme SUR la table. Dessine un ballon SOUS la table. Dessine une étoile À CÔTÉ de la table.",
     svg(700, 420, b), "Se repérer dans l'espace : le vocabulaire", "🧭")

# 47. Graphisme : boucles
b = ""
for r in range(3):
    y = 90 + r * 160
    path = f"M40 {y+40} " + " ".join(f"c 30 0 40 -70 10 -70 c -30 0 -20 70 10 70 c 20 0 30 0 40 0" for _ in range(8))
    b += (f'<path d="{path}" stroke="{C["violet"]}" stroke-width="5" fill="none"/>' if r == 0 else f'<path d="{path}" stroke="#9aa0b4" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round" fill="none"/>')
page("Les boucles", "Repasse sur les boucles en suivant le modèle violet. Ne lève pas le crayon : ça tourne, ça monte, ça redescend.",
     svg(700, 520, b), "Graphisme : les boucles (préparent l'écriture)", "✏️")

# 48. Bilan
bilan = """<table class="pt" style="font-size:15px"><tr><th>Je sais…</th><th>😀</th><th>🙂</th><th>😐</th></tr>""" + "".join(
    f"<tr><td>{t}</td><td></td><td></td><td></td></tr>" for t in [
        "sortir d'un labyrinthe", "relier les points de 1 à 10", "trouver l'intrus et dire pourquoi", "colorier comme dans un miroir",
        "frapper les syllabes d'un mot", "colorier en suivant les chiffres", "trouver des différences", "placer dessus, dessous, à côté", "faire des boucles"]) + "</table>"
page("Mon bilan du cahier 5", "L'adulte lit chaque ligne. Yanis montre le smiley qui correspond, puis on le colorie ensemble.", bilan, "Bilan", "🏅")

cover5 = """<section class="pg prog"><div class="cover" style="margin-bottom:12px"><div class="cv-t">Cahier de Yanis · 5</div><div class="cv-s">Nouveaux défis · pages 39 à 48</div></div>
<h3>Ce qu'on travaille dans ce cahier</h3>
<table class="pt"><tr><th>Page</th><th>Exercice</th><th>Objectif MS</th></tr>
<tr><td>39</td><td>Labyrinthe</td><td>Se repérer, anticiper un chemin, tenir le crayon</td></tr>
<tr><td>40</td><td>Relier 1 à 10</td><td>Suite des nombres, reconnaître les chiffres</td></tr>
<tr><td>41</td><td>L'intrus</td><td>Trier, justifier (« parce que… »)</td></tr>
<tr><td>42</td><td>Le miroir</td><td>Symétrie sur quadrillage</td></tr>
<tr><td>43</td><td>Les syllabes</td><td>Conscience phonologique : frapper les syllabes</td></tr>
<tr><td>44</td><td>Coloriage magique</td><td>Associer chiffre et code couleur (1 à 4)</td></tr>
<tr><td>45</td><td>Les 3 différences</td><td>Observation fine, comparer</td></tr>
<tr><td>46</td><td>Dessus, dessous, à côté</td><td>Vocabulaire de l'espace, comprendre une consigne</td></tr>
<tr><td>47</td><td>Les boucles</td><td>Graphisme : boucles continues</td></tr>
<tr><td>48</td><td>Bilan</td><td>Faire le point avec Yanis</td></tr></table>
<h3>Planning sur 3 semaines</h3>
<table class="pt"><tr><th>Semaine</th><th>Séance A</th><th>Séance B</th><th>Séance C</th><th>Jeu du week-end</th></tr>
<tr><td>13</td><td>Labyrinthe (p. 39)</td><td>Relier 1 à 10 (p. 40)</td><td>Intrus (p. 41)</td><td>Parcours dans la maison avec un plan</td></tr>
<tr><td>14</td><td>Miroir avec un vrai miroir, puis p. 42</td><td>Syllabes en tapant des mains (p. 43)</td><td>Coloriage magique (p. 44)</td><td>Jeu « Jacques a dit » : dessus, dessous</td></tr>
<tr><td>15</td><td>Différences (p. 45)</td><td>Dessus / dessous (p. 46)</td><td>Boucles (p. 47)</td><td>Bilan (p. 48) et fête 🎉</td></tr></table>
<p class="tip">💡 Page 43 : chat = 1 frappe, pomme / ballon / poisson / soleil = 2, étoile = 3 (é-toi-le). Page 40 : le dessin est une étoile.</p></section>"""
(OUT / "cahier-yanis-ms-5.html").write_text(head.replace("counter-reset:p 1", "counter-reset:p 38") + f"<body>{cover5}{''.join(pages[N4:])}</body></html>", encoding="utf-8")
print("cahier 5:", len(pages) - N4 + 1, "pages")

# ================= CAHIER 6 : pages 49 à 58 (langage oral, expression) =================
N5 = len(pages)


PH = {"⚽": "un ballon", "🍎": "une pomme", "🚗": "une voiture", "🐟": "un poisson", "🌙": "la lune", "🦋": "un papillon",
      "😴": "un garçon qui dort", "🍽️": "une fille qui mange", "🏃": "un garçon qui court", "🛁": "une fille dans le bain", "🎨": "un enfant qui peint", "📖": "un enfant qui lit",
      "🥚": "un œuf", "🐣": "le poussin sort de l'œuf", "🐥": "un petit poussin", "🌱": "une graine qui pousse", "🌿": "une petite plante", "🌻": "un tournesol",
      "🐶": "un chien", "😀": "enfant content", "😢": "enfant triste", "😡": "enfant en colère", "😨": "enfant qui a peur", "😲": "enfant surpris",
      "🐘": "un éléphant", "🐭": "une souris", "🔥": "un feu", "🧊": "un glaçon", "🌞": "le jour, soleil", "🍓": "des fruits", "🐄": "des animaux", "👕": "des vêtements", "🍳": "une cuisine"}


def em(e, x, y, s=90):
    if e == "🐱":
        return f'<text x="{x}" y="{y+s*.35}" font-size="{s}" text-anchor="middle">{e}</text>'
    d = PH.get(e, e); w = s * 1.6
    return (f'<rect x="{x-w/2}" y="{y-s/2}" width="{w}" height="{s}" rx="8" fill="#f3f4f8" stroke="#9aa0b4" stroke-width="2" stroke-dasharray="6 5"/>'
            f'<text x="{x}" y="{y-4}" font-size="{max(11,s/6)}" font-family="Andika" text-anchor="middle" fill="#6b7080">🖼️ Image :</text>'
            f'<text x="{x}" y="{y+s/6}" font-size="{max(11,s/6)}" font-family="Andika" text-anchor="middle" fill="{INK}">{d}</text>')


def cards(items, cols=3, w=210, h=170, s=90, lab=True):
    o = ""
    for i, (e, t) in enumerate(items):
        x, y = 10 + (i % cols) * (w + 20), 10 + (i // cols) * (h + 20)
        o += frame(x, y, w, h, "#fff", "#d9def0") + em(e, x + w / 2, y + h / 2 - (12 if lab else 0), s)
        if lab and t:
            o += f'<text x="{x+w/2}" y="{y+h-14}" font-size="20" font-family="Andika" text-anchor="middle" fill="#6b7080">{t}</text>'
    return o


def modele(t):
    return f'<p class="tip" style="font-size:17px;margin-top:10px">💬 Phrase modèle : <b>{t}</b></p>'


page("Je dis : un, une", "Montre chaque image. Yanis dit la phrase entière : « C'est un ballon. » « C'est une pomme. » Pas juste « ballon ».",
     svg(700, 380, cards([("⚽", ""), ("🍎", ""), ("🚗", ""), ("🐟", ""), ("🌙", ""), ("🦋", "")], lab=False)) + modele("C'est un… / C'est une…"),
     "Langage oral : vocabulaire et petits mots (déterminants)", "🗣️")

page("Qui fait quoi ?", "Pour chaque image, Yanis dit qui fait quoi, avec une phrase complète.",
     svg(700, 380, cards([("😴", "dormir"), ("🍽️", "manger"), ("🏃", "courir"), ("🛁", "se laver"), ("🎨", "dessiner"), ("📖", "lire")])) + modele("Le garçon dort. / La fille mange."),
     "Langage oral : faire des phrases (sujet + verbe)", "🗣️")

b = ""
for i, (dx, dy, t) in enumerate([(0, -70, "sur"), (0, 60, "dans"), (110, 0, "à côté de"), (0, 110, "sous"), (-25, -10, "derrière"), (0, 20, "devant")]):
    x, y = 10 + (i % 3) * 230, 10 + (i // 3) * 230
    b += frame(x, y, 210, 210, "#fff", "#d9def0")
    bx, by = x + 90, y + 100
    if t == "dans":
        b += em("🐱", bx, by - 10, 60) + f'<rect x="{bx-48}" y="{by}" width="96" height="60" fill="#e9c38b" stroke="{INK}" stroke-width="3"/>'
    elif t == "derrière":
        b += em("🐱", bx + 30, by - 30, 60) + f'<rect x="{bx-48}" y="{by-20}" width="96" height="80" fill="#e9c38b" stroke="{INK}" stroke-width="3"/>'
    else:
        b += f'<rect x="{bx-48}" y="{by-20}" width="96" height="80" fill="#e9c38b" stroke="{INK}" stroke-width="3"/>' + em("🐱", bx + dx, by + dy - 10, 60)
page("Où est le chat ?", "Demande : « Où est le chat ? » Yanis répond avec une phrase : « Le chat est sur la boîte. »",
     svg(700, 460, b) + modele("Le chat est sur / sous / dans / à côté de / devant / derrière la boîte."),
     "Langage oral : les mots de l'espace", "🗣️")

b = ""
for r, seq in enumerate([["🥚", "🐣", "🐥"], ["🌱", "🌿", "🌻"]]):
    for j, e in enumerate(seq):
        x, y = 10 + j * 230, 10 + r * 230
        b += frame(x, y, 210, 210, "#fffaf0", "#ffe0a8") + em(e, x + 105, y + 95, 100) + f'<text x="{x+105}" y="{y+195}" font-size="20" font-family="Fredoka" text-anchor="middle">{["d\'abord", "ensuite", "à la fin"][j]}</text>'
page("Je raconte en 3 images", "Yanis raconte chaque histoire avec « d'abord », « ensuite », « à la fin ». Aide-le avec des questions, puis laisse-le recommencer seul.",
     svg(700, 460, b) + modele("D'abord il y a un œuf. Ensuite le poussin sort. À la fin c'est un petit poussin."),
     "Langage oral : raconter dans l'ordre", "🗣️")

page("Les devinettes", "Lis une devinette, Yanis trouve. Puis c'est lui qui fait deviner : il donne 3 indices (couleur, forme, à quoi ça sert).",
     '<div class="story" style="font-size:20px"><p>🍌 Je suis jaune, long, et on m\'épluche pour me manger. Qui suis-je ?</p><p>🚒 Je suis rouge, j\'ai une sirène et une grande échelle. Qui suis-je ?</p><p>🐘 Je suis très gros, gris, et j\'ai une trompe. Qui suis-je ?</p><p>☂️ On m\'ouvre quand il pleut. Qui suis-je ?</p></div>'
     + svg(700, 200, cards([("🍎", "à toi !"), ("🐶", "à toi !"), ("⚽", "à toi !")], h=170))
     + modele("C'est rouge, c'est rond, ça se mange. Qu'est-ce que c'est ?"),
     "Langage oral : décrire avec des mots précis", "🗣️")

page("Comment il se sent ?", "Montre chaque visage. Yanis dit l'émotion, puis pourquoi : « Il est triste parce que… ». Ensuite : « Et toi, quand es-tu content ? »",
     svg(700, 380, cards([("😀", "content"), ("😢", "triste"), ("😡", "en colère"), ("😨", "a peur"), ("😲", "surpris"), ("😴", "fatigué")])) + modele("Il est triste parce qu'il a perdu son ballon."),
     "Langage oral : dire ses émotions, utiliser « parce que »", "🗣️")

page("Les contraires", "Montre les 2 images. Yanis complète la phrase de l'adulte avec le mot contraire.",
     svg(700, 380, cards([("🐘", "grand"), ("🐭", "…"), ("🔥", "chaud"), ("🧊", "…"), ("🌞", "jour"), ("🌙", "…")])) + modele("L'éléphant est grand, la souris est… petite !"),
     "Langage oral : vocabulaire, les contraires", "🗣️")

page("Je cherche des mots", "Jeu rapide : « Dis-moi 3 fruits ! » Yanis dessine ou colle une gommette par mot trouvé. Puis 3 animaux, 3 vêtements, 3 choses de la cuisine.",
     svg(700, 460, "".join(frame(10 + (i % 2) * 345, 10 + (i // 2) * 225, 330, 210, "#f4f7ff", "#d4ddff") + em(e, 10 + (i % 2) * 345 + 60, 10 + (i // 2) * 225 + 60, 60)
                          + f'<text x="{10+(i%2)*345+110}" y="{10+(i//2)*225+80}" font-size="26" font-family="Fredoka">{t}</text>' + "".join(box(10 + (i % 2) * 345 + 40 + k * 95, 10 + (i // 2) * 225 + 120, 70) for k in range(3))
                          for i, (e, t) in enumerate([("🍓", "les fruits"), ("🐄", "les animaux"), ("👕", "les vêtements"), ("🍳", "la cuisine")]))),
     "Langage oral : trouver et ranger les mots", "🗣️")

page("Mon week-end", "Yanis dessine ce qu'il a fait. Puis il raconte, l'adulte écrit ses phrases exactement, et relit à voix haute.",
     svg(700, 330, frame(10, 10, 680, 310, "#fff", "#d9def0")) + '<div style="font-family:Andika;font-size:17px;line-height:2.1">Yanis raconte : ' + "<br>" + "…" * 70 + "<br>" + "…" * 70 + "<br>" + "…" * 70 + "</div>",
     "Langage oral : raconter un moment vécu (dictée à l'adulte)", "🗣️")

conseils = '<div class="story" style="font-size:16px;line-height:1.55"><h2>Aider Yanis à parler, chaque jour</h2><p>🔁 <b>Reformuler sans corriger</b> : il dit « moi a mangé gâteau » → « Ah oui, tu as mangé un gâteau ! ». Ne pas lui faire répéter.</p><p>❓ <b>Questions ouvertes</b> : « Qu\'est-ce que tu as fait ? » plutôt que « C\'était bien ? » (oui / non).</p><p>⏳ <b>Lui laisser le temps</b> de finir sa phrase, sans terminer à sa place.</p><p>➕ <b>Ajouter un mot</b> : il dit « voiture » → « Une voiture rouge ! ».</p><p>📚 <b>Lire chaque soir</b> et lui demander de raconter la fin.</p><p>📵 Moins d\'écrans, plus de conversation à table et en voiture.</p></div>'
conseils += '<table class="pt" style="font-size:14px;margin-top:10px"><tr><th>Yanis sait…</th><th>😀</th><th>🙂</th><th>😐</th></tr>' + "".join(f"<tr><td>{t}</td><td></td><td></td><td></td></tr>" for t in [
    "dire « c'est un / une… »", "faire une phrase avec qui fait quoi", "dire où est un objet", "raconter 3 images dans l'ordre", "décrire un objet avec 3 indices", "dire une émotion avec « parce que »", "raconter son week-end"]) + "</table>"
conseils += '<p class="tip">🩺 Si les difficultés persistent (phrases très courtes à 4 ans, difficile à comprendre pour les autres), en parler à la maîtresse et au médecin : un bilan chez l\'orthophoniste peut beaucoup aider.</p>'
page("Conseils et bilan", "Pour les parents : à lire avant de commencer. Le bilan se remplit après 3 semaines.", conseils, "Bilan", "🏅")

cover6 = """<section class="pg prog"><div class="cover" style="margin-bottom:12px"><div class="cv-t">Cahier de Yanis · 6</div><div class="cv-s">Je parle, je raconte · pages 49 à 58</div></div>
<h3>Un cahier qui se fait surtout à l'oral</h3><p class="intro">Ici Yanis n'écrit presque pas : il <b>parle</b>. L'adulte montre, pose une question, attend, puis reprend la réponse en phrase complète. Programme MS (langage oral) : parler en phrases, enrichir le vocabulaire, raconter, décrire, dire ses émotions.</p>
<table class="pt"><tr><th>Page</th><th>Activité</th><th>Ce qu'on travaille</th></tr>
<tr><td>49</td><td>C'est un… / une…</td><td>Phrase complète, déterminants</td></tr><tr><td>50</td><td>Qui fait quoi ?</td><td>Sujet + verbe</td></tr>
<tr><td>51</td><td>Où est le chat ?</td><td>Sur, sous, dans, devant, derrière, à côté</td></tr><tr><td>52</td><td>Raconter 3 images</td><td>D'abord, ensuite, à la fin</td></tr>
<tr><td>53</td><td>Devinettes</td><td>Décrire avec précision</td></tr><tr><td>54</td><td>Les émotions</td><td>Dire ce qu'on ressent, « parce que »</td></tr>
<tr><td>55</td><td>Les contraires</td><td>Vocabulaire</td></tr><tr><td>56</td><td>Je cherche des mots</td><td>Trouver et classer des mots</td></tr>
<tr><td>57</td><td>Mon week-end</td><td>Raconter un moment vécu</td></tr><tr><td>58</td><td>Conseils et bilan</td><td>Pour les parents</td></tr></table>
<h3>Rythme</h3><p class="tip">🗓️ Une page par jour, 10 minutes, et la refaire plusieurs fois dans la semaine (il progresse en répétant). Lire d'abord la page 58.</p></section>"""
(OUT / "cahier-yanis-ms-6.html").write_text(head.replace("counter-reset:p 1", "counter-reset:p 48") + f"<body>{cover6}{''.join(pages[N5:])}</body></html>", encoding="utf-8")
print("cahier 6:", len(pages) - N5 + 1, "pages")
