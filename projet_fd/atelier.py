"""
atelier.py — Page « Atelier de données » : contrôle total sur le fichier.

Onglets :
  🧹 Colonnes        : nettoyage, normalisation, encodage... (une ou plusieurs colonnes)
  🔢 Lignes          : filtrer, trier, doublons, échantillon
  ✏️ Édition directe : modifier les cellules, ajouter / supprimer des lignes à la main
  ➕ Nouvelle colonne : colonne calculée avec une formule
  ⚖️ Équilibrage & réduction : classes, sélection de variables, ACP
  📜 Historique      : annuler, revenir à une étape, exporter le journal
"""
import re

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import charts
import preprocessing as prep


# =====================================================================
# OUTILS
# =====================================================================

def afficher(fig):
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def enregistrer(nouveau, texte, col=None):
    """Enregistre la nouvelle version du tableau dans l'historique, puis recharge la page."""
    avant = st.session_state.df
    st.session_state.historique.append({'texte': texte, 'df': avant})
    st.session_state.derniere_op = {
        'texte': texte, 'col': col,
        'avant': prep.statistiques_colonne(avant[col]) if col in avant.columns else None,
        'apres': prep.statistiques_colonne(nouveau[col]) if col in nouveau.columns else None,
    }
    st.session_state.df = nouveau
    st.session_state.resultat = None
    st.rerun()


def executer(fonction, prefixe, col=None):
    """Lance une opération ; affiche l'erreur proprement si elle échoue."""
    try:
        nouveau, message = fonction()
    except Exception as e:
        st.error(f"Erreur : {e}")
        return
    enregistrer(nouveau, f"{prefixe} — {message}", col)


def colonnes_numeriques(df):
    return [c for c in df.columns if prep.est_numerique(df[c])]


def apercu_colonne(serie):
    """Métriques + graphique d'une colonne."""
    c1, c2, c3 = st.columns(3)
    c1.metric("Type", "Nombre" if prep.est_numerique(serie) else "Texte")
    c2.metric("Manquantes", int(serie.isnull().sum()))
    c3.metric("Valeurs uniques", int(serie.nunique()))
    if serie.isnull().all():
        st.warning("Cette colonne est entièrement vide : vous pouvez la supprimer.")
    elif prep.est_numerique(serie) and serie.nunique() > 10:
        afficher(charts.histogramme_boxplot(serie))
    else:
        afficher(charts.barres_categories(serie))


# =====================================================================
# ONGLET 1 — OPÉRATIONS SUR LES COLONNES
# =====================================================================

OPERATIONS = {
    "Valeurs manquantes": ["Remplacer par la moyenne", "Remplacer par la médiane",
                           "Remplacer par le mode", "Remplacer par la valeur du groupe",
                           "Remplacer par une valeur choisie", "Supprimer les lignes vides",
                           "Transformer les 0 en manquantes"],
    "Bruit & outliers": ["Supprimer les outliers (IQR)", "Plafonner les outliers (IQR)",
                         "Lissage par intervalles (binning)", "Transformation log(1 + x)"],
    "Normalisation": ["Min-Max [0 ; 1]", "Z-score (standardisation)",
                      "Mise à l'échelle décimale"],
    "Encodage": ["Label Encoding", "One-Hot Encoding"],
    "Discrétisation": ["Intervalles de même largeur", "Intervalles de même effectif"],
    "Valeurs": ["Remplacer une valeur par une autre", "Regrouper des catégories", "Arrondir"],
    "Colonne": ["Renommer", "Dupliquer", "Supprimer", "Convertir en numérique",
                "Convertir en catégoriel"],
}

# Opérations qui demandent une colonne numérique
SEULEMENT_NUMERIQUE = {
    "Remplacer par la moyenne", "Remplacer par la médiane", "Transformer les 0 en manquantes",
    "Supprimer les outliers (IQR)", "Plafonner les outliers (IQR)",
    "Lissage par intervalles (binning)", "Transformation log(1 + x)",
    "Min-Max [0 ; 1]", "Z-score (standardisation)", "Mise à l'échelle décimale",
    "Intervalles de même largeur", "Intervalles de même effectif", "Arrondir",
}
# Opérations qui ne s'appliquent qu'à une seule colonne à la fois
UNE_SEULE_COLONNE = {"Renommer", "Regrouper des catégories"}
# Opérations sur les valeurs manquantes qu'on peut appliquer à quelques lignes seulement
PORTEE_CHOISIE = {"Remplacer par la moyenne", "Remplacer par la médiane", "Remplacer par le mode",
                  "Remplacer par la valeur du groupe", "Remplacer par une valeur choisie",
                  "Supprimer les lignes vides"}
