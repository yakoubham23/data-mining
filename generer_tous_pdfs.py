# -*- coding: utf-8 -*-
"""
generer_tous_pdfs.py
Génère 6 PDFs colorés, ultra-structurés et optimisés pour réviser sur smartphone :
  1. 01_Architecture_et_Scenario_MNIST.pdf
  2. 02_Code_app_py_En_Detail.pdf
  3. 03_Code_atelier_py_En_Detail.pdf
  4. 04_Code_preprocessing_py_En_Detail.pdf
  5. 05_Code_algorithms_py_En_Detail.pdf
  6. 06_Code_charts_et_theme_py_En_Detail.pdf
"""
import os
import re
import html
import subprocess
from pathlib import Path

OUT_DIR = Path("pdfs_revision")
OUT_DIR.mkdir(exist_ok=True)

CSS_TEMPLATE = """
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
        border-left: 6px solid #38bdf8;
        margin-bottom: 18pt;
    }
    .hero-tag {
        color: #38bdf8;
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
        border-bottom: 2px solid #3b82f6;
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
    p {
        margin: 6pt 0;
    }
    ul, ol {
        margin: 6pt 0 8pt 18pt;
    }
    li {
        margin-bottom: 5pt;
    }
    .fn-card {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-left: 4px solid #2563eb;
        padding: 10pt 12pt;
        margin: 10pt 0;
        border-radius: 4px;
    }
    .fn-title {
        font-family: 'Consolas', monospace;
        font-size: 11.5pt;
        font-weight: bold;
        color: #1d4ed8;
        margin-bottom: 4pt;
    }
    .code-box {
        background-color: #0f172a;
        color: #f8fafc;
        border: 1px solid #334155;
        border-left: 4px solid #38bdf8;
        padding: 10pt 12pt;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 9.8pt;
        line-height: 1.45;
        margin: 8pt 0 12pt 0;
        white-space: pre-wrap;
        word-wrap: break-word;
        border-radius: 4px;
    }
    .kw { color: #f472b6; font-weight: bold; }
    .fn { color: #38bdf8; font-weight: bold; }
    .str { color: #34d399; }
    .com { color: #94a3b8; font-style: italic; }
    .num { color: #fbbf24; font-weight: bold; }
    .ln { color: #64748b; font-weight: normal; }
    .badge {
        display: inline-block;
        background-color: #dbeafe;
        color: #1e40af;
        font-weight: bold;
        font-size: 9.5pt;
        padding: 1pt 6pt;
        border-radius: 3px;
        font-family: 'Consolas', monospace;
    }
    .piege {
        background-color: #fef2f2;
        border: 1px solid #fca5a5;
        border-left: 5px solid #dc2626;
        padding: 10pt 12pt;
        margin: 12pt 0;
        border-radius: 4px;
    }
    .piege-t {
        color: #b91c1c;
        font-weight: bold;
        font-size: 11.5pt;
        margin-bottom: 4pt;
    }
    .tip {
        background-color: #ecfdf5;
        border: 1px solid #6ee7b7;
        border-left: 5px solid #059669;
        padding: 10pt 12pt;
        margin: 12pt 0;
        border-radius: 4px;
    }
    .tip-t {
        color: #047857;
        font-weight: bold;
        font-size: 11.5pt;
        margin-bottom: 4pt;
    }
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 10pt 0;
        font-size: 10.5pt;
    }
    th, td {
        border: 1px solid #cbd5e1;
        padding: 6pt 8pt;
        text-align: left;
    }
    th {
        background-color: #1e3a8a;
        color: #ffffff;
        font-weight: bold;
    }
    tr:nth-child(even) td {
        background-color: #f8fafc;
    }
    .page-break {
        page-break-before: always;
    }
</style>
"""

KEYWORDS = {
    'def', 'return', 'if', 'elif', 'else', 'for', 'in', 'while', 'try', 'except',
    'with', 'as', 'import', 'from', 'not', 'and', 'or', 'is', 'None', 'True', 'False',
    'raise', 'pass', 'break', 'continue', 'lambda', 'del', 'class'
}

def highlight_python(code_snippet, start_line=1):
    """Colorise proprement un extrait Python avec numéros de ligne pour fond sombre."""
    lines = code_snippet.splitlines()
    out = []
    for idx, line in enumerate(lines, start=start_line):
        ln_str = f'<span class="ln">{idx:3d} | </span>'
        # Séparer commentaire éventuel
        # Approche simple et sûre : tokeniser chaînes, commentaires, mots, nombres
        tokens = re.findall(r'(\"\"\"[\s\S]*?\"\"\"|\'\'\'[\s\S]*?\'\'\'|\"(?:\\.|[^\"\\])*\"|\'(?:\\.|[^\'\\])*\'|#.*$|\b\d+(?:\.\d+)?\b|\b[A-Za-z_]\w*\b|\s+|.)', line)
        colored = []
        for t in tokens:
            esc = html.escape(t)
            if t.startswith('#'):
                colored.append(f'<span class="com">{esc}</span>')
            elif (t.startswith('"') or t.startswith("'")):
                colored.append(f'<span class="str">{esc}</span>')
            elif t in KEYWORDS:
                if t in ('None', 'True', 'False'):
                    colored.append(f'<span class="num">{esc}</span>')
                else:
                    colored.append(f'<span class="kw">{esc}</span>')
            elif re.match(r'^\d+(?:\.\d+)?$', t):
                colored.append(f'<span class="num">{esc}</span>')
            elif t in ('st', 'pd', 'np', 'plt', 'algo', 'prep', 'charts', 'theme', 'atelier', 'Path'):
                colored.append(f'<span class="fn">{esc}</span>')
            else:
                colored.append(esc)
        out.append(ln_str + "".join(colored))
    return '<div class="code-box">' + "\n".join(out) + '</div>'

def read_lines(filepath, start, end):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return "".join(lines[start-1:end]).rstrip('\n')

