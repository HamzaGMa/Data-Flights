"""Cahier d'éveil de Yasmine (2 ans) : HTML imprimable, PDF via Playwright."""
import math, pathlib
OUT = pathlib.Path(__file__).parent
INK = "#2b2d42"
C = {"rouge": "#e63946", "bleu": "#3a86ff", "jaune": "#ffbe0b", "orange": "#fb8500", "rose": "#ff8fab", "violet": "#8e44ad", "marron": "#8d5524", "feuille": "#7cb342"}


def svg(w, h, b):
    return f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">{b}</svg>'


def dash(d, sw=6, col="#9aa0b4"):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="3 14" stroke-linecap="round"/>'


pages = []


def page(title, consigne, body, astuce, icon):
    pages.append(f'''<section class="pg"><header><span class="dom">{icon}</span><span class="nm">Yasmine · le ............</span></header>
<h1>{title}</h1><p class="cons">👩 {consigne}</p><div class="body">{body}</div><p class="tip">💡 {astuce}</p>
<footer><span>J'ai aimé</span><i>😀</i><span>Un peu</span><i>🙂</i><span>Pas encore</span><i>😴</i></footer></section>''')


def sun(x, y, r=60):
    rays = "".join(f'<line x1="{x+math.cos(a)*(r+12)}" y1="{y+math.sin(a)*(r+12)}" x2="{x+math.cos(a)*(r+40)}" y2="{y+math.sin(a)*(r+40)}" stroke="{C["jaune"]}" stroke-width="10" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["jaune"]}" stroke="{INK}" stroke-width="4"/>'


def apple(x, y, r=60, fill=C["rouge"]):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x} {y-r} q4 -{r*.35} {r*.25} -{r*.4}" stroke="{C["marron"]}" stroke-width="7" fill="none"/>'
            f'<ellipse cx="{x+r*.3}" cy="{y-r*1.15}" rx="{r*.25}" ry="{r*.12}" fill="{C["feuille"]}"/>')


def fish(x, y, s=1, fill="#fff"):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="95" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<polygon points="140,0 230,-80 230,80" fill="{fill}" stroke="{INK}" stroke-width="5"/><circle cx="-85" cy="-25" r="14" fill="{INK}"/>'
            f'<path d="M-130 30 q20 15 40 0" stroke="{INK}" stroke-width="4" fill="none"/></g>')


def ball(x, y, r=110, fill="#fff"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{x-r} {y} Q{x} {y-r*.5} {x+r} {y}" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'<path d="M{x} {y-r} Q{x-r*.5} {y} {x} {y+r}" stroke="{INK}" stroke-width="5" fill="none"/>')


def cat(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><polygon points="-55,-40 -40,-95 -10,-55" fill="#ffd8a8" stroke="{INK}" stroke-width="4"/>'
            f'<polygon points="55,-40 40,-95 10,-55" fill="#ffd8a8" stroke="{INK}" stroke-width="4"/><circle cx="0" cy="0" r="62" fill="#ffd8a8" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-22" cy="-10" r="8" fill="{INK}"/><circle cx="22" cy="-10" r="8" fill="{INK}"/><polygon points="-8,10 8,10 0,20" fill="{C["rose"]}"/>'
            + "".join(f'<line x1="{sx*15}" y1="{18+dy}" x2="{sx*60}" y2="{12+dy*2}" stroke="{INK}" stroke-width="3"/>' for sx in (-1, 1) for dy in (0, 10)) + '</g>')


def car(x, y, s=1, fill=C["bleu"]):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-25" width="180" height="55" rx="16" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-50 -25 L-30 -65 L35 -65 L55 -25Z" fill="{fill}" stroke="{INK}" stroke-width="4"/><rect x="-25" y="-58" width="25" height="28" fill="#dff1ff"/><rect x="8" y="-58" width="28" height="28" fill="#dff1ff"/>'
            f'<circle cx="-50" cy="32" r="22" fill="{INK}"/><circle cx="50" cy="32" r="22" fill="{INK}"/></g>')


