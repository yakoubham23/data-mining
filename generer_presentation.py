"""
generer_presentation.py
Génère une présentation PowerPoint (.pptx) complète et professionnelle pour la soutenance / examen
du projet de Fouille de Données (Data Mining) avec Streamlit.
"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5) # Format 16:9 widescreen
    blank_layout = prs.slide_layouts[6]

    # Palette de couleurs professionnelle
    NAVY = RGBColor(15, 23, 42)       # Slate 900
    DEEP_BLUE = RGBColor(30, 58, 138) # Blue 900
    PRIMARY = RGBColor(37, 99, 235)   # Blue 600
    ACCENT = RGBColor(13, 148, 136)   # Teal 600
    AMBER = RGBColor(217, 119, 6)     # Amber 600
    DARK_TEXT = RGBColor(30, 41, 59)  # Slate 800
    MUTED = RGBColor(100, 116, 139)   # Slate 500
    BG_LIGHT = RGBColor(248, 250, 252)# Slate 50
    CARD_BG = RGBColor(255, 255, 255) # Blanc
    BORDER = RGBColor(226, 232, 240)  # Slate 200
    WHITE = RGBColor(255, 255, 255)
    GREEN = RGBColor(22, 163, 74)     # Vert émeraude

    def add_header(slide, title_text, category_text="PROJET FOUILLE DE DONNÉES & STREAMLIT"):
        # Fond général
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_LIGHT
        bg.line.color.rgb = BG_LIGHT

        # Barre supérieure décorative
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = PRIMARY
        top_bar.line.color.rgb = PRIMARY

        # Catégorie (petit surtitre)
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.7), Inches(0.35))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = PRIMARY
        p_cat.font.name = "Segoe UI"

        # Titre de la slide
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.7), Inches(0.65))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY
        p_title.font.name = "Segoe UI"

        # Ligne discrète sous l'en-tête
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = BORDER
        line.line.color.rgb = BORDER

    def add_card(slide, x, y, w, h, bg_color=CARD_BG, border_color=BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # ==========================================================
    # SLIDE 1 : PAGE DE GARDE
    # ==========================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = NAVY
    bg1.line.color.rgb = NAVY

    # Motif latéral
    dec = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.3), Inches(7.5))
    dec.fill.solid()
    dec.fill.fore_color.rgb = PRIMARY
    dec.line.color.rgb = PRIMARY

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11.0), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "SOUTENANCE & EXAMEN ORAL — DATA MINING"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT
    p0.font.name = "Segoe UI"

    p1 = tf.add_paragraph()
    p1.text = "Application Interactive de Fouille de Données\n& Explication Complète du Code Streamlit"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.font.name = "Segoe UI"
    p1.space_before = Pt(14)

    p2 = tf.add_paragraph()
    p2.text = "Prétraitement avancé, Algorithmes (k-NN, Naive Bayes, Arbres C4.5/CART, Régression) & Architecture Streamlit"
    p2.font.size = Pt(15)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.font.name = "Segoe UI"
    p2.space_before = Pt(12)

    # Cartouche bas
    card_info = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(5.6), Inches(10.8), Inches(1.1))
    card_info.fill.solid()
    card_info.fill.fore_color.rgb = RGBColor(30, 41, 59)
    card_info.line.color.rgb = PRIMARY

    tb_info = s1.shapes.add_textbox(Inches(1.4), Inches(5.7), Inches(10.4), Inches(0.9))
    tf_info = tb_info.text_frame
    p_info = tf_info.paragraphs[0]
    p_info.text = "Auteurs : Hamraras Yakoub & Zeghib Abdennour   |   Dépôt : github.com/yakoubham23/data-mining"
    p_info.font.size = Pt(13)
    p_info.font.bold = True
    p_info.font.color.rgb = WHITE
    p_info.font.name = "Segoe UI"

    p_sub = tf_info.add_paragraph()
    p_sub.text = "Technologies : Python 3.12, Streamlit, Scikit-Learn, Pandas, NumPy, Matplotlib, SciPy"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = RGBColor(203, 213, 225)
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(4)

    # ==========================================================
    # SLIDE 2 : SOMMAIRE & OBJECTIFS DE L'EXAMEN
    # ==========================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Sommaire & Vue d'Ensemble de la Présentation", "OBJECTIFS ET PLAN")

    cols_data = [
        ("1. Architecture Globale", "Structure en 6 modules Python, découplage MVC, rôle de chaque fichier (.py), flux de données et persistance."),
        ("2. Fonctionnement de l'App", "Guide complet des 5 pages : Données, Exploration (EDA), Atelier interactif, Algorithmes et Comparaison."),
        ("3. Mécanique Streamlit", "Gestion de l'état (st.session_state), cycle de vie d'un re-run, caching (@st.cache_data) et astuces d'optimisation."),
        ("4. Explication du Code", "Revue ligne par ligne de l'interface (app.py, atelier.py, theme.py) et compréhension des fonctions clés."),
        ("5. Algorithmes & Théorie", "Formules mathématiques et implémentations : k-NN, Naive Bayes, Entropie/Gini, Moindres Carrés, K-Fold."),
        ("6. Préparation Examen", "Anticipation des questions pièges de l'examinateur et justification des choix de conception logicielle.")
    ]

    for idx, (titre, desc) in enumerate(cols_data):
        row = idx // 3
        col = idx % 3
        x = 0.8 + col * 4.0
        y = 1.6 + row * 2.7
        add_card(s2, x, y, 3.73, 2.4)
        
        tb = s2.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.2), Inches(3.33), Inches(2.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = PRIMARY
        p_t.font.name = "Segoe UI"

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = DARK_TEXT
        p_d.font.name = "Segoe UI"
        p_d.space_before = Pt(8)

    # ==========================================================
    # SLIDE 3 : ARCHITECTURE TECHNIQUE ET MODULARITÉ
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Architecture Modulaire & Rôles des Fichiers", "CONCEPTION LOGICIELLE")

    modules = [
        ("app.py", "Chef d'Orchestre (Interface Principale)", [
            "Gère la navigation latérale (5 pages)",
            "Initialise l'état global st.session_state",
            "Pages 1 (Données), 2 (Exploration), 4 (Algos), 5 (Comparaison)",
            "Formulaires interactifs et déclencheurs d'exécution"
        ], PRIMARY),
        ("atelier.py", "Laboratoire de Données (Page 3)", [
            "Contrôle total sur le DataFrame (6 onglets)",
            "Système d'historique avec Rollback/Undo",
            "Prétraitement non-destructif (clonage copy())",
            "Édition directe de cellules (st.data_editor)"
        ], ACCENT),
        ("preprocessing.py", "Moteur de Prétraitement Pur", [
            "Lecture multi-format : CSV, ARFF (Weka), Excel",
            "Imputation (moyenne, médiane, mode, constante)",
            "Normalisation (Min-Max, Z-score, Robust)",
            "Encodage One-Hot / Label, détection IQR outliers"
        ], AMBER),
        ("algorithms.py", "Moteur de Calcul & Modélisation", [
            "k-NN, Naive Bayes (Gaussian & Multinomial)",
            "Arbres de décision C4.5 (Entropie) et CART (Gini)",
            "Régression linéaire simple (formule manuelle) & multiple",
            "Validation croisée K-Fold et StratifiedKFold"
        ], DEEP_BLUE),
        ("charts.py", "Générateur Visuel Matplotlib", [
            "Graphiques sans état (renvoient une Figure plt)",
            "Histogrammes, Boxplots, Heatmaps, Matrices",
            "Arbres graphiques (plot_tree), Courbe du meilleur k",
            "Palette adaptative mode clair / mode sombre"
        ], GREEN),
        ("theme.py", "Gestionnaire de Thème & Style", [
            "Injection de CSS dynamique dans la page",
            "Gestion du switch clair/sombre dans session_state",
            "Couleurs cohérentes pour le confort visuel",
            "Maintien de la lisibilité des tableaux et graphiques"
        ], MUTED)
    ]

    for idx, (nom, role, puces, col_theme) in enumerate(modules):
        col = idx % 3
        row = idx // 3
        x = 0.8 + col * 4.0
        y = 1.6 + row * 2.7
        card = add_card(s3, x, y, 3.73, 2.45)

        # Petite barre colorée en haut de chaque carte
        bar = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(3.73), Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = col_theme
        bar.line.color.rgb = col_theme

        tb = s3.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(3.33), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_n = tf.paragraphs[0]
        p_n.text = nom
        p_n.font.size = Pt(16)
        p_n.font.bold = True
        p_n.font.color.rgb = col_theme
        p_n.font.name = "Segoe UI"

        p_r = tf.add_paragraph()
        p_r.text = role
        p_r.font.size = Pt(11)
        p_r.font.bold = True
        p_r.font.color.rgb = NAVY
        p_r.font.name = "Segoe UI"
        p_r.space_before = Pt(2)

        for p_txt in puces:
            p_bullet = tf.add_paragraph()
            p_bullet.text = f"• {p_txt}"
            p_bullet.font.size = Pt(10)
            p_bullet.font.color.rgb = DARK_TEXT
            p_bullet.font.name = "Segoe UI"
            p_bullet.space_before = Pt(2)

    # ==========================================================
    # SLIDE 4 : LE CYCLE DE VIE STREAMLIT & SESSION_STATE
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Comprendre le Moteur Streamlit : Re-run & Session State", "MÉCANIQUE INTERNE")

    # Carte gauche : Le Problème du Re-run
    add_card(s4, 0.8, 1.6, 5.7, 5.2)
    tb_g = s4.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.3), Inches(4.8))
    tf_g = tb_g.text_frame
    tf_g.word_wrap = True

    p = tf_g.paragraphs[0]
    p.text = "⚡ Le Cycle d'Exécution Streamlit"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    points_g = [
        ("Ré-exécution intégrale :", "À chaque clic, modification d'un slider ou sélection dans un menu, Streamlit ré-exécute tout le script Python du haut vers le bas."),
        ("Perte des variables classiques :", "Une variable Python standard (ex: df = ...) est détruite et recréée à chaque re-run. Impossible de stocker un état sans mécanisme dédié."),
        ("st.session_state (Dictionnaire Persistant) :", "C'est la mémoire vive de l'application liée à la session du navigateur. Tout ce qui y est stocké survit aux re-runs."),
        ("st.rerun() :", "Force immédiatement une ré-exécution complète du script. Utilisé après un chargement de fichier, une action de prétraitement ou un reset."),
        ("Exception interne de rerun() :", "st.rerun() fonctionne en levant une exception interne (RerunException). Si on l'enferme dans un try/except sans précaution, l'exception est interceptée comme un bug !")
    ]
    for titre, corps in points_g:
        p_t = tf_g.add_paragraph()
        p_t.text = f"{titre} {corps}"
        p_t.font.size = Pt(11)
        p_t.font.color.rgb = DARK_TEXT
        p_t.space_before = Pt(8)

    # Carte droite : Les Clés session_state du Projet
    add_card(s4, 6.833, 1.6, 5.7, 5.2)
    tb_d = s4.shapes.add_textbox(Inches(7.033), Inches(1.8), Inches(5.3), Inches(4.8))
    tf_d = tb_d.text_frame
    tf_d.word_wrap = True

    p_d0 = tf_d.paragraphs[0]
    p_d0.text = "🧠 Les Clés Globales de Notre Projet"
    p_d0.font.size = Pt(16)
    p_d0.font.bold = True
    p_d0.font.color.rgb = ACCENT

    cles = [
        ("st.session_state.df :", "Le DataFrame actif utilisé partout. Chaque opération de l'Atelier remplace ce pointeur par un nouveau DataFrame."),
        ("st.session_state.df_original :", "Copie intacte du jeu de données brut. Permet au bouton 'Revenir aux données d'origine' de restaurer l'état initial instantanément."),
        ("st.session_state.nom :", "Nom du fichier ou du dataset chargé (affiché dans la barre latérale et les en-têtes)."),
        ("st.session_state.historique :", "Liste chronologique de dictionnaires [{'df': ..., 'texte': ..., 'col': ...}]. C'est la pile qui gère le système Undo / Annuler."),
        ("st.session_state.derniere_op :", "Dictionnaire stockant l'état avant et après sur la colonne modifiée pour afficher l'expander de comparaison."),
        ("st.session_state.resultat :", "Dictionnaire complet du dernier modèle entraîné (modele, X_train, y_test, y_pred, signature).")
    ]
    for c_titre, c_desc in cles:
        p_c = tf_d.add_paragraph()
        p_c.text = f"{c_titre} {c_desc}"
        p_c.font.size = Pt(11)
        p_c.font.color.rgb = DARK_TEXT
        p_c.space_before = Pt(7)

    # ==========================================================
    # SLIDE 5 : PAGE 1 — CHARGEMENT DES DONNÉES
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Page 1 — Chargement Universel & Gestion du Cache", "PARCOURS UTILISATEUR — ÉTAPE 1")

    # 3 colonnes de cartes
    add_card(s5, 0.8, 1.6, 3.73, 5.2)
    add_card(s5, 4.8, 1.6, 3.73, 5.2)
    add_card(s5, 8.8, 1.6, 3.73, 5.2)

    # Col 1 : Ingestion
    tb1 = s5.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(3.33), Inches(4.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "📂 Ingestion Multi-Format"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    items1 = [
        ("Formats acceptés :", "CSV, TXT, ARFF (format Weka des TPs), Excel (.xlsx)."),
        ("Détection automatique :", "Séparateurs testés (, ; tabulation |), encodages gérés (UTF-8, CP1252/Windows)."),
        ("Parser ARFF sur-mesure :", "Convertit les types nominaux Weka en chaînes propres et les valeurs '?' en NaN Pandas."),
        ("Protection anti-boucle :", "st.session_state.fichier_charge mémorise (nom, taille). Si l'utilisateur clique ailleurs, le fichier n'est pas ré-importé (on ne perd pas le prétraitement !)")
    ]
    for k, v in items1:
        p_i = tf1.add_paragraph()
        p_i.text = f"{k} {v}"
        p_i.font.size = Pt(11)
        p_i.font.color.rgb = DARK_TEXT
        p_i.space_before = Pt(6)

    # Col 2 : Datasets Intégrés
    tb2 = s5.shapes.add_textbox(Inches(5.0), Inches(1.8), Inches(3.33), Inches(4.8))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "🧪 Datasets Pédagogiques"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT
    items2 = [
        ("Diabetes Pima (TP1 & TP2) :", "768 patientes, 8 variables numériques, diagnostic binaire (tested_positive / negative). Problème de classification."),
        ("Iris de Fisher (TP3) :", "150 fleurs, 4 mesures de pétales/sépales, 3 espèces. Idéal pour les arbres de décision."),
        ("Diabetes Sklearn (TP4) :", "442 patients, 10 variables, progression continue du diabète en cible Y. Problème de régression."),
        ("Décorateur @st.cache_data :", "Met en cache mémoire le résultat de lecture pour un chargement instantané sans accès disque répété.")
    ]
    for k, v in items2:
        p_i = tf2.add_paragraph()
        p_i.text = f"{k} {v}"
        p_i.font.size = Pt(11)
        p_i.font.color.rgb = DARK_TEXT
        p_i.space_before = Pt(6)

    # Col 3 : Contrôles Qualité
    tb3 = s5.shapes.add_textbox(Inches(9.0), Inches(1.8), Inches(3.33), Inches(4.8))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "🔍 Validation & Aperçu"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = AMBER
    items3 = [
        ("Aperçu immédiat :", "Tableau interactif st.dataframe affichant les 100 premières lignes avec tri et redimensionnement."),
        ("Métriques KPI :", "Nombre de lignes (df.shape[0]), nombre de colonnes (df.shape[1]), volume des valeurs manquantes (df.isnull().sum().sum())."),
        ("Nettoyage automatique :", "Suppression des colonnes entièrement vides ou 'Unnamed' parasites générées par certains exports CSV."),
        ("Guide pédagogique :", "Si aucune donnée n'est chargée, affichage d'un schéma explicatif en 4 étapes pour guider l'examinateur.")
    ]
    for k, v in items3:
        p_i = tf3.add_paragraph()
        p_i.text = f"{k} {v}"
        p_i.font.size = Pt(11)
        p_i.font.color.rgb = DARK_TEXT
        p_i.space_before = Pt(6)

    # ==========================================================
    # SLIDE 6 : PAGE 2 — EXPLORATION DES DONNÉES (EDA)
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Page 2 — Exploration Statistique & Détection d'Anomalies", "PARCOURS UTILISATEUR — ÉTAPE 2")

    eda_tabs = [
        ("📋 Onglet 1 : Colonnes", "Diagnostic de Qualité", [
            "Généré par prep.resume_colonnes(df)",
            "Pour chaque colonne : Type Pandas (int, float, object)",
            "Nombre de valeurs non nulles et % de manquants",
            "Nombre de valeurs uniques (cardinalité)",
            "Exemples de valeurs pour repérer les anomalies"
        ]),
        ("📈 Onglet 2 : Statistiques", "Description Mathématique", [
            "Filtre uniquement les colonnes numériques",
            "df[numeriques].describe().T",
            "Indicateurs : Moyenne, Médiane (50%), Écart-type",
            "Valeurs extrêmes : Minimum et Maximum",
            "Formatage soigné à 3 chiffres après la virgule"
        ]),
        ("📊 Onglet 3 : Graphiques", "Distributions & Outliers", [
            "Si numérique (>10 valeurs) : Histogramme KDE + Boxplot",
            "Méthode IQR (Interquartile Range) : bornes Q1 - 1.5*IQR et Q3 + 1.5*IQR pour compter les valeurs aberrantes",
            "Comptage des zéros (ex: insuline = 0 dans Diabetes)",
            "Si catégorielle : Barres des fréquences de classes"
        ]),
        ("🔗 Onglet 4 : Corrélations", "Relations Multivariées", [
            "Matrice de corrélation linéaire de Pearson",
            "Heatmap bicolore avec coefficients chiffrés",
            "Permet d'identifier la multicolinéarité",
            "Permet de repérer les variables les plus corrélées à la cible pour la régression"
        ])
    ]

    for idx, (t1, t2, points) in enumerate(eda_tabs):
        col = idx % 2
        row = idx // 2
        x = 0.8 + col * 5.95
        y = 1.6 + row * 2.65
        add_card(s6, x, y, 5.75, 2.45)

        tb = s6.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(5.35), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = t1
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = PRIMARY
        p_t.font.name = "Segoe UI"

        p_sub = tf.add_paragraph()
        p_sub.text = t2
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = MUTED
        p_sub.font.name = "Segoe UI"

        for pt in points:
            p_pt = tf.add_paragraph()
            p_pt.text = f"• {pt}"
            p_pt.font.size = Pt(10.5)
            p_pt.font.color.rgb = DARK_TEXT
            p_pt.font.name = "Segoe UI"
            p_pt.space_before = Pt(2)

    # ==========================================================
    # SLIDE 7 : PAGE 3 — ATELIER DE DONNÉES & SYSTÈME D'HISTORIQUE
    # ==========================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Page 3 — L'Atelier : Prétraitement Non-Destructif & Undo", "PARCOURS UTILISATEUR — ÉTAPE 3")

    # Carte haut : Les 6 Onglets de l'Atelier
    add_card(s7, 0.8, 1.6, 11.733, 2.5)
    tb_at = s7.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(11.333), Inches(2.2))
    tf_at = tb_at.text_frame
    tf_at.word_wrap = True

    p = tf_at.paragraphs[0]
    p.text = "🛠 Les 6 Espaces de Transformation des Données (atelier.py)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    onglets_txt = [
        ("🧹 Colonnes :", "Imputation des valeurs manquantes (moyenne, médiane, mode, constante, suppression), Normalisation (Min-Max [0,1], Z-score N(0,1), Robust), Encodage (One-Hot, Label/Ordinal), Découpage en classes (binning), Traitement des outliers (écrêtage IQR / suppression)."),
        ("🔢 Lignes :", "Filtrage conditionnel (>, =, contient, non vide), Tri multi-colonnes, Détection et suppression des doublons, Échantillonnage aléatoire."),
        ("✏️ Édition directe :", "Tableau modifiable en direct avec st.data_editor (correction manuelle d'une cellule, ajout ou suppression de lignes)."),
        ("➕ Nouvelle colonne :", "Création de variables calculées avec df.eval() (ex: IMC = poids / (taille ** 2))."),
        ("⚖️ Équilibrage & Réduction :", "Sur-échantillonnage aléatoire / Sous-échantillonnage de classes, sélection de variables et ACP (PCA) 2D/3D."),
        ("📜 Historique :", "Journal complet de toutes les étapes, boutons 'Annuler la dernière opération', 'Revenir à l'étape N', export .txt.")
    ]
    for o_titre, o_desc in onglets_txt:
        p_o = tf_at.add_paragraph()
        p_o.text = f"{o_titre} {o_desc}"
        p_o.font.size = Pt(10)
        p_o.font.color.rgb = DARK_TEXT
        p_o.space_before = Pt(3)

    # Carte bas gauche : La Fonction enregistrer()
    add_card(s7, 0.8, 4.3, 5.7, 2.5)
    tb_enr = s7.shapes.add_textbox(Inches(1.0), Inches(4.4), Inches(5.3), Inches(2.2))
    tf_enr = tb_enr.text_frame
    tf_enr.word_wrap = True
    p = tf_enr.paragraphs[0]
    p.text = "💾 La Fonction Clé : enregistrer(nouveau, texte, col)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT
    exps_enr = [
        "1. Stocke l'état 'Avant' et 'Après' sur la colonne pour l'expander de comparaison.",
        "2. Empile dans st.session_state.historique : {'df': nouveau.copy(), 'texte': texte, 'col': col}.",
        "3. Met à jour st.session_state.df = nouveau.copy().",
        "4. Réinitialise le dernier modèle entraîné (st.session_state.resultat = None).",
        "5. Déclenche st.rerun() pour rafraîchir l'interface immédiatement."
    ]
    for exp in exps_enr:
        p_e = tf_enr.add_paragraph()
        p_e.text = exp
        p_e.font.size = Pt(10.5)
        p_e.font.color.rgb = DARK_TEXT
        p_e.space_before = Pt(2)

    # Carte bas droite : Le Mécanisme de Rollback
    add_card(s7, 6.833, 4.3, 5.7, 2.5)
    tb_roll = s7.shapes.add_textbox(Inches(7.033), Inches(4.4), Inches(5.3), Inches(2.2))
    tf_roll = tb_roll.text_frame
    tf_roll.word_wrap = True
    p = tf_roll.paragraphs[0]
    p.text = "↺ Mécanisme de Rollback (Annulation)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = AMBER
    exps_roll = [
        "• Annuler 1 étape : Pop du dernier élément de l'historique. Si la pile devient vide, on restaure df_original.",
        "• Revenir à l'étape i : L'historique est tronqué jusqu'à l'index i (historique = historique[:i+1]) et le DataFrame correspondant est restauré.",
        "• Garantie d'intégrité : Le DataFrame d'origine n'est jamais écrasé par inadvertance grâce à .copy().",
        "• Exportation du journal : Génération d'un fichier texte horodaté retraçant fidèlement la démarche scientifique suivie."
    ]
    for exp in exps_roll:
        p_e = tf_roll.add_paragraph()
        p_e.text = exp
        p_e.font.size = Pt(10.5)
        p_e.font.color.rgb = DARK_TEXT
        p_e.space_before = Pt(2)

    # ==========================================================
    # SLIDE 8 : PAGE 4 — ALGORITHMES DE CLASSIFICATION
    # ==========================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Page 4 — Classification : Théorie & Implémentation", "ALGORITHMES DE DATA MINING")

    algos_class = [
        ("k plus proches voisins (k-NN) — TP1", [
            "Principe : Vote majoritaire parmi les k plus proches exemples de l'espace.",
            "Distances : Euclidienne d(x,y)=sqrt(sum (xi-yi)^2) ou Manhattan d(x,y)=sum |xi-yi|.",
            "Point clé examen : TRÈS sensible aux échelles ! Nécessite une normalisation préalable (Min-Max ou Z-score).",
            "Courbe du k optimal : Boucle de k=1 à 30 calculant l'accuracy sur Test pour identifier le surapprentissage (k trop petit) ou sous-apprentissage (k trop grand)."
        ], PRIMARY),
        ("Classification Naïve Bayes — TP2", [
            "Théorème de Bayes : P(C|X) = P(X|C) * P(C) / P(X).",
            "Hypothèse 'Naïve' : Indépendance conditionnelle des variables sachant la classe.",
            "Variante Gaussienne : Suppose que chaque variable suit N(mu, sigma^2). L'app affiche mu par classe.",
            "Variante Multinomiale : Adaptée aux comptages et fréquences positives (données >= 0).",
            "Probabilités a priori P(C) affichées en direct depuis modele.class_prior_."
        ], ACCENT),
        ("Arbres de Décision (C4.5 & CART) — TP3", [
            "CART : Utilise l'Indice d'impureté de Gini : Gini(S) = 1 - sum (pi^2).",
            "C4.5 : Utilise l'Entropie de Shannon : H(S) = - sum (pi * log2(pi)) et le Gain d'Information.",
            "Calcul explicite : L'application calcule et affiche la valeur exacte de l'impureté à la racine.",
            "Élagage (Pruning) : Contrôle du surapprentissage via le paramètre max_depth.",
            "Visualisation graphique : Dessin complet de l'arbre et diagramme d'importance des variables."
        ], DEEP_BLUE)
    ]

    for idx, (titre, points, col_theme) in enumerate(algos_class):
        y = 1.6 + idx * 1.75
        add_card(s8, 0.8, y, 11.733, 1.65)
        
        bar = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(y), Inches(0.15), Inches(1.65))
        bar.fill.solid()
        bar.fill.fore_color.rgb = col_theme
        bar.line.color.rgb = col_theme

        tb = s8.shapes.add_textbox(Inches(1.1), Inches(y + 0.1), Inches(11.2), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = col_theme

        for pt in points:
            p_pt = tf.add_paragraph()
            p_pt.text = f"• {pt}"
            p_pt.font.size = Pt(10)
            p_pt.font.color.rgb = DARK_TEXT
            p_pt.space_before = Pt(1)

    # ==========================================================
    # SLIDE 9 : PAGE 4 — RÉGRESSION & VALIDATION CROISÉE
    # ==========================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Page 4 — Régression Linéaire & Validation Croisée", "ALGORITHMES DE DATA MINING")

    # Carte gauche : Régression Linéaire (TP4)
    add_card(s9, 0.8, 1.6, 5.7, 5.2)
    tb_reg = s9.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.3), Inches(4.8))
    tf_reg = tb_reg.text_frame
    tf_reg.word_wrap = True

    p = tf_reg.paragraphs[0]
    p.text = "📈 Régression Linéaire (TP4)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    points_reg = [
        ("Régression Linéaire Simple :", "Modèle Y = aX + b. Calcul manuel par la méthode des moindres carrés : a = Cov(X,Y)/Var(X) et b = moyenne(Y) - a*moyenne(X)."),
        ("Validation Scikit-Learn :", "L'interface compare le calcul mathématique manuel avec modele.coef_[0] et modele.intercept_ pour prouver l'exactitude des calculs."),
        ("Régression Linéaire Multiple :", "Modèle Y = b0 + sum (bi * Xi). L'équation complète est écrite dynamiquement en code LaTeX."),
        ("Effet standardisé (+1 écart-type) :", "bi * sigma(Xi) permet de comparer équitablement l'impact relatif des variables même si leurs unités sont différentes (ex: âge vs tension)."),
        ("Graphiques diagnostiques :", "Nuage Réel vs Prédit (alignement sur la diagonale idéale y=x) et Graphique des résidus (vérification de l'homoscédasticité et symétrie autour de 0).")
    ]
    for k, v in points_reg:
        p_r = tf_reg.add_paragraph()
        p_r.text = f"{k} {v}"
        p_r.font.size = Pt(11)
        p_r.font.color.rgb = DARK_TEXT
        p_r.space_before = Pt(6)

    # Carte droite : Validation Croisée K-Fold
    add_card(s9, 6.833, 1.6, 5.7, 5.2)
    tb_cv = s9.shapes.add_textbox(Inches(7.033), Inches(1.8), Inches(5.3), Inches(4.8))
    tf_cv = tb_cv.text_frame
    tf_cv.word_wrap = True

    p = tf_cv.paragraphs[0]
    p.text = "🔁 Validation Croisée (K-Fold)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    points_cv = [
        ("Pourquoi la validation croisée ? :", "Un seul découpage Train/Test peut être biaisé par la chance (échantillon test trop facile ou trop difficile). K-fold offre une évaluation robuste et objective."),
        ("Principe du découpage :", "Le dataset est divisé en K plis équitables (ex: K=5). Le modèle est entraîné 5 fois, chaque pli servant tour à tour de Testing Set pendant que les 4 autres forment le Training Set."),
        ("Stratification automatique :", "Pour la classification, StratifiedKFold préserve exactement le pourcentage de chaque classe dans chaque pli."),
        ("Résultats & Dispersion :", "Affichage de la métrique pour chaque pli sous forme de barres, accompagné de la Moyenne et de l'Écart-type (ex: Accuracy = 82.4% +/- 1.8%)."),
        ("Formulaire de Prédiction :", "Un encadré interactif permet à l'utilisateur de saisir les caractéristiques d'un individu pour prédire son résultat en temps réel.")
    ]
    for k, v in points_cv:
        p_c = tf_cv.add_paragraph()
        p_c.text = f"{k} {v}"
        p_c.font.size = Pt(11)
        p_c.font.color.rgb = DARK_TEXT
        p_c.space_before = Pt(6)

    # ==========================================================
    # SLIDE 10 : PAGE 5 — COMPARAISON GLOBALE & BENCHMARKING
    # ==========================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Page 5 — Comparaison Globale & Élection du Meilleur Modèle", "BENCHMARKING")

    add_card(s10, 0.8, 1.6, 11.733, 5.2)
    tb_cmp = s10.shapes.add_textbox(Inches(1.1), Inches(1.8), Inches(11.1), Inches(4.8))
    tf_cmp = tb_cmp.text_frame
    tf_cmp.word_wrap = True

    p = tf_cmp.paragraphs[0]
    p.text = "🏆 Protocole de Comparaison Rigoureux et Transparent"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    cmp_points = [
        ("Conditions d'évaluation identiques :", "Tous les algorithmes sont entraînés et testés sur STRICTEMENT les mêmes données (mêmes indices Train/Test et même graine aléatoire)."),
        ("Modes d'évaluation au choix :", "Comparaison sur un découpage Train/Test classique ou par Validation Croisée K-Fold (moyenne sur les K plis avec barre de chargement st.spinner)."),
        ("Métriques de Classification :", "Accuracy (taux global), Precision (qualité des positifs), Recall (sensibilité / détection des malades), F1-Score (moyenne harmonique équilibrant précision et rappel)."),
        ("Métriques de Régression :", "MAE (Mean Absolute Error), MSE (Mean Squared Error), RMSE (Root Mean Squared Error dans l'unité d'origine), R² (Coefficient de détermination expliquant la variance)."),
        ("Mise en valeur visuelle :", "Le tableau Pandas stylisé colore en vert émeraude la valeur optimale de chaque colonne (maximum pour Accuracy/F1/R², minimum pour MAE/MSE/RMSE)."),
        ("Élection du Gagnant :", "Analyse automatique du tableau pour décerner le trophée du meilleur modèle selon la métrique reine (F1-score en classification, R² en régression)."),
        ("Exportation des Résultats :", "Bouton de téléchargement st.download_button permettant d'exporter le tableau comparatif complet au format CSV.")
    ]
    for k, v in cmp_points:
        p_cp = tf_cmp.add_paragraph()
        p_cp.text = f"• {k} {v}"
        p_cp.font.size = Pt(11.5)
        p_cp.font.color.rgb = DARK_TEXT
        p_cp.space_before = Pt(6)

    # ==========================================================
    # SLIDE 11 : EXPLICATION DU CODE — APP.PY (LIGNES 1 À 110)
    # ==========================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Explication du Code : app.py (Lignes 1 à 110)", "REVUE DU CODE LIGNE PAR LIGNE")

    code_sections_1 = [
        ("Lignes 1 à 26 : Imports & Configuration", [
            "Pathlib.Path : manipulation portable des chemins de fichiers (compatible Windows/Linux).",
            "Matplotlib & Sklearn : briques scientifiques pour le calcul et les graphiques.",
            "Imports locaux : algo, atelier, charts, prep, theme (architecture modulaire).",
            "Ligne 27 : DOSSIER = Path(__file__).parent détermine le chemin racine absolu du script.",
            "Ligne 29 : st.set_page_config(layout='wide') — DOIT être la première instruction Streamlit appelée !"
        ]),
        ("Lignes 32 à 56 : Fonctions Utilitaires & Gestion d'État", [
            "Lignes 33-34 : theme.appliquer_theme() et theme.bouton_theme() injectent le CSS.",
            "Lignes 41-44 : afficher(fig) affiche st.pyplot(fig) puis exécute impérativement plt.close(fig) pour libérer la mémoire vive et éviter les fuites RAM !",
            "Lignes 47-55 : definir_dataset(df, nom) initialise les 5 variables clés dans st.session_state (df_original, df, nom, historique=[], resultat=None)."
        ]),
        ("Lignes 57 à 110 : Caching & Barre Latérale", [
            "Lignes 57-68 : @st.cache_data décore dataset_exemple() pour charger Diabetes et Iris en mémoire une seule fois.",
            "Lignes 73-79 : Test if 'df' not in st.session_state: initialise défensivement l'application au tout premier lancement sans écraser les futures modifications.",
            "Lignes 85-110 : with st.sidebar: crée le menu de navigation (st.radio), affiche les métriques du fichier et le bouton 'Revenir aux données d'origine' (st.rerun())."
        ])
    ]

    for idx, (titre, items) in enumerate(code_sections_1):
        y = 1.6 + idx * 1.75
        add_card(s11, 0.8, y, 11.733, 1.65)
        tb = s11.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.3), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = PRIMARY
        for it in items:
            p_i = tf.add_paragraph()
            p_i.text = f"• {it}"
            p_i.font.size = Pt(10)
            p_i.font.color.rgb = DARK_TEXT
            p_i.space_before = Pt(1)

    # ==========================================================
    # SLIDE 12 : EXPLICATION DU CODE — APP.PY (LIGNES 115 À 262)
    # ==========================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Explication du Code : app.py (Lignes 115 à 262)", "REVUE DU CODE LIGNE PAR LIGNE")

    code_sections_2 = [
        ("Lignes 115 à 162 : page_donnees() (Page 1)", [
            "Ligne 122 : st.file_uploader() permet le dépôt de fichiers par drag & drop.",
            "Ligne 125 : if fichier is not None and st.session_state.get('fichier_charge') != (fichier.name, fichier.size) empêche de recharger le fichier à chaque clic si l'utilisateur l'a déjà importé.",
            "Lignes 126-134 : Structure try...except...else. Pourquoi st.rerun() est dans le 'else' ? Parce que st.rerun() lève en interne une RerunException. Si placée dans le try, elle serait captée comme une fausse erreur !",
            "Lignes 156-160 : Affichage des métriques KPI et tableau interactif avec st.dataframe(df.head(100))."
        ]),
        ("Lignes 167 à 214 : page_exploration() (Page 2)", [
            "Ligne 170 : Compréhension de liste filtrant les colonnes numériques grâce à prep.est_numerique().",
            "Lignes 178-180 : st.tabs() crée 4 onglets dynamiques sans recharger la page.",
            "Ligne 187 : df[numeriques].describe().T transpose les statistiques pour une lecture tabulaire naturelle.",
            "Lignes 197-202 : Condition df[col].nunique() > 10. Si variable continue : histogramme + boxplot et calcul des bornes IQR pour compter les outliers. Sinon : diagramme en barres catégorielles."
        ]),
        ("Lignes 219 à 262 : choisir_parametres() (Helper Paramètres)", [
            "Ligne 224 : index_cible_probable(df) sélectionne automatiquement la dernière colonne ou une colonne nommée 'class'/'target'/'outcome'.",
            "Ligne 225 : algo.detecter_probleme() analyse la cible. Si texte ou <= 10 valeurs uniques -> Classification, sinon Régression.",
            "Ligne 232 : Sélection automatique des variables X en excluant la cible et les identifiants parasites ('id', 'index').",
            "Ligne 250 : algo.verifier_donnees() bloque l'entraînement si des valeurs manquantes ou des colonnes constantes sont détectées."
        ])
    ]

    for idx, (titre, items) in enumerate(code_sections_2):
        y = 1.6 + idx * 1.75
        add_card(s12, 0.8, y, 11.733, 1.65)
        tb = s12.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.3), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT
        for it in items:
            p_i = tf.add_paragraph()
            p_i.text = f"• {it}"
            p_i.font.size = Pt(10)
            p_i.font.color.rgb = DARK_TEXT
            p_i.space_before = Pt(1)

    # ==========================================================
    # SLIDE 13 : EXPLICATION DU CODE — APP.PY (LIGNES 267 À 425)
    # ==========================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Explication du Code : app.py (Lignes 267 à 425)", "REVUE DU CODE LIGNE PAR LIGNE")

    code_sections_3 = [
        ("Lignes 267 à 320 : page_algorithmes() & Le Rôle de la 'Signature'", [
            "Ligne 301 : signature = (nom, str(params), str(p), len(historique), df.shape). Rôle crucial pour l'examen : Cette empreinte numérique compare l'état actuel des réglages avec celui du résultat en cache.",
            "Ligne 303 : if st.button('Lancer l'algorithme', type='primary'): déclenche la séparation Train/Test et l'entraînement.",
            "Lignes 311-314 : Stockage du modèle et des prédictions dans st.session_state.resultat.",
            "Ligne 317 : if res is None or res['signature'] != signature: si l'utilisateur change un paramètre sans relancer, l'ancien résultat disparaît pour éviter toute incohérence !"
        ]),
        ("Lignes 335 à 359 : section_validation_croisee()", [
            "Ligne 337 : with st.expander('Validation croisée (k-fold)'): replié par défaut pour alléger l'interface.",
            "Ligne 341 : st.slider() permet de choisir le nombre de plis K (entre 3 et 10).",
            "Ligne 345 : algo.validation_croisee() découpe et évalue les K modèles.",
            "Ligne 351 : Concaténation de la table des plis avec .mean() et .std() pour mesurer la stabilité du modèle."
        ]),
        ("Lignes 360 à 425 : resultats_classification()", [
            "Ligne 362 : algo.mesures_classification() calcule Accuracy, Precision, Recall et F1-score.",
            "Lignes 374-375 : algo.matrice_confusion() et affichage graphique via charts.matrice_confusion().",
            "Lignes 386-395 : Branche k-NN avec affichage de la courbe d'accuracy de k=1 à 30.",
            "Lignes 396-407 : Branche Naive Bayes affichant les probabilités a priori et les paramètres des lois normales.",
            "Lignes 410-424 : Branche Arbres affichant la formule LaTeX de l'impureté (Entropie ou Gini) et le graphe de l'arbre."
        ])
    ]

    for idx, (titre, items) in enumerate(code_sections_3):
        y = 1.6 + idx * 1.75
        add_card(s13, 0.8, y, 11.733, 1.65)
        tb = s13.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.3), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = DEEP_BLUE
        for it in items:
            p_i = tf.add_paragraph()
            p_i.text = f"• {it}"
            p_i.font.size = Pt(10)
            p_i.font.color.rgb = DARK_TEXT
            p_i.space_before = Pt(1)

    # ==========================================================
    # SLIDE 14 : EXPLICATION DU CODE — APP.PY (LIGNES 426 À 580)
    # ==========================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Explication du Code : app.py (Lignes 426 à 580)", "REVUE DU CODE LIGNE PAR LIGNE")

    code_sections_4 = [
        ("Lignes 426 à 470 : resultats_regression()", [
            "Lignes 438-444 : Moindres carrés manuels algo.droite_moindres_carres() comparés avec scikit-learn.",
            "Ligne 441 : Écriture dynamique de l'équation de la droite en LaTeX (st.latex).",
            "Lignes 453-458 : Calcul de l'effet standardisé (coefs * std) pour classer les variables par ordre d'importance réelle.",
            "Lignes 464-469 : Affichage en colonnes du nuage Réel vs Prédit et du graphe d'analyse des résidus."
        ]),
        ("Lignes 471 à 486 : formulaire_prediction()", [
            "Ligne 474 : with st.form('prediction'): regroupe les champs de saisie pour n'envoyer la requête qu'au clic sur le bouton submit.",
            "Ligne 479 : Les valeurs par défaut des champs sont automatiquement pré-remplies avec la moyenne des variables de test.",
            "Ligne 482 : modele.predict(exemple) génère la prédiction instantanée sur le nouvel exemple saisi par l'examinateur."
        ]),
        ("Lignes 490 à 580 : page_comparaison() & Routeur Principal", [
            "Lignes 520-530 : Exécution de tous les modèles dans une boucle homogène (avec ou sans validation croisée).",
            "Lignes 544-550 : Application du style Pandas : highlight_max en vert pour les métriques positives, highlight_min pour les erreurs.",
            "Lignes 569-580 : Routeur final : dictionnaire de fonctions PAGES = {'1. Données': page_donnees, ...}. Si aucun DataFrame n'est chargé, affichage d'un message invitant à charger un fichier."
        ])
    ]

    for idx, (titre, items) in enumerate(code_sections_4):
        y = 1.6 + idx * 1.75
        add_card(s14, 0.8, y, 11.733, 1.65)
        tb = s14.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.3), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = titre
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = AMBER
        for it in items:
            p_i = tf.add_paragraph()
            p_i.text = f"• {it}"
            p_i.font.size = Pt(10)
            p_i.font.color.rgb = DARK_TEXT
            p_i.space_before = Pt(1)

    # ==========================================================
    # SLIDE 15 : QUESTIONS PIÈGES D'EXAMEN & RÉPONSES TYPES
    # ==========================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Questions Pièges Fréquentes à l'Examen Oral & Réponses", "STRATÉGIE POUR LA SOUTENANCE")

    questions = [
        ("Q1 : Pourquoi utiliser st.session_state plutôt que des variables globales en Python ?",
         "R : Dans Streamlit, chaque interaction recharge le script de zéro. Les variables globales sont réinstanciées et perdent leur état. Seul st.session_state est conservé en mémoire pour la session de l'utilisateur."),
        ("Q2 : Pourquoi normaliser avant le k-NN et pas forcément avant un Arbre de Décision ?",
         "R : Le k-NN calcule des distances géométriques (Euclidienne). Une variable avec de grandes valeurs (ex: tension = 120) écraserait une variable avec de petites valeurs (ex: glycémie = 1.2). Les arbres de décision testent des seuils univariés (X > seuil) insensibles aux échelles monotones."),
        ("Q3 : Qu'est-ce que le 'Data Leakage' mentionné dans l'application ?",
         "R : Si on normalise tout le dataset dans l'Atelier AVANT de séparer Train et Test, la moyenne et l'écart-type du Testing Set ont influencé les données de test. En production stricte, le scaler doit être ajusté (fit) uniquement sur le Train Set puis appliqué (transform) sur le Test Set."),
        ("Q4 : Pourquoi utiliser StratifiedKFold au lieu d'un KFold standard en classification ?",
         "R : Si un dataset a 70% de sains et 30% de malades, un K-Fold aléatoire pourrait créer un pli sans aucun malade ! StratifiedKFold force chaque pli à conserver rigoureusement le ratio 70/30 de la population globale."),
        ("Q5 : Comment fonctionne st.rerun() et pourquoi est-il hors du bloc try/except ?",
         "R : st.rerun() lève une exception interne spéciale pour stopper l'exécution courante et relancer la page. Si on la place dans un bloc try/except Exception, Streamlit intercepte sa propre exception et croit à une erreur de script !")
    ]

    for idx, (q, r) in enumerate(questions):
        y = 1.6 + idx * 1.05
        add_card(s15, 0.8, y, 11.733, 0.98)
        
        tb = s15.shapes.add_textbox(Inches(0.95), Inches(y + 0.05), Inches(11.4), Inches(0.9))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_q = tf.paragraphs[0]
        p_q.text = q
        p_q.font.size = Pt(11)
        p_q.font.bold = True
        p_q.font.color.rgb = PRIMARY
        
        p_r = tf.add_paragraph()
        p_r.text = r
        p_r.font.size = Pt(10)
        p_r.font.color.rgb = DARK_TEXT
        p_r.space_before = Pt(2)

    # ==========================================================
    # SLIDE 16 : CONCLUSION & POINTS FORTS DU PROJET
    # ==========================================================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Conclusion & Points Forts du Projet", "BILAN & VALEUR AJOUTÉE")

    points_forts = [
        ("Architecture MVC Propre & Modulaire", "Séparation stricte entre l'interface Streamlit (app, atelier), les calculs mathématiques purs (algorithms), la manipulation de données (preprocessing) et le rendu visuel (charts)."),
        ("Rigueur Scientifique & Transparence", "Calcul explicite des moindres carrés et des formules d'impureté (Gini, Entropie) comparés aux sorties officielles de Scikit-Learn."),
        ("Contrôle Non-Destructif des Données", "Système d'historique avec pile d'annulation (Undo / Redo), garantissant qu'aucune donnée d'origine n'est corrompue."),
        ("Expérience Utilisateur Moderne", "Mode clair / sombre dynamique, graphiques haute résolution avec gestion de la mémoire (plt.close), métriques claires et exportations CSV prêtes à l'emploi.")
    ]

    for idx, (titre, desc) in enumerate(points_forts):
        col = idx % 2
        row = idx // 2
        x = 0.8 + col * 5.95
        y = 1.6 + row * 2.5
        add_card(s16, x, y, 5.75, 2.3)

        tb = s16.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.2), Inches(5.35), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = f"✨ {titre}"
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = PRIMARY

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11.5)
        p_d.font.color.rgb = DARK_TEXT
        p_d.space_before = Pt(8)

    # Sauvegarde de la présentation PowerPoint
    prs.save(output_path)
    print(f"Présentation PPTX générée avec succès : {output_path}")

if __name__ == "__main__":
    out = "Presentation_Projet_Data_Mining.pptx"
    create_presentation(out)
