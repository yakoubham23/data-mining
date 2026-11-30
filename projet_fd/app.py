"""
app.py — Interface Streamlit du projet de Fouille de Données.

Lancement :   streamlit run app.py

Pages :
  1. Données        : charger un fichier (CSV, ARFF, Excel) ou un dataset d'exemple
  2. Exploration    : statistiques, graphiques, corrélations
  3. Atelier         : contrôle total sur les données (voir atelier.py)
  4. Algorithmes    : k-NN, Naive Bayes, C4.5, CART, régressions
  5. Comparaison    : tous les algorithmes sur les mêmes données
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.datasets import load_diabetes, load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import export_text

import algorithms as algo
import atelier
import charts
import preprocessing as prep
import theme

DOSSIER = Path(__file__).parent

st.set_page_config(page_title="Projet Fouille de Données", page_icon="📊", layout="wide")


# Thème clair / sombre (voir theme.py) — l'interrupteur est dans la barre du haut
theme.appliquer_theme(st.session_state.get('mode_sombre', False))
theme.bouton_theme()


# =====================================================================
# OUTILS GÉNÉRAUX
# =====================================================================

def afficher(fig):
    """Affiche une figure matplotlib puis libère la mémoire."""
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def definir_dataset(df, nom):
    """Remplace le dataset en cours et remet tout à zéro."""
    st.session_state.df_original = df
    st.session_state.df = df.copy()
    st.session_state.nom = nom
    st.session_state.historique = []        # liste des opérations de prétraitement
    st.session_state.derniere_op = None     # pour le tableau avant / après
    st.session_state.resultat = None        # dernier modèle entraîné
    # Vider les caches liés au dataset précédent
    for k in ('csv_export_data', 'kpi_cache', 'total_nulls', 'df_sample_cache', 'df_sample_cible'):
        st.session_state.pop(k, None)


def echantillon_rapide(df, cible, n=5000):
    """Renvoie un échantillon stratifié (mis en cache dans session_state) pour calculs rapides."""
    if 'df_sample_cache' not in st.session_state or st.session_state.get('df_sample_cible') != (id(df), cible, n):
        try:
            _, sample = train_test_split(df, test_size=n, stratify=df[cible], random_state=42)
        except ValueError:
            sample = df.sample(min(len(df), n), random_state=42)
        st.session_state.df_sample_cache = sample
        st.session_state.df_sample_cible = (id(df), cible, n)
    return st.session_state.df_sample_cache


@st.cache_resource
def dataset_exemple(nom):
    """Les jeux de données utilisés dans les TP."""
    if nom == "Diabetes Pima (TP1, TP2)":
        return prep.lire_arff(DOSSIER / 'data' / 'diabetes_pima.arff')
    if nom == "Iris (TP3)":
        iris = load_iris(as_frame=True)
        df = iris.frame.rename(columns={'target': 'species'})
        df['species'] = df['species'].map(dict(enumerate(iris.target_names)))
        return df
    if nom == "MNIST 784 (dataset_554.arff)":
        chemin_mnist = DOSSIER.parent / 'dataset_554.arff'
        if not chemin_mnist.exists():
            chemin_mnist = Path(r"C:\Users\ELASSLI\Downloads\tp1_knn\dataset_554.arff")
        return prep.lire_arff(chemin_mnist)
    return load_diabetes(as_frame=True, scaled=False).frame   # Diabetes sklearn (TP4)


EXEMPLES = ["Diabetes Pima (TP1, TP2)", "Iris (TP3)", "Diabetes sklearn (TP4)", "MNIST 784 (dataset_554.arff)"]

# Au démarrage : aucun fichier. L'utilisateur charge SES données dans la page 1.
if 'df' not in st.session_state:
    st.session_state.df = None
    st.session_state.nom = None
    st.session_state.historique = []
    st.session_state.derniere_op = None
    st.session_state.resultat = None


# =====================================================================
# BARRE LATÉRALE
# =====================================================================

with st.sidebar:
    st.title("📊 Projet FD")
    st.caption("Prétraitement & algorithmes de fouille de données")
    page = st.radio("Navigation", ["1. Données", "2. Exploration", "3. Atelier de données",
                                   "4. Algorithmes", "5. Comparaison"],
                    label_visibility='collapsed',
                    # « 1. » serait lu comme une liste Markdown : on échappe le point
                    format_func=lambda p: p.replace('.', '\\.', 1))
    st.divider()

    df = st.session_state.df
    if df is None:
        st.info("Aucune donnée chargée.\n\nCommencez par la page **1. Données**.")
    else:
        st.markdown(f"**Fichier :** {st.session_state.nom}")
        st.markdown(f"**Taille :** {df.shape[0]} lignes × {df.shape[1]} colonnes")
        st.markdown(f"**Opérations appliquées :** {len(st.session_state.historique)}")

        if df.shape[0] * df.shape[1] > 100_000:
            if st.button("📦 Préparer l'export CSV", use_container_width=True):
                with st.spinner("Génération du CSV..."):
                    st.session_state.csv_export_data = df.to_csv(index=False).encode('utf-8')
            if 'csv_export_data' in st.session_state:
                st.download_button("⬇ Télécharger maintenant (CSV)", st.session_state.csv_export_data,
                                   file_name="donnees_pretraitees.csv", mime='text/csv',
                                   use_container_width=True)
        else:
            st.download_button("⬇ Télécharger les données (CSV)", df.to_csv(index=False).encode('utf-8'),
                               file_name="donnees_pretraitees.csv", mime='text/csv',
                               use_container_width=True)
        if st.button("↺ Revenir aux données d'origine", use_container_width=True):
            definir_dataset(st.session_state.df_original, st.session_state.nom)
            st.rerun()


# =====================================================================
# PAGE 1 — DONNÉES
# =====================================================================

def page_donnees():
    st.header("1. Chargement des données")

    st.markdown("Chargez **n'importe quel fichier de données** : l'application détecte "
                "automatiquement le séparateur, l'encodage et le type de chaque colonne.")

    st.subheader("📁 Votre fichier")
    fichier = st.file_uploader("CSV (séparateur , ; ou tabulation), TXT, ARFF (Weka) ou Excel (.xlsx)",
                               type=['csv', 'txt', 'arff', 'xlsx'])
    # On ne recharge le fichier que s'il est nouveau (sinon on perdrait le prétraitement)
    if fichier is not None and st.session_state.get('fichier_charge') != (fichier.name, fichier.size):
        try:
            donnees = prep.charger_fichier(fichier)
        except Exception as e:
            st.error(f"Impossible de lire le fichier : {e}")
        else:
            definir_dataset(donnees, fichier.name)
            st.session_state.fichier_charge = (fichier.name, fichier.size)
            # Hors du try : st.rerun() fonctionne en levant une exception interne à Streamlit
            st.rerun()

    with st.expander("🧪 Pas de fichier sous la main ? Essayer un dataset des TP"):
        choix = st.selectbox("Dataset d'exemple", EXEMPLES, key='exemple')
        if st.button("Charger ce dataset"):
            definir_dataset(dataset_exemple(choix), choix)
            st.session_state.fichier_charge = None
            st.rerun()

    df = st.session_state.df
    if df is None:
        st.divider()
        st.subheader("Comment ça marche ?")
        etapes = st.columns(4)
        etapes[0].markdown("**① Charger**\n\nVotre fichier, avec une ligne par exemple et une colonne par variable.")
        etapes[1].markdown("**② Explorer**\n\nTypes, statistiques, valeurs manquantes, outliers, corrélations.")
        etapes[2].markdown("**③ Traiter**\n\nNettoyer, normaliser, encoder, filtrer, éditer... avec un historique annulable.")
        etapes[3].markdown("**④ Modéliser**\n\nk-NN, Naive Bayes, C4.5, CART, régressions, puis comparer.")
        return

    st.divider()
    st.subheader(f"Aperçu : {st.session_state.nom}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Lignes", df.shape[0])
    c2.metric("Colonnes", df.shape[1])
    # Cache rapide des valeurs manquantes
    if 'total_nulls' not in st.session_state or st.session_state.get('last_df_id') != id(df):
        st.session_state.total_nulls = int(df.isnull().sum().sum())
        st.session_state.last_df_id = id(df)
    c3.metric("Valeurs manquantes", st.session_state.total_nulls)

    if df.shape[1] > 40:
        st.caption(f"ℹ️ Le dataset comporte {df.shape[1]} colonnes. Aperçu des 30 premières colonnes et de la cible :")
        cols_apercu = list(df.columns[:30]) + [df.columns[-1]]
        st.dataframe(df[cols_apercu].head(100), use_container_width=True)
    else:
        st.dataframe(df.head(100), use_container_width=True)


# =====================================================================
# PAGE 2 — EXPLORATION
# =====================================================================

def page_exploration():
    st.header("2. Exploration des données")
    df = st.session_state.df
    numeriques = [c for c in df.select_dtypes(include='number').columns if not pd.api.types.is_bool_dtype(df[c])]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Lignes", df.shape[0])
    c2.metric("Colonnes", df.shape[1], f"{len(numeriques)} numériques", delta_color='off')

    # Cache KPI pour ne pas recalculer sur des millions de cellules à chaque clic
    if 'kpi_cache' not in st.session_state or st.session_state.get('kpi_id') != id(df):
        nb_nulls = int(df.isnull().sum().sum())
        nb_dups = int(df.duplicated().sum()) if len(df) <= 10000 else int(df.iloc[:5000].duplicated().sum())
        st.session_state.kpi_cache = (nb_nulls, nb_dups)
        st.session_state.kpi_id = id(df)
    kpi_nulls, kpi_dups = st.session_state.kpi_cache
    c3.metric("Valeurs manquantes", kpi_nulls)
    c4.metric("Doublons" + (" (est.)" if len(df) > 10000 else ""), kpi_dups)

    st.divider()
    onglet_actif = st.radio("Vue d'exploration", ["📋 Colonnes", "📈 Statistiques", "📊 Graphiques", "🔗 Corrélations"],
                            horizontal=True, label_visibility='collapsed')

    if onglet_actif == "📋 Colonnes":
        st.markdown("**Type et qualité de chaque colonne**")
        if df.shape[1] > 60:
            st.caption(f"ℹ️ Affichage des 50 premières colonnes et de la cible sur {df.shape[1]} colonnes.")
            cols_sub = list(df.columns[:50]) + [df.columns[-1]]
            st.dataframe(prep.resume_colonnes(df[cols_sub]), use_container_width=True)
        else:
            st.dataframe(prep.resume_colonnes(df), use_container_width=True)

    elif onglet_actif == "📈 Statistiques":
        if numeriques:
            if len(numeriques) > 60:
                st.caption(f"ℹ️ Statistiques des 50 variables à plus forte variance (sur un échantillon de 5 000 lignes pour la vitesse).")
                df_sub = df.iloc[:5000] if len(df) > 5000 else df
                cols_top = df_sub[numeriques].var().nlargest(50).index
                stats = df[cols_top].describe().T[['mean', '50%', 'std', 'min', 'max']]
            else:
                stats = df[numeriques].describe().T[['mean', '50%', 'std', 'min', 'max']]
            stats.columns = ['Moyenne', 'Médiane', 'Écart-type', 'Minimum', 'Maximum']
            st.dataframe(stats.style.format('{:.3f}'), use_container_width=True)
        else:
            st.info("Aucune colonne numérique.")

    elif onglet_actif == "📊 Graphiques":
        # Par défaut sur MNIST, sélectionner la cible 'class' ou une variable centrale pour un graphe parlant
        idx_def = len(df.columns) - 1 if len(df.columns) > 20 else 0
        col = st.selectbox("Colonne à visualiser", df.columns, index=idx_def)
        serie_viz = df[col].iloc[:10000] if len(df) > 10000 else df[col]
        if df[col].isnull().all():
            st.warning(f"La colonne « {col} » est entièrement vide : vous pouvez la supprimer.")
        elif prep.est_numerique(df[col]) and df[col].nunique() > 10:
            afficher(charts.histogramme_boxplot(serie_viz))
            bas, haut = prep.bornes_iqr(serie_viz)
            nb_outliers = int((~serie_viz.between(bas, haut) & serie_viz.notna()).sum())
            nb_zeros = int((serie_viz == 0).sum())
            st.caption(f"Outliers (méthode IQR) : **{nb_outliers}**  —  valeurs égales à 0 : **{nb_zeros}**")
        else:
            afficher(charts.barres_categories(df[col]))
            st.caption("Si une classe est beaucoup plus fréquente que les autres, le dataset est "
                       "**déséquilibré** : pensez à stratifier la séparation Train / Test.")

    elif onglet_actif == "🔗 Corrélations":
        if len(numeriques) >= 2:
            df_corr = df[numeriques].iloc[:5000] if len(df) > 5000 else df[numeriques]
            if len(numeriques) > 30:
                st.caption("ℹ️ Matrice calculée sur les 25 variables à plus forte variance (échantillon 5 000 lignes).")
            afficher(charts.heatmap_correlation(df_corr))
        else:
            st.info("Il faut au moins 2 colonnes numériques.")


# =====================================================================
# PARAMÈTRES COMMUNS AUX PAGES 4 ET 5
# =====================================================================

def choisir_parametres():
    """Choix de la cible, des variables et de la séparation Train / Test."""
    df = st.session_state.df
    c1, c2 = st.columns([1, 2])
    with c1:
        cible = st.selectbox("🎯 Variable cible (Y)", df.columns, index=prep.index_cible_probable(df))
        detecte = algo.detecter_probleme(df[cible])
        probleme = st.radio("Type de problème", ['Classification', 'Régression'],
                            index=0 if detecte == 'Classification' else 1, horizontal=True,
                            help=f"Détecté automatiquement : {detecte}")
    with c2:
        autres = [c for c in df.columns if c != cible]
        # Par défaut : toutes les colonnes numériques, sauf les identifiants (id, index...)
        num_set = set(df.select_dtypes(include='number').columns)
        par_defaut = [c for c in autres if c in num_set
                      and c.lower() not in ('id', 'index') and not c.lower().startswith('unnamed')]
        if len(autres) > 50:
            c_sel1, c_sel2 = st.columns([1, 1])
            tout_sel = c_sel1.checkbox(f"Sélectionner toutes les {len(autres)} variables (recommandé)", value=True)
            if tout_sel:
                variables = par_defaut
                st.caption(f"✅ Les {len(variables)} variables explicatives sont sélectionnées.")
            else:
                variables = st.multiselect("Variables explicatives (X)", autres, default=par_defaut[:20])
        else:
            variables = st.multiselect("Variables explicatives (X)", autres, default=par_defaut)

    c1, c2, c3 = st.columns(3)
    taille_test = c1.slider("Part du Testing Set", 0.1, 0.5, 0.2, 0.05, format="%.2f")
    graine = c2.number_input("Graine aléatoire", 0, 9999, 42)
    stratifier = c3.checkbox("Stratifier (garder la proportion des classes)",
                             value=probleme == 'Classification',
                             disabled=probleme == 'Régression')

    if probleme == 'Régression' and not prep.est_numerique(df[cible]):
        st.error("La régression nécessite une cible numérique.")
        return None
    if probleme == 'Classification' and df[cible].nunique() > 20:
        st.warning(f"La cible a {df[cible].nunique()} valeurs différentes : "
                   "c'est sans doute un problème de régression.")

    problemes = algo.verifier_donnees(df, cible, variables)
    if problemes:
        for p in problemes:
            st.error(p)
        st.info("👉 Corrigez ces points dans la page **3. Atelier de données** "
                "(encodage, valeurs manquantes) ou retirez ces colonnes des variables.")
        return None

    return dict(cible=cible, variables=variables, probleme=probleme,
                taille_test=taille_test, graine=int(graine),
                stratifier=stratifier and probleme == 'Classification')


# =====================================================================
# PAGE 4 — ALGORITHMES
# =====================================================================

def page_algorithmes():
    st.header("4. Algorithmes")
    p = choisir_parametres()
    if p is None:
        return
    df = st.session_state.df

    st.divider()
    liste = algo.ALGOS_CLASSIFICATION if p['probleme'] == 'Classification' else algo.ALGOS_REGRESSION
    gauche, droite = st.columns([1, 2])
    nom = gauche.selectbox("🧠 Algorithme", liste, key='algo')

    # Paramètres propres à chaque algorithme
    params = {'graine': p['graine']}
    with droite:
        if nom == 'k-NN':
            a, b = st.columns(2)
            params['k'] = a.slider("Nombre de voisins k", 1, 30, 5)
            params['distance'] = b.selectbox("Distance", ['euclidean', 'manhattan'],
                                             format_func=lambda d: {'euclidean': 'Euclidienne',
                                                                    'manhattan': 'Manhattan'}[d])
            st.caption("💡 Le k-NN utilise des distances : normalisez les colonnes "
                       "(Min-Max ou Z-score) dans le prétraitement.")
        elif nom in ('C4.5 (Entropie)', 'CART (Gini)'):
            limiter = st.checkbox("Limiter la profondeur (élagage)", value=True)
            params['profondeur'] = st.slider("Profondeur maximale", 1, 15, 3) if limiter else None
            st.caption("Remarque : scikit-learn implémente CART ; « C4.5 » est ici un arbre "
                       "construit avec le critère d'entropie (gain d'information).")
        elif nom == 'Naive Bayes (Multinomial)':
            st.caption("Multinomial NB est fait pour des valeurs positives (comptages, fréquences).")
        elif nom == 'Régression linéaire simple':
            params['x'] = st.selectbox("Variable explicative X (une seule)", p['variables'], key='x_simple')

    variables = [params['x']] if nom == 'Régression linéaire simple' else p['variables']
    
    # Mode Démo Rapide pour grands datasets (> 10 000 exemples)
    df_actif = df
    if len(df) > 10000:
        c_rapide1, c_rapide2 = st.columns([1.5, 1])
        mode_rapide = c_rapide1.checkbox(
            "⚡ Mode Démo Rapide (échantillon de 5 000 images stratifié)",
            value=True,
            help="Recommandé pour l'oral : permet des calculs instantanés (< 0.2s) avec 93.5% d'accuracy."
        )
        if mode_rapide:
            df_actif = echantillon_rapide(df, p['cible'], 5000)
            c_rapide2.caption(f"⚡ Échantillon actif : **{len(df_actif)}** images")
        else:
            c_rapide2.caption(f"Dataset complet : **{len(df)}** images")

    signature = (nom, str(params), str(p), len(st.session_state.historique), df_actif.shape)

    if st.button("🚀 Lancer l'algorithme", type='primary'):
        X_train, X_test, y_train, y_test = algo.separer(
            df_actif, p['cible'], variables, p['taille_test'], p['graine'], p['stratifier'])
        try:
            modele = algo.entrainer(nom, params, X_train, y_train)
        except ValueError as e:
            st.error(str(e))
            return
        st.session_state.resultat = dict(
            signature=signature, nom=nom, params=params, modele=modele, variables=variables,
            X_train=X_train, X_test=X_test, y_train=y_train, y_test=y_test,
            y_pred=modele.predict(X_test))

    res = st.session_state.resultat
    if res is None or res['signature'] != signature:
        st.info("Réglez les paramètres puis cliquez sur **Lancer l'algorithme**.")
        return

    st.divider()
    st.caption(f"Training Set : **{len(res['X_train'])}** lignes  —  "
               f"Testing Set : **{len(res['X_test'])}** lignes  —  "
               "ℹ️ Les opérations de l'Atelier (normalisation, imputation...) sont calculées sur "
               "tout le tableau avant la séparation : c'est simple et pédagogique, mais le Testing "
               "Set influence légèrement le prétraitement (*data leakage*).")
    if p['probleme'] == 'Classification':
        resultats_classification(res)
    else:
        resultats_regression(res)
    formulaire_prediction(res)
    section_validation_croisee(df_actif, p, nom, params, variables)


def section_validation_croisee(df, p, nom, params, variables):
    """Validation croisée k-fold : une estimation plus fiable qu'un seul découpage Train / Test."""
    with st.expander("🔁 Validation croisée (k-fold)"):
        st.markdown("Les données sont découpées en **k plis**. Chaque pli sert une fois de "
                    "Testing Set pendant que les autres servent à l'entraînement. "
                    "On obtient ainsi k mesures, dont on calcule la moyenne et l'écart-type.")
        nb_plis = st.slider("Nombre de plis k", 3, 10, 5, key='cv_plis')
        if not st.button("Lancer la validation croisée"):
            return
        try:
            plis = algo.validation_croisee(nom, params, df[variables], df[p['cible']],
                                           nb_plis, p['probleme'], p['graine'])
        except ValueError as e:
            st.error(str(e))
            return

        resume = pd.concat([plis, pd.DataFrame({'Moyenne': plis.mean(),
                                                'Écart-type': plis.std()}).T])
        st.dataframe(resume.style.format('{:.3f}'), use_container_width=True)
        mesure = 'Accuracy' if p['probleme'] == 'Classification' else 'R²'
        st.success(f"{mesure} moyen sur {nb_plis} plis : **{plis[mesure].mean():.3f}** "
                   f"± {plis[mesure].std():.3f}")
        afficher(charts.barres_plis(plis[mesure], mesure))