CASE = "✔ Traiter"


def operation_colonne(df, col, operation, options):
    """Appelle la bonne fonction de preprocessing.py pour UNE colonne."""
    o = options
    lignes = o.get('lignes')   # None = toutes les valeurs manquantes
    correspondance = {
        "Remplacer par la moyenne": lambda: prep.remplacer_manquantes(df, col, 'Moyenne', lignes=lignes),
        "Remplacer par la médiane": lambda: prep.remplacer_manquantes(df, col, 'Médiane', lignes=lignes),
        "Remplacer par le mode": lambda: prep.remplacer_manquantes(df, col, 'Mode', lignes=lignes),
        "Remplacer par la valeur du groupe":
            lambda: prep.remplacer_par_groupe(df, col, o.get('groupe'), o.get('methode'), lignes=lignes),
        "Remplacer par une valeur choisie":
            lambda: prep.remplacer_manquantes(df, col, 'Valeur',
                                              prep.convertir_saisie(o.get('valeur'), df[col]),
                                              lignes=lignes),
        "Supprimer les lignes vides": lambda: prep.supprimer_lignes_manquantes(df, col, lignes=lignes),
        "Transformer les 0 en manquantes": lambda: prep.zeros_en_manquantes(df, col),
        "Supprimer les outliers (IQR)": lambda: prep.supprimer_outliers(df, col),
        "Plafonner les outliers (IQR)": lambda: prep.plafonner_outliers(df, col),
        "Lissage par intervalles (binning)":
            lambda: prep.lisser_intervalles(df, col, o.get('nb'), o.get('methode')),
        "Transformation log(1 + x)": lambda: prep.transformer_log(df, col),
        "Min-Max [0 ; 1]": lambda: prep.normaliser_minmax(df, col),
        "Z-score (standardisation)": lambda: prep.standardiser_zscore(df, col),
        "Mise à l'échelle décimale": lambda: prep.normaliser_decimale(df, col),
        "Label Encoding": lambda: prep.encoder_label(df, col),
        "One-Hot Encoding": lambda: prep.encoder_onehot(df, col),
        "Intervalles de même largeur":
            lambda: prep.discretiser(df, col, o.get('nb'), 'Même largeur'),
        "Intervalles de même effectif":
            lambda: prep.discretiser(df, col, o.get('nb'), 'Même effectif'),
        "Remplacer une valeur par une autre":
            lambda: prep.remplacer_valeur(df, col, o.get('ancienne'), o.get('nouvelle')),
        "Regrouper des catégories":
            lambda: prep.regrouper_categories(df, col, o.get('categories'), o.get('nom')),
        "Arrondir": lambda: prep.arrondir(df, col, o.get('decimales')),
        "Renommer": lambda: prep.renommer_colonne(df, col, o.get('nom')),
        "Dupliquer": lambda: prep.dupliquer_colonne(df, col),
        "Supprimer": lambda: prep.supprimer_colonne(df, col),
        "Convertir en numérique": lambda: prep.changer_type(df, col, 'Numérique'),
        "Convertir en catégoriel": lambda: prep.changer_type(df, col, 'Catégoriel'),
    }
    return correspondance[operation]()