# 1. Gribouillis
page("Je gribouille", "Donne une grosse craie. Laisse Yasmine remplir le grand rond comme elle veut. Dis : « Tu tournes, tu tournes ! »",
     svg(600, 560, f'<circle cx="300" cy="280" r="250" fill="#fff" stroke="{C["violet"]}" stroke-width="8"/>'),
     "À 2 ans, le gribouillis est normal et précieux : il prépare la tenue du crayon. Pas de « dépasse pas ».", "✏️ Graphisme")

# 2. Gommettes coccinelle
b = f'<ellipse cx="300" cy="300" rx="230" ry="200" fill="{C["rouge"]}" stroke="{INK}" stroke-width="6"/><line x1="300" y1="100" x2="300" y2="500" stroke="{INK}" stroke-width="6"/>'
b += f'<circle cx="300" cy="95" r="70" fill="{INK}"/><circle cx="275" cy="80" r="10" fill="#fff"/><circle cx="325" cy="80" r="10" fill="#fff"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' for x, y in [(190, 230), (410, 230), (170, 360), (430, 360), (230, 450), (370, 450)])
page("Les points de la coccinelle", "Colle une grosse gommette noire sur chaque rond blanc. Compte avec elle : « un, deux… » sans attendre qu'elle compte seule.",
     svg(600, 560, b), "Gommettes de 2 à 3 cm. Décoller une gommette, c'est déjà un vrai exercice de la pince des doigts.", "🖐️ Motricité fine")

# 3. Pluie
b = "".join(f'<circle cx="{x}" cy="90" r="{r}" fill="#dbe7ff" stroke="{INK}" stroke-width="5"/>' for x, r in [(170, 70), (270, 95), (390, 85), (480, 60)])
b += f'<rect x="120" y="90" width="400" height="70" fill="#dbe7ff"/><line x1="105" y1="160" x2="540" y2="160" stroke="{INK}" stroke-width="5"/>'
b += "".join(dash(f"M{x} 190 L{x} 500", 8, C["bleu"]) for x in range(150, 520, 60))
page("Il pleut !", "Avec le doigt puis un gros feutre bleu, fais tomber la pluie : du nuage vers le bas. Dis « plic, ploc ! »",
     svg(640, 540, b), "Traits du haut vers le bas. Si elle fait des ronds, ce n'est pas grave : on montre une fois, on ne force pas.", "✏️ Graphisme")

# 4. Empreintes de doigts : pommier
b = f'<rect x="270" y="330" width="70" height="210" rx="10" fill="{C["marron"]}" stroke="{INK}" stroke-width="5"/>'
b += f'<circle cx="305" cy="230" r="200" fill="#d8efc4" stroke="{INK}" stroke-width="6"/>'
page("Les pommes du pommier", "Trempe le bout du doigt dans la peinture rouge et pose des pommes partout sur l'arbre. Tap, tap, tap !",
     svg(610, 550, b), "Peinture lavable au doigt, tablier, et une seule couleur à la fois. Nomme : « rouge, comme la pomme ».", "🎨 Arts")

# 5. Colorier le ballon
page("Mon gros ballon", "Choisis avec Yasmine une couleur. Elle colorie le ballon. Dis le nom de la couleur plusieurs fois.",
     svg(600, 560, ball(300, 280, 240)), "À cet âge on ne demande pas de rester dans le trait : on découvre la couleur et le geste.", "🎨 Couleurs")

# 6. Imagier
b = sun(150, 140, 55) + apple(450, 150, 70) + cat(150, 430, 1.1) + car(450, 440, 1.1)
page("Montre-moi…", "Demande : « Où est le chat ? Montre-moi la pomme ! » Puis montre une image et demande : « C'est quoi ? »",
     svg(600, 580, b), "Montrer avant de dire : c'est normal de comprendre beaucoup plus de mots qu'on n'en dit. Répète le mot, ne corrige pas.", "🗣️ Langage")

# 7. Grand / petit
b = ball(180, 300, 150, C["rouge"]) + ball(470, 380, 60, C["rouge"]) + apple(170, 540 - 0, 0) if False else ball(190, 280, 160, "#ffd6da") + ball(480, 380, 60, "#ffd6da")
page("Le grand et le petit", "Montre le GRAND ballon (grosse voix), puis le petit ballon (petite voix). Ensuite, à elle de montrer.",
     svg(640, 480, b), "Jouer aussi avec de vrais objets : grande cuillère, petite cuillère ; chaussure de papa, chaussure de Yasmine.", "🔢 Comparer")

