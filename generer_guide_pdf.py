# -*- coding: utf-8 -*-
"""
generer_guide_pdf.py
Génère le document complet d'explication de l'application et du code ligne par ligne
au format HTML stylisé, puis le convertit en PDF haute définition via Word COM.
"""
import os
import subprocess
from pathlib import Path

html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Guide d'Examen — Explication Ligne par Ligne de l'Interface Streamlit</title>
<style>
    @page {
        size: A4;
        margin: 2cm 2cm 2cm 2cm;
    }
    body {
        font-family: 'Segoe UI', Arial, sans-serif;
        color: #1e293b;
        line-height: 1.5;
        font-size: 11pt;
    }
    h1 {
        color: #1e3a8a;
        font-size: 24pt;
        border-bottom: 3px solid #2563eb;
        padding-bottom: 8px;
        margin-top: 0;
    }
    h2 {
        color: #1e40af;
        font-size: 16pt;
        border-bottom: 1.5px solid #cbd5e1;
        padding-bottom: 4px;
        margin-top: 24pt;
        page-break-after: avoid;
    }
    h3 {
        color: #0f766e;
        font-size: 13pt;
        margin-top: 16pt;
        page-break-after: avoid;
    }
    h4 {
        color: #334155;
        font-size: 11.5pt;
        margin-top: 12pt;
        font-weight: bold;
    }
    p {
        margin: 6pt 0;
        text-align: justify;
    }
    ul, ol {
        margin: 6pt 0 6pt 20pt;
    }
    li {
        margin-bottom: 4pt;
    }
    .code-block {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-left: 4px solid #2563eb;
        padding: 8pt 12pt;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 9.5pt;
        margin: 8pt 0;
        white-space: pre-wrap;
        color: #0f172a;
    }
    .badge {
        display: inline-block;
        padding: 2px 6px;
        font-size: 8.5pt;
        font-weight: bold;
        border-radius: 4px;
        background-color: #e0e7ff;
        color: #3730a3;
    }
    .badge-algo {
        background-color: #ccfbf1;
        color: #115e59;
    }
    .alert-piege {
        background-color: #fef2f2;
        border: 1px solid #fecaca;
        border-left: 4px solid #ef4444;
        padding: 8pt 12pt;
        margin: 10pt 0;
        border-radius: 2px;
    }
    .alert-piege strong {
        color: #991b1b;
    }
    .alert-note {
        background-color: #eff6ff;
        border: 1px solid #bfdbfe;
        border-left: 4px solid #3b82f6;
        padding: 8pt 12pt;
        margin: 10pt 0;
        border-radius: 2px;
    }
    .alert-note strong {
        color: #1e40af;
    }
    .table-container {
        width: 100%;
        border-collapse: collapse;
        margin: 10pt 0;
        font-size: 10pt;
    }
    .table-container th, .table-container td {
        border: 1px solid #cbd5e1;
        padding: 6pt 8pt;
        text-align: left;
    }
    .table-container th {
        background-color: #f1f5f9;
        color: #0f172a;
        font-weight: bold;
    }
    .page-break {
        page-break-before: always;
    }
    .title-box {
        background-color: #0f172a;
        color: #ffffff;
        padding: 24pt;
        border-radius: 6px;
        margin-bottom: 24pt;
    }
    .title-box h1 {
        color: #ffffff;
        border-bottom: 2px solid #38bdf8;
    }
    .title-box p {
        color: #cbd5e1;
        font-size: 12pt;
    }
</style>
</head>
<body>

<div class="title-box">
    <h1>GUIDE DE SOUTENANCE & EXAMEN ORAL</h1>
    <p><strong>Application de Fouille de Données (Data Mining) avec Streamlit</strong></p>
    <p>Explication intégrale du fonctionnement, des algorithmes et <strong>analyse ligne par ligne du code de l'interface</strong>.</p>
    <p style="font-size: 10pt; color: #94a3b8; margin-top: 12pt;">
        Auteurs : Hamraras Yakoub & Zeghib Abdennour | Projet Universitaire Master / Ingénieur | Code source : github.com/yakoubham23/data-mining
    </p>
</div>