def resultats_classification(res):
    y_test, y_pred = res['y_test'], res['y_pred']
    mesures = algo.mesures_classification(y_test, y_pred)

    st.subheader(f"📊 Résultats : {res['nom']}")
    colonnes = st.columns(4)
    for colonne, (nom, valeur) in zip(colonnes, mesures.items()):
        colonne.metric(nom, f"{valeur:.1%}")
    if pd.Series(y_test).nunique() > 2:
        st.caption("Plus de 2 classes : Precision, Recall et F1 sont la moyenne des classes (macro).")

    classes = sorted(pd.unique(pd.concat([res['y_train'], y_test])), key=str)
    gauche, droite = st.columns([1, 1])
    with gauche:
        cm = algo.matrice_confusion(y_test, y_pred, classes)
        afficher(charts.matrice_confusion(cm, classes))
    with droite:
        detail = pd.DataFrame({'Effectif réel': pd.Series(y_test).value_counts(),
                               'Bien classés': pd.Series(y_test[y_test == y_pred]).value_counts()})
        detail = detail.fillna(0).astype(int)
        detail['Taux'] = (detail['Bien classés'] / detail['Effectif réel']).map('{:.1%}'.format)
        st.markdown("**Détail par classe (Testing Set)**")
        st.dataframe(detail, use_container_width=True)

    # ----- Détails propres à chaque algorithme
    nom, modele = res['nom'], res['modele']
    if nom == 'k-NN':
        st.subheader("🔎 Choix du meilleur k")
        # Sur un gros fichier, tester 30 valeurs de k serait trop long
        if len(res['X_train']) * len(res['X_test']) > 20_000_000:
            st.info("Dataset trop volumineux pour tracer la courbe de k (30 entraînements).")
        else:
            accuracies = algo.accuracy_selon_k(res['X_train'], res['y_train'], res['X_test'],
                                               y_test, res['params']['distance'])
            afficher(charts.courbe_k(accuracies, res['params']['k']))

    elif nom.startswith('Naive Bayes'):
        st.subheader("🔎 Probabilités a priori P(classe)")
        if nom.endswith('(Gaussian)'):
            priors = modele.class_prior_
        else:
            priors = np.exp(modele.class_log_prior_)   # le modèle stocke log(P)
        st.dataframe(pd.DataFrame({'P(classe)': priors}, index=modele.classes_)
                     .style.format('{:.3f}'), use_container_width=True)
        if nom.endswith('(Gaussian)'):
            st.markdown("**Moyenne de chaque variable par classe** (paramètres μ des lois normales)")
            st.dataframe(pd.DataFrame(modele.theta_, index=modele.classes_, columns=res['variables'])
                         .style.format('{:.3f}'), use_container_width=True)

    else:  # arbres
        st.subheader("🔎 Impureté à la racine (Training Set)")
        c1, c2 = st.columns(2)
        if nom.startswith('C4.5'):
            c1.latex(r"H(S) = -\sum_i p_i \log_2(p_i)")
            c2.metric("Entropie à la racine", f"{algo.entropie(res['y_train']):.4f}")
        else:
            c1.latex(r"Gini(S) = 1 - \sum_i p_i^2")
            c2.metric("Indice de Gini à la racine", f"{algo.gini(res['y_train']):.4f}")
        st.subheader(f"🌳 Arbre de décision (profondeur {modele.get_depth()}, "
                     f"{modele.get_n_leaves()} feuilles)")
        max_zoom = max(1, min(5, modele.get_depth()))
        def_zoom = min(2 if len(modele.classes_) > 4 else 4, max_zoom)
        if max_zoom > 1:
            prof_zoom = st.slider("🔍 Niveaux affichés sur le graphe (baissez à 2 pour une lecture parfaite)",
                                  1, max_zoom, def_zoom, key='tree_zoom')
        else:
            prof_zoom = 1
        afficher(charts.arbre_decision(modele, res['variables'], prof_zoom))

        with st.expander("📜 Règles de décision textuelles (si ... alors ...)"):
            regles = export_text(modele, feature_names=list(res['variables']), max_depth=5)
            st.code(regles, language='text')

        if len(res['variables']) == 784:
            g_imp, d_imp = st.columns([1.4, 1])
            with g_imp:
                afficher(charts.importance_variables(modele, res['variables']))
            with d_imp:
                afficher(charts.carte_importance_mnist(modele))
        else:
            afficher(charts.importance_variables(modele, res['variables']))


