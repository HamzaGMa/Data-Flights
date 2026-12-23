import pathlib
OUT = pathlib.Path(__file__).parent
D = [
("🗣️ Langage oral", "BO n°41 du 31 oct. 2024", [
 ("Parler en phrases complètes, se faire comprendre", "toutes les consignes orales"),
 ("Raconter un événement vécu, une histoire connue", "—"),
 ("Enrichir son vocabulaire (mots du quotidien, couleurs, formes, espace)", "C2-C5"),
 ("Mémoriser et dire des comptines et poésies (un texte par semaine)", "—"),
 ("Bien prononcer les sons de la langue", "—"),
 ("Comprendre une consigne et une histoire lue", "C5 p.46")]),
("🔤 Conscience phonologique et principe alphabétique", "BO n°41 du 31 oct. 2024", [
 ("Repérer des mots dans une phrase", "—"),
 ("Scander, compter les syllabes d'un mot", "C5 p.43"),
 ("Repérer une syllabe identique (début ou fin de mot), rimes", "—"),
 ("Reconnaître des lettres et les nommer, en commençant par son prénom", "C1"),
 ("Commencer à relier le nom de la lettre et le son qu'elle produit", "—"),
 ("Comprendre que l'écrit code l'oral ; essais d'écriture (encodage de mots simples)", "—")]),
("✏️ Geste d'écriture et graphisme", "BO n°41 du 31 oct. 2024", [
 ("Tenir correctement le crayon (pince)", "tous"),
 ("Tracés : traits, ronds, ponts, vagues, boucles", "C1, C5 p.47"),
 ("Écrire son prénom en capitales", "C1"),
 ("Découper, coller (motricité fine)", "C4")]),
("🔢 Nombres et calcul", "BO n°41 du 31 oct. 2024 (appliqué rentrée 2025)", [
 ("Réciter la comptine numérique au-delà de 6 (vers 12)", "C5 p.40"),
 ("Dénombrer une collection jusqu'à 6, en passant une seule fois par chaque objet", "C2, C3, C4"),
 ("Constituer une collection d'un nombre donné", "C2 p.12-14, C3 p.19, C4 p.33"),
 ("Reconnaître sans compter de petites quantités (dé, doigts)", "C3 p.21"),
 ("Lire et écrire les chiffres de 1 à 6", "C3 p.27, C4 p.36"),
 ("Comparer des collections : plus, moins, autant", "C3 p.20"),
 ("Composer et décomposer les nombres jusqu'à 5-6", "C3 p.22, C4 p.34"),
 ("Résoudre de petits problèmes (ajouter, retirer, partager) avec des objets", "—")]),
("🔷 Formes, grandeurs, motifs", "BO n°41 du 31 oct. 2024", [
 ("Reconnaître et nommer rond, carré, triangle, rectangle", "C1, C5 p.41"),
 ("Trier, classer, trouver l'intrus", "C5 p.41"),
 ("Comparer et ranger des longueurs, des tailles, des masses", "C4 p.29"),
 ("Reconnaître, reproduire, prolonger un motif répétitif (suite) et dire la règle", "C3 p.23, C4 p.31"),
 ("Assembler des formes, reconstituer un puzzle", "C4 p.35")]),
("🧭 Espace et temps", "BO n°19 du 7 mai 2026", [
 ("Vocabulaire de position : dessus, dessous, devant, derrière, à côté", "C5 p.46"),
 ("Reproduire un modèle sur quadrillage ; symétrie simple", "C3 p.26, C5 p.42"),
 ("Suivre un chemin, un labyrinthe, un plan simple", "C5 p.39"),
 ("Se repérer dans la journée, la semaine ; avant / après", "—")]),
("🏃 Activités physiques", "BO n°19 du 7 mai 2026", [
 ("Courir, sauter, lancer, attraper", "—"), ("Équilibre, parcours", "—"), ("Danser, rondes et jeux collectifs avec règles", "—")]),
("🎨 Activités artistiques", "BO n°19 du 7 mai 2026", [
 ("Dessiner, peindre, explorer couleurs et mélanges", "—"), ("Chanter, écouter de la musique, rythmes", "—"), ("Observer des œuvres et en parler", "—")]),
("🌱 Vivant, matière, objets", "BO n°19 du 7 mai 2026", [
 ("Observer animaux et plantes, croissance", "—"), ("Les 5 sens, le corps, l'hygiène", "—"), ("Manipuler matières et objets (eau, sable, aimants)", "—")]),
]
rows = ""
for dom, ref, items in D:
    rows += f'<tr class="h"><td colspan="5">{dom} <small>{ref}</small></td></tr>'
    rows += "".join(f'<tr><td>{t}</td><td class="c">{p}</td><td class="b"></td><td class="b"></td><td class="b"></td></tr>' for t, p in items)
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Checklist MS</title><style>
@page{{size:A4;margin:12mm}}body{{font-family:Arial,sans-serif;font-size:11.5px;color:#2b2d42}}h1{{font-size:22px;margin:0 0 4px}}
.n{{background:#fff7e6;border-left:5px solid #ffbe0b;padding:7px 10px;margin:6px 0 10px;font-size:11px}}
table{{width:100%;border-collapse:collapse}}td,th{{border-bottom:1px solid #e3e6ef;padding:5px}}th{{background:#eef2ff;text-align:left}}
tr.h td{{background:#4338ca;color:#fff;font-weight:bold;padding:6px}}tr.h small{{font-weight:normal;opacity:.85;margin-left:8px}}
.b{{width:42px;text-align:center}}.b:after{{content:"☐";font-size:15px}}.c{{width:150px;color:#555}}tr{{page-break-inside:avoid}}</style></head><body>
<h1>Checklist Moyenne Section – Yanis</h1>
<div class="n"><b>Sources :</b> programme de l'école maternelle, français et mathématiques : arrêté du 22 oct. 2024, BO n°41 du 31 oct. 2024 (depuis la rentrée 2025). Autres domaines : arrêté du 16 avr. 2026, BO n°19 du 7 mai 2026 (depuis la rentrée 2026).<br>
⚠️ Les intitulés sont <b>résumés</b> : le texte officiel complet n'a pas pu être lu ici. Vérifier sur education.gouv.fr (BO 2026 n°19) et eduscol. Le programme donne des repères par âge, pas un examen.<br>
« Pages » renvoie aux cahiers de Yanis (C1 à C5). « — » = à travailler hors cahier (jeux, lecture, sport).</div>
<table><tr><th>Objectif</th><th>Pages</th><th class="b" style="width:42px">Vu</th><th style="width:42px">En cours</th><th style="width:42px">Acquis</th></tr>{rows}</table></body></html>"""
(OUT / "checklist-ms.html").write_text(html, encoding="utf-8")