def build_doc(filename, tag, title, subtitle, body_html):
    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>{html.escape(title)}</title>
{CSS_TEMPLATE}
</head>
<body>
<div class="hero">
    <div class="hero-tag">{html.escape(tag)}</div>
    <h1>{html.escape(title)}</h1>
    <p>{html.escape(subtitle)}</p>
</div>
{body_html}
</body>
</html>"""
    html_path = OUT_DIR / f"{filename}.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    return html_path

# ==============================================================================
# PDF 1 : ARCHITECTURE + SCÉNARIO COMPLET MNIST (dataset_554.arff) + PIÈGES
# ==============================================================================
body_1 = """
<h2>1. Architecture Globale du Projet (Vue d'Ensemble)</h2>
<p>Le projet suit une architecture modulaire stricte (inspirée du modèle <strong>MVC — Modèle / Vue / Contrôleur</strong>) répartie en 6 fichiers spécialisés dans <code>projet_fd/</code> :</p>
<table>
    <tr><th>Fichier</th><th>Rôle</th><th>Ce qu'il contient</th></tr>
    <tr><td><strong><code>app.py</code></strong></td><td>Interface Principale & Routeur</td><td>Sidebar, navigation, <code>st.session_state</code>, pages 1, 2, 4 et 5, Mode Démo Rapide, prédiction image 28×28.</td></tr>
    <tr><td><strong><code>atelier.py</code></strong></td><td>Laboratoire de Données (Page 3)</td><td>6 outils de prétraitement, édition directe, formules dynamiques, système d'historique <strong>Undo / Rollback</strong>.</td></tr>
    <tr><td><strong><code>preprocessing.py</code></strong></td><td>Moteur de Transformation Pur</td><td>35+ fonctions pures sans interface (lecture CSV/ARFF/Excel + cache <code>.pkl</code>, imputation, normalisation, encodage, IQR, ACP).</td></tr>
    <tr><td><strong><code>algorithms.py</code></strong></td><td>Moteur IA & Mathématiques</td><td>k-NN, Naive Bayes, C4.5/CART, Régression, Validation Croisée K-Fold, calculs manuels (Gini, Entropie, Moindres Carrés).</td></tr>
    <tr><td><strong><code>charts.py</code></strong></td><td>Moteur Graphique Matplotlib</td><td>15 fonctions générant des figures haute résolution adaptées au mode clair/sombre et aux grandes dimensions.</td></tr>
    <tr><td><strong><code>theme.py</code></strong></td><td>Gestionnaire CSS & Thème</td><td>Bascule dynamique Clair / Sombre par injection CSS et inversion intelligente des tableaux canvas.</td></tr>
</table>

<h2>2. Le Cycle de Vie Streamlit (Question n°1 de l'Oral)</h2>
<ul>
    <li><strong>Le Re-run intégral :</strong> À chaque clic, slider ou sélection, Streamlit ré-exécute le script <strong>de la ligne 1 jusqu'à la fin</strong>.</li>
    <li><strong>La Persistance (<code>st.session_state</code>) :</strong> Comme les variables ordinaires sont détruites à chaque re-run, on stocke le DataFrame actif (<code>df</code>), l'original (<code>df_original</code>), la pile <code>historique</code> et le modèle <code>resultat</code> dans <code>st.session_state</code>.</li>
    <li><strong><code>st.rerun()</code> :</strong> Force un rechargement immédiat en levant une exception interne (<code>RerunException</code>).</li>
</ul>

<h2>3. Tout sur Votre Dataset d'Examen : <code>dataset_554.arff</code> (MNIST)</h2>
<ul>
    <li><strong>Nature du problème :</strong> Reconnaissance Optique de Caractères manuscrits (Vision par ordinateur).</li>
    <li><strong>Dimensions :</strong> <strong>70 000 images</strong> × <strong>785 colonnes</strong> (<code>pixel1</code> à <code>pixel784</code> = grille 28×28 en niveaux de gris [0..255], plus <code>class</code> = chiffres <code>'0'</code> à <code>'9'</code>).</li>
    <li><strong>Qualité :</strong> 0 valeur manquante, 0 doublon, classes très équilibrées (~7 000 images par chiffre).</li>
    <li><strong>Particularité clé (Piège visuel) :</strong> Les pixels des bords (ex: <code>pixel1</code>) valent <strong>toujours 0</strong> (variance nulle). Les pixels du centre (ex: <code>pixel407</code>, <code>pixel379</code>) contiennent le tracé du chiffre (min 0, max 255).</li>
</ul>

<h3>Comment on a dompté un fichier de 128 Mo (55 millions de cases)</h3>
<ol>
    <li><strong>Upload 500 Mo :</strong> <code>maxUploadSize = 500</code> dans <code>.streamlit/config.toml</code> (au lieu de 200 Mo par défaut).</li>
    <li><strong>Cache binaire <code>float32</code> :</strong> Lecture en <strong>0.10 s</strong> au lieu de 23 s, et division par 2 de la RAM (209 Mo).</li>
    <li><strong>Lazy CSV Export :</strong> Le CSV n'est plus recalculé à chaque clic dans la barre de gauche (évite 300 Mo de texte en boucle).</li>
    <li><strong>Exécution paresseuse des onglets :</strong> Remplacement de <code>st.tabs</code> par <code>st.radio</code> dans l'Atelier et l'Exploration pour ne pas exécuter <code>st.data_editor</code> (55M cases) en arrière-plan.</li>
    <li><strong>Mode Démo Rapide :</strong> Échantillon stratifié de 5 000 images (500 par chiffre) via <code>echantillon_rapide()</code> : k-NN passe de 30s à <strong>0.2s</strong> avec 93.5% d'accuracy !</li>
    <li><strong>Visualisations adaptées :</strong> Heatmap limitée aux 25 pixels à plus forte variance, Arbre zoomé à 2 niveaux avec <code>proportion=True</code>, Top 15 variables + Carte Cerveau 28×28, et affichage en direct de l'image manuscrite lors de la prédiction.</li>
</ol>

<div class="page-break"></div>

<h2>4. Scénario Parfait de Soutenance (Étape par Étape)</h2>
<div class="tip">
    <div class="tip-t">Étape 1 — Page 1 : Chargement (0.3 s)</div>
    <p>Chargez <strong>MNIST 784 (dataset_554.arff)</strong>. Montrez les 70 000 lignes, 785 colonnes et 0 valeurs manquantes. Expliquez l'aperçu allégé aux 30 premières colonnes + cible.</p>
</div>
<div class="tip">
    <div class="tip-t">Étape 2 — Page 2 : Exploration</div>
    <p>Montrez la répartition équilibrée de <code>class</code>. Comparez <code>pixel1</code> (toujours 0 dans le coin) vs <code>pixel407</code> (actif au centre). Montrez la Heatmap de corrélation filtrée sur les 25 pixels les plus variables.</p>
</div>
<div class="tip">
    <div class="tip-t">Étape 3 — Page 3 : Atelier & Rollback</div>
    <p>Allez dans <strong>🧹 Colonnes</strong> $\to$ choisissez <strong><code>pixel407</code></strong> (surtout pas <code>pixel1</code> !) $\to$ Normalisation <strong>Min-Max [0 ; 1]</strong>. Montrez le tableau Avant (0 à 255) / Après (0 à 1). Puis allez dans <strong>📜 Historique</strong> et cliquez sur <strong>Annuler la dernière opération</strong> pour prouver le système non-destructif.</p>
</div>
<div class="tip">
    <div class="tip-t">Étape 4 — Page 4 : Algorithmes & Prédiction Image en Direct</div>
    <ul>
        <li><strong>Naive Bayes Multinomial</strong> (~81.6% en 0.03s) : bat le Gaussien (~60.1%) car les pixels sont positifs avec beaucoup de zéros.</li>
        <li><strong>C4.5 (Entropie)</strong> (~80% à profondeur 12) : montrez la formule LaTeX de l'entropie, l'arbre zoomé à 2 niveaux, les règles textuelles et la <strong>carte cerveau 28×28</strong> des pixels centraux.</li>
        <li><strong>k-NN (k=3, Euclidienne)</strong> (~94% 🏆) : champion grâce à la similarité spatiale des pixels. Déroulez <strong>🔮 Prédire un nouvel exemple</strong>, bougez le curseur pour afficher l'image manuscrite 28×28 en direct et devinez le chiffre devant le jury !</li>
        <li><strong>Validation Croisée 5-Fold</strong> : prouve que le score (~93% ± 0.8%) n'est pas dû à la chance d'un seul découpage.</li>
    </ul>
</div>
<div class="tip">
    <div class="tip-t">Étape 5 — Page 5 : Comparaison Globale</div>
    <p>Lancez <strong>Comparer</strong> : tous les algos s'affrontent sur le même découpage en 0.8s. Le tableau surligne le vert et décerne le trophée au <strong>k-NN</strong>.</p>
</div>

<h2>5. Cas Spéciaux & Pièges de l'Examen</h2>
<div class="piege">
    <div class="piege-t">Piège 1 : Pourquoi ne pas faire de Régression sur `class` ?</div>
    <p>Même si les chiffres 0 à 9 s'écrivent avec des nombres, ce sont des <strong>étiquettes de catégories</strong>, pas des grandeurs continues ('8' n'est pas le double de '4'). C'est donc de la <strong>Classification multi-classe</strong>.</p>
</div>
<div class="piege">
    <div class="piege-t">Piège 2 : Pourquoi `st.rerun()` est-il dans le `else:` et hors du `try:` ?</div>
    <p><code>st.rerun()</code> lève une exception interne <code>RerunException</code>. Dans un bloc <code>try/except Exception</code>, elle serait attrapée comme un bug !</p>
</div>
<div class="piege">
    <div class="piege-t">Piège 3 : Qu'est-ce que le Data Leakage mentionné en Page 4 ?</div>
    <p>Les normalisations dans l'Atelier sont faites sur tout le tableau avant Train/Test split (les moyennes du Test influencent légèrement le Train). En production industrielle, on utilise un <code>Pipeline</code> Scikit-Learn ajusté uniquement sur <code>X_train</code>.</p>
</div>
<div class="piege">
    <div class="piege-t">Piège 4 : Si on met K-Fold = 10, quelle part est en Train et en Test ?</div>
    <p><strong>90% en Train</strong> (9 plis) et <strong>10% en Test</strong> (1 pli) à chaque tour, répété 10 fois pour couvrir 100% des données.</p>
</div>
"""

# ==============================================================================
# PDF 2 : CODE DE app.py EN DÉTAIL
# ==============================================================================
body_2 = f"""
<h2>Vue d'ensemble de <code>projet_fd/app.py</code> (727 lignes)</h2>
<p><code>app.py</code> est le chef d'orchestre de l'application Streamlit. Il gère l'initialisation, la mémoire <code>st.session_state</code>, la barre latérale et les pages 1, 2, 4 et 5.</p>

<h3>1. Imports, Chemin Absolu & Configuration (Lignes 13–47)</h3>
{highlight_python(read_lines('projet_fd/app.py', 13, 47), 13)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.28</span> <code>DOSSIER = Path(__file__).parent</code> : garantit que le chemin vers <code>data/</code> marche quel que soit le dossier depuis lequel on lance le terminal.</li>
        <li><span class="badge">L.30</span> <code>st.set_page_config(...)</code> : doit être la <strong>toute première commande Streamlit</strong> du script. Active la pleine largeur (<code>wide</code>).</li>
        <li><span class="badge">L.43–46</span> <code>afficher(fig)</code> : appelle <code>plt.close(fig)</code> après affichage pour libérer la RAM et éviter les fuites de mémoire Matplotlib.</li>
    </ul>
</div>

<h3>2. Persistance, Échantillon Rapide & Cache (Lignes 49–90)</h3>
{highlight_python(read_lines('projet_fd/app.py', 49, 90), 49)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.49–59</span> <code>definir_dataset()</code> : clone le DataFrame avec <code>.copy()</code> pour garder <code>df_original</code> intact, remet l'historique et le modèle à zéro, et vide les caches de session.</li>
        <li><span class="badge">L.62–71</span> <code>echantillon_rapide()</code> : extrait 5 000 images stratifiées (500 par classe) via <code>train_test_split(..., stratify=...)</code> et les met en cache dans <code>session_state</code> pour une démo fluide en &lt;1s.</li>
        <li><span class="badge">L.74</span> <code>@st.cache_resource</code> : garde le gros DataFrame en mémoire partagée sans le sérialiser à chaque clic.</li>
    </ul>
</div>

<div class="page-break"></div>

<h3>3. Initialisation Défensive & Barre Latérale (Lignes 94–140)</h3>
{highlight_python(read_lines('projet_fd/app.py', 94, 140), 94)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.94</span> <code>if 'df' not in st.session_state:</code> : s'exécute uniquement au premier démarrage, sinon chaque clic remettrait <code>df</code> à <code>None</code>.</li>
        <li><span class="badge">L.113</span> <code>format_func=lambda p: p.replace('.', '\\.', 1)</code> : échappe le point de <code>1. </code> pour empêcher Markdown de le transformer en liste HTML numérotée.</li>
        <li><span class="badge">L.125–135</span> <strong>Lazy CSV Export :</strong> évite de recalculer 300 Mo de CSV à chaque re-run sur les tableaux &gt;100 000 cases.</li>
    </ul>
</div>

<h3>4. Page 1 : Chargement Universel (Lignes 146–202)</h3>
{highlight_python(read_lines('projet_fd/app.py', 146, 202), 146)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.156</span> Condition <code>fichier_charge != (fichier.name, fichier.size)</code> : empêche de recharger le fichier brut à chaque interaction (sinon les prétraitements de l'Atelier seraient perdus !).</li>
        <li><span class="badge">L.164</span> <code>st.rerun()</code> est placé dans le bloc <code>else:</code> hors du <code>try:</code> car il lève une exception interne.</li>
        <li><span class="badge">L.196–201</span> Sur &gt;40 colonnes, limite l'aperçu aux 30 premières colonnes + cible pour préserver la fluidité du navigateur.</li>
    </ul>
</div>

<div class="page-break"></div>

<h3>5. Page 2 : Exploration & Caching KPI (Lignes 208–280)</h3>
{highlight_python(read_lines('projet_fd/app.py', 208, 280), 208)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.218–224</span> Cache <code>kpi_cache</code> identifié par <code>id(df)</code> : ne recalcule pas <code>isnull()</code> et <code>duplicated()</code> sur 55M de cases à chaque clic.</li>
        <li><span class="badge">L.228</span> <code>st.radio</code> horizontal au lieu de <code>st.tabs</code> : n'exécute que le code de l'onglet sélectionné.</li>
        <li><span class="badge">L.262–265</span> Calcul des bornes IQR (<code>prep.bornes_iqr</code>) pour compter outliers et zéros.</li>
    </ul>
</div>

<h3>6. Helper Commun : <code>choisir_parametres()</code> (Lignes 286–338)</h3>
{highlight_python(read_lines('projet_fd/app.py', 286, 338), 286)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.291–295</span> Sélectionne automatiquement la cible probable et détecte Classification vs Régression.</li>
        <li><span class="badge">L.299–309</span> Utilise <code>select_dtypes(include='number')</code> (1ms) et remplace les 784 pills par une case à cocher quand il y a &gt;50 colonnes.</li>
        <li><span class="badge">L.329</span> <code>algo.verifier_donnees()</code> bloque l'entraînement si valeurs manquantes ou colonnes textuelles non encodées.</li>
    </ul>
</div>

<div class="page-break"></div>

<h3>7. Page 4 : Entraînement, Signature & Validation Croisée (Lignes 344–450)</h3>
{highlight_python(read_lines('projet_fd/app.py', 380, 450), 380)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.394</span> <strong>Tuple <code>signature</code> :</strong> empreinte <code>(algo, params, config, nb_ops, shape)</code>. Si l'utilisateur change un curseur sans recliquer sur "Lancer", les anciens résultats sont masqués (<span class="badge">L.410</span>).</li>
        <li><span class="badge">L.428–450</span> <code>section_validation_croisee</code> : exécute $K$ entraînements, calcule Moyenne et Écart-type, et utilise <code>df_actif</code> (Mode Rapide compatible).</li>
    </ul>
</div>

<h3>8. Résultats Classification, Arbre Zoomé, Régression & Prédiction Image (Lignes 453–624)</h3>
{highlight_python(read_lines('projet_fd/app.py', 502, 535), 502)}
{highlight_python(read_lines('projet_fd/app.py', 581, 610), 581)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.516–532</span> Slider de zoom interactif sur l'arbre, règles textuelles <code>export_text()</code>, et carte 28×28 pour MNIST.</li>
        <li><span class="badge">L.584–605</span> Sur haute dimension (784 pixels), affiche en direct le dessin 28×28 du chiffre sélectionné et permet de tester la prédiction en 1 clic.</li>
        <li><span class="badge">L.630–727</span> <code>page_comparaison()</code> évalue tous les algorithmes ensemble, surligne les meilleurs scores en vert, puis le routeur <code>PAGES[page]()</code> exécute la page choisie.</li>
    </ul>
</div>
"""

# ==============================================================================
# PDF 3 : CODE DE atelier.py EN DÉTAIL
# ==============================================================================
body_3 = f"""
<h2>Vue d'ensemble de <code>projet_fd/atelier.py</code> (588 lignes)</h2>
<p><code>atelier.py</code> implémente la Page 3 : un laboratoire complet de transformation de données non-destructif avec pile d'annulation (Undo/Redo).</p>

<h3>1. Le Cœur du Système Non-Destructif : <code>enregistrer()</code> & <code>executer()</code> (Lignes 31–57)</h3>
{highlight_python(read_lines('projet_fd/atelier.py', 31, 57), 31)}
<div class="fn-card">
    <div class="fn-title">Comment fonctionne l'historique ?</div>
    <ul>
        <li><span class="badge">L.33–34</span> Avant de remplacer <code>st.session_state.df</code>, on empile l'ancien DataFrame dans <code>historique</code> avec la description textuelle de l'action.</li>
        <li><span class="badge">L.35–39</span> <code>derniere_op</code> capture les statistiques Avant et Après de la colonne pour l'expander de comparaison.</li>
        <li><span class="badge">L.41–42</span> Invalide l'ancien modèle entraîné (<code>resultat = None</code>) car les données ont changé, puis appelle <code>st.rerun()</code>.</li>
        <li><span class="badge">L.45–52</span> <code>executer()</code> est un wrapper sécurisé avec <code>try/except</code> qui attrape toute erreur de transformation et l'affiche proprement via <code>st.error</code>.</li>
    </ul>
</div>

<h3>2. Dictionnaire des Opérations & Onglet Colonnes (Lignes 110–265)</h3>
{highlight_python(read_lines('projet_fd/atelier.py', 110, 152), 110)}
<div class="fn-card">
    <div class="fn-title">Pattern Table Dispatch + Imputation Ligne par Ligne</div>
    <ul>
        <li><span class="badge">L.114–151</span> Au lieu de 20 <code>if/elif</code>, <code>operation_colonne()</code> utilise un dictionnaire associant chaque nom d'opération à une fonction <code>lambda</code> appelant <code>preprocessing.py</code>.</li>
        <li><span class="badge">L.161</span> Détection rapide des colonnes de groupe sur les 1 000 premières lignes (optimisé pour MNIST).</li>
        <li><span class="badge">L.227–239</span> Si l'utilisateur choisit *"Choisir les lignes une par une"*, un mini <code>st.data_editor</code> avec cases à cocher permet une imputation chirurgicale.</li>
    </ul>
</div>

<div class="page-break"></div>

<h3>3. Onglets Lignes, Édition Directe & Nouvelle Colonne (Lignes 283–410)</h3>
{highlight_python(read_lines('projet_fd/atelier.py', 353, 376), 353)}
<div class="fn-card">
    <div class="fn-title">Protections & Évaluation de Formules</div>
    <ul>
        <li><span class="badge">L.283–351</span> <code>onglet_lignes()</code> gère filtrage dynamique par opérateur, tri multi-sens, suppression de doublons/lignes incomplètes et échantillonnage aléatoire.</li>
        <li><span class="badge">L.357–362</span> <strong>Protection Anti-Crash :</strong> bloque <code>st.data_editor</code> si <code>&gt; 2000</code> lignes ou <code>&gt; 50</code> colonnes pour ne pas geler Chrome/Firefox avec 55 millions de cellules.</li>
        <li><span class="badge">L.380–408</span> <code>onglet_nouvelle_colonne()</code> teste la formule sur les 5 premières lignes (<code>df.head(5)</code>) en direct avant d'autoriser la création sur tout le tableau.</li>
    </ul>
</div>

<h3>4. Réduction, Historique (Rollback) & Page Principale (Lignes 415–588)</h3>
{highlight_python(read_lines('projet_fd/atelier.py', 500, 526), 500)}
{highlight_python(read_lines('projet_fd/atelier.py', 538, 588), 538)}
<div class="fn-card">
    <div class="fn-title">Points clés à expliquer</div>
    <ul>
        <li><span class="badge">L.467–495</span> <strong>ACP intelligente :</strong> sur &gt;50 colonnes, pré-sélectionne automatiquement les 30 variables à plus forte variance et trace le graphe de variance sur 3 000 lignes max.</li>
        <li><span class="badge">L.508</span> <strong>Annuler 1 étape :</strong> <code>historique.pop()</code> dépile le dernier état et restaure <code>df</code>.</li>
        <li><span class="badge">L.517–518</span> <strong>Revenir à l'étape N :</strong> <code>del historique[etape:]</code> tronque le futur et restaure l'état exact de l'étape choisie.</li>
        <li><span class="badge">L.524</span> Expression régulière <code>re.sub(r'\\*\\*(.+?)\\*\\*', r'\\1', ...)</code> retire le gras Markdown sans casser la puissance Python <code>** 2</code> lors de l'export du journal <code>.txt</code> !</li>
        <li><span class="badge">L.562</span> <code>st.radio</code> remplace <code>st.tabs</code> pour n'exécuter que l'onglet actif.</li>
    </ul>
</div>
"""

# ==============================================================================
# PDF 4 : CODE DE preprocessing.py EN DÉTAIL
# ==============================================================================
body_4 = f"""
<h2>Vue d'ensemble de <code>projet_fd/preprocessing.py</code> (564 lignes)</h2>
<p><strong>Principe fondamental :</strong> Toutes les fonctions de ce fichier sont des <strong>fonctions pures</strong>. Elles prennent un DataFrame, le clonent (<code>df = df.copy()</code>), appliquent la transformation et retournent un tuple <code>(nouveau_df, message_journal)</code>. Aucune dépendance à Streamlit ici !</p>

<h3>1. Chargement Multi-Formats & Cache Binaire (Lignes 20–97)</h3>
{highlight_python(read_lines('projet_fd/preprocessing.py', 68, 96), 68)}
<div class="fn-card">
    <div class="fn-title">Détails des fonctions de lecture</div>
    <ul>
        <li><code>charger_fichier(fichier)</code> : dispatche selon l'extension (<code>.csv</code>, <code>.txt</code>, <code>.arff</code>, <code>.xlsx</code>).</li>
        <li><code>lire_csv(contenu)</code> : teste successivement les encodages (<code>utf-8-sig</code> puis <code>cp1252</code> Windows/Excel) et laisse Pandas deviner le séparateur (<code>sep=None, engine='python'</code>).</li>
        <li><code>nettoyer_apres_chargement(df)</code> : supprime les colonnes entièrement vides et les colonnes parasites <code>Unnamed: ...</code>.</li>
        <li><code>lire_arff(source)</code> : vérifie si un cache binaire <code>.pkl</code> existe pour un chargement en 0.1s ; sinon parse via <code>scipy.io.arff.loadarff</code>, décode les chaînes bytes en UTF-8, remplace <code>'?'</code> par <code>NaN</code>, et génère le cache <code>.pkl</code>.</li>
    </ul>
</div>

<h3>2. Qualité, Statistiques & Détection de la Cible (Lignes 104–156)</h3>
{highlight_python(read_lines('projet_fd/preprocessing.py', 104, 134), 104)}
<ul>
    <li><code>est_numerique(serie)</code> : retourne <code>True</code> si numérique et non-booléen.</li>
    <li><code>index_cible_probable(df)</code> : cherche une colonne nommée <code>class</code>, <code>target</code>, <code>outcome</code>... sinon renvoie la dernière colonne (<code>len(df.columns) - 1</code>).</li>
    <li><code>resume_colonnes(df)</code> & <code>statistiques_colonne(serie)</code> : génèrent les tableaux de qualité (type, manquantes, uniques) et la comparaison Avant/Après.</li>
</ul>

<div class="page-break"></div>

<h3>3. Imputation & Traitement des Outliers IQR (Lignes 160–265)</h3>
{highlight_python(read_lines('projet_fd/preprocessing.py', 247, 265), 247)}
<ul>
    <li><code>remplacer_manquantes()</code> : Moyenne, Médiane, Mode, ou valeur constante (ciblée possible sur une liste d'indices <code>lignes</code>).</li>
    <li><code>remplacer_par_groupe()</code> : imputation conditionnelle intelligente via <code>df.groupby(groupe)[col].transform(...)</code> (ex: moyenne des patients malades vs sains).</li>
    <li><code>zeros_en_manquantes()</code> : convertit les <code>0</code> aberrants (ex: insuline = 0) en <code>NaN</code>.</li>
    <li><code>bornes_iqr()</code> : règle de Tukey <strong>[Q₁ − 1.5 × IQR ; Q₃ + 1.5 × IQR]</strong>.</li>
    <li><code>supprimer_outliers()</code> (retire les lignes) vs <code>plafonner_outliers()</code> (winsorisation : ramène aux bornes via <code>.clip(bas, haut)</code> sans perdre de lignes).</li>
</ul>

<h3>4. Normalisation, Encodage & Discrétisation (Lignes 267–410)</h3>
{highlight_python(read_lines('projet_fd/preprocessing.py', 267, 290), 267)}
<ul>
    <li><code>normaliser_minmax()</code> : <strong>(X − min) / (max − min) ∈ [0 ; 1]</strong>. Protégé contre la division par zéro si colonne constante.</li>
    <li><code>standardiser_zscore()</code> : <strong>(X − μ) / σ</strong> (moyenne 0, écart-type 1).</li>
    <li><code>normaliser_decimale()</code> : divise par <strong>10ᵏ</strong> tel que max(|X|) / 10ᵏ &lt; 1.</li>
    <li><code>encoder_label()</code> : assigne un entier 0, 1, 2... (<code>pd.factorize</code>).</li>
    <li><code>encoder_onehot()</code> : crée des colonnes binaires 0/1 via <code>pd.get_dummies(..., dtype=int)</code>.</li>
    <li><code>discretiser()</code> : découpe en intervalles de même largeur (<code>pd.cut</code>) ou même effectif (<code>pd.qcut</code>).</li>
    <li><code>lisser_intervalles()</code> & <code>transformer_log()</code> : lissage par moyenne/médiane/bornes de bin, et <strong>ln(1 + x)</strong> pour réduire l'asymétrie.</li>
</ul>

<h3>5. Manipulation Lignes, Formules, Équilibrage & ACP (Lignes 451–564)</h3>
<ul>
    <li><code>creer_colonne()</code> : exécute <code>df.eval(formule)</code> pour évaluer des formules mathématiques vectorisées.</li>
    <li><code>filtrer_lignes()</code>, <code>trier()</code>, <code>supprimer_doublons()</code>, <code>echantillonner()</code>.</li>
    <li><code>equilibrer_classes()</code> : Sur-échantillonnage (duplication aléatoire des classes minoritaires) ou Sous-échantillonnage (réduction à la taille de la classe minoritaire).</li>
    <li><code>selection_par_correlation()</code> : garde les <strong>k</strong> variables les plus corrélées à la cible (<code>corrwith().abs().nlargest(k)</code>).</li>
    <li><code>supprimer_variables_redondantes()</code> : élimine les colonnes ayant une corrélation <strong>|r| &gt; seuil</strong> entre elles.</li>
    <li><code>appliquer_acp()</code> : standardise avec <code>StandardScaler</code> puis projette sur <strong>k</strong> composantes principales via <code>sklearn.decomposition.PCA</code>.</li>
</ul>
"""

# ==============================================================================
# PDF 5 : CODE DE algorithms.py EN DÉTAIL
# ==============================================================================
body_5 = f"""
<h2>Vue d'ensemble de <code>projet_fd/algorithms.py</code> (245 lignes)</h2>
<p>Contient toute la logique d'apprentissage automatique (Scikit-Learn), les vérifications, les métriques d'évaluation, les calculs manuels pour l'examen et le benchmarking.</p>

<h3>1. Détection, Vérification & Découpage (Lignes 32–64)</h3>
{highlight_python(read_lines('projet_fd/algorithms.py', 32, 64), 32)}
<div class="fn-card">
    <div class="fn-title">Points clés</div>
    <ul>
        <li><code>detecter_probleme()</code> : Classification si non-numérique ou <strong>&le; 10</strong> modalités distinctes ; Régression sinon.</li>
        <li><code>verifier_donnees()</code> : refuse l'entraînement s'il reste des colonnes textuelles non encodées ou des valeurs manquantes.</li>
        <li><code>separer()</code> : appelle <code>train_test_split(..., stratify=strat)</code> avec un filet de sécurité <code>except ValueError</code> si une classe rare a moins de 2 exemples.</li>
    </ul>
</div>

<h3>2. Création & Entraînement des 7 Modèles (Lignes 70–97)</h3>
{highlight_python(read_lines('projet_fd/algorithms.py', 70, 97), 70)}
<div class="fn-card">
    <div class="fn-title">Points clés</div>
    <ul>
        <li><strong>k-NN :</strong> <code>KNeighborsClassifier(n_neighbors=k, metric=distance)</code> (Euclidienne ou Manhattan).</li>
        <li><strong>Naive Bayes :</strong> <code>GaussianNB()</code> (lois normales) vs <code>MultinomialNB()</code> (vérifie à la ligne 91 qu'il n'y a aucune valeur négative !).</li>
        <li><strong>C4.5 vs CART :</strong> tous deux utilisent <code>DecisionTreeClassifier</code>, C4.5 avec <code>criterion='entropy'</code> et CART avec <code>criterion='gini'</code>.</li>
        <li><strong>Régression :</strong> <code>LinearRegression()</code> (moindres carrés ordinaires).</li>
    </ul>
</div>

<div class="page-break"></div>

<h3>3. Métriques & Calculs « À La Main » (Lignes 103–165)</h3>
{highlight_python(read_lines('projet_fd/algorithms.py', 103, 165), 103)}
<div class="fn-card">
    <div class="fn-title">Détail mathématique des formules</div>
    <ul>
        <li><span class="badge">L.108–111</span> <strong>Binary vs Macro :</strong> si 2 classes, calcule Precision/Recall/F1 sur la classe positive (<code>average='binary'</code>). Si &gt;2 classes (comme MNIST 10 classes), passe automatiquement en moyenne <code>macro</code> !</li>
        <li><span class="badge">L.124–131</span> <strong>Régression :</strong> MAE, MSE, <strong>RMSE = &radic;MSE</strong> et <strong>R²</strong>.</li>
        <li><span class="badge">L.138–147</span> <strong>Entropie & Gini à la main :</strong> <strong>H = &minus;&Sigma; pᵢ log₂(pᵢ)</strong> et <strong>G = 1 &minus; &Sigma; pᵢ²</strong>.</li>
        <li><span class="badge">L.150–154</span> <strong>Moindres Carrés à la main :</strong> <strong>a = &Sigma;(x&minus;x&#772;)(y&minus;y&#772;) / &Sigma;(x&minus;x&#772;)²</strong> et <strong>b = y&#772; &minus; a&middot;x&#772;</strong>.</li>
        <li><span class="badge">L.157–164</span> <strong>Boucle de Tuning k-NN :</strong> teste <strong>k = 1..30</strong> pour tracer la courbe du meilleur k.</li>
    </ul>
</div>

<h3>4. Validation Croisée & Benchmarking Global (Lignes 171–245)</h3>
{highlight_python(read_lines('projet_fd/algorithms.py', 171, 213), 171)}
<div class="fn-card">
    <div class="fn-title">Points clés</div>
    <ul>
        <li><span class="badge">L.174–181</span> Utilise <code>StratifiedKFold</code> en classification (avec fallback <code>KFold</code> si classe trop petite) et <code>KFold</code> en régression.</li>
        <li><span class="badge">L.195–245</span> <code>comparer_validation_croisee</code>, <code>comparer_classification</code> et <code>comparer_regression</code> évaluent tous les algorithmes compatibles dans une boucle uniforme avec gestion d'erreurs isolée (si Multinomial NB échoue sur des valeurs négatives, il est signalé sans faire planter les autres modèles !).</li>
    </ul>
</div>
"""

# ==============================================================================
# PDF 6 : CODE DE charts.py & theme.py EN DÉTAIL
# ==============================================================================
body_6 = f"""
<h2>Partie A — <code>projet_fd/charts.py</code> (313 lignes)</h2>
<p>Génère toutes les figures Matplotlib. Règle d'or : <code>matplotlib.use('Agg')</code> (mode serveur sans fenêtre graphique) et chaque fonction retourne un objet <code>fig</code> qui sera ensuite affiché et fermé par <code>app.py</code>.</p>

<h3>1. Thème & Graphiques d'Exploration (Lignes 24–135)</h3>
{highlight_python(read_lines('projet_fd/charts.py', 81, 108), 81)}
<ul>
    <li><code>definir_theme(sombre)</code> : met à jour <code>plt.rcParams</code> (fond sombre <code>#0f172a</code> ou blanc <code>#ffffff</code>) pour que les graphiques s'intègrent au thème de l'interface.</li>
    <li><code>histogramme_boxplot(serie)</code> : crée 2 graphiques superposés partageant le même axe X (<code>sharex=True</code>) : boxplot en haut pour voir les outliers, histogramme + moyenne + médiane en bas.</li>
    <li><code>barres_categories(serie)</code> : diagramme en barres pour les variables qualitatives (ou la cible <code>class</code>).</li>
    <li><code>heatmap_correlation(df)</code> : <strong>Optimisation MNIST :</strong> si &gt;30 variables, filtre les <strong>25 variables ayant la plus forte variance</strong> pour éviter une figure de 500 pouces !</li>
    <li><code>variance_acp(X, nb_choisi)</code> : barres de variance expliquée par chaque composante + courbe rouge de variance cumulée + ligne seuil 80%.</li>
</ul>

<h3>2. Graphiques de Classification & Améliorations MNIST (Lignes 137–220)</h3>
{highlight_python(read_lines('projet_fd/charts.py', 173, 219), 173)}
<ul>
    <li><code>matrice_confusion(cm, classes)</code> : grille bicolore avec valeurs numériques centrées et contraste texte automatique (blanc sur bleu foncé, noir sur clair).</li>
    <li><code>courbe_k(accuracies, k_choisi)</code> : courbe d'accuracy de <strong>k = 1..30</strong>, étoile orange sur le k optimal et pointillé vertical sur le k choisi.</li>
    <li><code>arbre_decision()</code> : zoom dynamique (par défaut 2 niveaux si &gt;4 classes), <code>proportion=True</code> et large canevas pour zéro chevauchement.</li>
    <li><code>importance_variables()</code> : trie par importance et n'affiche que le <strong>Top 15</strong> si &gt;20 variables.</li>
    <li><code>carte_importance_mnist()</code> : reformate les 784 importances en image 28×28 (<code>.reshape(28, 28)</code>) pour visualiser la zone centrale regardée par l'arbre.</li>
</ul>

<div class="page-break"></div>

<h3>3. Graphiques de Régression & Comparaison (Lignes 227–313)</h3>
<ul>
    <li><code>droite_regression()</code> : nuage des points Train (bleu) et Test (orange) traversés par la droite rouge <strong>Y = aX + b</strong>.</li>
    <li><code>reel_vs_predit()</code> : compare prédictions vs vraies valeurs avec la diagonale idéale <strong>y = x</strong> en rouge.</li>
    <li><code>residus()</code> : erreurs <strong>(y_test &minus; y_pred)</strong> autour de la ligne horizontale 0.</li>
    <li><code>influence_coefficients()</code> : barres horizontales vertes (effet positif) et rouges (effet négatif) des variables standardisées.</li>
    <li><code>barres_plis()</code> & <code>barres_comparaison()</code> : graphiques en barres des scores K-Fold et du benchmarking final.</li>
</ul>

<h2>Partie B — <code>projet_fd/theme.py</code> (105 lignes)</h2>
<p>Gère le basculement Clair / Sombre en temps réel. Comme Streamlit ne permet pas nativement de recharger <code>config.toml</code> en pleine session, <code>theme.py</code> injecte du CSS personnalisé.</p>
{highlight_python(read_lines('projet_fd/theme.py', 87, 105), 87)}
<div class="fn-card">
    <div class="fn-title">Astuces CSS remarquables pour l'examen</div>
    <ul>
        <li><span class="badge">L.23–27</span> Positionne l'interrupteur <code>🌙 Mode sombre</code> en position fixe dans la barre supérieure droite à côté du bouton <em>Deploy</em>.</li>
        <li><span class="badge">L.88</span> <strong>Astuce géniale :</strong> Les tableaux <code>st.dataframe</code> de Streamlit sont dessinés sur un Canvas HTML5 (impossible à styler en CSS normal). La règle <code>filter: invert(0.9) hue-rotate(180deg);</code> inverse intelligemment la luminosité du tableau tout en préservant les teintes de couleurs !</li>
        <li><span class="badge">L.95–105</span> <code>appliquer_theme(sombre)</code> synchronise aussi les graphiques Matplotlib via <code>charts.definir_theme(sombre)</code>.</li>
    </ul>
</div>
"""

docs = [
    ("01_Architecture_et_Scenario_MNIST", "GUIDE EXAMEN — PARTIE 1", "Architecture & Scénario Complet sur dataset_554.arff", "Vue d'ensemble MVC, optimisations 128 Mo, parcours de test & questions pièges", body_1),
    ("02_Code_app_py_En_Detail", "GUIDE EXAMEN — PARTIE 2", "Analyse Ligne par Ligne : app.py", "Interface principale, st.session_state, cache, signatures & prédiction 28x28", body_2),
    ("03_Code_atelier_py_En_Detail", "GUIDE EXAMEN — PARTIE 3", "Analyse Ligne par Ligne : atelier.py", "Prétraitement non-destructif, pile d'historique, Rollback & protections", body_3),
    ("04_Code_preprocessing_py_En_Detail", "GUIDE EXAMEN — PARTIE 4", "Analyse Détaillée : preprocessing.py", "Fonctions pures de lecture ARFF/CSV, imputation, normalisation, IQR & ACP", body_4),
    ("05_Code_algorithms_py_En_Detail", "GUIDE EXAMEN — PARTIE 5", "Analyse Détaillée : algorithms.py", "Scikit-Learn, calculs manuels (Gini, Entropie, Moindres Carrés) & K-Fold", body_5),
    ("06_Code_charts_et_theme_py_En_Detail", "GUIDE EXAMEN — PARTIE 6", "Analyse Détaillée : charts.py & theme.py", "Visualisations Matplotlib, arbre zoomé, carte 28x28 & injection CSS sombre", body_6),
]

html_files = []
for fname, tag, title, sub, body in docs:
    hp = build_doc(fname, tag, title, sub, body)
    html_files.append(hp)
    print(f"HTML généré : {hp}")

# Conversion en lot de tous les HTML vers PDF via une seule instance Word COM
ps_script = f'''
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$dir = (Resolve-Path "{OUT_DIR}").Path

Get-ChildItem -Path $dir -Filter "*.html" | ForEach-Object {{
    $html = $_.FullName
    $pdf = [System.IO.Path]::ChangeExtension($html, ".pdf")
    Write-Host "Conversion de $($_.Name)..."
    $doc = $word.Documents.Open($html)
    $doc.SaveAs([ref]$pdf, [ref]17)
    $doc.Close()
    Remove-Item $html
}}
$word.Quit()
Write-Host "Tous les PDFs ont ete generes avec succes !"
'''

ps_path = OUT_DIR / "batch_convert.ps1"
with open(ps_path, "w", encoding="utf-8") as f:
    f.write(ps_script)

print("Lancement de la conversion PDF via Word COM...")
subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(ps_path)], check=True)
if ps_path.exists():
    ps_path.unlink()
print("Terminé !")
