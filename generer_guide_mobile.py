# -*- coding: utf-8 -*-
"""
generer_guide_mobile.py
Crée une interface HTML responsive et colorée, spécialement optimisée pour la lecture sur smartphone,
avec coloration syntaxique du code, sections repliables, cartes d'examen et navigation fluide.
Convertit également en PDF mobile.
"""
import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes">
    <title>Guide d'Examen — Explication Code Ligne par Ligne (Mobile)</title>
    <style>
        :root {
            --bg-body: #0b0f19;
            --bg-card: #111827;
            --bg-card-sub: #1f2937;
            --text-main: #f3f4f6;
            --text-muted: #9ca3af;
            --primary: #38bdf8;
            --primary-bg: rgba(56, 189, 248, 0.1);
            --accent: #34d399;
            --accent-bg: rgba(52, 211, 153, 0.1);
            --warning: #fbbf24;
            --warning-bg: rgba(251, 191, 36, 0.1);
            --danger: #f87171;
            --danger-bg: rgba(248, 113, 113, 0.15);
            --code-bg: #030712;
            --code-border: #374151;
            --border: #1f2937;
            --kw: #f472b6;       /* rose pour les mots-clés python (def, if, import...) */
            --fn: #60a5fa;       /* bleu ciel pour les fonctions */
            --str: #34d399;      /* vert menthe pour les chaînes de texte */
            --com: #6b7280;      /* gris pour les commentaires */
            --num: #fb923c;      /* orange pour les nombres et booléens */
            --ln: #4b5563;       /* numéros de lignes */
        }

        body.light-mode {
            --bg-body: #f8fafc;
            --bg-card: #ffffff;
            --bg-card-sub: #f1f5f9;
            --text-main: #0f172a;
            --text-muted: #475569;
            --primary: #0284c7;
            --primary-bg: #e0f2fe;
            --accent: #059669;
            --accent-bg: #d1fae5;
            --warning: #d97706;
            --warning-bg: #fef3c7;
            --danger: #dc2626;
            --danger-bg: #fee2e2;
            --code-bg: #0f172a;
            --code-border: #cbd5e1;
            --border: #e2e8f0;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            -webkit-tap-highlight-color: transparent;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            line-height: 1.6;
            font-size: 15px;
            padding-bottom: 80px;
        }

        /* En-tête mobile collant */
        header {
            position: sticky;
            top: 0;
            z-index: 100;
            background-color: rgba(17, 24, 39, 0.95);
            backdrop-filter: blur(8px);
            border-bottom: 1px solid var(--border);
            padding: 12px 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        body.light-mode header {
            background-color: rgba(255, 255, 255, 0.95);
        }

        .header-title {
            font-weight: 800;
            font-size: 16px;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .theme-btn {
            background: var(--bg-card-sub);
            border: 1px solid var(--border);
            color: var(--text-main);
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            cursor: pointer;
        }

        /* Barre de navigation rapide horizontale */
        .quick-nav {
            display: flex;
            gap: 8px;
            overflow-x: auto;
            padding: 10px 16px;
            background: var(--bg-card);
            border-bottom: 1px solid var(--border);
            white-space: nowrap;
            -webkit-overflow-scrolling: touch;
        }
        .quick-nav::-webkit-scrollbar { display: none; }

        .nav-chip {
            background: var(--bg-card-sub);
            color: var(--text-muted);
            text-decoration: none;
            padding: 6px 12px;
            border-radius: 16px;
            font-size: 13px;
            font-weight: 600;
            border: 1px solid var(--border);
            transition: all 0.2s;
        }
        .nav-chip.active, .nav-chip:hover {
            background: var(--primary);
            color: #000;
            border-color: var(--primary);
        }

        /* Conteneur principal */
        .container {
            max-width: 800px;
            margin: 0 auto;
            padding: 16px;
        }

        /* Carte d'en-tête / Hero */
        .hero-card {
            background: linear-gradient(135deg, #1e3a8a, #0f172a);
            border: 1px solid #2563eb;
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 20px;
            color: white;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        }
        .hero-badge {
            display: inline-block;
            background: #38bdf8;
            color: #0f172a;
            font-size: 11px;
            font-weight: 800;
            padding: 3px 8px;
            border-radius: 12px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 8px;
        }
        .hero-title {
            font-size: 20px;
            font-weight: 800;
            line-height: 1.3;
            margin-bottom: 8px;
        }
        .hero-subtitle {
            font-size: 13px;
            color: #cbd5e1;
            margin-bottom: 12px;
        }
        .hero-meta {
            font-size: 12px;
            color: #93c5fd;
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            padding-top: 10px;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }

        /* Cartes de sections */
        .section-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 18px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.15);
        }

        .section-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 14px;
            cursor: pointer;
        }

        .section-title {
            font-size: 17px;
            font-weight: 700;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .badge-line {
            background: var(--bg-card-sub);
            color: var(--warning);
            border: 1px solid var(--border);
            font-size: 11px;
            font-weight: 700;
            padding: 3px 8px;
            border-radius: 10px;
        }

        /* Blocs de Code Stylisés et Colorés */
        .code-box {
            background-color: var(--code-bg);
            border: 1px solid var(--code-border);
            border-radius: 10px;
            overflow-x: auto;
            margin: 12px 0;
            font-family: 'Consolas', 'Fira Code', 'Courier New', monospace;
            font-size: 12.5px;
            line-height: 1.6;
            color: #e5e7eb;
            padding: 12px 14px;
            white-space: pre;
            -webkit-overflow-scrolling: touch;
        }

        .kw { color: var(--kw); font-weight: bold; }      /* Mots-clés */
        .fn { color: var(--fn); font-weight: bold; }      /* Fonctions */
        .str { color: var(--str); }                       /* Chaînes */
        .com { color: var(--com); font-style: italic; }   /* Commentaires */
        .num { color: var(--num); font-weight: bold; }    /* Nombres / Booléens */
        .ln { color: var(--ln); user-select: none; display: inline-block; width: 32px; } /* Numéro de ligne */

        /* Explications ligne par ligne */
        .line-explain {
            background: var(--bg-card-sub);
            border-left: 3px solid var(--primary);
            border-radius: 0 8px 8px 0;
            padding: 10px 12px;
            margin: 10px 0;
            font-size: 13.5px;
        }
        .line-num-badge {
            font-weight: bold;
            color: var(--primary);
            margin-right: 6px;
        }

        /* Boîtes d'alerte questions d'examen */
        .piege-box {
            background: var(--danger-bg);
            border: 1px solid var(--danger);
            border-left: 4px solid var(--danger);
            border-radius: 10px;
            padding: 12px 14px;
            margin: 14px 0;
            font-size: 13.5px;
        }
        .piege-title {
            color: var(--danger);
            font-weight: 800;
            font-size: 14px;
            display: flex;
            align-items: center;
            gap: 6px;
            margin-bottom: 6px;
        }

        .tip-box {
            background: var(--accent-bg);
            border: 1px solid var(--accent);
            border-left: 4px solid var(--accent);
            border-radius: 10px;
            padding: 12px 14px;
            margin: 14px 0;
            font-size: 13.5px;
        }
        .tip-title {
            color: var(--accent);
            font-weight: 800;
            font-size: 14px;
            margin-bottom: 6px;
        }

        /* Cartes d'algorithmes */
        .algo-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 12px;
            margin: 12px 0;
        }
        @media(min-width: 600px) {
            .algo-grid { grid-template-columns: 1fr 1fr; }
        }

        .algo-card {
            background: var(--bg-card-sub);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 14px;
        }
        .algo-card h4 {
            color: var(--primary);
            font-size: 15px;
            margin-bottom: 8px;
        }
        .algo-card ul {
            padding-left: 18px;
            font-size: 13px;
            color: var(--text-muted);
        }
        .algo-card li { margin-bottom: 6px; }

        /* Accordéon interactif pour les questions d'examen */
        details {
            background: var(--bg-card-sub);
            border: 1px solid var(--border);
            border-radius: 10px;
            margin-bottom: 10px;
            overflow: hidden;
        }
        summary {
            padding: 12px 14px;
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            color: var(--primary);
            list-style: none;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        summary::-webkit-details-marker { display: none; }
        summary::after {
            content: '＋';
            font-size: 16px;
            color: var(--primary);
        }
        details[open] summary::after {
            content: '—';
        }
        .details-content {
            padding: 12px 14px;
            border-top: 1px solid var(--border);
            font-size: 13.5px;
            color: var(--text-main);
            background: rgba(0, 0, 0, 0.15);
        }

        /* Pied de page */
        footer {
            text-align: center;
            padding: 24px 16px;
            font-size: 12px;
            color: var(--text-muted);
            border-top: 1px solid var(--border);
        }
    </style>
</head>
<body>

    <!-- Header Collant -->
    <header>
        <div class="header-title">
            <span>📊</span> Examen Data Mining
        </div>
        <button class="theme-btn" onclick="toggleTheme()">☀️ / 🌙</button>
    </header>

    <!-- Barre de Navigation Rapide Mobile -->
    <nav class="quick-nav">
        <a href="#hero" class="nav-chip active">Accueil</a>
        <a href="#streamlit" class="nav-chip">Moteur Streamlit</a>
        <a href="#bloc1" class="nav-chip">1. Imports (1-35)</a>
        <a href="#bloc2" class="nav-chip">2. État & Cache (37-80)</a>
        <a href="#bloc3" class="nav-chip">3. Sidebar (82-110)</a>
        <a href="#bloc4" class="nav-chip">4. Données (112-162)</a>
        <a href="#bloc5" class="nav-chip">5. Exploration (164-214)</a>
        <a href="#bloc6" class="nav-chip">6. Paramètres (216-262)</a>
        <a href="#bloc7" class="nav-chip">7. Algos (264-334)</a>
        <a href="#bloc8" class="nav-chip">8. K-Fold (335-359)</a>
        <a href="#bloc9" class="nav-chip">9. Classification (360-425)</a>
        <a href="#bloc10" class="nav-chip">10. Régression (426-470)</a>
        <a href="#bloc11" class="nav-chip">11. Prédiction (471-487)</a>
        <a href="#bloc12" class="nav-chip">12. Comparaison (489-564)</a>
        <a href="#bloc13" class="nav-chip">13. Routeur (566-580)</a>
        <a href="#atelier" class="nav-chip">Atelier & Undo</a>
        <a href="#theorie" class="nav-chip">Théorie TPs</a>
        <a href="#pieges" class="nav-chip">12 Questions Pièges</a>
    </nav>

    <div class="container">

        <!-- Carte d'Accueil Hero -->
        <section id="hero" class="hero-card">
            <span class="hero-badge">Guide de Soutenance Mobile</span>
            <h1 class="hero-title">Fouille de Données : Application & Explication Ligne par Ligne</h1>
            <p class="hero-subtitle">Format pensé spécialement pour réviser sur smartphone dans les transports ou juste avant l'oral d'examen.</p>
            <div class="hero-meta">
                <div>👨‍💻 <strong>Auteurs :</strong> Hamraras Yakoub & Zeghib Abdennour</div>
                <div>📁 <strong>GitHub :</strong> github.com/yakoubham23/data-mining</div>
                <div>⚙️ <strong>Stack :</strong> Python 3.12, Streamlit, Scikit-Learn, Pandas, NumPy, Matplotlib</div>
            </div>
        </section>

        <!-- Section Fonctionnement Streamlit -->
        <section id="streamlit" class="section-card">
            <div class="section-header">
                <h2 class="section-title">⚡ Comment Fonctionne Streamlit en Coulisses ?</h2>
            </div>
            <p style="font-size: 13.5px; color: var(--text-muted); margin-bottom: 10px;">
                C'est <strong>la question n°1</strong> que l'examinateur posera pour vérifier que vous comprenez votre code :
            </p>
            
            <div class="tip-box">
                <div class="tip-title">1. Le Principe du "Re-run" (Ré-exécution intégrale)</div>
                <p>À chaque clic sur un bouton, déplacement d'un slider ou sélection dans un menu, <strong>Streamlit ré-exécute tout le script Python de la première ligne à la dernière</strong>.</p>
            </div>

            <div class="tip-box">
                <div class="tip-title">2. Pourquoi vos données ne sont pas perdues ? (st.session_state)</div>
                <p>Une variable Python ordinaire (ex: <code>df = ...</code>) est détruite et recréée à chaque re-run. C'est pourquoi on utilise <strong><code>st.session_state</code></strong> : c'est un dictionnaire en mémoire vive sur le serveur qui conserve nos objets intacts d'un re-run à l'autre !</p>
            </div>

            <div class="piege-box">
                <div class="piege-title">⚠️ Question Piège Fréquente</div>
                <p><em>"À quoi sert <code>st.rerun()</code> et pourquoi est-il hors du bloc try/except ?"</em></p>
                <p style="margin-top: 4px;"><strong>Réponse :</strong> <code>st.rerun()</code> interrompt immédiatement l'exécution courante en levant une exception interne spéciale. Si on le mettait dans un <code>try...except Exception:</code>, Streamlit intercepterait sa propre exception comme un bug et afficherait un faux message d'erreur rouge !</p>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 1 : LIGNES 1 À 35                     -->
        <!-- ========================================== -->
        <section id="bloc1" class="section-card">
            <div class="section-header">
                <h2 class="section-title">📦 Bloc 1 : Imports & Dossier Absolu</h2>
                <span class="badge-line">Lignes 1 à 35</span>
            </div>

            <div class="code-box"><span class="ln">13 </span><span class="kw">from</span> pathlib <span class="kw">import</span> Path
<span class="ln">14 </span>
<span class="ln">15 </span><span class="kw">import</span> matplotlib.pyplot <span class="kw">as</span> plt
<span class="ln">16 </span><span class="kw">import</span> numpy <span class="kw">as</span> np
<span class="ln">17 </span><span class="kw">import</span> pandas <span class="kw">as</span> pd
<span class="ln">18 </span><span class="kw">import</span> streamlit <span class="kw">as</span> st
<span class="ln">19 </span><span class="kw">from</span> sklearn.datasets <span class="kw">import</span> load_diabetes, load_iris
<span class="ln">20 </span>
<span class="ln">21 </span><span class="kw">import</span> algorithms <span class="kw">as</span> algo
<span class="ln">22 </span><span class="kw">import</span> atelier
<span class="ln">23 </span><span class="kw">import</span> charts
<span class="ln">24 </span><span class="kw">import</span> preprocessing <span class="kw">as</span> prep
<span class="ln">25 </span><span class="kw">import</span> theme
<span class="ln">26 </span>
<span class="ln">27 </span>DOSSIER = Path(__file__).parent
<span class="ln">28 </span>
<span class="ln">29 </span>st.set_page_config(page_title=<span class="str">"Projet Fouille de Données"</span>, page_icon=<span class="str">"📊"</span>, layout=<span class="str">"wide"</span>)
<span class="ln">33 </span>theme.appliquer_theme(st.session_state.get(<span class="str">'mode_sombre'</span>, <span class="num">False</span>))
<span class="ln">34 </span>theme.bouton_theme()</div>

            <div class="line-explain">
                <span class="line-num-badge">Ligne 13</span> <strong><code>Pathlib.Path</code></strong> : Gestion moderne des chemins de fichiers. Avantage : fonctionne identiquement sur Windows (antislash <code>\</code>) et Linux/Mac (slash <code>/</code>).
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Lignes 21-25</span> <strong>Imports modulaires</strong> : On découpe le projet en modules métier (<code>algo</code>, <code>prep</code>, <code>charts</code>, <code>theme</code>, <code>atelier</code>) pour séparer l'interface des calculs mathématiques (pattern MVC).
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 27</span> <strong><code>DOSSIER = Path(__file__).parent</code></strong> : Détermine le répertoire exact où se trouve <code>app.py</code>. Crucial pour charger <code>diabetes_pima.arff</code> sans erreur quel que soit le dossier depuis lequel l'application a été lancée dans le terminal.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 29</span> <strong><code>st.set_page_config(...)</code></strong> : Active le mode large (<code>layout="wide"</code>) et le titre du navigateur. <em>Point examen : Doit impérativement être la TOUTE PREMIÈRE commande Streamlit sous peine d'erreur !</em>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 2 : LIGNES 37 À 80                    -->
        <!-- ========================================== -->
        <section id="bloc2" class="section-card">
            <div class="section-header">
                <h2 class="section-title">🧠 Bloc 2 : Gestion de Mémoire & Cache</h2>
                <span class="badge-line">Lignes 37 à 80</span>
            </div>

            <div class="code-box"><span class="ln">41 </span><span class="kw">def</span> <span class="fn">afficher</span>(fig):
<span class="ln">42 </span>    <span class="com">\"\"\"Affiche une figure matplotlib puis libère la mémoire.\"\"\"</span>
<span class="ln">43 </span>    st.pyplot(fig, use_container_width=<span class="num">True</span>)
<span class="ln">44 </span>    plt.close(fig)
<span class="ln">45 </span>
<span class="ln">47 </span><span class="kw">def</span> <span class="fn">definir_dataset</span>(df, nom):
<span class="ln">48 </span>    <span class="com">\"\"\"Remplace le dataset en cours et remet tout à zéro.\"\"\"</span>
<span class="ln">49 </span>    st.session_state.df_original = df.copy()
<span class="ln">50 </span>    st.session_state.df = df.copy()
<span class="ln">51 </span>    st.session_state.nom = nom
<span class="ln">52 </span>    st.session_state.historique = []
<span class="ln">53 </span>    st.session_state.derniere_op = <span class="num">None</span>
<span class="ln">54 </span>    st.session_state.resultat = <span class="num">None</span>
<span class="ln">55 </span>
<span class="ln">57 </span>@st.cache_data
<span class="ln">58 </span><span class="kw">def</span> <span class="fn">dataset_exemple</span>(nom):
<span class="ln">61 </span>    <span class="kw">if</span> nom == <span class="str">"Diabetes Pima (TP1, TP2)"</span>:
<span class="ln">62 </span>        <span class="kw">return</span> prep.lire_arff(DOSSIER / <span class="str">'data'</span> / <span class="str">'diabetes_pima.arff'</span>)
...
<span class="ln">73 </span><span class="kw">if</span> <span class="str">'df'</span> <span class="kw">not in</span> st.session_state:
<span class="ln">74 </span>    st.session_state.df = <span class="num">None</span>
<span class="ln">75 </span>    st.session_state.nom = <span class="num">None</span>
<span class="ln">76 </span>    st.session_state.historique = []
<span class="ln">77 </span>    st.session_state.derniere_op = <span class="num">None</span>
<span class="ln">78 </span>    st.session_state.resultat = <span class="num">None</span></div>

            <div class="line-explain">
                <span class="line-num-badge">Ligne 44</span> <strong><code>plt.close(fig)</code></strong> : <span class="kw">Pourquoi fermer la figure ?</span> Si on ne le fait pas, Matplotlib garde chaque graphique en mémoire RAM. Après plusieurs clics, Streamlit sature la mémoire vive (fuite de mémoire). Fermer la figure libère immédiatement la RAM.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Lignes 49-50</span> <strong><code>.copy()</code></strong> : En Python, faire <code>b = a</code> ne crée qu'une référence pointeur. Grâce à <code>.copy()</code>, <code>df_original</code> reste intact même si l'utilisateur modifie <code>df</code> dans l'Atelier.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 57</span> <strong><code>@st.cache_data</code></strong> : Met en cache le résultat en mémoire. Le fichier ARFF n'est lu qu'une seule fois sur le disque dur ; les clics suivants sont instantanés.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 73</span> <strong><code>if 'df' not in st.session_state:</code></strong> : Initialisation défensive. Sans cette condition, chaque re-run écraserait <code>df = None</code> !
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 3 : LIGNES 82 À 110                   -->
        <!-- ========================================== -->
        <section id="bloc3" class="section-card">
            <div class="section-header">
                <h2 class="section-title">📱 Bloc 3 : Barre Latérale & Menu</h2>
                <span class="badge-line">Lignes 82 à 110</span>
            </div>

            <div class="code-box"><span class="ln">85 </span><span class="kw">with</span> st.sidebar:
<span class="ln">86 </span>    st.title(<span class="str">"📊 Projet FD"</span>)
<span class="ln">88 </span>    page = st.radio(<span class="str">"Navigation"</span>, [<span class="str">"1. Données"</span>, <span class="str">"2. Exploration"</span>, <span class="str">"3. Atelier de données"</span>,
<span class="ln">89 </span>                                   <span class="str">"4. Algorithmes"</span>, <span class="str">"5. Comparaison"</span>],
<span class="ln">90 </span>                    label_visibility=<span class="str">'collapsed'</span>,
<span class="ln">91 </span>                    format_func=<span class="kw">lambda</span> p: p.replace(<span class="str">'.'</span>, <span class="str">'\\.'</span>, <span class="num">1</span>))
<span class="ln">95 </span>    df = st.session_state.df
<span class="ln">98 </span>    <span class="kw">if</span> df <span class="kw">is not</span> <span class="num">None</span>:
<span class="ln">99 </span>        st.markdown(<span class="str">f"**Fichier :** {st.session_state.nom}"</span>)
<span class="ln">100</span>        st.markdown(<span class="str">f"**Taille :** {df.shape[0]} lignes × {df.shape[1]} colonnes"</span>)
<span class="ln">101</span>        st.markdown(<span class="str">f"**Opérations appliquées :** {len(st.session_state.historique)}"</span>)
<span class="ln">103</span>        st.download_button(<span class="str">"⬇ Télécharger les données (CSV)"</span>, df.to_csv(index=<span class="num">False</span>).encode(<span class="str">'utf-8'</span>),
<span class="ln">104</span>                           file_name=<span class="str">"donnees_pretraitees.csv"</span>, mime=<span class="str">'text/csv'</span>, use_container_width=<span class="num">True</span>)
<span class="ln">106</span>        <span class="kw">if</span> st.button(<span class="str">"↺ Revenir aux données d'origine"</span>, use_container_width=<span class="num">True</span>):
<span class="ln">107</span>            definir_dataset(st.session_state.df_original, st.session_state.nom)
<span class="ln">108</span>            st.rerun()</div>

            <div class="line-explain">
                <span class="line-num-badge">Ligne 91</span> <strong><code>p.replace('.', '\\.', 1)</code></strong> : En syntaxe Markdown, "1. " est transformé en balise HTML <code>&lt;ol&gt;</code>, ce qui décalerait le texte. Échapper le point force l'affichage normal.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Lignes 103-104</span> <strong><code>st.download_button</code></strong> : Génère dynamiquement le fichier CSV en mémoire (octets UTF-8 sans l'index numérique) pour que l'examinateur puisse exporter le dataset nettoyé.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 107</span> <strong>Bouton Reset</strong> : Restaure <code>df_original</code> en un clic sans devoir recharger le fichier.
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 4 : LIGNES 112 À 162                  -->
        <!-- ========================================== -->
        <section id="bloc4" class="section-card">
            <div class="section-header">
                <h2 class="section-title">📂 Bloc 4 : Page 1 — Données & Upload</h2>
                <span class="badge-line">Lignes 112 à 162</span>
            </div>

            <div class="code-box"><span class="ln">122</span>    fichier = st.file_uploader(<span class="str">"CSV, TXT, ARFF ou Excel"</span>, type=[<span class="str">'csv'</span>, <span class="str">'txt'</span>, <span class="str">'arff'</span>, <span class="str">'xlsx'</span>])