<h2>Table des Matières</h2>
<ol>
    <li><strong>Vue d'Ensemble & Architecture du Projet</strong></li>
    <li><strong>Le Fonctionnement Interne de Streamlit (Ce qu'il faut savoir pour l'examen)</strong></li>
    <li><strong>Explication Détaillée Ligne par Ligne de <code>app.py</code> (Lignes 1 à 580)</strong>
        <ul>
            <li>Bloc 1 : En-tête, Imports et Configuration Générale (Lignes 1 à 35)</li>
            <li>Bloc 2 : Outils d'Affichage et Persistance de l'État (Lignes 37 à 80)</li>
            <li>Bloc 3 : Barre Latérale et Navigation (Lignes 82 à 110)</li>
            <li>Bloc 4 : Page 1 — Chargement des Données (Lignes 112 à 162)</li>
            <li>Bloc 5 : Page 2 — Exploration Statistique & Qualité (Lignes 164 à 214)</li>
            <li>Bloc 6 : Helper de Paramétrage Train / Test (Lignes 216 à 262)</li>
            <li>Bloc 7 : Page 4 — Algorithmes, Entraînement et Signature (Lignes 264 à 334)</li>
            <li>Bloc 8 : Validation Croisée K-Fold (Lignes 335 à 359)</li>
            <li>Bloc 9 : Affichage des Résultats de Classification (Lignes 360 à 425)</li>
            <li>Bloc 10 : Affichage des Résultats de Régression (Lignes 426 à 470)</li>
            <li>Bloc 11 : Formulaire de Prédiction Interactive (Lignes 471 à 487)</li>
            <li>Bloc 12 : Page 5 — Comparaison et Benchmarking Global (Lignes 489 à 564)</li>
            <li>Bloc 13 : Routeur Principal et Exécution (Lignes 566 à 580)</li>
        </ul>
    </li>
    <li><strong>Explication du Code de l'Atelier (<code>atelier.py</code>) : Le Système d'Historique Undo / Rollback</strong></li>
    <li><strong>Fiches Théoriques des Algorithmes (Pour les questions de cours de l'examinateur)</strong></li>
    <li><strong>Les 10 Questions Pièges Incontournables de l'Examen Oral & Leurs Réponses</strong></li>
</ol>

<div class="page-break"></div>

<h2>1. Vue d'Ensemble & Architecture du Projet</h2>
<p>
L'application développée est un laboratoire complet de <strong>Fouille de Données (Data Mining)</strong>, articulé autour d'une interface web interactive développée en Python avec <strong>Streamlit</strong>. Elle intègre l'ensemble des notions abordées lors des travaux pratiques (TP1 à TP4) :
</p>
<ul>
    <li><strong>TP1</strong> : Algorithme des <em>k</em> plus proches voisins (<strong>k-NN</strong>) et influence du paramètre <em>k</em> et des métriques de distance.</li>
    <li><strong>TP2</strong> : Classification bayésienne naïve (<strong>Naive Bayes</strong> Gaussien et Multinomial) et calcul des probabilités <em>a priori</em> et conditionnelles.</li>
    <li><strong>TP3</strong> : Arbres de décision (<strong>C4.5</strong> basé sur l'entropie de Shannon et le gain d'information, et <strong>CART</strong> basé sur l'indice de Gini).</li>
    <li><strong>TP4</strong> : Régression linéaire simple (formule manuelle des moindres carrés) et régression linéaire multiple avec analyse des résidus.</li>
    <li><strong>Projet Global</strong> : Un pipeline complet de prétraitement non-destructif (imputation, encodage, normalisation, détection d'outliers par la méthode IQR, édition directe des données, équilibrage des classes).</li>
</ul>

<h3>Découpage Modulaire (Architecture Logicielle)</h3>
<table class="table-container">
    <tr>
        <th>Fichier</th>
        <th>Rôle & Responsabilité</th>
        <th>Lignes</th>
    </tr>
    <tr>
        <td><code>app.py</code></td>
        <td><strong>Chef d'orchestre de l'interface</strong> : barre latérale, navigation, gestion de <code>st.session_state</code>, pages 1, 2, 4 et 5.</td>
        <td>580</td>
    </tr>
    <tr>
        <td><code>atelier.py</code></td>
        <td><strong>Page 3 (Atelier)</strong> : transformations interactives des données, 6 onglets spécialisés, système d'historique avec Rollback.</td>
        <td>481</td>
    </tr>
    <tr>
        <td><code>preprocessing.py</code></td>
        <td><strong>Moteur de prétraitement pur</strong> : fonctions pures prenant un DataFrame et renvoyant une copie modifiée sans effet de bord.</td>
        <td>510</td>
    </tr>
    <tr>
        <td><code>algorithms.py</code></td>
        <td><strong>Moteur mathématique</strong> : implémentation et entraînement des modèles scikit-learn, calculs manuels (moindres carrés, Gini, entropie).</td>
        <td>245</td>
    </tr>
    <tr>
        <td><code>charts.py</code></td>
        <td><strong>Générateur visuel</strong> : création de graphiques Matplotlib retournés sous forme d'objets Figure pour être affichés dans Streamlit.</td>
        <td>279</td>
    </tr>
    <tr>
        <td><code>theme.py</code></td>
        <td><strong>Gestion du style</strong> : injection de règles CSS pour le basculement dynamique entre mode clair et mode sombre.</td>
        <td>100</td>
    </tr>
</table>

<div class="page-break"></div>

<h2>2. Le Fonctionnement Interne de Streamlit</h2>
<p>
Pour réussir votre examen, vous <strong>devez impérativement comprendre comment Streamlit fonctionne en coulisses</strong>, car c'est la première chose que les professeurs vérifient.
</p>

<h3>Le Paradigme du "Re-run" (Ré-exécution Intégrale)</h3>
<p>
Contrairement à une application web traditionnelle (ex: Django, Flask ou React), un script Streamlit <strong>s'exécute de haut en bas à chaque interaction utilisateur</strong> :
</p>
<ul>
    <li>Si l'utilisateur déplace un curseur (<code>st.slider</code>), le script recommence à la ligne 1 et s'exécute jusqu'à la fin.</li>
    <li>Si l'utilisateur clique sur un bouton (<code>st.button</code>), tout le script recommence à la ligne 1.</li>
    <li>Si l'utilisateur change d'onglet ou coche une case, le script recommence à la ligne 1.</li>
</ul>

<div class="alert-piege">
    <strong>Question Piège d'Examen :</strong> <em>"Si le script recommence à zéro à chaque clic, pourquoi vos données prétraitées ne sont-elles pas effacées à chaque fois ?"</em><br>
    <strong>Réponse :</strong> Grâce à l'objet spécial <code>st.session_state</code> ! C'est un dictionnaire mémoire persistant partagé qui est conservé côté serveur pour la session de ce navigateur. Les variables Python locales ordinaires disparaissent à chaque re-run, mais tout ce qui est rangé dans <code>st.session_state</code> est conservé intact d'un re-run à l'autre.
</div>

<h3>Les 3 Piliers de l'Application</h3>
<ol>
    <li><strong><code>st.session_state</code></strong> : Stocke le DataFrame actif (<code>df</code>), la copie d'origine (<code>df_original</code>), l'historique d'annulation (<code>historique</code>), et le dernier modèle entraîné (<code>resultat</code>).</li>
    <li><strong><code>@st.cache_data</code></strong> : Utilisé sur <code>dataset_exemple()</code>. Streamlit intercepte l'appel : si la fonction a déjà été exécutée avec le même argument, il renvoie le résultat stocké en mémoire cache au lieu de relire le disque dur.</li>
    <li><strong><code>st.rerun()</code></strong> : Force immédiatement une nouvelle exécution du script depuis la première ligne. On l'utilise dès qu'une action modifie l'état des données (ex: après une normalisation ou une suppression de colonne) pour que l'interface se mette à jour instantanément.</li>
</ol>

<div class="page-break"></div>

<h2>3. Explication Détaillée Ligne par Ligne de <code>app.py</code></h2>

<h3>Bloc 1 : En-tête, Imports et Configuration Générale (Lignes 1 à 35)</h3>
<div class="code-block">1:  \"\"\"
2:  app.py — Interface Streamlit du projet de Fouille de Données.
...
12: \"\"\"
13: from pathlib import Path
14: 
15: import matplotlib.pyplot as plt
16: import numpy as np
17: import pandas as pd
18: import streamlit as st
19: from sklearn.datasets import load_diabetes, load_iris
20: 
21: import algorithms as algo
22: import atelier
23: import charts
24: import preprocessing as prep
25: import theme
26: 
27: DOSSIER = Path(__file__).parent
28: 
29: st.set_page_config(page_title="Projet Fouille de Données", page_icon="📊", layout="wide")
30: 
31: # Thème clair / sombre
33: theme.appliquer_theme(st.session_state.get('mode_sombre', False))
34: theme.bouton_theme()</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 1-12</strong> : Docstring du module décrivant la finalité du fichier et listant les 5 pages disponibles.</li>
    <li><strong>Ligne 13 (<code>from pathlib import Path</code>)</strong> : Importe la classe moderne de gestion des chemins de fichiers. Avantage pour l'examen : <code>Path</code> gère nativement les barres obliques Windows (<code>\</code>) et Unix (<code>/</code>), évitant les bugs multiplateformes.</li>
    <li><strong>Lignes 15-20</strong> : Importation des bibliothèques scientifiques standards de l'écosystème Python : Matplotlib pour les tracés, NumPy pour les tableaux numériques, Pandas pour les DataFrames, Streamlit pour le framework web, et les datasets d'exemple officiels de Scikit-Learn.</li>
    <li><strong>Lignes 21-25</strong> : Importation des 5 modules locaux créés spécifiquement pour le projet. L'utilisation d'alias courts (<code>algo</code>, <code>prep</code>) rend le code plus lisible et concis.</li>
    <li><strong>Ligne 27 (<code>DOSSIER = Path(__file__).parent</code>)</strong> : <span class="badge">Ligne Cruciale</span> Récupère le chemin absolu du dossier contenant <code>app.py</code>. Cela garantit que l'accès au dossier <code>data/diabetes_pima.arff</code> fonctionne TOUJOURS, quel que soit le dossier depuis lequel l'utilisateur a lancé la commande dans son terminal.</li>
    <li><strong>Ligne 29 (<code>st.set_page_config(...)</code>)</strong> : Configure le titre de l'onglet du navigateur, l'icône, et active le mode <code>layout="wide"</code> (pleine largeur de l'écran). <em>Attention examen : Cette fonction doit obligatoirement être la TOUTE PREMIÈRE commande Streamlit exécutée dans le script sous peine d'erreur !</em></li>
    <li><strong>Lignes 33-34</strong> : Applique le thème CSS injecté selon la valeur booléenne stockée dans <code>st.session_state</code> (par défaut <code>False</code> = thème clair), puis place le bouton de bascule en haut de l'interface.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 2 : Outils d'Affichage et Persistance de l'État (Lignes 37 à 80)</h3>
<div class="code-block">41: def afficher(fig):
42:     \"\"\"Affiche une figure matplotlib puis libère la mémoire.\"\"\"
43:     st.pyplot(fig, use_container_width=True)
44:     plt.close(fig)
45: 
47: def definir_dataset(df, nom):
48:     \"\"\"Remplace le dataset en cours et remet tout à zéro.\"\"\"
49:     st.session_state.df_original = df.copy()
50:     st.session_state.df = df.copy()
51:     st.session_state.nom = nom
52:     st.session_state.historique = []
53:     st.session_state.derniere_op = None
54:     st.session_state.resultat = None
55: 
57: @st.cache_data
58: def dataset_exemple(nom):
...
68: 
73: if 'df' not in st.session_state:
74:     st.session_state.df = None
75:     st.session_state.nom = None
76:     st.session_state.historique = []
77:     st.session_state.derniere_op = None
78:     st.session_state.resultat = None</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 41-44 (<code>afficher(fig)</code>)</strong> :
        <ul>
            <li><code>st.pyplot(fig, use_container_width=True)</code> : Dessine l'objet Figure de Matplotlib dans l'interface Streamlit en l'adaptant à la largeur du conteneur.</li>
            <li><code>plt.close(fig)</code> : <span class="badge">Question d'examen fréquente</span> <strong>Pourquoi fermer la figure ?</strong> Si on n'appelle pas <code>plt.close()</code>, Matplotlib conserve la figure en mémoire RAM. À chaque re-run Streamlit, de nouvelles figures s'accumulent, provoquant un avertissement de mémoire saturée (<em>Memory Leak</em>). Fermer la figure libère immédiatement la mémoire vive.</li>
        </ul>
    </li>
    <li><strong>Ligne 47-55 (<code>definir_dataset(df, nom)</code>)</strong> :
        <ul>
            <li><code>st.session_state.df_original = df.copy()</code> : Conserve une copie de référence des données brutes. <strong>Pourquoi <code>.copy()</code> ?</strong> En Python, affecter un DataFrame (<code>b = a</code>) ne crée qu'une référence pointeur. Sans <code>.copy()</code>, modifier <code>df</code> modifierait aussi <code>df_original</code> !</li>
            <li><code>st.session_state.df = df.copy()</code> : Le DataFrame actif de travail.</li>
            <li><code>st.session_state.historique = []</code> : Réinitialise la pile d'historique de l'Atelier.</li>
            <li><code>st.session_state.resultat = None</code> : Efface le modèle entraîné précédent (car il n'est plus valable sur le nouveau dataset).</li>
        </ul>
    </li>
    <li><strong>Ligne 57-68 (<code>@st.cache_data def dataset_exemple(nom)</code>)</strong> :
        <ul>
            <li>Le décorateur <code>@st.cache_data</code> indique à Streamlit de garder en mémoire le résultat du chargement. Pour "Diabetes Pima (TP1, TP2)", il appelle <code>prep.lire_arff(...)</code>. Pour "Iris (TP3)", il appelle <code>load_iris()</code>. Pour "Diabetes sklearn (TP4)", il charge la version régression.</li>
        </ul>
    </li>
    <li><strong>Ligne 73-79 (<code>if 'df' not in st.session_state:</code>)</strong> :
        <ul>
            <li>Initialisation défensive exécutée une seule fois lors de l'ouverture du site dans le navigateur. Si on ne mettait pas la condition <code>if 'df' not in st.session_state</code>, chaque clic remettrait <code>st.session_state.df = None</code>, rendant l'application inutilisable !</li>
        </ul>
    </li>
</ul>

<div class="page-break"></div>

<h3>Bloc 3 : Barre Latérale et Navigation (Lignes 82 à 110)</h3>
<div class="code-block">85: with st.sidebar:
86:     st.title("📊 Projet FD")
87:     st.caption("Prétraitement & algorithmes de fouille de données")
88:     page = st.radio("Navigation", ["1. Données", "2. Exploration", "3. Atelier de données",
89:                                    "4. Algorithmes", "5. Comparaison"],
90:                     label_visibility='collapsed',
91:                     format_func=lambda p: p.replace('.', '\\.', 1))
92:     st.divider()
93: 
95:     df = st.session_state.df
96:     if df is None:
97:         st.info("Aucune donnée chargée.\n\nCommencez par la page **1. Données**.")
98:     else:
99:         st.markdown(f"**Fichier :** {st.session_state.nom}")
100:        st.markdown(f"**Taille :** {df.shape[0]} lignes × {df.shape[1]} colonnes")
101:        st.markdown(f"**Opérations appliquées :** {len(st.session_state.historique)}")
102:
103:        st.download_button("⬇ Télécharger les données (CSV)", df.to_csv(index=False).encode('utf-8'),
104:                           file_name="donnees_pretraitees.csv", mime='text/csv',
105:                           use_container_width=True)
106:        if st.button("↺ Revenir aux données d'origine", use_container_width=True):
107:            definir_dataset(st.session_state.df_original, st.session_state.nom)
108:            st.rerun()</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 85 (<code>with st.sidebar:</code>)</strong> : Tout le bloc indenté est injecté dans le volet rétractable de gauche (la barre latérale).</li>
    <li><strong>Lignes 88-91 (<code>st.radio</code>)</strong> : Crée le menu de navigation principal à 5 boutons radio.
        <ul>
            <li><code>format_func=lambda p: p.replace('.', '\\.', 1)</code> : <span class="badge">Astuce d'expert</span> En Markdown, un chiffre suivi d'un point (ex: "1. ") est interprété comme une liste ordonnée HTML <code>&lt;ol&gt;</code>, ce qui décale le texte. Échapper le point (<code>\.</code>) force l'affichage en ligne normal.</li>
        </ul>
    </li>
    <li><strong>Lignes 95-102</strong> : Si des données sont chargées en mémoire, affiche en direct les caractéristiques du tableau : le nom, les dimensions (<code>df.shape[0]</code> = lignes, <code>df.shape[1]</code> = colonnes) et le nombre d'étapes de prétraitement effectuées.</li>
    <li><strong>Lignes 103-105 (<code>st.download_button</code>)</strong> : Génère un fichier CSV téléchargeable à la volée. <code>df.to_csv(index=False).encode('utf-8')</code> convertit le DataFrame Pandas en octets UTF-8 sans inclure la colonne d'index numérique inutile.</li>
    <li><strong>Lignes 106-108 (Bouton Reset)</strong> : Si l'utilisateur clique sur "Revenir aux données d'origine", <code>definir_dataset()</code> restaure <code>df_original</code>, réinitialise l'historique à zéro, et <code>st.rerun()</code> actualise immédiatement toute l'application.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 4 : Page 1 — Chargement des Données (Lignes 112 à 162)</h3>
<div class="code-block">115: def page_donnees():
116:     st.header("1. Chargement des données")
...
122:     fichier = st.file_uploader("CSV (séparateur , ; ou tabulation), TXT, ARFF (Weka) ou Excel (.xlsx)",
123:                                type=['csv', 'txt', 'arff', 'xlsx'])
124:     # On ne recharge le fichier que s'il est nouveau (sinon on perdrait le prétraitement)
125:     if fichier is not None and st.session_state.get('fichier_charge') != (fichier.name, fichier.size):
126:         try:
127:             donnees = prep.charger_fichier(fichier)
128:         except Exception as e:
129:             st.error(f"Impossible de lire le fichier : {e}")
130:         else:
131:             definir_dataset(donnees, fichier.name)
132:             st.session_state.fichier_charge = (fichier.name, fichier.size)
133:             st.rerun()
...
136:     with st.expander("🧪 Pas de fichier sous la main ? Essayer un dataset des TP"):
137:         choix = st.selectbox("Dataset d'exemple", EXEMPLES, key='exemple')
138:         if st.button("Charger ce dataset"):
139:             definir_dataset(dataset_exemple(choix), choix)
140:             st.session_state.fichier_charge = None
141:             st.rerun()
...
156:     c1, c2, c3 = st.columns(3)
157:     c1.metric("Lignes", df.shape[0])
158:     c2.metric("Colonnes", df.shape[1])
159:     c3.metric("Valeurs manquantes", int(df.isnull().sum().sum()))
160:     st.dataframe(df.head(100), use_container_width=True)</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 122-123 (<code>st.file_uploader</code>)</strong> : Widget permettant à l'utilisateur de glisser-déposer un fichier de données. L'argument <code>type=['csv', 'txt', 'arff', 'xlsx']</code> restreint les formats acceptés.</li>
    <li><strong>Ligne 125 (Vérification anti-écrasement)</strong> : <span class="badge">Ligne Très Importante</span>
        <p><code>if fichier is not None and st.session_state.get('fichier_charge') != (fichier.name, fichier.size):</code></p>
        <p>Pourquoi cette vérification ? Si l'utilisateur charge un fichier, puis va dans l'Atelier normaliser une colonne, Streamlit ré-exécute tout le script. <code>fichier</code> est toujours présent dans le composant d'upload ! Sans cette condition, Streamlit rechargerait le fichier brut à chaque interaction et écraserait le travail de normalisation fait dans l'Atelier ! En comparant le tuple <code>(nom, taille)</code>, on ne charge le fichier qu'une seule fois.</p>
    </li>
    <li><strong>Lignes 126-134 (Bloc <code>try...except...else</code>)</strong> :
        <div class="alert-piege">
            <strong>Question Piège d'Examen :</strong> <em>"Pourquoi avez-vous mis <code>st.rerun()</code> dans la clause <code>else:</code> et non à la fin du bloc <code>try:</code> ?"</em><br>
            <strong>Réponse :</strong> Dans Streamlit, la fonction <code>st.rerun()</code> interrompt le script en levant une exception interne spéciale (<code>RerunException</code>). Si <code>st.rerun()</code> était placé dans le bloc <code>try:</code>, la clause <code>except Exception as e:</code> intercepterait l'exception interne de Streamlit et afficherait à l'utilisateur un message d'erreur rouge disant "Impossible de lire le fichier" alors que tout s'est bien passé ! Le bloc <code>else:</code> ne s'exécute que si aucune exception n'a été levée.
        </div>
    </li>
    <li><strong>Lignes 136-141 (Expander des datasets de TP)</strong> : Permet de tester immédiatement l'application sans avoir à chercher un fichier sur son disque dur (Pima Diabetes, Iris, etc.).</li>
    <li><strong>Lignes 156-160 (Aperçu)</strong> : Découpe la page en 3 colonnes de métriques visuelles avec <code>st.metric</code> et affiche le tableau dynamique des 100 premières lignes (<code>df.head(100)</code>).</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 5 : Page 2 — Exploration Statistique & Qualité (Lignes 164 à 214)</h3>
<div class="code-block">167: def page_exploration():
168:     st.header("2. Exploration des données")
169:     df = st.session_state.df
170:     numeriques = [c for c in df.columns if prep.est_numerique(df[c])]
171: 
172:     c1, c2, c3, c4 = st.columns(4)
173:     c1.metric("Lignes", df.shape[0])
174:     c2.metric("Colonnes", df.shape[1], f"{len(numeriques)} numériques", delta_color='off')
175:     c3.metric("Valeurs manquantes", int(df.isnull().sum().sum()))
176:     c4.metric("Doublons", int(df.duplicated().sum()))
177: 
178:     onglet1, onglet2, onglet3, onglet4 = st.tabs(
179:         ["📋 Colonnes", "📈 Statistiques", "📊 Graphiques", "🔗 Corrélations"])
...
187:         stats = df[numeriques].describe().T[['mean', '50%', 'std', 'min', 'max']]
188:         stats.columns = ['Moyenne', 'Médiane', 'Écart-type', 'Minimum', 'Maximum']
189:         st.dataframe(stats.style.format('{:.3f}'), use_container_width=True)
...
197:         elif prep.est_numerique(df[col]) and df[col].nunique() > 10:
198:             afficher(charts.histogramme_boxplot(df[col]))
199:             bas, haut = prep.bornes_iqr(df[col])
200:             nb_outliers = int((~df[col].between(bas, haut) & df[col].notna()).sum())
201:             nb_zeros = int((df[col] == 0).sum())
202:             st.caption(f"Outliers (méthode IQR) : **{nb_outliers}** — valeurs égales à 0 : **{nb_zeros}**")
...
210:             afficher(charts.heatmap_correlation(df[numeriques]))</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 170</strong> : Compréhension de liste filtrant les colonnes quantitatives. <code>prep.est_numerique()</code> vérifie si le type est de type <code>np.number</code> ou convertible en float.</li>
    <li><strong>Lignes 172-176</strong> : 4 indicateurs KPI résumant la santé du jeu de données, dont le nombre de doublons calculé par <code>df.duplicated().sum()</code>.</li>
    <li><strong>Lignes 178-179 (<code>st.tabs</code>)</strong> : Organise l'exploration en 4 onglets ergonomiques.</li>
    <li><strong>Lignes 187-189 (Onglet Statistiques)</strong> : <code>df[numeriques].describe().T</code> calcule les statistiques descriptives et transpose la matrice (<code>.T</code>) pour avoir les variables en lignes et les mesures en colonnes. On extrait la moyenne (<code>mean</code>), la médiane (<code>50%</code>), l'écart-type (<code>std</code>), le min et le max, puis on formate à 3 décimales.</li>
    <li><strong>Lignes 197-202 (Onglet Graphiques - Détection d'Outliers)</strong> :
        <ul>
            <li><code>df[col].nunique() > 10</code> : Si la colonne a plus de 10 valeurs distinctes, c'est une variable continue. L'application génère un histogramme avec courbe KDE combiné à un Boxplot.</li>
            <li><strong>Méthode IQR (Écart Interquartile)</strong> : $IQR = Q_3 - Q_1$. Les bornes de Tukey sont $Bas = Q_1 - 1.5 \times IQR$ et $Haut = Q_3 + 1.5 \times IQR$. Toute valeur en dehors de cet intervalle est comptabilisée comme valeur aberrante (outlier).</li>
            <li><strong>Comptage des zéros</strong> : Crucial sur le dataset Diabetes Pima (où une pression artérielle ou un taux d'insuline à 0 correspond en réalité à une valeur manquante mal encodée).</li>
        </ul>
    </li>
    <li><strong>Ligne 210 (Onglet Corrélations)</strong> : Si au moins 2 variables numériques existent, affiche la matrice de corrélation linéaire de Pearson sous forme de Heatmap de chaleur.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 6 : Helper de Paramétrage Train / Test (Lignes 216 à 262)</h3>
<div class="code-block">219: def choisir_parametres():
220:     \"\"\"Choix de la cible, des variables et de la séparation Train / Test.\"\"\"
221:     df = st.session_state.df
222:     c1, c2 = st.columns([1, 2])
223:     with c1:
224:         cible = st.selectbox("🎯 Variable cible (Y)", df.columns, index=prep.index_cible_probable(df))
225:         detecte = algo.detecter_probleme(df[cible])
226:         probleme = st.radio("Type de problème", ['Classification', 'Régression'],
227:                             index=0 if detecte == 'Classification' else 1, horizontal=True)
228:     with c2:
229:         autres = [c for c in df.columns if c != cible]
230:         par_defaut = [c for c in autres if prep.est_numerique(df[c])
231:                       and c.lower() not in ('id', 'index') and not c.lower().startswith('unnamed')]
232:         variables = st.multiselect("Variables explicatives (X)", autres, default=par_defaut)
233: 
234:     c1, c2, c3 = st.columns(3)
235:     taille_test = c1.slider("Part du Testing Set", 0.1, 0.5, 0.2, 0.05, format="%.2f")
236:     graine = c2.number_input("Graine aléatoire", 0, 9999, 42)
237:     stratifier = c3.checkbox("Stratifier (garder la proportion des classes)",
238:                              value=probleme == 'Classification',
239:                              disabled=probleme == 'Régression')
...
250:     problemes = algo.verifier_donnees(df, cible, variables)
251:     if problemes:
252:         for p in problemes:
253:             st.error(p)
254:         return None
255: 
256:     return dict(cible=cible, variables=variables, probleme=probleme,
257:                 taille_test=taille_test, graine=int(graine),
258:                 stratifier=stratifier and probleme == 'Classification')</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 219 (Fonction commune)</strong> : Cette fonction est partagée par la Page 4 (Algorithmes) et la Page 5 (Comparaison). Cela garantit une cohérence totale du paramétrage.</li>
    <li><strong>Lignes 224-227 (Détection de la cible)</strong> :
        <ul>
            <li><code>prep.index_cible_probable(df)</code> cherche en priorité une colonne nommée <code>class</code>, <code>target</code>, <code>outcome</code>, ou par défaut prend la dernière colonne.</li>
            <li><code>algo.detecter_probleme(df[cible])</code> : Si la variable cible est non-numérique ou a 10 valeurs distinctes ou moins, le système sélectionne automatiquement <strong>Classification</strong>. Sinon, il sélectionne <strong>Régression</strong>.</li>
        </ul>
    </li>
    <li><strong>Lignes 229-232 (Sélection des variables X)</strong> : Pré-sélectionne intelligemment toutes les colonnes numériques en filtrant les identifiants techniques (colonnes <code>id</code>, <code>index</code> ou <code>Unnamed</code>).</li>
    <li><strong>Lignes 234-241 (Découpage Train / Test)</strong> :
        <ul>
            <li><code>taille_test</code> : Curseur réglant la fraction du jeu de test (20% par défaut).</li>
            <li><code>graine</code> : Fixe la graine du générateur pseudo-aléatoire (<code>random_state=42</code>) pour assurer la <strong>reproductibilité scientifique</strong> des résultats.</li>
            <li><code>stratifier</code> : <span class="badge">Question d'examen fréquente</span> En classification, la stratification impose que la répartition des classes (ex: 65% de négatifs et 35% de positifs) soit identique dans le Train Set et dans le Test Set. En régression, cette option est désactivée car la cible est continue.</li>
        </ul>
    </li>
    <li><strong>Lignes 250-254 (Vérifications préliminaires)</strong> : <code>algo.verifier_donnees()</code> vérifie qu'il n'y a pas de valeurs manquantes (<code>NaN</code>) ou de variables textuelles non encodées, et bloque l'exécution en affichant un message explicatif guidant vers l'Atelier.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 7 : Page 4 — Algorithmes, Entraînement et Signature (Lignes 264 à 334)</h3>
<div class="code-block">267: def page_algorithmes():
268:     st.header("4. Algorithmes")
269:     p = choisir_parametres()
270:     if p is None:
271:         return
272:     df = st.session_state.df
...
277:     nom = gauche.selectbox("🧠 Algorithme", liste, key='algo')
...
301:     variables = [params['x']] if nom == 'Régression linéaire simple' else p['variables']
302:     signature = (nom, str(params), str(p), len(st.session_state.historique), df.shape)
303: 
304:     if st.button("🚀 Lancer l'algorithme", type='primary'):
305:         X_train, X_test, y_train, y_test = algo.separer(
306:             df, p['cible'], variables, p['taille_test'], p['graine'], p['stratifier'])
307:         try:
308:             modele = algo.entrainer(nom, params, X_train, y_train)
309:         except ValueError as e:
310:             st.error(str(e))
311:             return
312:         st.session_state.resultat = dict(
313:             signature=signature, nom=nom, params=params, modele=modele, variables=variables,
314:             X_train=X_train, X_test=X_test, y_train=y_train, y_test=y_test,
315:             y_pred=modele.predict(X_test))
316: 
317:     res = st.session_state.resultat
318:     if res is None or res['signature'] != signature:
319:         st.info("Réglez les paramètres puis cliquez sur **Lancer l'algorithme**.")
320:         return</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 302 (La Signature de Validité)</strong> : <span class="badge">Concept Avancé du Projet</span>
        <div class="alert-note">
            <strong>Pourquoi créer ce tuple <code>signature</code> ?</strong><br>
            Le tuple contient : <code>(nom_algo, paramètres, config_train_test, nb_opérations_atelier, dimensions_df)</code>.<br>
            Si l'utilisateur a entraîné un modèle k-NN avec $k=5$, les résultats s'affichent. Mais s'il modifie le slider à $k=7$ sans ré-appuyer sur "Lancer l'algorithme", la condition <code>res['signature'] != signature</code> (Ligne 318) détecte immédiatement le décalage ! Elle masque alors les résultats obsolètes pour ne pas induire l'utilisateur en erreur.
        </div>
    </li>
    <li><strong>Lignes 304-306 (<code>algo.separer(...)</code>)</strong> : Appelle <code>train_test_split</code> de Scikit-Learn avec les paramètres choisis (part test, graine, stratification).</li>
    <li><strong>Lignes 307-310 (<code>algo.entrainer(...)</code>)</strong> : Instancie et entraîne le modèle Scikit-Learn correspondant via la méthode <code>.fit(X_train, y_train)</code>.</li>
    <li><strong>Lignes 312-315 (Sauvegarde dans <code>st.session_state.resultat</code>)</strong> : Stocke dans un dictionnaire complet le modèle entraîné, les jeux de données d'entraînement et de test, la signature, ainsi que les prédictions calculées sur le jeu de test par <code>modele.predict(X_test)</code>.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 8 : Validation Croisée K-Fold (Lignes 335 à 359)</h3>
<div class="code-block">335: def section_validation_croisee(df, p, nom, params, variables):
336:     \"\"\"Validation croisée k-fold : une estimation plus fiable qu'un seul découpage Train / Test.\"\"\"
337:     with st.expander("🔁 Validation croisée (k-fold)"):
338:         st.markdown("Les données sont découpées en **k plis**...")
341:         nb_plis = st.slider("Nombre de plis k", 3, 10, 5, key='cv_plis')
342:         if not st.button("Lancer la validation croisée"):
343:             return
344:         try:
345:             plis = algo.validation_croisee(nom, params, df[variables], df[p['cible']],
346:                                            nb_plis, p['probleme'], p['graine'])
347:         except ValueError as e:
348:             st.error(str(e))
349:             return
350: 
351:         resume = pd.concat([plis, pd.DataFrame({'Moyenne': plis.mean(),
352:                                                 'Écart-type': plis.std()}).T])
353:         st.dataframe(resume.style.format('{:.3f}'), use_container_width=True)
354:         mesure = 'Accuracy' if p['probleme'] == 'Classification' else 'R²'
355:         st.success(f"{mesure} moyen sur {nb_plis} plis : **{plis[mesure].mean():.3f}** "
356:                    f"± {plis[mesure].std():.3f}")
357:         afficher(charts.barres_plis(plis[mesure], mesure))</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 337 (<code>with st.expander(...)</code>)</strong> : Crée une boîte dépliable. Cela permet de garder l'écran aéré et de n'exécuter la validation croisée que si l'utilisateur le demande explicitement.</li>
    <li><strong>Ligne 345 (<code>algo.validation_croisee(...)</code>)</strong> :
        <ul>
            <li>En classification, utilise <code>StratifiedKFold(n_splits=k)</code>.</li>
            <li>En régression, utilise <code>KFold(n_splits=k)</code>.</li>
            <li>Effectue $k$ itérations : à chaque tour, $k-1$ plis entraînent le modèle et le pli restant sert à mesurer l'erreur.</li>
        </ul>
    </li>
    <li><strong>Lignes 351-353</strong> : Construit un tableau récapitulatif avec les métriques individuelles de chaque pli, puis ajoute à la fin la ligne de <strong>Moyenne</strong> et d'<strong>Écart-type</strong> ($\sigma$).</li>
    <li><strong>Lignes 355-357</strong> : Affiche le score moyen accompagné de son intervalle d'incertitude ($\pm \sigma$) et trace un graphique en barres illustrant la variance entre les plis.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 9 : Affichage des Résultats de Classification (Lignes 360 à 425)</h3>
<div class="code-block">360: def resultats_classification(res):
361:     y_test, y_pred = res['y_test'], res['y_pred']
362:     mesures = algo.mesures_classification(y_test, y_pred)
363: 
364:     st.subheader(f"📊 Résultats : {res['nom']}")
365:     colonnes = st.columns(4)
366:     for colonne, (nom, valeur) in zip(colonnes, mesures.items()):
367:         colonne.metric(nom, f"{valeur:.1%}")
...
374:         cm = algo.matrice_confusion(y_test, y_pred, classes)
375:         afficher(charts.matrice_confusion(cm, classes))
...
386:     nom, modele = res['nom'], res['modele']
387:     if nom == 'k-NN':
388:         st.subheader("🔎 Choix du meilleur k")
392:         accuracies = algo.accuracy_selon_k(res['X_train'], res['y_train'], res['X_test'],
393:                                            y_test, res['params']['distance'])
394:         afficher(charts.courbe_k(accuracies, res['params']['k']))
396:     elif nom.startswith('Naive Bayes'):
397:         st.subheader("🔎 Probabilités a priori P(classe)")
...
409:     else: # Arbres de décision
413:         c1.latex(r"H(S) = -\\sum_i p_i \\log_2(p_i)") # Si C4.5
416:         c1.latex(r"Gini(S) = 1 - \\sum_i p_i^2")        # Si CART
422:         afficher(charts.arbre_decision(modele, res['variables']))
423:         afficher(charts.importance_variables(modele, res['variables']))</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 362-367</strong> : Calcule les 4 métriques fondamentales de classification :
        <ul>
            <li><strong>Accuracy</strong> : Proportion globale d'exemples bien classés $\frac{VP + VN}{Total}$.</li>
            <li><strong>Precision</strong> : Pureté des prédictions positives $\frac{VP}{VP + FP}$.</li>
            <li><strong>Recall (Rappel)</strong> : Capacité à détecter tous les cas positifs réels $\frac{VP}{VP + FN}$.</li>
            <li><strong>F1-score</strong> : Moyenne harmonique $2 \times \frac{Precision \times Recall}{Precision + Recall}$.</li>
        </ul>
    </li>
    <li><strong>Lignes 374-375</strong> : Affiche la matrice de confusion sous forme de heatmap avec les vraies classes en ordonnée et les classes prédites en abscisse.</li>
    <li><strong>Lignes 387-394 (Spécifique k-NN)</strong> : Entraîne 30 modèles k-NN successifs de $k=1$ à $k=30$ et trace la courbe de performance pour identifier visuellement la valeur de $k$ optimale.</li>
    <li><strong>Lignes 396-407 (Spécifique Naive Bayes)</strong> : Extrait les probabilités <em>a priori</em> $P(C)$ stockées dans <code>modele.class_prior_</code> et, pour la variante gaussienne, affiche le tableau des moyennes $\mu$ de chaque variable par classe (paramètres des lois normales).</li>
    <li><strong>Lignes 409-423 (Spécifique Arbres C4.5 / CART)</strong> :
        <ul>
            <li>Affiche la formule mathématique en $\LaTeX$ selon le critère d'impureté utilisé.</li>
            <li>Calcule l'impureté exacte à la racine sur le jeu d'entraînement avec <code>algo.entropie()</code> ou <code>algo.gini()</code>.</li>
            <li>Dessine l'arbre complet avec <code>plot_tree</code> de Scikit-Learn et trace le diagramme en barres de l'importance relative de chaque caractéristique (<code>feature_importances_</code>).</li>
        </ul>
    </li>
</ul>

<div class="page-break"></div>

<h3>Bloc 10 : Affichage des Résultats de Régression (Lignes 426 à 470)</h3>
<div class="code-block">426: def resultats_regression(res):
427:     y_test, y_pred = res['y_test'], res['y_pred']
428:     modele = res['modele']
429:     mesures = algo.mesures_regression(y_test, y_pred)
...
439:         a, b = algo.droite_moindres_carres(res['X_train'][x], res['y_train'])
440:         st.subheader("📐 Équation de la droite : Y = aX + b")
441:         st.latex(rf"\\text{{{cible}}} = {a:.4f} \\times \\text{{{x}}} {b:+.4f}")
...
450:         st.subheader("📐 Équation : Y = b₀ + b₁X₁ + … + bₙXₙ")
454:         effets = coefs * res['X_train'].std()
...
466:         afficher(charts.reel_vs_predit(y_test, y_pred, mesures['R²']))
468:         afficher(charts.residus(y_test, y_pred))</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 429-435</strong> : Calcule les métriques d'erreur de régression :
        <ul>
            <li><strong>MAE</strong> (Erreur Absolue Moyenne) : $\frac{1}{n}\sum |y_i - \hat{y}_i|$.</li>
            <li><strong>MSE</strong> (Erreur Quadratique Moyenne) : $\frac{1}{n}\sum (y_i - \hat{y}_i)^2$.</li>
            <li><strong>RMSE</strong> (Racine de la MSE) : Exprime l'erreur dans la même unité physique que la cible $Y$.</li>
            <li><strong>$R^2$</strong> (Coefficient de détermination) : Pourcentage de variance de $Y$ expliqué par les variables $X$ (1 = prédiction parfaite, 0 = modèle équivalent à la simple moyenne).</li>
        </ul>
    </li>
    <li><strong>Lignes 439-445 (Régression Simple - Moindres Carrés Manuels)</strong> :
        <div class="alert-note">
            L'application calcule manuellement la pente $a = \frac{Cov(X,Y)}{Var(X)}$ et l'ordonnée à l'origine $b = \bar{Y} - a\bar{X}$, et affiche un tableau comparatif avec les coefficients calculés par Scikit-Learn pour prouver au jury que les formules mathématiques du TP4 sont parfaitement maîtrisées.
        </div>
    </li>
    <li><strong>Ligne 454 (Effet de +1 écart-type)</strong> : En régression multiple, les variables ont des unités différentes (ex: âge en années vs tension en mmHg). Multiplier le coefficient par l'écart-type ($b_i \times \sigma_i$) permet de comparer leur influence réelle sur un pied d'égalité.</li>
    <li><strong>Lignes 466-468 (Graphiques Diagnostiques)</strong> :
        <ul>
            <li><strong>Réel vs Prédit</strong> : Nuage de points comparé à la première bissectrice idéale $y=x$.</li>
            <li><strong>Graphique des résidus</strong> : Tracé des erreurs $e_i = y_i - \hat{y}_i$ en fonction des valeurs prédites pour vérifier l'hypothèse d'homoscédasticité (dispersion constante des erreurs).</li>
        </ul>
    </li>
</ul>

<div class="page-break"></div>

<h3>Bloc 11 : Formulaire de Prédiction Interactive (Lignes 471 à 487)</h3>
<div class="code-block">471: def formulaire_prediction(res):
472:     \"\"\"Saisie d'un nouvel exemple pour obtenir sa prédiction.\"\"\"
473:     with st.expander("🔮 Prédire un nouvel exemple"):
474:         with st.form("prediction"):
475:             colonnes = st.columns(min(4, len(res['variables'])))
476:             valeurs = {}
477:             for i, var in enumerate(res['variables']):
478:                 valeurs[var] = colonnes[i % len(colonnes)].number_input(
479:                     var, value=float(res['X_train'][var].mean()), format="%.4f")
480:             if st.form_submit_button("Prédire", type='primary'):
481:                 exemple = pd.DataFrame([valeurs])
482:                 prediction = res['modele'].predict(exemple)[0]
483:                 if isinstance(prediction, float):
484:                     prediction = round(prediction, 3)
485:                 st.success(f"Prédiction : **{prediction}**")</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Ligne 474 (<code>with st.form("prediction"):</code>)</strong> : <span class="badge">Mécanisme Streamlit</span>
        <p>Pourquoi utiliser un formulaire <code>st.form</code> ? Sans formulaire, chaque modification d'un seul chiffre dans un champ de saisie déclencherait un re-run immédiat de tout le script. <code>st.form</code> regroupe tous les champs : l'utilisateur peut modifier 10 variables, et la prédiction n'est envoyée que lorsqu'il clique sur le bouton <code>st.form_submit_button</code>.</p>
    </li>
    <li><strong>Ligne 479 (Pré-remplissage intelligent)</strong> : Les champs sont automatiquement initialisés avec la valeur moyenne de la variable (<code>res['X_train'][var].mean()</code>), évitant à l'examinateur d'avoir à saisir manuellement 8 variables depuis zéro lors de la démonstration orale.</li>
    <li><strong>Lignes 481-485</strong> : Crée un DataFrame Pandas d'une seule ligne avec les valeurs saisies, appelle <code>modele.predict(exemple)</code>, et affiche le diagnostic ou la valeur prédite dans une bannière verte <code>st.success</code>.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 12 : Page 5 — Comparaison et Benchmarking Global (Lignes 489 à 564)</h3>
<div class="code-block">492: def page_comparaison():
493:     st.header("5. Comparaison des algorithmes")
...
509:     evaluation = c1.radio("Méthode d'évaluation",
510:                           ['Train / Test (un seul découpage)', 'Validation croisée (k-fold)'],
511:                           horizontal=True, key='cmp_eval')
...
520:         with st.spinner("Validation croisée en cours..."):
521:             resultats, erreurs = algo.comparer_validation_croisee(...)
...
544:     style = resultats.style.format('{:.3f}')
546:     style = style.highlight_max(axis=0, subset=[c for c in resultats.columns if c not in erreurs_reg], props=vert)
548:     style = style.highlight_min(axis=0, subset=erreurs_reg, props=vert)
549:     st.dataframe(style, use_container_width=True)
...
557:     meilleur = resultats[mesure_cle].idxmax() if plus_haut_mieux else resultats[mesure_cle].idxmin()
558:     st.success(f"🏆 Meilleur modèle selon le {mesure_cle} : **{meilleur}** "
559:                f"({mesure_cle} = {resultats.loc[meilleur, mesure_cle]:.3f})")</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 492-515</strong> : Configure une comparaison multi-modèles objective. L'utilisateur choisit entre une évaluation par simple split Train/Test ou par Validation Croisée K-Fold.</li>
    <li><strong>Ligne 520 (<code>st.spinner</code>)</strong> : Affiche une animation de chargement circulaire fluide pendant l'exécution des calculs, pour informer l'utilisateur que les modèles s'entraînent en arrière-plan.</li>
    <li><strong>Lignes 544-549 (Stylage dynamique Pandas)</strong> :
        <ul>
            <li><code>style.highlight_max(...)</code> : Surligne en vert la valeur maximale pour les métriques de succès (Accuracy, Precision, Recall, F1, $R^2$).</li>
            <li><code>style.highlight_min(...)</code> : Surligne en vert la valeur minimale pour les métriques d'erreur (MAE, MSE, RMSE).</li>
        </ul>
    </li>
    <li><strong>Lignes 557-559 (Élection du champion)</strong> : Utilise <code>idxmax()</code> sur la métrique reine (F1-score pour la classification, $R^2$ pour la régression) pour extraire automatiquement le modèle le plus performant et afficher son trophée.</li>
</ul>

<div class="page-break"></div>

<h3>Bloc 13 : Routeur Principal et Exécution (Lignes 566 à 580)</h3>
<div class="code-block">569: PAGES = {
570:     "1. Données": page_donnees,
571:     "2. Exploration": page_exploration,
572:     "3. Atelier de données": atelier.page_atelier,
573:     "4. Algorithmes": page_algorithmes,
574:     "5. Comparaison": page_comparaison,
575: }
576: if st.session_state.df is None and page != "1. Données":
577:     st.header(page)
578:     st.info("👉 Chargez d'abord un fichier dans la page **1. Données**.")
579: else:
580:     PAGES[page]()</div>

<h4>Explication ligne par ligne :</h4>
<ul>
    <li><strong>Lignes 569-575 (Table de routage)</strong> : Utilise le pattern de conception <strong>Table Dispatcher</strong> (dictionnaire associant une clé textuelle à une référence de fonction). Cela remplace avantageusement une longue chaîne de <code>if...elif...elif</code>.</li>
    <li><strong>Lignes 576-579 (Garde de sécurité)</strong> : Si aucun fichier n'a encore été chargé par l'utilisateur et qu'il clique sur une page d'analyse (2, 3, 4 ou 5), l'application intercepte la requête et affiche un message pédagogique lui demandant de commencer par charger un jeu de données.</li>
    <li><strong>Ligne 580 (<code>PAGES[page]()</code>)</strong> : Exécute dynamiquement la fonction de la page sélectionnée.</li>
</ul>

<div class="page-break"></div>

<h2>4. Explication du Code de l'Atelier (<code>atelier.py</code>) : Le Système d'Historique</h2>
<p>
L'Atelier de données est la partie la plus technique du projet en termes de manipulation de données. Voici les éléments clés à expliquer au jury :
</p>

<h3>La Fonction Clé : <code>enregistrer(nouveau, texte, col=None)</code></h3>
<div class="code-block">def enregistrer(nouveau, texte, col=None):
    # 1. Mémorise l'état avant et après sur la colonne pour l'expander de comparaison
    st.session_state.derniere_op = {
        'texte': texte, 'col': col,
        'avant': st.session_state.df[col].head(10).copy() if col and col in st.session_state.df else None,
        'apres': nouveau[col].head(10).copy() if col and col in nouveau else None
    }
    # 2. Empile dans la pile d'historique
    st.session_state.historique.append({
        'df': nouveau.copy(),
        'texte': texte,
        'col': col
    })
    # 3. Met à jour le DataFrame actif
    st.session_state.df = nouveau.copy()
    # 4. Invalide le dernier modèle entraîné
    st.session_state.resultat = None
    # 5. Rafraîchit l'interface
    st.rerun()</div>

<h3>Comment Fonctionne le Rollback (Annulation) ?</h3>
<p>
Dans l'onglet <strong>Historique</strong> (<code>onglet_historique()</code>) :
</p>
<ul>
    <li><strong>Annuler la dernière opération :</strong> L'application retire le dernier élément de la liste avec <code>st.session_state.historique.pop()</code>. Si la liste devient vide, elle restaure <code>st.session_state.df = st.session_state.df_original.copy()</code>. Sinon, elle restaure le DataFrame de la dernière étape restante dans la pile.</li>
    <li><strong>Revenir à l'étape $i$ :</strong> L'application tronque la liste grâce au slicing Python : <code>st.session_state.historique = st.session_state.historique[:index+1]</code> et réaffecte <code>df</code>.</li>
</ul>

<h3>Les Opérations de Prétraitement Réalisées :</h3>
<ul>
    <li><strong>Imputation des valeurs manquantes :</strong> Remplacement par la moyenne (variables symétriques), la médiane (variables avec outliers), le mode (variables catégorielles), ou une valeur constante.</li>
    <li><strong>Normalisation :</strong>
        <ul>
            <li><strong>Min-Max :</strong> $X_{norm} = \frac{X - X_{min}}{X_{max} - X_{min}} \in [0, 1]$.</li>
            <li><strong>Z-Score (Standardisation) :</strong> $Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0, 1)$.</li>
            <li><strong>Robust Scaler :</strong> Utilise la médiane et l'IQR pour résister aux outliers : $\frac{X - Médiane}{IQR}$.</li>
        </ul>
    </li>
    <li><strong>Encodage catégoriel :</strong>
        <ul>
            <li><strong>One-Hot Encoding :</strong> Crée une colonne binaire (0 ou 1) par modalité (via <code>pd.get_dummies</code>).</li>
            <li><strong>Label / Ordinal Encoding :</strong> Attribue un entier unique (0, 1, 2...) à chaque modalité.</li>
        </ul>
    </li>
    <li><strong>Création de colonnes par formule :</strong> Utilise <code>df.eval(formule)</code> pour calculer à la volée de nouvelles variables sans boucle Python (ex: <code>IMC = poids / (taille ** 2)</code>).</li>
</ul>

<div class="page-break"></div>

<h2>5. Fiches Théoriques des Algorithmes pour l'Examen</h2>

<h3>1. k plus proches voisins (k-NN) — TP1</h3>
<ul>
    <li><strong>Principe :</strong> Algorithme d'apprentissage paresseux (<em>Lazy Learning</em>). Pas de phase d'apprentissage explicite ; lors de la prédiction, il recherche les $k$ observations d'entraînement les plus proches du point requête selon une distance géométrique.</li>
    <li><strong>Distance Euclidienne :</strong> $d(x, y) = \sqrt{\sum_{i=1}^p (x_i - y_i)^2}$.</li>
    <li><strong>Distance de Manhattan :</strong> $d(x, y) = \sum_{i=1}^p |x_i - y_i|$.</li>
    <li><strong>Impact de $k$ :</strong> Si $k$ est trop petit ($k=1$), risque élevé de surapprentissage (<em>Overfitting</em>) car le modèle est sensible au bruit. Si $k$ est trop grand ($k \to N$), sous-apprentissage (<em>Underfitting</em>) car il prédit toujours la classe majoritaire.</li>
</ul>

<h3>2. Naive Bayes — TP2</h3>
<ul>
    <li><strong>Théorème de Bayes :</strong> $P(C_k | X) = \frac{P(X | C_k) \cdot P(C_k)}{P(X)}$.</li>
    <li><strong>Hypothèse Naïve :</strong> Les variables explicatives $X_1, X_2, \dots, X_p$ sont mutuellement indépendantes conditionnellement à la classe $C_k$ : $P(X | C_k) = \prod_{i=1}^p P(X_i | C_k)$.</li>
    <li><strong>Gaussian Naive Bayes :</strong> Pour les variables continues, on modélise chaque variable par une loi normale :
        $$P(X_i = x | C_k) = \frac{1}{\sqrt{2\pi\sigma_{ik}^2}} \exp\left(-\frac{(x - \mu_{ik})^2}{2\sigma_{ik}^2}\right)$$
    </li>
</ul>

<h3>3. Arbres de Décision (C4.5 & CART) — TP3</h3>
<ul>
    <li><strong>CART (Classification and Regression Trees) :</strong> Utilise l'indice d'impureté de Gini :
        $$Gini(S) = 1 - \sum_{i=1}^C p_i^2$$
    </li>
    <li><strong>C4.5 (Arbre de Quinlan) :</strong> Utilise l'Entropie de Shannon et le Gain d'Information :
        $$H(S) = -\sum_{i=1}^C p_i \log_2(p_i)$$
        $$Gain(S, A) = H(S) - \sum_{v \in Valeurs(A)} \frac{|S_v|}{|S|} H(S_v)$$
    </li>
    <li><strong>Élagage (Pruning) :</strong> Contrôle de la profondeur maximale (<code>max_depth</code>) pour éviter les arbres trop complexes qui mémorisent le bruit d'entraînement.</li>
</ul>

<h3>4. Régression Linéaire — TP4</h3>
<ul>
    <li><strong>Régression Simple :</strong> Modèle $Y = aX + b$. Formule exacte des moindres carrés :
        $$a = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sum (X_i - \bar{X})^2} = \frac{Cov(X, Y)}{Var(X)}$$
        $$b = \bar{Y} - a\bar{X}$$
    </li>
    <li><strong>Régression Multiple :</strong> Modèle matriciel $Y = X\beta + \varepsilon$. Solution des moindres carrés : $\hat{\beta} = (X^T X)^{-1} X^T Y$.</li>
</ul>

<div class="page-break"></div>

<h2>6. Les 10 Questions Pièges de l'Examen Oral & Réponses Types</h2>

<div class="alert-piege">
    <strong>Question 1 :</strong> Pourquoi doit-on impérativement normaliser les variables avant d'appliquer le k-NN, alors que ce n'est pas nécessaire pour un arbre de décision ?<br>
    <strong>Réponse :</strong> Le k-NN calcule des distances spatiales (ex: Euclidienne). Si une variable est sur une grande échelle (ex: salaire entre 10 000 et 100 000) et une autre sur une petite échelle (ex: âge entre 18 et 70), le salaire écrasera totalement l'âge dans le calcul de la distance. Les arbres de décision, eux, effectuent des séparations univariées orthogonales ($X_i \leq seuil$) qui ne dépendent que de l'ordre des valeurs et sont invariantes aux transformations monotones.
</div>

<div class="alert-piege">
    <strong>Question 2 :</strong> Qu'est-ce que le "Data Leakage" (fuite de données) mentionné dans la page 4 de votre application ?<br>
    <strong>Réponse :</strong> Dans notre application, les prétraitements de l'Atelier (ex: normalisation Min-Max ou imputation par la moyenne) sont calculés sur l'ensemble du DataFrame avant que l'utilisateur ne clique sur séparer Train et Test. Théoriquement, les statistiques du jeu de test (sa moyenne et son max) ont donc influencé les données d'entraînement. En production industrielle stricte, on doit séparer d'abord, puis faire <code>scaler.fit(X_train)</code> et <code>scaler.transform(X_test)</code>.
</div>

<div class="alert-piege">
    <strong>Question 3 :</strong> Quelle est la différence fondamentale entre l'Accuracy et le F1-score, et pourquoi l'Accuracy est-elle trompeuse sur des données déséquilibrées ?<br>
    <strong>Réponse :</strong> Si un dataset contient 95% de personnes saines et 5% de malades, un modèle naïf qui prédit toujours "sain" obtiendra 95% d'Accuracy tout en ayant un Rappel de 0% sur les malades ! Le F1-score, en tant que moyenne harmonique entre la Précision et le Rappel, sanctionne sévèrement les modèles qui ignorent la classe minoritaire.
</div>

<div class="alert-piege">
    <strong>Question 4 :</strong> Pourquoi utilisez-vous <code>st.form</code> pour le module de prédiction d'un nouvel individu ?<br>
    <strong>Réponse :</strong> Dans Streamlit, chaque composant interactif déclenche un re-run dès qu'on le touche. Si nous avions 8 champs de saisie numériques indépendants, chaque chiffre tapé relancerait tout le script Python. <code>st.form</code> "gèle" les saisies et n'envoie la requête de calcul que lorsque l'utilisateur appuie sur le bouton de soumission.
</div>

<div class="alert-piege">
    <strong>Question 5 :</strong> Comment fonctionne la détection des outliers par la méthode IQR ?<br>
    <strong>Réponse :</strong> On calcule le 1er quartile $Q_1$ (25% des données) et le 3ème quartile $Q_3$ (75% des données). L'écart interquartile est $IQR = Q_3 - Q_1$. Selon la règle de Tukey, toute valeur inférieure à $Q_1 - 1.5 \times IQR$ ou supérieure à $Q_3 + 1.5 \times IQR$ est considérée comme aberrante.
</div>

<div class="alert-piege">
    <strong>Question 6 :</strong> À quoi sert le paramètre <code>random_state=42</code> (graine aléatoire) ?<br>
    <strong>Réponse :</strong> Les algorithmes de découpage (Train/Test split) et certains modèles utilisent des générateurs de nombres pseudo-aléatoires. Fixer la graine garantit que le tirage sera rigoureusement identique à chaque exécution, assurant la reproductibilité des mesures scientifiques lors de la soutenance.
</div>

<div class="alert-piege">
    <strong>Question 7 :</strong> Quelle est la différence entre C4.5 et CART ?<br>
    <strong>Réponse :</strong> CART produit des arbres strictement binaires en utilisant l'indice d'impureté de Gini ($1 - \sum p_i^2$). C4.5 (l'évolution d'ID3 développée par Ross Quinlan) utilise l'Entropie de Shannon ($-\sum p_i \log_2 p_i$) et le Gain d'Information normalisé par le Gain Ratio.
</div>

<div class="alert-piege">
    <strong>Question 8 :</strong> Pourquoi avoir implémenté à la fois Train/Test split et Validation Croisée K-Fold ?<br>
    <strong>Réponse :</strong> Un simple split Train/Test dépend fortement du hasard du découpage (on peut tomber sur un test set particulièrement facile ou difficile). La validation croisée $K$-fold entraîne et teste le modèle sur $K$ plis différents, fournissant une moyenne et un écart-type ($\pm \sigma$) qui mesurent la robustesse réelle du modèle.
</div>

<div class="alert-piege">
    <strong>Question 9 :</strong> Comment votre application gère-t-elle les formats de fichiers multiples (CSV, ARFF, Excel) ?<br>
    <strong>Réponse :</strong> Dans <code>preprocessing.py</code>, la fonction <code>charger_fichier()</code> analyse l'extension. Pour les ARFF (format Weka), un parser dédié extrait les attributs et convertit les types nominaux. Pour les CSV, un algorithme d'essai teste les séparateurs usuels (<code>,</code>, <code>;</code>, <code>\t</code>) et les encodages (UTF-8, CP1252) pour éviter tout échec de décodage.
</div>

<div class="alert-piege">
    <strong>Question 10 :</strong> Si vous deviez mettre cette application en production pour des médecins, quelle amélioration technique apporteriez-vous ?<br>
    <strong>Réponse :</strong> J'encapsulerais les étapes de prétraitement dans un <code>Pipeline</code> Scikit-Learn combiné à <code>ColumnTransformer</code>. Cela permettrait d'ajuster le prétraitement uniquement sur le Train Set (évitant 100% du data leakage) et de sérialiser le pipeline complet sous forme de fichier <code>.joblib</code> ou <code>.onnx</code> pour une inférence en temps réel via une API REST sécurisée.
</div>

</body>
</html>
"""

# 1. Écriture du fichier HTML
html_file = "Guide_Examen_Explication_Code_Ligne_Par_Ligne.html"
with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Fichier HTML généré : {html_file}")

# 2. Conversion en PDF via Word COM
pdf_file = "Guide_Examen_Explication_Code_Ligne_Par_Ligne.pdf"
powershell_cmd = r'''
$html = Resolve-Path "Guide_Examen_Explication_Code_Ligne_Par_Ligne.html"
$pdf = Join-Path (Get-Location) "Guide_Examen_Explication_Code_Ligne_Par_Ligne.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Open($html.Path)
# 17 = wdFormatPDF
$doc.SaveAs([ref]$pdf, [ref]17)
$doc.Close()
$word.Quit()

if (Test-Path $pdf) {
    Write-Host "PDF created successfully! Size:" (Get-Item $pdf).Length "bytes"
} else {
    Write-Host "PDF creation failed."
}
'''

cmd_script = "convert_guide_to_pdf.ps1"
with open(cmd_script, "w", encoding="utf-8") as f:
    f.write(powershell_cmd)

print("Conversion en PDF en cours...")
subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", cmd_script], check=True)
if os.path.exists(cmd_script):
    os.remove(cmd_script)
print("Conversion terminée !")