# 8. Un / beaucoup
b = f'<rect x="10" y="10" width="290" height="420" rx="24" fill="#fff8e6" stroke="#ffe0a8" stroke-width="4"/><rect x="340" y="10" width="290" height="420" rx="24" fill="#fff8e6" stroke="#ffe0a8" stroke-width="4"/>'
b += apple(155, 230, 60)
b += "".join(apple(400 + (i % 3) * 80, 100 + (i // 3) * 95, 30) for i in range(9))
b += f'<text x="155" y="400" font-size="34" text-anchor="middle" font-family="Fredoka">une</text><text x="485" y="400" font-size="34" text-anchor="middle" font-family="Fredoka">beaucoup</text>'
page("Une ou beaucoup ?", "« Ici, il y a UNE pomme. Là, il y a BEAUCOUP de pommes ! » Puis : « Montre-moi beaucoup. »",
     svg(640, 440, b), "À 2 ans on ne compte pas encore : on sent la différence entre un, deux et beaucoup. Utiliser les mots à table (« encore un ? »).", "🔢 Quantités")

# 9. Boules de pâte à modeler
b = f'<path d="M300 60 Q250 200 160 330 M300 60 Q360 200 440 320" stroke="{C["feuille"]}" stroke-width="10" fill="none"/>'
b += f'<ellipse cx="330" cy="60" rx="60" ry="26" fill="{C["feuille"]}" stroke="{INK}" stroke-width="4"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="70" fill="#fff" stroke="{INK}" stroke-width="5" stroke-dasharray="10 8"/>' for x, y in [(160, 400), (440, 390)])
page("Les cerises", "Roule avec Yasmine deux boules de pâte à modeler rouge et écrase-les sur les cerises.",
     svg(600, 500, b), "Rouler entre les mains, écraser avec la paume : excellent pour la force des mains. Ne jamais laisser seule (petits morceaux).", "🖐️ Motricité fine")

# 10. Papier déchiré
page("Le poisson multicolore", "Déchirez ensemble des petits bouts de papier de couleur. Mets de la colle dans le poisson, Yasmine pose les morceaux.",
     svg(640, 420, fish(260, 210, 1.15)), "Déchirer (pas découper) : c'est l'âge des doigts, pas des ciseaux. Colle en bâton, l'adulte encolle.", "🖐️ Motricité fine")

# 11. Chemin
b = f'<path d="M80 460 C 160 200, 330 520, 400 280 S 560 120, 560 120" stroke="#ffe7b3" stroke-width="80" fill="none" stroke-linecap="round"/>'
b += dash("M80 460 C 160 200, 330 520, 400 280 S 560 120, 560 120", 7, C["orange"]) + cat(560, 110, .7) + apple(80, 470, 40)
page("Le chemin du chat", "Avec le doigt, suis le chemin de la pomme jusqu'au chat. Puis avec un gros crayon.",
     svg(640, 560, b), "Le doigt d'abord, puis le crayon. Chemin large : réussir est plus important que la précision.", "✏️ Graphisme")

# 12. Bilan d'observation
rows = ["Dit des mots et commence à les assembler (« encore lait »)", "Montre l'image quand on la nomme", "Gribouille avec plaisir", "Pose une gommette sur un rond",
        "Fait la différence grand / petit", "Comprend une consigne simple (« donne-moi la balle »)", "Tourne les pages d'un livre cartonné", "Empile 4 à 6 cubes"]
bil = '<table class="pt"><tr><th>J\'observe que Yasmine…</th><th>Oui</th><th>Parfois</th><th>Pas encore</th></tr>' + "".join(f"<tr><td>{r}</td><td></td><td></td><td></td></tr>" for r in rows) + "</table>"
bil += '<p class="tip">Ce ne sont pas des notes : chaque enfant avance à son rythme. En cas de doute (langage, regard, marche), en parler au médecin ou à la PMI.</p>'
page("Ce que j'observe", "L'adulte coche, sans tester Yasmine : on observe pendant le jeu, sur plusieurs jours.", bil, "Refaire ce tableau dans 3 mois et comparer.", "🏅 Bilan")

cover = """<section class="pg prog"><div class="cover"><div class="cv-t">Cahier d'éveil de Yasmine</div><div class="cv-s">2 ans · jouer, toucher, parler · 12 activités</div></div>
<h3>Ce qui est adapté à 2 ans</h3>
<p class="intro">Avant l'école : il n'y a pas de programme scolaire, mais des repères de développement (carnet de santé, PMI). À 2 ans, on apprend en <b>jouant, en manipulant et en parlant</b>, jamais par des « exercices » à réussir.</p>
<table class="pt"><tr><th style="width:28%">Domaine</th><th>Repères vers 2 ans</th><th style="width:26%">Pages</th></tr>
<tr><td>🗣️ Langage</td><td>Comprend beaucoup de mots et des consignes simples ; dit plusieurs dizaines de mots ; commence à en assembler deux.</td><td>Montre-moi (6), une/beaucoup (8)</td></tr>
<tr><td>✏️ Graphisme</td><td>Gribouille, fait des traits et des ronds qui tournent ; tient le crayon à pleine main.</td><td>Gribouillis (1), pluie (3), chemin (11)</td></tr>
<tr><td>🖐️ Motricité fine</td><td>Pince pouce-index ; décolle, pose, déchire, roule, écrase.</td><td>Gommettes (2), cerises (9), poisson (10)</td></tr>
<tr><td>🎨 Couleurs, arts</td><td>Découvre les couleurs (les nommer viendra plus tard) ; peinture au doigt.</td><td>Pommier (4), ballon (5)</td></tr>
<tr><td>🔢 Premières notions</td><td>Grand / petit ; un / beaucoup ; « encore » ; encastrer, empiler.</td><td>Grand-petit (7), une/beaucoup (8)</td></tr></table>
<h3>Comment s'en servir</h3>
<p class="tip">⏱️ 5 à 10 minutes, quand elle est reposée. On arrête dès qu'elle n'a plus envie.<br>🧸 Faire d'abord avec de vrais objets, puis la page.<br>🔁 Refaire une page plusieurs fois, c'est bien : elle aime répéter.<br>⚠️ Toujours un adulte à côté : gommettes, pâte à modeler et bouchons de feutres vont à la bouche.<br>💬 Parler beaucoup : nommer ce qu'elle fait, sans la corriger.</p>
<h3>Idées pour Yanis</h3><p class="intro">Yanis peut « faire la maîtresse » : montrer la pluie, compter les points de la coccinelle avec sa sœur.</p></section>"""

css = f"""@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Fredoka,sans-serif;color:{INK};counter-reset:p}}
.pg{{width:210mm;height:297mm;padding:12mm 13mm;page-break-after:always;display:flex;flex-direction:column;position:relative;overflow:hidden}}
header{{display:flex;justify-content:space-between;align-items:center;font-size:14px}}.dom{{background:#fdeef4;color:#be185d;border-radius:20px;padding:4px 12px;font-weight:600}}.nm{{color:#555}}
h1{{font-size:34px;margin:10px 0 4px;font-weight:600}}.cons{{background:#fff7e6;border-left:6px solid #ffbe0b;border-radius:10px;padding:10px 14px;font-family:Andika,sans-serif;font-size:16px;margin:6px 0 10px}}
.body{{flex:1;display:flex;flex-direction:column;justify-content:center}}
footer{{display:flex;gap:10px;align-items:center;justify-content:center;font-size:14px;color:#666;border-top:2px dashed #e2e5ef;padding-top:8px}}footer i{{font-style:normal;font-size:22px;margin-right:12px}}
.cover{{background:linear-gradient(120deg,#ff8fab,#c084fc 55%,#60a5fa);border-radius:20px;color:#fff;padding:28px}}.cv-t{{font-size:40px;font-weight:600}}.cv-s{{font-size:18px}}
.intro{{font-family:Andika,sans-serif;font-size:14.5px;line-height:1.5}}.prog h3{{margin:14px 0 6px}}
.pt{{width:100%;border-collapse:collapse;font-family:Andika,sans-serif;font-size:13.5px;margin-bottom:10px}}.pt th{{background:#fdeef4;text-align:left;padding:7px;font-family:Fredoka}}.pt td{{border-bottom:1px solid #e5e7f0;padding:8px;vertical-align:top}}
.tip{{font-family:Andika,sans-serif;font-size:14px;background:#f5f0ff;border-radius:10px;padding:10px 12px;margin:8px 0;line-height:1.55}}
.pg:not(.prog)::after{{content:counter(p);counter-increment:p;position:absolute;bottom:6mm;right:10mm;font-size:12px;color:#999}}"""
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Cahier d'éveil de Yasmine</title>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&family=Andika&display=swap" rel="stylesheet"><style>{css}</style></head><body>{cover}{''.join(pages)}</body></html>"""
(OUT / "cahier-yasmine-2ans.html").write_text(html, encoding="utf-8")
print(len(pages) + 1, "pages")

# ================= CAHIER 2 : chiffres, lettres, bases =================
pages.clear()


def big(ch, x, y, size=380, col="#c7cbe0", fill="none"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-family="Fredoka" font-weight="600" text-anchor="middle" fill="{fill}" '
            f'stroke="{col}" stroke-width="14" stroke-linejoin="round">{ch}</text>')


def gom(x, y, r=26, col="#fff"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>'


# Y de Yasmine
b = f'<path d="M140 60 L300 240 L460 60 M300 240 L300 430" stroke="#ffc2d4" stroke-width="90" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' + "".join(gom(x, y) for x, y in [(150, 72), (225, 155), (450, 72), (375, 155), (300, 245), (300, 335), (300, 420)])
page("Le Y de Yasmine", "Montre la lettre : « C'est le Y de Yasmine ! » Elle passe le doigt dessus, puis colle une gommette sur chaque rond.",
     svg(600, 460, b), "À 2 ans on ne demande pas de reconnaître les lettres : on les rencontre. La 1re qui compte, c'est celle de son prénom.", "🔤 Lettres")

# Prénom
b = "".join(f'<rect x="{10+i*84}" y="60" width="76" height="110" rx="14" fill="{c}" opacity=".25"/>' + big(l, 48 + i * 84, 150, 100, INK, "#fff")
            for i, (l, c) in enumerate(zip("YASMINE", [C["rose"], C["jaune"], C["bleu"], C["orange"], C["violet"], C["rouge"], C["feuille"]])))
b += f'<text x="300" y="260" font-size="22" font-family="Andika" text-anchor="middle" fill="{INK}">Colorie chaque lettre de sa couleur</text>'
b += "".join(big(l, 48 + i * 84, 420, 100, "#c7cbe0") for i, l in enumerate("YASMINE"))
page("Mon prénom", "Lis le prénom en montrant chaque lettre du doigt. En bas, Yasmine colorie les lettres comme elle veut.",
     svg(600, 460, b), "Afficher son prénom sur sa chambre, son verre, son porte-manteau : elle le reconnaîtra comme une image.", "🔤 Lettres")


def numpage(n, obj, label):
    b = big(str(n), 140, 330, 360, C["bleu"], "#e0ecff")
    pos = [[(450, 230)], [(400, 160), (500, 300)], [(400, 120), (500, 230), (400, 340)]][n - 1]
    b += "".join(obj(x, y) for x, y in pos)
    b += f'<text x="300" y="440" font-size="40" font-family="Fredoka" text-anchor="middle" fill="{INK}">{label}</text>'
    return svg(600, 460, b)


page("Un", "Passe le doigt sur le 1. Montre : « UNE pomme. » Touche la pomme en disant « un ! »", numpage(1, lambda x, y: apple(x, y, 70), "1 pomme"),
     "Montrer 1 doigt en même temps. Toute la journée : « un biscuit, une chaussure ».", "🔢 Chiffres")
page("Deux", "Passe le doigt sur le 2. Touche chaque ballon : « un, deux ! » Montre 2 doigts.", numpage(2, lambda x, y: ball(x, y, 60, "#ffd6da"), "2 ballons"),
     "Deux, c'est partout sur le corps : 2 yeux, 2 mains, 2 pieds. Jouer à les montrer.", "🔢 Chiffres")
page("Trois", "Passe le doigt sur le 3. Touche chaque soleil : « un, deux, trois ! »", numpage(3, lambda x, y: sun(x, y, 34), "3 soleils"),
     "Compter en touchant chaque objet, toujours dans le même ordre. Comptine : « 1, 2, 3, nous irons au bois ».", "🔢 Chiffres")

# Combien ? 1 2 3
b = ""
for r, n in enumerate([2, 1, 3]):
    y = 80 + r * 150
    b += f'<rect x="10" y="{y-65}" width="580" height="130" rx="20" fill="#fff8e6"/>' + "".join(apple(70 + j * 110, y, 42) for j in range(n))
    b += "".join(f'<circle cx="{410+k*65}" cy="{y}" r="27" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="{410+k*65}" y="{y+12}" font-size="32" font-family="Fredoka" text-anchor="middle">{k+1}</text>' for k in range(3))
page("Combien de pommes ?", "Comptez ensemble les pommes de chaque ligne. Puis montre-lui le bon chiffre et faites-le entourer ou toucher.",
     svg(600, 460, b), "Si elle se trompe, recompter ensemble en touchant. Le but : entendre « un, deux, trois » associé aux objets.", "🔢 Chiffres")

# Le rond
b = "".join(dash(f"M{x+70} {y} a70 70 0 1 0 0.1 0", 7, c) for (x, y), c in zip([(150, 150), (450, 150), (150, 360), (450, 360)], [C["rouge"], C["bleu"], C["jaune"], C["violet"]]))
page("Je fais des ronds", "Avec le doigt, tourne sur chaque rond. Puis avec un gros crayon. « Ça tourne, ça tourne ! »",
     svg(600, 580, b), "Le rond est la 1re forme. Jouer aussi : faire des ronds dans le sable, la mousse, la farine.", "🔷 Formes")

# Couleurs
cols = [("rouge", C["rouge"]), ("bleu", C["bleu"]), ("jaune", C["jaune"])]
b = ""
for i, (n, c) in enumerate(cols):
    y = 80 + i * 150
    b += f'<circle cx="90" cy="{y}" r="45" fill="{c}" stroke="{INK}" stroke-width="4"/><text x="90" y="{y+72}" font-size="22" font-family="Fredoka" text-anchor="middle">{n}</text>'
    b += "".join(gom(240 + j * 100, y, 32) for j in range(4))
page("Rouge, bleu, jaune", "Donne des gommettes des 3 couleurs. Sur chaque ligne, Yasmine colle les gommettes de la même couleur que le gros rond.",
     svg(600, 460, b), "Commencer par 2 couleurs seulement si 3 c'est trop. Dire la couleur à chaque gommette.", "🎨 Couleurs")

# Visage
b = (f'<circle cx="300" cy="240" r="200" fill="#ffe0c2" stroke="{INK}" stroke-width="6"/>'
     f'<circle cx="230" cy="200" r="22" fill="{INK}"/><circle cx="370" cy="200" r="22" fill="{INK}"/>'
     f'<path d="M300 230 q-18 50 0 60" stroke="{INK}" stroke-width="5" fill="none"/><path d="M230 330 q70 50 140 0" stroke="{C["rouge"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
     f'<ellipse cx="96" cy="240" rx="22" ry="40" fill="#ffe0c2" stroke="{INK}" stroke-width="5"/><ellipse cx="504" cy="240" rx="22" ry="40" fill="#ffe0c2" stroke="{INK}" stroke-width="5"/>'
     f'<path d="M120 160 Q300 -20 480 160" stroke="{C["marron"]}" stroke-width="30" fill="none"/>')
page("Mon visage", "« Montre les yeux ! Le nez ! La bouche ! Les oreilles ! » Puis montre-les sur ton visage et sur le sien.",
     svg(600, 460, b), "Les parties du corps font partie des premiers mots. Chanson : « Jean Petit qui danse ».", "🗣️ Langage")

# Jour / nuit
b = f'<rect x="10" y="10" width="285" height="420" rx="24" fill="#dff1ff"/><rect x="305" y="10" width="285" height="420" rx="24" fill="#2b2d6e"/>'
b += sun(150, 170, 60) + f'<path d="M490 120 a80 80 0 1 0 0 150 a60 60 0 1 1 0 -150z" fill="{C["jaune"]}"/>'
b += "".join(f'<text x="{x}" y="{y}" font-size="28">⭐</text>' for x, y in [(360, 90), (540, 330), (380, 360)])
b += f'<text x="150" y="400" font-size="34" font-family="Fredoka" text-anchor="middle">le jour</text><text x="447" y="400" font-size="34" font-family="Fredoka" text-anchor="middle" fill="#fff">la nuit</text>'
page("Le jour et la nuit", "« Le jour, il y a le soleil, on joue. La nuit, il y a la lune, on dort. » Montre-moi la nuit !",
     svg(600, 440, b), "Premiers repères du temps : raconter la journée (« d'abord le bain, après le dodo »).", "🧭 Temps")

# Bilan
rows = ["Montre le Y de son prénom", "Récite « un, deux, trois » avec l'adulte", "Montre 1 ou 2 doigts quand on demande", "Fait des ronds (même imparfaits)",
        "Trie 2 couleurs", "Nomme ou montre yeux, nez, bouche", "Distingue jour / nuit sur l'image", "Regarde un livre et nomme des images"]
bil = '<table class="pt"><tr><th>J\'observe que Yasmine…</th><th>Oui</th><th>Parfois</th><th>Pas encore</th></tr>' + "".join(f"<tr><td>{r}</td><td></td><td></td><td></td></tr>" for r in rows) + "</table>"
bil += '<p class="tip">« Pas encore » est la réponse la plus fréquente à 2 ans, et c\'est normal. On refait dans quelques mois.</p>'
page("Ce que j'observe", "L'adulte coche en observant pendant le jeu, sans faire passer de test.", bil, "Garder le cahier : ce sera un beau souvenir.", "🏅 Bilan")

cover = """<section class="pg prog"><div class="cover"><div class="cv-t">Yasmine · cahier 2</div><div class="cv-s">Les chiffres, les lettres, les bases · 2 ans</div></div>
<h3>Quelles bases à 2 ans ?</h3>
<p class="intro">À 2 ans, on ne fait pas « apprendre » les chiffres et les lettres comme à l'école : on les fait <b>rencontrer</b>, dans le jeu. Ce qui compte vraiment à cet âge : le <b>langage</b> (comprendre et dire des mots), le <b>sens</b> de « un, deux, beaucoup », et le plaisir.</p>
<table class="pt"><tr><th style="width:24%">Base</th><th>Ce qui est adapté à 2 ans</th><th>Ce qui viendra plus tard</th><th style="width:14%">Pages</th></tr>
<tr><td>🔤 Lettres</td><td>Voir la 1re lettre de son prénom et son prénom entier, comme une image</td><td>Nommer les lettres (3-4 ans), les écrire (4-5 ans)</td><td>1, 2</td></tr>
<tr><td>🔢 Chiffres</td><td>Entendre « un, deux, trois » ; montrer 1-2 doigts ; voir les chiffres 1, 2, 3</td><td>Compter vraiment jusqu'à 3 (3 ans), jusqu'à 5-10 (4-5 ans)</td><td>3 à 6</td></tr>
<tr><td>🔷 Formes</td><td>Faire des ronds ; encastrer rond, carré</td><td>Nommer carré, triangle (3-4 ans)</td><td>7</td></tr>
<tr><td>🎨 Couleurs</td><td>Trier 2 ou 3 couleurs (même sans les nommer)</td><td>Nommer les couleurs (2 ans ½ - 3 ans)</td><td>8</td></tr>
<tr><td>🗣️ Langage</td><td>Parties du visage et du corps, objets du quotidien</td><td>Petites phrases (2 ans ½ - 3 ans)</td><td>9</td></tr>
<tr><td>🧭 Temps</td><td>Jour / nuit, avant / après dans la routine</td><td>Matin, midi, soir ; jours de la semaine (4 ans)</td><td>10</td></tr></table>
<h3>Comment s'en servir</h3>
<p class="tip">⏱️ Une page, 5 à 10 minutes, dans la bonne humeur. On s'arrête dès qu'elle décroche.<br>🧸 Toujours avec du concret : vraies pommes, doigts, gommettes, lettres aimantées.<br>📚 Lire des imagiers et des comptines chaque jour compte plus que n'importe quel cahier.<br>⚠️ Adulte toujours présent (gommettes, petits objets).</p></section>"""
(OUT / "cahier-yasmine-2ans-2.html").write_text(html.split("<body>")[0] + f"<body>{cover}{''.join(pages)}</body></html>", encoding="utf-8")
print("cahier 2:", len(pages) + 1, "pages")
