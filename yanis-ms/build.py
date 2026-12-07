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

# ---------- programme ----------
prog = """<section class="pg prog"><div class="cover"><div class="cv-t">Cahier de Yanis</div><div class="cv-s">Moyenne section · Programme d'apprentissage à la maison</div></div>
<p class="intro">Ce cahier suit le <b>programme de l'école maternelle (cycle 1)</b> de l'Éducation nationale, appliqué dans toutes les écoles, dont celles de l'académie de Versailles. Il complète ce que Yanis fait en classe, sans le remplacer. <b>Séances courtes (10 à 15 min)</b>, dans le jeu, quand Yanis est disponible et en forme : on s'arrête dès qu'il est fatigué. On félicite l'effort plus que le résultat.</p>
<table class="pt"><tr><th>Domaine du programme</th><th>Ce qu'on vise en MS</th><th>Pages</th></tr>
<tr><td>🔢 Construire les premiers outils pour structurer sa pensée : nombres</td><td>Dire la suite des nombres jusqu'à 10 et plus ; dénombrer jusqu'à 5-6 ; associer quantité et chiffre ; ajouter un, enlever un ; composer un petit nombre (3 = 2 + 1).</td><td>5, 8, 9, 10, 11</td></tr>
<tr><td>🔷 Explorer formes, grandeurs et suites organisées</td><td>Nommer rond, carré, triangle, rectangle ; trier et reconnaître une forme quelle que soit sa taille ; continuer un algorithme de 2 puis 3 éléments.</td><td>2, 3, 6, 7</td></tr>
<tr><td>🎨 Activités artistiques</td><td>Nommer les couleurs ; découvrir les mélanges (secondaires) ; colorier en respectant les contours.</td><td>4, 5</td></tr>
<tr><td>✏️ Graphisme, écriture</td><td>Tenir le crayon (pince) ; tracer les chiffres 1 à 5 dans le bon sens ; écrire son prénom.</td><td>9</td></tr>
<tr><td>📖 Mobiliser le langage</td><td>Écouter une histoire, répondre à des questions, remettre 4 images dans l'ordre, raconter avec ses mots.</td><td>12, 13</td></tr></table>
<h3>Planning sur 6 semaines (3 à 4 séances par semaine)</h3>
<table class="pt"><tr><th>Semaine</th><th>Séance A</th><th>Séance B</th><th>Séance C</th><th>Jeu du week-end</th></tr>
<tr><td>1</td><td>Formes : je colorie (p. 2)</td><td>Compter jusqu'à 5 avec des objets</td><td>Histoire de Nino (p. 12)</td><td>Chasse aux ronds et carrés dans la maison</td></tr>
<tr><td>2</td><td>Formes : je relie (p. 3)</td><td>Je compte et j'entoure (p. 8)</td><td>Images dans l'ordre (p. 13)</td><td>Jeu de l'oie avec un dé (1 à 3)</td></tr>
<tr><td>3</td><td>Mélange de peinture (p. 4)</td><td>Colliers de perles (p. 6), avec de vraies perles</td><td>Écrire 1, 2, 3 (p. 9)</td><td>Enfiler un vrai collier avec un motif</td></tr>
<tr><td>4</td><td>Colorie selon le code (p. 5)</td><td>J'ajoute (p. 10), avec des jetons</td><td>Écrire 4, 5 (p. 9)</td><td>Mettre la table : 1 assiette par personne</td></tr>
<tr><td>5</td><td>Collier de formes (p. 7)</td><td>J'enlève (p. 11), avec des gâteaux</td><td>Raconter Nino à papa ou maman</td><td>Bataille de cartes (1 à 6)</td></tr>
<tr><td>6</td><td>Bilan : refaire une page réussie</td><td>Bilan : jeux de nombres</td><td>Choisir une nouvelle histoire</td><td>Fête des réussites 🎉</td></tr></table>
<p class="tip">💡 Toujours manipuler avant d'écrire : jetons, perles, Lego, fruits. Pour chaque page, entourez le smiley en bas : 😀 réussi seul, 🙂 avec aide, 😐 à revoir.</p></section>"""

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

html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Cahier de Yanis - MS</title>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&family=Andika&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{prog}{''.join(pages)}</body></html>"""
(OUT / "cahier-yanis-ms.html").write_text(html, encoding="utf-8")
print("html ok", len(pages) + 1, "pages")