def options_operation(df, col, operation):
    """Affiche les réglages propres à l'opération choisie."""
    options = {}
    if operation == "Remplacer par une valeur choisie":
        options['valeur'] = st.text_input("Valeur de remplacement", "0", key='opt_valeur')
    elif operation == "Remplacer par la valeur du groupe":
        # Colonnes qui peuvent servir de groupe : peu de valeurs différentes (classe, sexe, ville...)
        df_check = df.iloc[:1000] if len(df) > 1000 else df
        groupes = [c for c in df.columns[:50] + ([df.columns[-1]] if len(df.columns) > 50 else [])
                   if c != col and 1 < df_check[c].nunique() <= 20]
        if not groupes:
            st.warning("Aucune colonne ne peut servir de groupe (il faut 2 à 20 valeurs différentes).")
            return options
        options['groupe'] = st.selectbox("Groupe (ex. la classe)", groupes, key='opt_groupe_col',
                                         index=groupes.index(df.columns[prep.index_cible_probable(df)])
                                         if df.columns[prep.index_cible_probable(df)] in groupes else 0)
        options['methode'] = st.radio("Valeur du groupe", ['Médiane', 'Moyenne', 'Mode'],
                                      horizontal=True, key='opt_groupe_methode')
        st.caption(f"Chaque valeur manquante reçoit la valeur de **son** groupe : par exemple, la "
                   f"médiane des lignes ayant le même « {options['groupe']} ».")
    elif operation in ("Intervalles de même largeur", "Intervalles de même effectif"):
        options['nb'] = st.slider("Nombre d'intervalles", 2, 10, 4, key='opt_nb')
    elif operation == "Lissage par intervalles (binning)":
        options['nb'] = st.slider("Nombre d'intervalles", 2, 20, 5, key='opt_nb_lissage')
        options['methode'] = st.radio("Remplacer chaque valeur par",
                                      ['Moyenne', 'Médiane', 'Bornes'], horizontal=True, key='opt_methode',
                                      help="Moyenne / médiane de l'intervalle, ou la borne "
                                           "(min ou max) la plus proche.")
    elif operation == "Remplacer une valeur par une autre":
        a, b = st.columns(2)
        options['ancienne'] = a.text_input("Valeur à remplacer", "", key='opt_ancienne')
        options['nouvelle'] = b.text_input("Nouvelle valeur (vide = manquante)", "", key='opt_nouvelle')
    elif operation == "Regrouper des catégories":
        options['categories'] = st.multiselect("Catégories à regrouper",
                                               sorted(df[col].dropna().unique(), key=str), key='opt_categories')
        options['nom'] = st.text_input("Nom du nouveau groupe", "Autre", key='opt_groupe')
    elif operation == "Arrondir":
        options['decimales'] = st.slider("Nombre de décimales", 0, 6, 2, key='opt_decimales')
    elif operation == "Renommer":
        options['nom'] = st.text_input("Nouveau nom", col, key='opt_renommer')
    return options


def onglet_colonnes(df):
    gauche, droite = st.columns([1, 1.25], gap='large')

    with gauche:
        cols = st.multiselect("① Colonne(s) à traiter", list(df.columns),
                              default=[df.columns[0]], key='op_cols',
                              help="Vous pouvez choisir plusieurs colonnes : "
                                   "l'opération sera appliquée à chacune.")
        categorie = st.radio("② Catégorie", list(OPERATIONS), horizontal=True, key='op_cat')
        operation = st.selectbox("③ Opération", OPERATIONS[categorie], key='op_nom')
        if not cols:
            st.info("Choisissez au moins une colonne.")
            return

        options = options_operation(df, cols[0], operation)

        # ④ Portée : toutes les valeurs manquantes, ou seulement certaines lignes
        nb_vides = int(df[cols[0]].isnull().sum())
        choix_lignes = False
        if operation in PORTEE_CHOISIE and len(cols) == 1:
            portee = st.radio("④ Appliquer à", ["Toutes les valeurs manquantes",
                                                "Choisir les lignes une par une"],
                              key='opt_portee', disabled=nb_vides == 0,
                              captions=[f"{nb_vides} valeur(s) manquante(s)",
                                        "Voir chaque ligne et cocher celles à traiter"])
            choix_lignes = portee.startswith("Choisir") and nb_vides > 0

    with droite:
        st.markdown(f"**Aperçu de « {cols[0]} »**")
        apercu_colonne(df[cols[0]])

    # Tableau des lignes vides à cocher (pleine largeur pour voir toute la ligne)
    if choix_lignes:
        st.markdown(f"**Lignes où « {cols[0]} » est vide** — cochez celles à traiter avec "
                    f"« {operation} ». Les autres restent vides pour un traitement suivant.")
        lignes_vides = df[df[cols[0]].isnull()].copy()
        lignes_vides.insert(0, CASE, False)
        coche = st.data_editor(
            lignes_vides, use_container_width=True, height=min(400, 38 + 35 * len(lignes_vides)),
            disabled=[c for c in lignes_vides.columns if c != CASE],
            column_config={CASE: st.column_config.CheckboxColumn(CASE, help="Cocher pour traiter cette ligne")},
            # La clé change après chaque opération pour repartir de cases décochées
            key=f"choix_lignes_{len(st.session_state.historique)}_{cols[0]}")
        options['lignes'] = coche.index[coche[CASE]].tolist()
        st.caption(f"👉 **{len(options['lignes'])}** ligne(s) cochée(s) sur {nb_vides}.")

    # Vérifications avant d'appliquer
    probleme = None
    texte = [c for c in cols if not prep.est_numerique(df[c])]
    if operation in SEULEMENT_NUMERIQUE and texte:
        probleme = (f"« {operation} » nécessite des colonnes numériques. "
                    f"Non numérique(s) : {', '.join(texte)} (encodez-les d'abord).")
    if (operation == "Remplacer par la valeur du groupe" and texte
            and options.get('methode') in ('Moyenne', 'Médiane')):
        probleme = "La moyenne et la médiane nécessitent une colonne numérique : choisissez « Mode »."
    if operation == "Remplacer par la valeur du groupe" and 'groupe' not in options:
        probleme = "Aucune colonne de groupe disponible."
    if operation in UNE_SEULE_COLONNE and len(cols) > 1:
        probleme = f"« {operation} » s'applique à une seule colonne à la fois."
    if choix_lignes and not options.get('lignes'):
        probleme = "Cochez au moins une ligne dans le tableau ci-dessus."
    if probleme:
        st.warning(probleme)

    if st.button(f"✅ Appliquer à {len(cols)} colonne(s)" if not choix_lignes
                 else f"✅ Appliquer aux {len(options.get('lignes', []))} ligne(s) cochée(s)",
                 type='primary', disabled=probleme is not None, use_container_width=True):
        nouveau, messages = df, []
        try:
            for col in cols:
                nouveau, message = operation_colonne(nouveau, col, operation, options)
                messages.append(f"{col} : {message}" if len(cols) > 1 else message)
        except Exception as e:
            st.error(f"Erreur sur « {col} » : {e}")
        else:
            if choix_lignes:
                numeros = ', '.join(str(i) for i in options['lignes'][:15])
                messages.append(f"lignes n° {numeros}{'…' if len(options['lignes']) > 15 else ''}")
            enregistrer(nouveau, f"**{', '.join(cols)}** : {operation} — {' | '.join(messages)}",
                        col=cols[0] if len(cols) == 1 else None)