<span class="ln">125</span>    <span class="kw">if</span> fichier <span class="kw">is not</span> <span class="num">None</span> <span class="kw">and</span> st.session_state.get(<span class="str">'fichier_charge'</span>) != (fichier.name, fichier.size):
<span class="ln">126</span>        <span class="kw">try</span>:
<span class="ln">127</span>            donnees = prep.charger_fichier(fichier)
<span class="ln">128</span>        <span class="kw">except</span> Exception <span class="kw">as</span> e:
<span class="ln">129</span>            st.error(<span class="str">f"Impossible de lire le fichier : {e}"</span>)
<span class="ln">130</span>        <span class="kw">else</span>:
<span class="ln">131</span>            definir_dataset(donnees, fichier.name)
<span class="ln">132</span>            st.session_state.fichier_charge = (fichier.name, fichier.size)
<span class="ln">133</span>            st.rerun()</div>

            <div class="piege-box">
                <div class="piege-title">⚠️ Question Piège Fondamentale d'Examen</div>
                <p><strong>1. Pourquoi tester <code>st.session_state.get('fichier_charge') != (fichier.name, fichier.size)</code> ?</strong></p>
                <p>Si l'utilisateur charge un fichier, puis va dans l'Atelier pour supprimer une colonne, Streamlit ré-exécute tout. Le widget <code>st.file_uploader</code> contient TOUJOURS le fichier ! Sans ce test, Streamlit ré-importerait le fichier brut à chaque clic et écraserait le travail de l'Atelier !</p>
                <p style="margin-top: 6px;"><strong>2. Pourquoi <code>st.rerun()</code> est dans le bloc <code>else:</code> ?</strong></p>
                <p><code>st.rerun()</code> déclenche en interne une exception (<code>RerunException</code>). Si on le mettait dans le <code>try:</code>, la ligne <code>except Exception as e:</code> l'intercepterait et afficherait un faux message d'erreur rouge ! Le <code>else:</code> ne s'exécute que s'il n'y a eu aucune vraie erreur.</p>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 5 : LIGNES 164 À 214                  -->
        <!-- ========================================== -->
        <section id="bloc5" class="section-card">
            <div class="section-header">
                <h2 class="section-title">🔍 Bloc 5 : Page 2 — Exploration (EDA)</h2>
                <span class="badge-line">Lignes 164 à 214</span>
            </div>

            <div class="code-box"><span class="ln">170</span>    numeriques = [c <span class="kw">for</span> c <span class="kw">in</span> df.columns <span class="kw">if</span> prep.est_numerique(df[c])]
