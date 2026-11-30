# -*- coding: utf-8 -*-
"""
generer_pdf_data.py
Génère le 7ème PDF : 07_Maitrise_Complete_Dataset_554_MNIST.pdf
Comprend les statistiques exactes du fichier, les images embarquées et les réponses d'expert.
"""
import os
import shutil
import subprocess
from pathlib import Path

OUT_DIR = Path("pdfs_revision")
OUT_DIR.mkdir(exist_ok=True)

# Copier mnist_apercu_images.png dans OUT_DIR pour que Word l'embarque proprement
shutil.copy("mnist_apercu_images.png", OUT_DIR / "mnist_apercu_images.png")

html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Maîtrise Complète du Dataset 554 (MNIST)</title>
<style>
    @page {
        size: A4;
        margin: 1.3cm 1.2cm 1.3cm 1.2cm;
    }
    body {
        font-family: 'Segoe UI', Arial, sans-serif;
        color: #0f172a;
        background-color: #ffffff;
        line-height: 1.55;
        font-size: 12pt;
    }
    .hero {
        background-color: #0f172a;
        color: #ffffff;
        padding: 18pt 20pt;
        border-radius: 8px;
        border-left: 6px solid #10b981;
        margin-bottom: 18pt;
    }
    .hero-tag {
        color: #34d399;
        font-size: 10pt;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .hero h1 {
        color: #ffffff;
        font-size: 20pt;
        margin: 4pt 0 6pt 0;
        border: none;
        padding: 0;
    }
    .hero p {
        color: #cbd5e1;
        font-size: 11pt;
        margin: 0;
    }
    h2 {
        color: #1e3a8a;
        font-size: 15.5pt;
        border-bottom: 2px solid #10b981;
        padding-bottom: 4pt;
        margin-top: 20pt;
        margin-bottom: 10pt;
        page-break-after: avoid;
    }
    h3 {
        color: #0f766e;
        font-size: 13pt;
        margin-top: 14pt;
        margin-bottom: 6pt;
        page-break-after: avoid;
    }
    p { margin: 6pt 0; }
    ul, ol { margin: 6pt 0 8pt 18pt; }
    li { margin-bottom: 5pt; }
    .img-wrap {
        text-align: center;
        margin: 12pt 0;
        padding: 6pt;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        background-color: #f8fafc;
    }
    .img-wrap img {
        max-width: 100%;
        height: auto;
    }
    .img-caption {
        font-size: 9.5pt;
        color: #475569;
        margin-top: 4pt;
        font-style: italic;
    }
    .kpi-grid {
        width: 100%;
        border-collapse: collapse;
        margin: 10pt 0;
    }
    .kpi-grid td {
        border: 1px solid #cbd5e1;
        background-color: #f8fafc;
        padding: 8pt;
        text-align: center;
        width: 25%;
    }
    .kpi-val {
        font-size: 15pt;
        font-weight: bold;
        color: #1d4ed8;
    }
    .kpi-lbl {
        font-size: 9.5pt;
        color: #475569;
    }
    table.data-tbl {
        width: 100%;
        border-collapse: collapse;
        margin: 10pt 0;
        font-size: 10.5pt;
    }
    table.data-tbl th, table.data-tbl td {
        border: 1px solid #cbd5e1;
        padding: 6pt 8pt;
        text-align: left;
    }
    table.data-tbl th {
        background-color: #0f766e;
        color: #ffffff;
    }
    table.data-tbl tr:nth-child(even) td {
        background-color: #f8fafc;
    }
    .piege {
        background-color: #fef2f2;
        border: 1px solid #fca5a5;
        border-left: 5px solid #dc2626;
        padding: 7pt 10pt;
        margin: 6pt 0;
        border-radius: 4px;
    }
    .piege-t {
        color: #b91c1c;
        font-weight: bold;
        font-size: 11pt;
        margin-bottom: 3pt;
    }
    .tip {
        background-color: #ecfdf5;
        border: 1px solid #6ee7b7;
        border-left: 5px solid #059669;
        padding: 7pt 10pt;
        margin: 6pt 0;
        border-radius: 4px;
    }
    .tip-t {
        color: #047857;
        font-weight: bold;
        font-size: 11pt;
        margin-bottom: 3pt;
    }
    .code-inline {
        font-family: 'Consolas', monospace;
        background-color: #f1f5f9;
        color: #0f172a;
        padding: 1pt 4pt;
        border-radius: 3px;
        font-size: 10pt;
    }
    .page-break {
        page-break-before: always;
    }
</style>
</head>
<body>

<div class="hero">
    <div class="hero-tag">GUIDE EXAMEN — PARTIE 7 (SPÉCIAL DATA)</div>
    <h1>Maîtriser à 100% le Dataset <code>dataset_554.arff</code> (MNIST)</h1>
    <p>Origine historique, structure mathématique 28×28, statistiques exactes, comportement des algorithmes &amp; réponses expertes.</p>
</div>

<h2>1. Carte d'Identité du Dataset</h2>
<p>Le fichier <span class="code-inline">dataset_554.arff</span> (127,9 Mo) est le célèbre jeu de données <strong>MNIST</strong> (<em>Modified National Institute of Standards and Technology</em>), compilé par Yann LeCun et al. à partir de chiffres manuscrits tracés par des employés de bureau (SD-3) et des lycéens (SD-1).</p>

<table class="kpi-grid">
    <tr>
        <td><div class="kpi-val">70 000</div><div class="kpi-lbl">Images (Lignes)</div></td>
        <td><div class="kpi-val">785</div><div class="kpi-lbl">Colonnes (784 pixels + classe)</div></td>
        <td><div class="kpi-val">54,95 M</div><div class="kpi-lbl">Cellules totales</div></td>
        <td><div class="kpi-val">0 / 0</div><div class="kpi-lbl">Manquantes / Doublons</div></td>
    </tr>
</table>

<h3>Quel est le but concret (métier) de ces données ?</h3>
<ul>
    <li><strong>Domaine :</strong> Vision par ordinateur et Reconnaissance Optique de Caractères (<strong>OCR</strong>).</li>
    <li><strong>Objectif :</strong> Prédire automatiquement le chiffre écrit à la main (de <span class="code-inline">'0'</span> à <span class="code-inline">'9'</span>) uniquement à partir de ses 784 pixels.</li>
    <li><strong>Applications réelles :</strong> Lecture automatique des codes postaux sur les enveloppes (tri postal), lecture des montants sur les chèques bancaires, numérisation de formulaires papier.</li>
</ul>

<h2>2. Comment une Image Devient un Tableau Excel ?</h2>
<p>Chaque image manuscrite est un carré de <strong>28 pixels de haut × 28 pixels de large</strong>. Pour qu'un algorithme tabulaire (comme k-NN, Naive Bayes ou Arbre de décision) puisse la lire, on "aplatit" la matrice 28×28 ligne par ligne pour obtenir <strong>1 seule ligne de 784 colonnes</strong> (<span class="code-inline">pixel1</span> à <span class="code-inline">pixel784</span>).</p>
<ul>
    <li><strong>Valeur <code>0</code> :</strong> Pixel complètement noir (le fond de l'image).</li>
    <li><strong>Valeurs <code>1</code> à <code>254</code> :</strong> Nuances de gris dues à l'anti-aliasing (les bords du trait du stylo).</li>
    <li><strong>Valeur <code>255</code> :</strong> Pixel complètement blanc (le cœur du trait d'encre).</li>
    <li><strong>Colonne <code>class</code> :</strong> Étiquette nominale (<span class="code-inline">{0,1,2,3,4,5,6,7,8,9}</span>) — <em>Type : Classification multi-classe</em>.</li>
</ul>

<div class="img-wrap">
    <img src="mnist_apercu_images.png" width="580" alt="Aperçu des chiffres MNIST">
    <div class="img-caption">Figure 1 : Vraies images extraites de dataset_554.arff (28×28) et localisation de pixel1 (coin=0) vs pixel407 (centre actif).</div>
</div>

<div class="page-break"></div>

<h2>3. Anatomie Statistique Exacte (Chiffres Clés pour le Jury)</h2>
<p>Voici les propriétés mathématiques exactes mesurées directement sur votre fichier <span class="code-inline">dataset_554.arff</span> :</p>

<ul>
    <li><strong>Taux de zéros extrême (Matrice creuse / Sparse) :</strong> <strong>80,86%</strong> de toutes les valeurs du fichier sont exactement égales à <strong>0</strong> ! Seuls 19,14% des pixels contiennent de l'encre (dont 0,68% à 255 pur).</li>
    <li><strong>Moyenne &amp; Écart-type globaux :</strong> Moyenne = <strong>33,39</strong> | Écart-type = <strong>78,65</strong>.</li>
    <li><strong>65 Colonnes "Mortes" (Variance nulle) :</strong> Sur les 784 pixels, exactement <strong>65 pixels situés sur les bordures extérieures</strong> (comme <span class="code-inline">pixel1</span> à <span class="code-inline">pixel10</span>) valent <strong>0 sur les 70 000 images sans exception</strong> !</li>
    <li><strong>Top 5 des pixels les plus informatifs (au centre du chiffre) :</strong>
        <span class="code-inline">pixel379</span> (moy. 111.7), <span class="code-inline">pixel407</span> (moy. 130.6), <span class="code-inline">pixel462</span>, <span class="code-inline">pixel628</span>, <span class="code-inline">pixel438</span>.</li>
</ul>

<div class="img-wrap">
    <img src="mnist_stats_visuelles.png" width="580" alt="Statistiques visuelles MNIST">
    <div class="img-caption">Figure 2 : Répartition des 10 classes (gauche), image moyenne des 70 000 chiffres (centre) et carte des zones actives vs bordures mortes (droite).</div>
</div>

<h3>Répartition Exacte des 10 Classes</h3>
<p>Le jeu de données est <strong>très bien équilibré</strong> (chaque chiffre représente environ 9% à 11% du total) :</p>
<table class="data-tbl">
    <tr><th>Chiffre</th><th>Effectif</th><th>Part</th><th>Chiffre</th><th>Effectif</th><th>Part</th></tr>
    <tr><td><strong>0</strong></td><td>6 903</td><td>9,86%</td><td><strong>5</strong> (min)</td><td>6 313</td><td>9,02%</td></tr>
    <tr><td><strong>1</strong> (max)</td><td>7 877</td><td>11,25%</td><td><strong>6</strong></td><td>6 876</td><td>9,82%</td></tr>
    <tr><td><strong>2</strong></td><td>6 990</td><td>9,99%</td><td><strong>7</strong></td><td>7 293</td><td>10,42%</td></tr>
    <tr><td><strong>3</strong></td><td>7 141</td><td>10,20%</td><td><strong>8</strong></td><td>6 825</td><td>9,75%</td></tr>
    <tr><td><strong>4</strong></td><td>6 824</td><td>9,75%</td><td><strong>9</strong></td><td>6 958</td><td>9,94%</td></tr>
</table>

<div class="page-break"></div>

<h2>4. Comment Chaque Algorithme se Comporte sur Cette Data ?</h2>

<table class="data-tbl">
    <tr>
        <th>Algorithme</th>
        <th>Score (MNIST)</th>
        <th>Explication Scientifique de ce Comportement</th>
    </tr>
    <tr>
        <td><strong>🏆 k-NN (Euclidienne, k=3)</strong></td>
        <td><strong>94,00%</strong></td>
        <td><strong>Le Champion :</strong> Deux chiffres identiques et centrés activent presque les mêmes pixels. La distance géométrique entre deux '1' ou deux '0' est très faible. <em>Défaut : lent sur 70k lignes sans échantillonnage.</em></td>
    </tr>
    <tr>
        <td><strong>k-NN (Manhattan, k=3)</strong></td>
        <td><strong>92,80%</strong></td>
        <td>Très solide aussi, calcule la somme des différences absolues pixel par pixel (un peu plus lent que l'Euclidienne).</td>
    </tr>
    <tr>
        <td><strong>Naive Bayes Multinomial</strong></td>
        <td><strong>81,65%</strong></td>
        <td><strong>Le Champion de la Vitesse (0.03s) :</strong> Traite les valeurs [0..255] comme des fréquences d'encre positives. Parfaitement adapté aux 80% de zéros !</td>
    </tr>
    <tr>
        <td><strong>C4.5 (Entropie, prof=12)</strong></td>
        <td><strong>80,35%</strong></td>
        <td>Crée des règles lisibles sur les pixels centraux. Sa carte d'importance prouve visuellement que les bordures ont une importance égale à 0.</td>
    </tr>
    <tr>
        <td><strong>CART (Gini, prof=6)</strong></td>
        <td><strong>71,95%</strong></td>
        <td>Arbre plus compact à profondeur 6, utile pour expliquer les premières coupures sans surapprentissage.</td>
    </tr>
    <tr>
        <td><strong>Naive Bayes Gaussien</strong></td>
        <td><strong>60,15%</strong></td>
        <td><strong>Pourquoi il est moins bon :</strong> Il suppose que chaque pixel suit une courbe normale (cloche). Or avec 80,86% de zéros et 65 colonnes de variance nulle, l'hypothèse gaussienne est fausse !</td>
    </tr>
</table>

<h2>5. Les 6 Questions Spéciales sur la Data que le Jury Peut Poser</h2>

<div class="piege">
    <div class="piege-t">Q1 : Pourquoi avez-vous choisi <code>pixel407</code> et non <code>pixel1</code> pour la normalisation ?</div>
    <p><strong>R :</strong> <code>pixel1</code> est situé dans le coin haut-gauche : il vaut toujours 0 sur les 70 000 images (variance nulle). <code>pixel407</code> (ligne 14, col 14) est en plein centre de l'image (moyenne 130.6, max 255) et montre parfaitement le passage de [0 ; 255] à [0 ; 1].</p>
</div>

<div class="piege">
    <div class="piege-t">Q2 : Pourquoi le dataset est-il "équilibré" et qu'est-ce que ça change ?</div>
    <p><strong>R :</strong> Chaque chiffre pèse entre 9% et 11,25%. Aucune classe n'est écrasée, donc l'<strong>Accuracy</strong> est fiable et reflète bien la réalité (contrairement à un dataset médical à 95% / 5%). Il n'est pas nécessaire de faire du sur-échantillonnage.</p>
</div>

<div class="piege">
    <div class="piege-t">Q3 : Pourquoi la Régression Linéaire ne s'applique-t-elle pas sur <code>class</code> ?</div>
    <p><strong>R :</strong> Bien que les valeurs soient des chiffres (0 à 9), ce sont des <strong>étiquettes nominales</strong> (des symboles dessinés), pas des quantités numériques continues. Un '8' n'est pas "plus grand" qu'un '4'.</p>
</div>

<div class="piege">
    <div class="piege-t">Q4 : Que fait l'ACP (PCA) sur ces 784 pixels ?</div>
    <p><strong>R :</strong> L'ACP élimine automatiquement les pixels redondants et les 65 bordures toujours à 0. En gardant seulement 30 composantes au lieu de 784, on conserve déjà <strong>73,6% de l'information totale</strong> en 0.1 seconde !</p>
</div>

<div class="tip">
    <div class="tip-t">Q5 : Quel chiffre risque le plus d'être confondu dans la matrice de confusion ?</div>
    <p><strong>R :</strong> Visuellement, les erreurs les plus fréquentes se produisent entre des tracés géométriquement proches : <strong>4 et 9</strong>, <strong>3 et 5</strong>, ou <strong>7 et 1</strong>.</p>
</div>

<div class="tip">
    <div class="tip-t">Q6 : Comment passer de 94% (k-NN) à 99,5% sur MNIST ?</div>
    <p><strong>R :</strong> Les algorithmes classiques (k-NN, Arbres, Naive Bayes) traitent les 784 pixels indépendamment sans notion de voisinage 2D. Pour atteindre 99,5%, il faut des <strong>Réseaux de Neurones Convolutifs (CNN)</strong> qui analysent des motifs locaux (courbes, boucles, angles) via des filtres 3×3.</p>
</div>

</body>
</html>
"""

html_path = OUT_DIR / "07_Maitrise_Complete_Dataset_554_MNIST.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

ps_script = f'''
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$html = (Resolve-Path "{html_path}").Path
$pdf = [System.IO.Path]::ChangeExtension($html, ".pdf")
$doc = $word.Documents.Open($html)

# Garantir que toutes les images rentrent parfaitement dans les marges A4 sans déborder
$maxWidth = $doc.PageSetup.PageWidth - $doc.PageSetup.LeftMargin - $doc.PageSetup.RightMargin - 20
foreach ($shape in $doc.InlineShapes) {{
    if ($shape.Width -gt $maxWidth) {{
        $ratio = $shape.Height / $shape.Width
        $shape.Width = $maxWidth
        $shape.Height = $maxWidth * $ratio
    }}
}}

$doc.SaveAs([ref]$pdf, [ref]17)
$doc.Close()
$word.Quit()
if (Test-Path $pdf) {{
    Write-Host "PDF 07 cree avec succes ! Taille :" (Get-Item $pdf).Length "bytes"
}}
'''

ps_path = OUT_DIR / "convert_07.ps1"
with open(ps_path, "w", encoding="utf-8") as f:
    f.write(ps_script)

subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(ps_path)], check=True)

# Nettoyage des fichiers temporaires (HTML, PS1, copies d'images)
for tmp in [html_path, ps_path, OUT_DIR / "mnist_apercu_images.png", OUT_DIR / "mnist_stats_visuelles.png"]:
    if tmp.exists():
        tmp.unlink()
print("Nettoyage terminé !")