# =====================================================================
# ONGLET 2 — LIGNES
# =====================================================================

def filtre_lignes(df):
    st.markdown("#### 🔎 Filtrer les lignes selon une condition")
    c1, c2, c3, c4 = st.columns([1.2, 1, 1.2, 1])
    col = c1.selectbox("Colonne", df.columns, key='f_col')
    operateur = c2.selectbox("Condition", prep.OPERATEURS, key='f_op')
    sans_valeur = operateur in ('est vide', "n'est pas vide")
    valeur = c3.text_input("Valeur", "", key='f_val', disabled=sans_valeur)
    action = c4.radio("Lignes concernées", ['Garder', 'Supprimer'], key='f_action')

    # Sans valeur, « = vide » ne correspond à aucune ligne : « Garder » viderait tout le tableau
    if not sans_valeur and not valeur.strip():
        st.caption("✏️ Saisissez une valeur pour la condition.")
        return
    try:
        nb = int(prep.masque_condition(df, col, operateur, valeur).sum())
    except Exception as e:
        st.caption(f"⚠️ {e}")
        return

    restantes = nb if action == 'Garder' else len(df) - nb
    st.caption(f"👉 **{nb}** ligne(s) sur {len(df)} respectent la condition "
               f"« {col} {operateur} {valeur} » → il en restera **{restantes}**.")
    if restantes == 0:
        st.warning("Ce filtre supprimerait toutes les lignes.")
        return
    # Le bouton est hors du try : st.rerun() ne doit jamais être attrapé par un except
    if st.button("Appliquer le filtre", type='primary'):
        executer(lambda: prep.filtrer_lignes(df, col, operateur, valeur, action),
                 f"**Filtre** : {action.lower()} les lignes où {col} {operateur} {valeur}")