<span class="ln">178</span>    onglet1, onglet2, onglet3, onglet4 = st.tabs([<span class="str">"📋 Colonnes"</span>, <span class="str">"📈 Statistiques"</span>, <span class="str">"📊 Graphiques"</span>, <span class="str">"🔗 Corrélations"</span>])
<span class="ln">187</span>        stats = df[numeriques].describe().T[[<span class="str">'mean'</span>, <span class="str">'50%'</span>, <span class="str">'std'</span>, <span class="str">'min'</span>, <span class="str">'max'</span>]]
<span class="ln">197</span>        <span class="kw">elif</span> prep.est_numerique(df[col]) <span class="kw">and</span> df[col].nunique() > <span class="num">10</span>:
<span class="ln">198</span>            afficher(charts.histogramme_boxplot(df[col]))
<span class="ln">199</span>            bas, haut = prep.bornes_iqr(df[col])
<span class="ln">200</span>            nb_outliers = <span class="fn">int</span>((~df[col].between(bas, haut) & df[col].notna()).sum())
<span class="ln">201</span>            nb_zeros = <span class="fn">int</span>((df[col] == <span class="num">0</span>).sum())</div>

            <div class="line-explain">
                <span class="line-num-badge">Ligne 187</span> <strong><code>.describe().T</code></strong> : Transpose les statistiques descriptives pour avoir chaque variable sur une ligne propre avec sa moyenne, sa médiane (50%), son écart-type (std), son minimum et son maximum.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Lignes 199-200</span> <strong>Méthode IQR (Tukey)</strong> : Calcule l'écart interquartile $IQR = Q_3 - Q_1$. Les valeurs hors de $[Q_1 - 1.5 \times IQR, Q_3 + 1.5 \times IQR]$ sont détectées automatiquement comme valeurs aberrantes (outliers).
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 201</span> <strong>Comptage des zéros</strong> : Très utile pour le jeu de données Diabetes, où une tension ou un taux d'insuline égal à 0 représente en réalité une valeur manquante déguisée !
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 6 : LIGNES 216 À 262                  -->
        <!-- ========================================== -->
        <section id="bloc6" class="section-card">
            <div class="section-header">
                <h2 class="section-title">⚙️ Bloc 6 : Helper Train / Test</h2>
                <span class="badge-line">Lignes 216 à 262</span>
            </div>

            <div class="code-box"><span class="ln">224</span>        cible = st.selectbox(<span class="str">"🎯 Variable cible (Y)"</span>, df.columns, index=prep.index_cible_probable(df))