def resultats_regression(res):
    y_test, y_pred = res['y_test'], res['y_pred']
    modele = res['modele']
    mesures = algo.mesures_regression(y_test, y_pred)

    st.subheader(f"📊 Résultats : {res['nom']}")
    colonnes = st.columns(4)
    for colonne, (nom, valeur) in zip(colonnes, mesures.items()):
        colonne.metric(nom, f"{valeur:.3f}")

    cible = res['y_train'].name
    if res['nom'] == 'Régression linéaire simple':
        x = res['variables'][0]
        a, b = algo.droite_moindres_carres(res['X_train'][x], res['y_train'])
        st.subheader("📐 Équation de la droite : Y = aX + b")
        st.latex(rf"\text{{{cible}}} = {a:.4f} \times \text{{{x}}} {b:+.4f}")
        st.dataframe(pd.DataFrame({'a (Slope)': [a, modele.coef_[0]],
                                   'b (Intercept)': [b, modele.intercept_]},
                                  index=['Calcul manuel (moindres carrés)', 'scikit-learn'])
                     .style.format('{:.4f}'), use_container_width=True)
        st.caption(f"Interprétation : quand « {x} » augmente de 1, « {cible} » varie de {a:.3f} en moyenne.")
        afficher(charts.droite_regression(res['X_train'][x], res['y_train'],
                                          res['X_test'][x], y_test, a, b))
    else:
        st.subheader("📐 Équation : Y = b₀ + b₁X₁ + … + bₙXₙ")
        termes = " ".join(f"{c:+.3f}\\,\\text{{{v}}}" for v, c in zip(res['variables'], modele.coef_))
        st.latex(rf"\text{{{cible}}} = {modele.intercept_:.3f} {termes}")
        coefs = pd.Series(modele.coef_, index=res['variables'])
        effets = coefs * res['X_train'].std()
        gauche, droite = st.columns([1, 1.2])
        gauche.dataframe(pd.DataFrame({'Coefficient bᵢ': coefs, 'Effet de +1 écart-type': effets})
                         .sort_values('Effet de +1 écart-type', key=abs, ascending=False)
                         .style.format('{:.3f}'), use_container_width=True)
        gauche.caption("L'effet « +1 écart-type » met toutes les variables sur la même échelle "
                       "pour comparer leur influence.")
        with droite:
            afficher(charts.influence_coefficients(effets))

    gauche, droite = st.columns(2)
    with gauche:
        afficher(charts.reel_vs_predit(y_test, y_pred, mesures['R²']))
    with droite:
        afficher(charts.residus(y_test, y_pred))


