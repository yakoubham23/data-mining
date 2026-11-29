"""
theme.py — Mode clair / sombre de l'application.

Le mode clair vient de .streamlit/config.toml.
Le mode sombre est appliqué par une feuille de style CSS ajoutée à la page :
c'est la méthode la plus fiable, car Streamlit ne permet pas de changer
de thème pendant la session.
"""
import streamlit as st

import charts

# Styles présents dans les deux modes
CSS_COMMUN = """
.block-container { padding-top: 3.5rem; }
[data-testid="stMetric"] {
    background: var(--carte); border: 1px solid var(--bordure);
    border-radius: 10px; padding: 12px 16px;
}
:root { --carte: #f8fafc; --bordure: #e2e8f0; }

/* Le bouton du thème est placé dans la barre du haut, à gauche de « Deploy » */
.element-container:has(#bouton-theme) { display: none; }
.element-container:has(#bouton-theme) + .element-container {
    position: fixed !important; top: 0.75rem; left: calc(100vw - 320px);
    width: auto !important; z-index: 1000001;
}
"""

# Couleurs du mode sombre
FOND, FOND_2, FOND_3 = '#0f172a', '#1e293b', '#334155'
TEXTE, TEXTE_2, BLEU = '#e2e8f0', '#94a3b8', '#60a5fa'

CSS_SOMBRE = f"""
:root {{ --carte: {FOND_2}; --bordure: {FOND_3}; color-scheme: dark; }}

/* Fonds principaux */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{ background: {FOND} !important; }}
[data-testid="stSidebar"] > div:first-child {{ background: {FOND_2} !important; }}

/* Textes */
.stApp, .stApp p, .stApp span, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp h5, .stApp h6, .stApp td, .stApp th, .stApp summary,
[data-testid="stMetricValue"], [data-testid="stMetricLabel"] p {{ color: {TEXTE} !important; }}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * ,
[data-testid="stWidgetLabel"] small {{ color: {TEXTE_2} !important; }}
.stApp a {{ color: {BLEU} !important; }}
.stApp code {{ background: {FOND_3} !important; color: #fbbf24 !important; }}
.stApp hr {{ border-color: {FOND_3} !important; }}

/* Champs de saisie et listes déroulantes */
[data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"],
[data-baseweb="textarea"], .stApp input, .stApp textarea {{
    background: {FOND_2} !important; color: {TEXTE} !important; border-color: {FOND_3} !important;
}}
[data-baseweb="tag"] {{ background: {FOND_3} !important; }}
[data-baseweb="popover"] ul, [data-baseweb="popover"] li, [data-baseweb="menu"] {{
    background: {FOND_2} !important; color: {TEXTE} !important;
}}
[data-baseweb="popover"] li:hover {{ background: {FOND_3} !important; }}
.stApp svg {{ fill: currentColor; }}

/* Boutons secondaires */
.stButton > button[kind="secondary"], .stDownloadButton > button, .stFormSubmitButton > button[kind="secondary"] {{
    background: {FOND_2} !important; color: {TEXTE} !important; border-color: {FOND_3} !important;
}}
.stButton > button[kind="secondary"]:hover, .stDownloadButton > button:hover {{
    border-color: {BLEU} !important; color: {BLEU} !important;
}}

/* Boutons « Browse files » et boutons – / + des champs numériques */
[data-testid="baseButton-secondary"], [data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"], [data-testid="stNumberInput"] button {{
    background: {FOND_3} !important; color: {TEXTE} !important; border-color: {FOND_3} !important;
}}
[data-testid="stFileUploaderDropzoneInstructions"] small {{ color: {TEXTE_2} !important; }}

/* Zone d'envoi de fichier, onglets, encadrés, formulaires */
[data-testid="stFileUploaderDropzone"], [data-testid="stFileUploader"] section {{ background: {FOND_2} !important; }}
.stApp small {{ color: {TEXTE_2} !important; }}
[data-baseweb="tab-list"] button p {{ color: {TEXTE_2} !important; }}
[data-baseweb="tab-list"] button[aria-selected="true"] p {{ color: {BLEU} !important; }}
[data-baseweb="tab-border"] {{ background: {FOND_3} !important; }}
[data-testid="stExpander"] details, [data-testid="stForm"] {{ border-color: {FOND_3} !important; background: {FOND} !important; }}
[data-testid="stExpander"] summary:hover {{ background: {FOND_2} !important; }}

/* Tableaux : dessinés sur un canvas, on inverse leurs couleurs */
[data-testid="stDataFrame"], [data-testid="stTable"] {{ filter: invert(0.9) hue-rotate(180deg); }}

/* Barre du haut (Deploy, menu) */
[data-testid="stToolbar"] button, [data-testid="stToolbar"] span {{ color: {TEXTE} !important; }}
"""


def appliquer_theme(sombre):
    """Applique le mode clair ou sombre aux pages et aux graphiques."""
    charts.definir_theme(sombre)
    css = CSS_COMMUN + (CSS_SOMBRE if sombre else "")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def bouton_theme():
    """Interrupteur affiché dans la barre du haut (placé par le CSS)."""
    st.markdown('<div id="bouton-theme"></div>', unsafe_allow_html=True)
    st.toggle("🌙 Mode sombre", key='mode_sombre')