<span class="ln">225</span>        detecte = algo.detecter_probleme(df[cible])
<span class="ln">226</span>        probleme = st.radio(<span class="str">"Type de problème"</span>, [<span class="str">'Classification'</span>, <span class="str">'Régression'</span>],
<span class="ln">227</span>                            index=<span class="num">0</span> <span class="kw">if</span> detecte == <span class="str">'Classification'</span> <span class="kw">else</span> <span class="num">1</span>)
<span class="ln">237</span>    taille_test = c1.slider(<span class="str">"Part du Testing Set"</span>, <span class="num">0.1</span>, <span class="num">0.5</span>, <span class="num">0.2</span>, <span class="num">0.05</span>)
<span class="ln">238</span>    graine = c2.number_input(<span class="str">"Graine aléatoire"</span>, <span class="num">0</span>, <span class="num">9999</span>, <span class="num">42</span>)
<span class="ln">239</span>    stratifier = c3.checkbox(<span class="str">"Stratifier"</span>, value=probleme == <span class="str">'Classification'</span>)</div>

            <div class="line-explain">
                <span class="line-num-badge">Ligne 225</span> <strong>Auto-détection</strong> : Si la cible est textuelle ou comporte $\leq 10$ valeurs différentes $\to$ <strong>Classification</strong>. Sinon $\to$ <strong>Régression</strong>.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 238</span> <strong><code>graine = 42</code></strong> : Fixe le générateur pseudo-aléatoire (<code>random_state</code>) pour que les résultats soient 100% reproductibles pendant votre présentation.
            </div>
            <div class="line-explain">
                <span class="line-num-badge">Ligne 239</span> <strong>Stratification</strong> : Force le jeu de test à contenir exactement la même proportion de malades et de sains que le jeu d'entraînement.
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOC 7 : LIGNES 264 À 334                  -->
        <!-- ========================================== -->
        <section id="bloc7" class="section-card">
            <div class="section-header">
                <h2 class="section-title">🚀 Bloc 7 : Page 4 — Algos & Signature</h2>
                <span class="badge-line">Lignes 264 à 334</span>
            </div>

            <div class="code-box"><span class="ln">302</span>    signature = (nom, <span class="fn">str</span>(params), <span class="fn">str</span>(p), <span class="fn">len</span>(st.session_state.historique), df.shape)