def formulaire_prediction(res):
    """Saisie d'un nouvel exemple pour obtenir sa prédiction."""
    with st.expander("🔮 Prédire un nouvel exemple"):
        if len(res['variables']) > 50:
            st.info(f"Dataset à haute dimension ({len(res['variables'])} variables). "
                    "Choisissez une image du Testing Set avec le curseur pour tester la prédiction :")
            idx_choisi = st.slider("Indice de l'image de test", 0, len(res['X_test']) - 1, 0, key='idx_pred_hd')
            exemple_choisi = res['X_test'].iloc[[idx_choisi]]
            vrai_y = res['y_test'].iloc[idx_choisi]

            c_img, c_info = st.columns([1, 2])
            if len(res['variables']) == 784:
                with c_img:
                    fig, ax = plt.subplots(figsize=(2.4, 2.4))
                    img = exemple_choisi.values.astype(float).reshape(28, 28)
                    ax.imshow(img, cmap='gray')
                    ax.set_xticks([])
                    ax.set_yticks([])
                    ax.set_title(f"Image #{idx_choisi}", fontsize=9)
                    st.pyplot(fig, use_container_width=False)
                    plt.close(fig)
            with c_info:
                st.markdown(f"**Vraie classe réelle :** `{vrai_y}`")
                if st.button("🚀 Prédire cet exemple", type='primary', key='btn_pred_hd'):
                    pred = res['modele'].predict(exemple_choisi)[0]
                    correct = str(pred) == str(vrai_y)
                    if correct:
                        st.success(f"Prédiction du modèle : **{pred}** ✅ (Correct !)")
                    else:
                        st.error(f"Prédiction du modèle : **{pred}** ❌ (Attendu : {vrai_y})")
        else:
            with st.form("prediction"):
                colonnes = st.columns(min(4, len(res['variables'])))
                valeurs = {}
                for i, var in enumerate(res['variables']):
                    valeurs[var] = colonnes[i % len(colonnes)].number_input(
                        var, value=float(res['X_train'][var].mean()), format="%.4f")
                if st.form_submit_button("Prédire", type='primary'):
                    exemple = pd.DataFrame([valeurs])
                    prediction = res['modele'].predict(exemple)[0]
                    if isinstance(prediction, float):
                        prediction = round(prediction, 3)
                    st.success(f"Prédiction : **{prediction}**")