def onglet_lignes(df):
    filtre_lignes(df)

    st.divider()
    gauche, milieu, droite = st.columns(3)
    with gauche:
        st.markdown("#### ↕️ Trier")
        col_tri = st.selectbox("Trier selon", df.columns, key='t_col')
        croissant = st.radio("Ordre", ['Croissant', 'Décroissant'], horizontal=True,
                             key='t_ordre') == 'Croissant'
        if st.button("Trier"):
            executer(lambda: prep.trier(df, col_tri, croissant), f"**{col_tri}** : tri")

    with milieu:
        st.markdown("#### 🧽 Nettoyage global")
        if len(df) > 10000:
            st.caption("Grand tableau : cliquez sur un bouton ci-dessous pour nettoyer.")
        else:
            st.caption(f"Doublons : **{int(df.duplicated().sum())}**  —  lignes incomplètes : "
                       f"**{int(df.isnull().any(axis=1).sum())}**")
        if st.button("Supprimer les doublons", use_container_width=True):
            executer(lambda: prep.supprimer_doublons(df), "**Tableau** : doublons")
        if st.button("Supprimer les lignes incomplètes", use_container_width=True):
            executer(lambda: prep.supprimer_lignes_incompletes(df), "**Tableau** : lignes incomplètes")

    with droite:
        st.markdown("#### 🎲 Échantillon aléatoire")
        nb_lignes = st.number_input("Nombre de lignes à garder", 1, max(1, len(df)),
                                    min(len(df), 500), key='e_nb')
        graine = st.number_input("Graine", 0, 9999, 42, key='e_graine')
        if st.button("Échantillonner"):
            executer(lambda: prep.echantillonner(df, int(nb_lignes), int(graine)),
                     "**Tableau** : échantillon")


# =====================================================================
# ONGLET 3 — ÉDITION DIRECTE
# =====================================================================

def onglet_edition(df):
    st.markdown("Modifiez les cellules directement, comme dans Excel. "
                "Pour **ajouter** une ligne : cliquez sous la dernière ligne. "
                "Pour **supprimer** : cochez les lignes à gauche puis appuyez sur *Suppr*.")
    if len(df) > 2000 or df.shape[1] > 50:
        st.warning(f"⚠️ Tableau très volumineux ({len(df)} × {df.shape[1]}). "
                   "L'édition cellule par cellule directe est limitée aux datasets de moins de 2 000 lignes et 50 colonnes "
                   "pour ne pas bloquer le navigateur. Utilisez plutôt les onglets **Colonnes** et **Lignes**.")
        return

    # La clé change après chaque opération, sinon Streamlit ré-appliquerait les anciennes modifications
    modifie = st.data_editor(df, num_rows='dynamic', use_container_width=True, height=450,
                             key=f"editeur_{len(st.session_state.historique)}")

    if modifie.equals(df):
        st.caption("Aucune modification en attente.")
    else:
        st.warning("Modifications non enregistrées.")
        if st.button("💾 Enregistrer les modifications", type='primary'):
            enregistrer(modifie.reset_index(drop=True),
                        f"**Édition manuelle** — {len(df)} → {len(modifie)} ligne(s)")


# =====================================================================
# ONGLET 4 — NOUVELLE COLONNE
# =====================================================================

def onglet_nouvelle_colonne(df):
    st.markdown("Créez une colonne calculée à partir des autres avec une **formule**.")
    c1, c2 = st.columns([1, 2])
    nom = c1.text_input("Nom de la nouvelle colonne", "nouvelle_colonne", key='nc_nom')
    formule = c2.text_input("Formule", key='nc_formule', placeholder="ex. :  colonne_a / colonne_b   ou   (colonne_a > 100) * 1")

    with st.expander("📖 Aide et exemples"):
        st.markdown("""
| Exemple | Résultat |
|---|---|
| `poids / taille ** 2` | IMC (`**` = puissance) |
| `(age > 50) * 1` | 1 si âge > 50, sinon 0 |
| `a + b - c` | Somme / différence de colonnes |
| `` `ma colonne` * 2 `` | Nom avec espaces ou accents : entre accents graves |
""")
        cols_list = df.columns[:30] if len(df.columns) > 30 else df.columns
        suffix = f" ... (+{len(df.columns) - 30} autres)" if len(df.columns) > 30 else ""
        st.markdown("**Colonnes disponibles :** " + ", ".join(f"`{c}`" for c in cols_list) + suffix)

    if formule:
        try:
            apercu, _ = prep.creer_colonne(df.head(5), nom, formule)
            st.markdown("**Aperçu (5 premières lignes)**")
            st.dataframe(apercu, use_container_width=True)
        except Exception as e:
            st.error(f"Formule invalide : {e}")
            return
        if st.button("➕ Créer la colonne", type='primary'):
            executer(lambda: prep.creer_colonne(df, nom, formule), "**Nouvelle colonne**", col=nom)