<span class="ln">303</span>    <span class="kw">if</span> st.button(<span class="str">"🚀 Lancer l'algorithme"</span>, type=<span class="str">'primary'</span>):
<span class="ln">304</span>        X_train, X_test, y_train, y_test = algo.separer(...)
<span class="ln">308</span>        modele = algo.entrainer(nom, params, X_train, y_train)
<span class="ln">312</span>        st.session_state.resultat = <span class="fn">dict</span>(signature=signature, nom=nom, params=params,
<span class="ln">313</span>            modele=modele, variables=variables, X_train=X_train, X_test=X_test,
<span class="ln">314</span>            y_train=y_train, y_test=y_test, y_pred=modele.predict(X_test))
<span class="ln">317</span>    res = st.session_state.resultat
<span class="ln">318</span>    <span class="kw">if</span> res <span class="kw">is</span> <span class="num">None</span> <span class="kw">or</span> res[<span class="str">'signature'</span>] != signature:
<span class="ln">319</span>        st.info(<span class="str">"Réglez les paramètres puis cliquez sur **Lancer l'algorithme**."</span>)
<span class="ln">320</span>        <span class="kw">return</span></div>

            <div class="tip-box">
                <div class="tip-title">Le Rôle Fondamental du tuple `signature` (Ligne 302)</div>
                <p>C'est une <strong>empreinte numérique</strong> de la configuration. Si l'utilisateur modifie la distance Euclidienne en Manhattan, ou change $k=5$ en $k=9$ sans cliquer sur "Lancer", <code>res['signature'] != signature</code> s'en aperçoit et masque les résultats pour éviter tout affichage faux ou contradictoire.</p>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- BLOCS 8 À 13 : RÉSULTATS, FORMULAIRE & ROUTEUR -->
        <!-- ========================================== -->
        <section id="bloc8" class="section-card">
            <div class="section-header">
                <h2 class="section-title">📊 Blocs 8 à 13 : Résultats, Prédiction & Comparaison</h2>
                <span class="badge-line">Lignes 335 à 580</span>
            </div>

            <div class="line-explain">
                <strong>Validation Croisée K-Fold (L. 335-359) :</strong> Découpe les données en $K$ plis (`StratifiedKFold` en classification). Affiche la moyenne et l'écart-type ($\pm \sigma$) des performances.
            </div>
            <div class="line-explain">
                <strong>Résultats Classification (L. 360-425) :</strong> Accuracy, Precision, Recall, F1-score macro, matrice de confusion, courbe du $k$ optimal (1 à 30), moyennes $\mu$ de Naive Bayes et arbre tracé avec `plot_tree`.
            </div>
            <div class="line-explain">
                <strong>Résultats Régression (L. 426-470) :</strong> Équation de droite en $\LaTeX$, moindres carrés manuels comparés à `sklearn`, effets normalisés ($b_i \times \sigma_i$) et graphe des résidus.
            </div>
            <div class="line-explain">
                <strong>Formulaire de Prédiction (L. 471-487) :</strong> Encapsulé dans <code>with st.form("prediction"):</code>. Pourquoi ? Pour ne pas recharger le script à chaque chiffre tapé ! La prédiction n'est calculée qu'au clic sur "Prédire".
            </div>
            <div class="line-explain">
                <strong>Comparaison (L. 489-564) :</strong> Évalue tous les algorithmes sur les mêmes données, colore en vert les meilleurs scores (<code>highlight_max</code>) et élit le gagnant avec son trophée 🏆.
            </div>
            <div class="line-explain">
                <strong>Routeur Principal (L. 569-580) :</strong> Dictionnaire de fonctions <code>PAGES = {"1. Données": page_donnees, ...}</code> exécutant la page active sans longue chaîne de `if/elif`.
            </div>
        </section>

        <!-- ========================================== -->
        <!-- ATELIER : L'HISTORIQUE & UNDO              -->
        <!-- ========================================== -->
        <section id="atelier" class="section-card">
            <div class="section-header">
                <h2 class="section-title">🛠 L'Atelier de Données (atelier.py)</h2>
            </div>
            <p style="font-size: 13.5px; color: var(--text-muted); margin-bottom: 12px;">
                Comment fonctionne le système d'historique non-destructif et d'annulation (Undo / Redo) :
            </p>

            <div class="code-box"><span class="kw">def</span> <span class="fn">enregistrer</span>(nouveau, texte, col=<span class="num">None</span>):
    <span class="com"># 1. Sauvegarde l'état avant / après pour affichage</span>
    st.session_state.derniere_op = {
        <span class="str">'texte'</span>: texte, <span class="str">'col'</span>: col,
        <span class="str">'avant'</span>: st.session_state.df[col].head(<span class="num">10</span>).copy() <span class="kw">if</span> col <span class="kw">in</span> st.session_state.df <span class="kw">else</span> <span class="num">None</span>,
        <span class="str">'apres'</span>: nouveau[col].head(<span class="num">10</span>).copy() <span class="kw">if</span> col <span class="kw">in</span> nouveau <span class="kw">else</span> <span class="num">None</span>
    }
    <span class="com"># 2. Empile la nouvelle version dans l'historique</span>
    st.session_state.historique.append({<span class="str">'df'</span>: nouveau.copy(), <span class="str">'texte'</span>: texte, <span class="str">'col'</span>: col})
    <span class="com"># 3. Met à jour le DataFrame actif</span>
    st.session_state.df = nouveau.copy()
    <span class="com"># 4. Invalide le dernier modèle entraîné</span>
    st.session_state.resultat = <span class="num">None</span>
    <span class="com"># 5. Rafraîchit l'interface</span>
    st.rerun()</div>

            <div class="tip-box">
                <div class="tip-title">Mécanisme d'Annulation (Rollback)</div>
                <p>• <strong>Annuler 1 étape :</strong> <code>st.session_state.historique.pop()</code>. Si la pile devient vide, on restaure <code>df_original</code>.</p>
                <p>• <strong>Revenir à l'étape $i$ :</strong> On tronque la pile par slicing Python : <code>historique[:i+1]</code>.</p>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- THÉORIE DES 4 TPS                          -->
        <!-- ========================================== -->
        <section id="theorie" class="section-card">
            <div class="section-header">
                <h2 class="section-title">📚 Fiches Théoriques des TP1 à TP4</h2>
            </div>

            <div class="algo-grid">
                <div class="algo-card">
                    <h4>TP1 — k-NN</h4>
                    <ul>
                        <li><strong>Vote majoritaire :</strong> parmi les $k$ plus proches voisins.</li>
                        <li><strong>Distance Euclidienne :</strong> $\sqrt{\sum (x_i - y_i)^2}$.</li>
                        <li><strong>Sensible aux échelles :</strong> Normalisation obligatoire (Min-Max ou Z-score).</li>
                    </ul>
                </div>
                <div class="algo-card">
                    <h4>TP2 — Naive Bayes</h4>
                    <ul>
                        <li><strong>Théorème :</strong> $P(C|X) = \frac{P(X|C)P(C)}{P(X)}$.</li>
                        <li><strong>Hypothèse naïve :</strong> variables indépendantes conditionnellement à la classe.</li>
                        <li><strong>Gaussien :</strong> chaque variable suit une loi normale $\mathcal{N}(\mu, \sigma^2)$.</li>
                    </ul>
                </div>
                <div class="algo-card">
                    <h4>TP3 — Arbres C4.5 & CART</h4>
                    <ul>
                        <li><strong>CART :</strong> Indice de Gini : $1 - \sum p_i^2$.</li>
                        <li><strong>C4.5 :</strong> Entropie de Shannon : $-\sum p_i \log_2(p_i)$ et Gain d'information.</li>
                        <li><strong>Élagage :</strong> contrôle par `max_depth`.</li>
                    </ul>
                </div>
                <div class="algo-card">
                    <h4>TP4 — Régression Linéaire</h4>
                    <ul>
                        <li><strong>Simple :</strong> $Y = aX + b$. Moindres carrés : $a = \frac{Cov(X,Y)}{Var(X)}$.</li>
                        <li><strong>Multiple :</strong> $Y = b_0 + \sum b_i X_i$.</li>
                        <li><strong>Standardisation :</strong> effet $+1\sigma = b_i \times \sigma_i$.</li>
                    </ul>
                </div>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- LES 12 QUESTIONS PIÈGES DE L'EXAMEN        -->
        <!-- ========================================== -->
        <section id="pieges" class="section-card">
            <div class="section-header">
                <h2 class="section-title">🎯 Les 12 Questions Pièges de l'Examen Oral</h2>
            </div>
            <p style="font-size: 13.5px; color: var(--text-muted); margin-bottom: 12px;">
                Touchez chaque question pour afficher la réponse modèle attendue par le jury :
            </p>

            <details>
                <summary>1. Pourquoi utiliser st.session_state plutôt que des variables globales ?</summary>
                <div class="details-content">
                    Streamlit ré-exécute le script complet à chaque interaction. Les variables globales Python sont recréées à chaque fois et perdent leur état. Seul <code>st.session_state</code> est conservé dans la mémoire de session du serveur.
                </div>
            </details>

            <details>
                <summary>2. Pourquoi normaliser pour le k-NN et pas pour un Arbre de décision ?</summary>
                <div class="details-content">
                    Le k-NN calcule des distances spatiales. Une variable à grande échelle (ex: salaire 10 000 - 100 000) écraserait une petite variable (âge 20 - 70). Les arbres effectuent des coupures univariées ($X_i \leq s$) insensibles aux échelles monotones.
                </div>
            </details>

            <details>
                <summary>3. Qu'est-ce que le Data Leakage dans votre application ?</summary>
                <div class="details-content">
                    Les opérations de l'Atelier (normalisation, imputation) sont calculées sur tout le tableau avant la séparation Train/Test. La moyenne du Test Set influence donc légèrement le Train Set. En production, on isole le scaler via un <code>Pipeline</code> Scikit-Learn ajusté uniquement sur <code>X_train</code>.
                </div>
            </details>

            <details>
                <summary>4. Pourquoi le F1-score est-il meilleur que l'Accuracy sur données déséquilibrées ?</summary>
                <div class="details-content">
                    Si un dataset a 95% de personnes saines et 5% de malades, prédire toujours "sain" donne 95% d'Accuracy mais 0% de détection des malades ! Le F1-score est la moyenne harmonique entre Precision et Recall, et sanctionne sévèrement l'oubli de la classe minoritaire.
                </div>
            </details>

            <details>
                <summary>5. Pourquoi placer st.rerun() hors du bloc try/except ?</summary>
                <div class="details-content">
                    <code>st.rerun()</code> fonctionne en levant en interne une exception (<code>RerunException</code>). Si on la met dans un <code>try:</code>, elle est captée par <code>except Exception:</code> comme un bug et affiche un faux message d'erreur rouge.
                </div>
            </details>

            <details>
                <summary>6. Comment fonctionne la détection des outliers par la méthode IQR ?</summary>
                <div class="details-content">
                    On calcule $IQR = Q_3 - Q_1$. Selon Tukey, toute valeur en dehors de $[Q_1 - 1.5 \times IQR, Q_3 + 1.5 \times IQR]$ est considérée comme aberrante.
                </div>
            </details>

            <details>
                <summary>7. Pourquoi utiliser st.form pour la prédiction d'un nouvel exemple ?</summary>
                <div class="details-content">
                    Sans formulaire, chaque caractère tapé dans un champ de saisie déclencherait un re-run immédiat de tout le script. <code>st.form</code> met en attente les modifications et n'envoie la prédiction qu'au clic sur "Prédire".
                </div>
            </details>

            <details>
                <summary>8. Quelle est la différence entre C4.5 et CART ?</summary>
                <div class="details-content">
                    CART construit des arbres strictement binaires basés sur l'impureté de Gini ($1 - \sum p_i^2$). C4.5 utilise l'Entropie de Shannon ($-\sum p_i \log_2 p_i$) et le Gain d'Information normalisé.
                </div>
            </details>

            <details>
                <summary>9. À quoi sert la graine aléatoire (random_state=42) ?</summary>
                <div class="details-content">
                    Elle initialise le générateur pseudo-aléatoire pour que les découpages Train/Test et les résultats soient strictement identiques à chaque passage, garantissant la reproductibilité scientifique.
                </div>
            </details>

            <details>
                <summary>10. Pourquoi utiliser StratifiedKFold plutôt qu'un KFold classique ?</summary>
                <div class="details-content">
                    <code>StratifiedKFold</code> garantit que chaque pli conserve exactement le même ratio de classes que le dataset d'origine (ex: 70% sain / 30% malade), évitant des plis sans aucun représentant de la classe rare.
                </div>
            </details>

            <details>
                <summary>11. Comment gérez-vous les fuites de mémoire graphiques ?</summary>
                <div class="details-content">
                    Dans la fonction <code>afficher(fig)</code>, on appelle impérativement <code>plt.close(fig)</code> après <code>st.pyplot(fig)</code> pour détruire la figure Matplotlib en mémoire RAM.
                </div>
            </details>

            <details>
                <summary>12. Comment fonctionne le tableau d'édition directe de l'Atelier ?</summary>
                <div class="details-content">
                    On utilise <code>st.data_editor(df)</code> qui fournit un tableau modifiable en ligne. Quand l'utilisateur enregistre, la nouvelle version passe par <code>enregistrer(nouveau, "Édition manuelle")</code> pour s'ajouter à l'historique annulable.
                </div>
            </details>
        </section>

        <footer>
            Projet de Fouille de Données — Hamraras Yakoub & Zeghib Abdennour<br>
            Application déployable sur Streamlit Community Cloud : <strong>github.com/yakoubham23/data-mining</strong>
        </footer>

    </div>

    <script>
        function toggleTheme() {
            document.body.classList.toggle('light-mode');
        }

        // Met en surbrillance le bouton de navigation actif lors du scroll
        window.addEventListener('scroll', () => {
            const sections = document.querySelectorAll('section');
            const navLinks = document.querySelectorAll('.nav-chip');
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop - 100;
                if (pageYOffset >= sectionTop) {
                    current = section.getAttribute('id');
                }
            });
            navLinks.forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === '#' + current) {
                    link.classList.add('active');
                }
            });
        });
    </script>
</body>
</html>
"""

# Écriture du fichier HTML mobile
output_html = "Guide_Mobile_Examen.html"
with open(output_html, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Guide Mobile HTML généré : {output_html}")

# Conversion en PDF Mobile via Word COM
pdf_output = "Guide_Mobile_Examen.pdf"
ps_cmd = r'''
$html = (Resolve-Path "Guide_Mobile_Examen.html").Path
$pdf = "$((Get-Location).Path)\Guide_Mobile_Examen.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Open($html)
$doc.SaveAs([ref]$pdf, [ref]17)
$doc.Close()
$word.Quit()

if (Test-Path $pdf) {
    Write-Host "Mobile PDF created successfully! Size:" (Get-Item $pdf).Length "bytes"
} else {
    Write-Host "Mobile PDF creation failed."
}
'''

with open("convert_mobile_pdf.ps1", "w", encoding="utf-8") as f:
    f.write(ps_cmd)

print("Conversion du guide mobile en PDF...")
subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", "convert_mobile_pdf.ps1"], check=True)
if os.path.exists("convert_mobile_pdf.ps1"):
    os.remove("convert_mobile_pdf.ps1")
print("Terminé !")