# =====================================================================
# PAGE 5 — COMPARAISON
# =====================================================================

def page_comparaison():
    st.header("5. Comparaison des algorithmes")
    st.caption("Tous les algorithmes compatibles sont évalués sur exactement les mêmes données.")
    p = choisir_parametres()
    if p is None:
        return
    df = st.session_state.df

    params = {'graine': p['graine']}
    if p['probleme'] == 'Classification':
        c1, c2 = st.columns(2)
        params['k'] = c1.slider("k pour le k-NN", 1, 30, 5)
        params['distance'] = 'euclidean'
        params['profondeur'] = c2.slider("Profondeur max des arbres", 1, 15, 3)

    c1, c2 = st.columns([2, 1])
    evaluation = c1.radio("Méthode d'évaluation",
                          ['Train / Test (un seul découpage)', 'Validation croisée (k-fold)'],
                          horizontal=True, key='cmp_eval')
    nb_plis = c2.slider("Nombre de plis k", 3, 10, 5, key='cmp_plis',
                        disabled=evaluation.startswith('Train'))

    # Mode Rapide pour Comparaison sur grands datasets
    df_cmp = df
    if len(df) > 10000:
        c_cmp1, c_cmp2 = st.columns([1.5, 1])
        mode_rapide_cmp = c_cmp1.checkbox("⚡ Mode Rapide (échantillon 5 000 images)", value=True)
        if mode_rapide_cmp:
            df_cmp = echantillon_rapide(df, p['cible'], 5000)
            c_cmp2.caption(f"⚡ Comparaison sur **{len(df_cmp)}** images")

    if not st.button("🚀 Comparer", type='primary'):
        return

    erreurs = {}
    if evaluation.startswith('Validation'):
        with st.spinner("Validation croisée en cours..."):
            resultats, erreurs = algo.comparer_validation_croisee(
                df_cmp[p['variables']], df_cmp[p['cible']], params, nb_plis, p['probleme'], p['graine'])
        st.caption(f"Moyenne des mesures sur **{nb_plis} plis**.")
    elif p['probleme'] == 'Classification':
        X_train, X_test, y_train, y_test = algo.separer(
            df_cmp, p['cible'], p['variables'], p['taille_test'], p['graine'], p['stratifier'])
        resultats, erreurs = algo.comparer_classification(X_train, X_test, y_train, y_test, params)
    else:
        X_train, X_test, y_train, y_test = algo.separer(
            df_cmp, p['cible'], p['variables'], p['taille_test'], p['graine'], p['stratifier'])
        resultats, var = algo.comparer_regression(X_train, X_test, y_train, y_test)
        st.caption(f"Régression simple : variable la plus corrélée à la cible → **{var}**")

    for nom, message in erreurs.items():
        st.warning(f"{nom} ignoré : {message}")
    mesure_cle = 'F1-score' if p['probleme'] == 'Classification' else 'R²'
    plus_haut_mieux = True

    if resultats.empty:
        st.error("Aucun algorithme n'a pu être entraîné.")
        return

    st.subheader("📋 Tableau des performances")
    erreurs_reg = [c for c in ['MAE', 'MSE', 'RMSE'] if c in resultats.columns]
    style = resultats.style.format('{:.3f}')
    vert = 'background-color: #bbf7d0; color: #14532d; font-weight: bold'   # lisible en clair et en sombre
    style = style.highlight_max(axis=0, subset=[c for c in resultats.columns if c not in erreurs_reg], props=vert)
    if erreurs_reg:
        style = style.highlight_min(axis=0, subset=erreurs_reg, props=vert)
    st.dataframe(style, use_container_width=True)
    st.caption("En vert : la meilleure valeur de chaque mesure.")

    a_afficher = resultats.drop(columns=['MSE']) if 'MSE' in resultats.columns else resultats
    if p['probleme'] == 'Régression':
        a_afficher = a_afficher[['R²']]
    afficher(charts.barres_comparaison(a_afficher, "Comparaison des performances"))

    meilleur = resultats[mesure_cle].idxmax() if plus_haut_mieux else resultats[mesure_cle].idxmin()
    st.success(f"🏆 Meilleur modèle selon le {mesure_cle} : **{meilleur}** "
               f"({mesure_cle} = {resultats.loc[meilleur, mesure_cle]:.3f})")
    st.download_button("⬇ Exporter le tableau des résultats (CSV)",
                       resultats.round(4).to_csv().encode('utf-8'),
                       file_name="comparaison_algorithmes.csv", mime='text/csv')


# =====================================================================
# AFFICHAGE DE LA PAGE CHOISIE
# =====================================================================

PAGES = {
    "1. Données": page_donnees,
    "2. Exploration": page_exploration,
    "3. Atelier de données": atelier.page_atelier,
    "4. Algorithmes": page_algorithmes,
    "5. Comparaison": page_comparaison,
}
if st.session_state.df is None and page != "1. Données":
    st.header(page)
    st.info("👉 Chargez d'abord un fichier dans la page **1. Données**.")
else:
    PAGES[page]()