# =====================================================================
# ONGLET 5 — ÉQUILIBRAGE ET RÉDUCTION
# =====================================================================

def onglet_reduction(df):
    numeriques = colonnes_numeriques(df)

    st.markdown("#### ⚖️ Équilibrage des classes")
    gauche, droite = st.columns([1, 1.3])
    with gauche:
        cible = st.selectbox("Colonne des classes (cible)", df.columns,
                             index=prep.index_cible_probable(df), key='eq_cible')
        methode = st.radio("Méthode", ['Sur-échantillonnage', 'Sous-échantillonnage'],
                           key='eq_methode',
                           help="Sur : on duplique des exemples des classes rares. "
                                "Sous : on retire des exemples des classes fréquentes.")
        if df[cible].nunique() > 20:
            st.warning("Cette colonne a trop de valeurs différentes pour être une classe.")
        elif st.button("Équilibrer les classes", type='primary'):
            executer(lambda: prep.equilibrer_classes(df, cible, methode, 42),
                     f"**{cible}** : équilibrage")
    with droite:
        if df[cible].nunique() <= 20:
            afficher(charts.barres_categories(df[cible], "Répartition actuelle des classes"))

    st.divider()
    st.markdown("#### 🎯 Sélection de variables")
    gauche, droite = st.columns(2)
    with gauche:
        st.markdown("**Garder les k variables les plus corrélées à la cible**")
        if len(numeriques) < 3:
            st.info("Il faut au moins 3 colonnes numériques (la cible + 2 variables).")
        else:
            cible_num = st.selectbox("Cible (numérique)", numeriques,
                                     index=len(numeriques) - 1, key='sel_cible')
            k = st.slider("Nombre de variables à garder (k)", 1, len(numeriques) - 1,
                          min(5, len(numeriques) - 1), key='sel_k')
            if st.button("Sélectionner"):
                executer(lambda: prep.selection_par_correlation(df, cible_num, k),
                         f"**Sélection** : {k} meilleures variables pour {cible_num}")
    with droite:
        st.markdown("**Supprimer les variables redondantes**")
        seuil = st.slider("Seuil de corrélation |r|", 0.5, 0.99, 0.9, 0.01, key='red_seuil',
                          help="Si deux variables ont |r| > seuil, la seconde est supprimée.")
        exclure = st.selectbox("Colonne à ne jamais supprimer (cible)", ['—'] + list(df.columns),
                               key='red_cible')
        if st.button("Supprimer les redondantes", disabled=len(numeriques) < 2):
            executer(lambda: prep.supprimer_variables_redondantes(
                         df, seuil, None if exclure == '—' else exclure),
                     f"**Redondance** : seuil {seuil}")

    st.divider()
    st.markdown("#### 📉 ACP — Analyse en Composantes Principales")
    if len(numeriques) < 2:
        st.info("Il faut au moins 2 colonnes numériques.")
        return
    if len(numeriques) > 50:
        st.info(f"Dataset haute dimension ({len(numeriques)} colonnes numériques). Par défaut les 30 colonnes les plus variables sont pré-sélectionnées pour l'ACP.")
        df_v = df.iloc[:2000] if len(df) > 2000 else df
        def_acp = list(df_v[numeriques].var().nlargest(30).index)
        cols_acp = st.multiselect("Colonnes à résumer", numeriques, default=def_acp, key='acp_cols')
    else:
        cols_acp = st.multiselect("Colonnes à résumer", numeriques, default=numeriques[:-1], key='acp_cols')
    if len(cols_acp) < 2:
        st.info("Choisissez au moins 2 colonnes.")
        return
    if df[cols_acp].isnull().any().any():
        st.warning("Ces colonnes contiennent des valeurs manquantes : traitez-les d'abord.")
        return
    constantes = [c for c in cols_acp if df[c].std() == 0]
    if constantes:
        st.warning(f"Colonne(s) constante(s), inutiles pour l'ACP : {', '.join(constantes[:10])}... "
                   "Retirez-les de la sélection.")
        return
    gauche, droite = st.columns([1, 1.4])
    with gauche:
        nb = st.slider("Nombre de composantes à garder", 1, len(cols_acp),
                       min(2, len(cols_acp)), key='acp_nb')
        if st.button("Appliquer l'ACP", type='primary'):
            executer(lambda: prep.appliquer_acp(df, cols_acp, nb), "**ACP**")
    with droite:
        df_acp_viz = df[cols_acp].iloc[:3000] if len(df) > 3000 else df[cols_acp]
        afficher(charts.variance_acp(df_acp_viz, nb))


# =====================================================================
# ONGLET 6 — HISTORIQUE
# =====================================================================

def onglet_historique():
    historique = st.session_state.historique
    if not historique:
        st.info("Aucune opération pour l'instant.")
        return

    for i, op in enumerate(historique, start=1):
        st.markdown(f"{i}. {op['texte']}")

    st.divider()
    c1, c2, c3 = st.columns(3)
    if c1.button("↩ Annuler la dernière opération", use_container_width=True):
        st.session_state.df = historique.pop()['df']
        st.session_state.derniere_op = None
        st.session_state.resultat = None
        st.rerun()

    etape = c2.selectbox("Revenir à l'état après l'étape n°", range(0, len(historique)),
                         format_func=lambda i: "0 (données d'origine)" if i == 0 else str(i),
                         key='hist_etape')
    if c2.button("⏪ Revenir à cette étape", use_container_width=True):
        st.session_state.df = historique[etape]['df']
        del historique[etape:]
        st.session_state.derniere_op = None
        st.session_state.resultat = None
        st.rerun()

    # Retire le gras Markdown (**texte**) sans toucher aux formules comme `taille ** 2`
    journal = "\n".join(f"{i}. {re.sub(r'\*\*(.+?)\*\*', r'\1', op['texte'])}"
                        for i, op in enumerate(historique, start=1))
    c3.download_button("⬇ Exporter le journal (.txt)", journal.encode('utf-8'),
                       file_name="journal_pretraitement.txt", use_container_width=True)


# =====================================================================
# PAGE COMPLÈTE
# =====================================================================

def page_atelier():
    st.header("3. Atelier de données")
    st.caption("Contrôle total sur le fichier : chaque opération est enregistrée et peut être annulée.")
    df = st.session_state.df

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Lignes", df.shape[0])
    c2.metric("Colonnes", df.shape[1])
    if 'at_nulls_cache' not in st.session_state or st.session_state.get('at_nulls_id') != id(df):
        st.session_state.at_nulls_cache = int(df.isnull().sum().sum())
        st.session_state.at_nulls_id = id(df)
    c3.metric("Valeurs manquantes", st.session_state.at_nulls_cache)
    c4.metric("Opérations", len(st.session_state.historique))

    derniere = st.session_state.derniere_op
    if derniere:
        st.success(f"✔ {derniere['texte']}")
        if derniere['avant'] is not None and derniere['apres'] is not None:
            with st.expander(f"Comparer avant / après sur « {derniere['col']} »", expanded=False):
                comparaison = pd.DataFrame({'Avant': derniere['avant'], 'Après': derniere['apres']})
                st.dataframe(comparaison.map(lambda v: round(v, 4) if isinstance(v, float) else v)
                             .astype(str), use_container_width=True)

    st.divider()
    onglet_actif = st.radio(
        "Outil Atelier",
        ["🧹 Colonnes", "🔢 Lignes", "✏️ Édition directe", "➕ Nouvelle colonne", "⚖️ Équilibrage & réduction", "📜 Historique"],
        horizontal=True, label_visibility='collapsed'
    )

    if onglet_actif == "🧹 Colonnes":
        onglet_colonnes(df)
    elif onglet_actif == "🔢 Lignes":
        onglet_lignes(df)
    elif onglet_actif == "✏️ Édition directe":
        onglet_edition(df)
    elif onglet_actif == "➕ Nouvelle colonne":
        onglet_nouvelle_colonne(df)
    elif onglet_actif == "⚖️ Équilibrage & réduction":
        onglet_reduction(df)
    elif onglet_actif == "📜 Historique":
        onglet_historique()

    st.divider()
    with st.expander("👁 Voir le tableau actuel (aperçu rapide)"):
        if len(df) > 200 or df.shape[1] > 40:
            st.caption(f"Aperçu des 100 premières lignes et 30 premières colonnes (sur {len(df)} × {df.shape[1]}).")
            cols_show = list(df.columns[:30]) + ([df.columns[-1]] if df.shape[1] > 30 else [])
            st.dataframe(df[cols_show].head(100), use_container_width=True)
        else:
            st.dataframe(df, use_container_width=True)
