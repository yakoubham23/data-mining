"""
preprocessing.py — Chargement des données et opérations de prétraitement.

Chaque opération :
  - reçoit le DataFrame et le nom de la colonne,
  - renvoie un NOUVEAU DataFrame (l'original n'est jamais modifié)
    et un court message qui décrit ce qui a été fait.
"""
import io

import numpy as np
import pandas as pd
from scipy.io import arff


# =====================================================================
# 1. CHARGEMENT DES FICHIERS
# =====================================================================

def charger_fichier(fichier):
    """Lit un fichier CSV, ARFF ou Excel envoyé par l'utilisateur."""
    nom = fichier.name.lower()

    if nom.endswith('.csv') or nom.endswith('.txt'):
        df = lire_csv(fichier.getvalue())
    elif nom.endswith('.arff'):
        texte = fichier.getvalue().decode('utf-8', errors='ignore')
        df = lire_arff(io.StringIO(texte))
    elif nom.endswith('.xlsx'):
        df = pd.read_excel(fichier)
    else:
        raise ValueError("Format non supporté. Utilisez un fichier CSV, ARFF ou Excel (.xlsx).")

    return nettoyer_apres_chargement(df)


def lire_csv(contenu):
    """Lit un CSV en devinant l'encodage (UTF-8 ou Windows/Excel) et le séparateur."""
    for encodage in ('utf-8-sig', 'cp1252'):
        try:
            texte = contenu.decode(encodage)
            break
        except UnicodeDecodeError:
            continue
    # sep=None : pandas devine le séparateur ( , ; tabulation ...)
    return pd.read_csv(io.StringIO(texte), sep=None, engine='python', na_values=['?'])


def nettoyer_apres_chargement(df):
    """Petites corrections automatiques pour que tous les fichiers soient utilisables."""
    df.columns = [str(c).strip() for c in df.columns]      # noms de colonnes propres

    for col in df.columns:
        # True / False  →  1 / 0
        if pd.api.types.is_bool_dtype(df[col]):
            df[col] = df[col].astype(int)

        # Nombres écrits à la française "1,75"  →  1.75
        elif df[col].dtype == object:
            valeurs = df[col].dropna().astype(str).str.strip()
            converties = pd.to_numeric(valeurs.str.replace(',', '.', regex=False), errors='coerce')
            if len(valeurs) > 0 and converties.notna().all():
                df[col] = pd.to_numeric(df[col].astype(str).str.strip()
                                        .str.replace(',', '.', regex=False), errors='coerce')
    return df


def lire_arff(source):
    """Lit un fichier ARFF (format Weka) et le transforme en DataFrame avec cache ultra-rapide."""
    from pathlib import Path
    # Si c'est un chemin de fichier, vérifier s'il existe une version cache .pkl ultra-rapide
    if isinstance(source, (str, Path)):
        p = Path(source)
        pkl_path = p.with_suffix('.pkl')
        if pkl_path.exists():
            try:
                return pd.read_pickle(str(pkl_path))
            except Exception:
                pass

    donnees, _ = arff.loadarff(source)
    df = pd.DataFrame(donnees)

    # Les colonnes texte sont lues en bytes (b'tested_positive') : on les décode
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.decode('utf-8')
        df[col] = df[col].replace('?', np.nan)   # '?' = valeur manquante en ARFF

    # Sauvegarde automatique du cache pour les prochains démarrages instantanés
    if isinstance(source, (str, Path)):
        try:
            p = Path(source)
            df.to_pickle(str(p.with_suffix('.pkl')))
        except Exception:
            pass

    return df


# =====================================================================
# 2. INFORMATIONS SUR LES COLONNES
# =====================================================================

def est_numerique(serie):
    """True si la colonne contient des nombres."""
    return pd.api.types.is_numeric_dtype(serie) and not pd.api.types.is_bool_dtype(serie)


NOMS_CIBLES = ['class', 'classe', 'target', 'species', 'label', 'outcome', 'y']


def index_cible_probable(df):
    """Position de la colonne qui ressemble le plus à une cible :
    1) un nom habituel (class, target...)  2) la dernière colonne texte  3) la dernière colonne."""
    for i, c in enumerate(df.columns):
        if str(c).lower() in NOMS_CIBLES:
            return i
    for i in reversed(range(len(df.columns))):
        if not est_numerique(df.iloc[:, i]):
            return i
    return len(df.columns) - 1


def resume_colonnes(df):
    """Tableau : type, valeurs uniques et valeurs manquantes de chaque colonne."""
    return pd.DataFrame({
        'Type': ['Numérique' if est_numerique(df[c]) else 'Catégorielle' for c in df.columns],
        'Valeurs uniques': df.nunique(),
        'Manquantes': df.isnull().sum(),
        '% manquantes': (df.isnull().mean() * 100).round(1),
        'Exemple': [str(df[c].dropna().iloc[0]) if df[c].notna().any() else '-' for c in df.columns],
    })


def statistiques_colonne(serie):
    """Statistiques principales d'une colonne (pour le tableau avant/après)."""
    stats = {
        'Nb valeurs': int(serie.count()),
        'Manquantes': int(serie.isnull().sum()),
        'Valeurs uniques': int(serie.nunique()),
    }
    if est_numerique(serie):
        stats.update({
            'Moyenne': serie.mean(),
            'Médiane': serie.median(),
            'Écart-type': serie.std(),
            'Minimum': serie.min(),
            'Maximum': serie.max(),
        })
    else:
        mode = serie.mode()
        stats['Valeur la plus fréquente'] = mode.iloc[0] if len(mode) else '-'
    return pd.Series(stats, dtype=object)


# =====================================================================
# 3. VALEURS MANQUANTES
# =====================================================================

def lignes_a_traiter(df, col, lignes=None):
    """Les lignes vides de la colonne : toutes, ou seulement celles choisies par l'utilisateur."""
    vides = df[col].isnull()
    if lignes is not None:
        vides = vides & df.index.isin(lignes)
    return vides


def supprimer_lignes_manquantes(df, col, lignes=None):
    """Supprime les lignes où la colonne est vide (toutes, ou seulement celles choisies)."""
    a_supprimer = lignes_a_traiter(df, col, lignes)
    df = df[~a_supprimer].reset_index(drop=True)
    return df, f"{int(a_supprimer.sum())} ligne(s) supprimée(s)"


def remplacer_manquantes(df, col, methode, valeur=None, lignes=None):
    """Remplace les valeurs manquantes par : moyenne, médiane, mode ou une valeur fixe.
    La statistique est calculée sur toutes les valeurs connues de la colonne ;
    le remplacement ne touche que les lignes choisies (toutes par défaut)."""
    df = df.copy()
    a_remplir = lignes_a_traiter(df, col, lignes)

    if methode == 'Moyenne':
        remplacement = df[col].mean()
    elif methode == 'Médiane':
        remplacement = df[col].median()
    elif methode == 'Mode':
        remplacement = df[col].mode().iloc[0]
    else:  # valeur choisie par l'utilisateur
        remplacement = valeur

    df.loc[a_remplir, col] = remplacement
    if isinstance(remplacement, float):
        remplacement = round(remplacement, 3)
    return df, f"{int(a_remplir.sum())} valeur(s) remplacée(s) par {remplacement}"


def remplacer_par_groupe(df, col, groupe, methode, lignes=None):
    """Remplace chaque valeur manquante par la moyenne / médiane / mode de SON groupe.
    Ex. : glycémie manquante d'un patient « malade » → médiane des patients malades."""
    if groupe == col:
        raise ValueError("La colonne de groupe doit être différente de la colonne à traiter.")
    df = df.copy()
    a_remplir = lignes_a_traiter(df, col, lignes)
    par_groupe = df.groupby(groupe)[col]

    if methode == 'Moyenne':
        valeurs = par_groupe.transform('mean')
    elif methode == 'Médiane':
        valeurs = par_groupe.transform('median')
    else:  # mode
        valeurs = par_groupe.transform(lambda s: s.mode().iloc[0] if s.notna().any() else np.nan)

    df.loc[a_remplir, col] = valeurs[a_remplir]
    restantes = int(df.loc[a_remplir, col].isnull().sum())   # groupe sans aucune valeur connue

    # Détail des valeurs utilisées pour chaque groupe
    detail = valeurs.groupby(df[groupe]).first().dropna()
    texte = ', '.join(f"{g} → {round(v, 3) if isinstance(v, float) else v}" for g, v in detail.items())
    message = f"{int(a_remplir.sum()) - restantes} valeur(s) remplacée(s) par la {methode.lower()} de leur groupe « {groupe} » ({texte})"
    if restantes:
        message += f" — {restantes} restée(s) vide(s) (groupe sans valeur connue)"
    return df, message


def zeros_en_manquantes(df, col):
    """Les 0 impossibles (ex. glycémie = 0) deviennent des valeurs manquantes."""
    df = df.copy()
    nb = int((df[col] == 0).sum())
    df[col] = df[col].replace(0, np.nan)
    return df, f"{nb} zéro(s) transformé(s) en valeurs manquantes"


# =====================================================================
# 4. SUPPRESSION
# =====================================================================

def supprimer_colonne(df, col):
    return df.drop(columns=[col]), "colonne supprimée"


def supprimer_doublons(df):
    avant = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    return df, f"{avant - len(df)} doublon(s) supprimé(s)"


def bornes_iqr(serie):
    """Bornes de la méthode IQR : [Q1 - 1.5×IQR ; Q3 + 1.5×IQR]."""
    q1, q3 = serie.quantile(0.25), serie.quantile(0.75)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def supprimer_outliers(df, col):
    """Supprime les lignes dont la valeur est en dehors des bornes IQR."""
    bas, haut = bornes_iqr(df[col])
    garder = df[col].between(bas, haut) | df[col].isnull()
    nb = int((~garder).sum())
    df = df[garder].reset_index(drop=True)
    return df, f"{nb} outlier(s) supprimé(s) (hors de [{bas:.2f} ; {haut:.2f}])"


# =====================================================================
# 5. NORMALISATION
# =====================================================================

def normaliser_minmax(df, col):
    """Min-Max : x' = (x - min) / (max - min)  →  valeurs entre 0 et 1."""
    df = df.copy()
    mini, maxi = df[col].min(), df[col].max()
    if maxi == mini:
        raise ValueError("La colonne est constante : impossible de la normaliser.")
    df[col] = (df[col] - mini) / (maxi - mini)
    return df, f"Min-Max (min = {mini:.3f}, max = {maxi:.3f}) → [0 ; 1]"


def standardiser_zscore(df, col):
    """Z-score : x' = (x - moyenne) / écart-type  →  moyenne 0, écart-type 1."""
    df = df.copy()
    moyenne, ecart = df[col].mean(), df[col].std()
    if ecart == 0:
        raise ValueError("La colonne est constante : impossible de la standardiser.")
    df[col] = (df[col] - moyenne) / ecart
    return df, f"Z-score (moyenne = {moyenne:.3f}, écart-type = {ecart:.3f})"


# =====================================================================
# 6. ENCODAGE
# =====================================================================

def encoder_label(df, col):
    """Label Encoding : chaque catégorie reçoit un numéro (0, 1, 2 ...)."""
    df = df.copy()
    categories = sorted(df[col].dropna().unique(), key=str)
    correspondance = {cat: i for i, cat in enumerate(categories)}
    df[col] = df[col].map(correspondance)
    texte = ', '.join(f"{cat} → {i}" for cat, i in correspondance.items())
    return df, f"Label Encoding : {texte}"


def encoder_onehot(df, col):
    """One-Hot : une colonne 0/1 par catégorie (ex. couleur_rouge, couleur_bleu)."""
    nouvelles = pd.get_dummies(df[col], prefix=col, dtype=int)
    # Les nouvelles colonnes prennent la place de l'ancienne (pas à la fin du tableau)
    position = df.columns.get_loc(col)
    df = pd.concat([df.iloc[:, :position], nouvelles, df.iloc[:, position + 1:]], axis=1)
    return df, f"One-Hot : {nouvelles.shape[1]} colonne(s) créée(s)"


# =====================================================================
# 7. DISCRÉTISATION
# =====================================================================

def discretiser(df, col, nb_intervalles, methode):
    """Découpe une colonne numérique en intervalles.
    - 'Même largeur'  : intervalles de même taille (pd.cut)
    - 'Même effectif' : même nombre de valeurs dans chaque intervalle (pd.qcut)
    """
    df = df.copy()
    if methode == 'Même largeur':
        intervalles = pd.cut(df[col], bins=nb_intervalles)
    else:
        intervalles = pd.qcut(df[col], q=nb_intervalles, duplicates='drop')
    # On garde l'intervalle sous forme de texte, ex. "(20.5, 30.0]"
    df[col] = intervalles.astype(str).where(intervalles.notna(), np.nan)
    return df, f"{nb_intervalles} intervalles ({methode.lower()})"


# =====================================================================
# 8. CHANGEMENT DE TYPE
# =====================================================================

def changer_type(df, col, nouveau_type):
    df = df.copy()
    if nouveau_type == 'Numérique':
        avant = int(df[col].isnull().sum())
        df[col] = pd.to_numeric(df[col], errors='coerce')  # texte non convertible → vide
        perdues = int(df[col].isnull().sum()) - avant
        return df, f"converti en numérique ({perdues} valeur(s) non convertible(s) → vide)"

    # Vers texte : on garde les valeurs manquantes vides
    df[col] = df[col].where(df[col].isnull(), df[col].astype(str))
    return df, "converti en catégoriel (texte)"


# =====================================================================
# 9. AUTRES TECHNIQUES DU COURS
# =====================================================================

def normaliser_decimale(df, col):
    """Normalisation par mise à l'échelle décimale : x' = x / 10^j,
    avec j le plus petit entier tel que max|x'| < 1."""
    df = df.copy()
    maxi = df[col].abs().max()
    j = int(np.floor(np.log10(maxi))) + 1 if maxi > 0 else 0
    df[col] = df[col] / (10 ** j)
    return df, f"mise à l'échelle décimale : division par 10^{j}"


def lisser_intervalles(df, col, nb_intervalles, methode):
    """Lissage du bruit (binning) : les valeurs sont réparties en intervalles de même
    effectif, puis remplacées par la moyenne, la médiane ou la borne la plus proche."""
    df = df.copy()
    groupes = pd.qcut(df[col], q=nb_intervalles, labels=False, duplicates='drop')
    par_groupe = df[col].groupby(groupes)

    if methode == 'Moyenne':
        df[col] = par_groupe.transform('mean')
    elif methode == 'Médiane':
        df[col] = par_groupe.transform('median')
    else:  # Bornes : chaque valeur prend la borne (min ou max) la plus proche
        mini, maxi = par_groupe.transform('min'), par_groupe.transform('max')
        df[col] = np.where(df[col] - mini <= maxi - df[col], mini, maxi)
    return df, f"lissage par {methode.lower()} sur {nb_intervalles} intervalles de même effectif"


def plafonner_outliers(df, col):
    """Les outliers sont ramenés aux bornes IQR au lieu d'être supprimés."""
    df = df.copy()
    bas, haut = bornes_iqr(df[col])
    nb = int((~df[col].between(bas, haut) & df[col].notna()).sum())
    df[col] = df[col].clip(bas, haut)
    return df, f"{nb} outlier(s) ramené(s) dans [{bas:.2f} ; {haut:.2f}]"


def transformer_log(df, col):
    """x' = log(1 + x) : réduit l'effet des très grandes valeurs."""
    if df[col].min() < 0:
        raise ValueError("Le logarithme nécessite des valeurs positives ou nulles.")
    df = df.copy()
    df[col] = np.log1p(df[col])
    return df, "transformation log(1 + x)"


def arrondir(df, col, decimales):
    df = df.copy()
    df[col] = df[col].round(decimales)
    return df, f"arrondi à {decimales} décimale(s)"


# =====================================================================
# 10. CONTRÔLE TOTAL : VALEURS, COLONNES, LIGNES
# =====================================================================

def convertir_saisie(texte, serie):
    """Transforme le texte saisi par l'utilisateur en nombre si la colonne est numérique."""
    if est_numerique(serie):
        try:
            return float(str(texte).replace(',', '.'))
        except ValueError:
            pass
    return texte


def remplacer_valeur(df, col, ancienne, nouvelle):
    """Remplace toutes les occurrences d'une valeur par une autre (vide = valeur manquante)."""
    df = df.copy()
    ancienne = convertir_saisie(ancienne, df[col])
    nouvelle = np.nan if str(nouvelle).strip() == '' else convertir_saisie(nouvelle, df[col])
    nb = int((df[col] == ancienne).sum())
    df[col] = df[col].replace(ancienne, nouvelle)
    return df, f"{nb} occurrence(s) de « {ancienne} » remplacée(s) par « {nouvelle} »"


def regrouper_categories(df, col, categories, nouveau_nom):
    """Fusionne plusieurs catégories en une seule (ex. 'Alger', 'Oran' → 'Nord')."""
    if not categories:
        raise ValueError("Choisissez au moins une catégorie.")
    df = df.copy()
    nb = int(df[col].isin(categories).sum())
    df[col] = df[col].where(~df[col].isin(categories), nouveau_nom)
    return df, f"{len(categories)} catégorie(s) regroupée(s) en « {nouveau_nom} » ({nb} lignes)"


def renommer_colonne(df, col, nouveau_nom):
    nouveau_nom = nouveau_nom.strip()
    if not nouveau_nom:
        raise ValueError("Le nouveau nom est vide.")
    if nouveau_nom in df.columns:
        raise ValueError(f"La colonne « {nouveau_nom} » existe déjà.")
    return df.rename(columns={col: nouveau_nom}), f"renommée en « {nouveau_nom} »"


def dupliquer_colonne(df, col):
    df = df.copy()
    nouveau = f"{col}_copie"
    df.insert(df.columns.get_loc(col) + 1, nouveau, df[col])
    return df, f"copie créée : « {nouveau} »"


def creer_colonne(df, nom, formule):
    """Nouvelle colonne calculée avec une formule, ex. :  poids / taille ** 2"""
    if not nom.strip():
        raise ValueError("Donnez un nom à la nouvelle colonne.")
    df = df.copy()
    # Un nom de colonne avec espaces ou accents s'écrit entre `accents graves`
    df[nom.strip()] = df.eval(formule)
    return df, f"colonne « {nom} » = `{formule}`"


OPERATEURS = ['=', '≠', '>', '≥', '<', '≤', 'contient', 'est vide', "n'est pas vide"]


def masque_condition(df, col, operateur, valeur):
    """Renvoie True pour chaque ligne qui respecte la condition."""
    serie = df[col]
    if operateur == 'est vide':
        return serie.isnull()
    if operateur == "n'est pas vide":
        return serie.notna()
    if operateur == 'contient':
        return serie.astype(str).str.contains(str(valeur), case=False, na=False, regex=False)
    valeur = convertir_saisie(valeur, serie)
    if operateur == '=':
        return serie == valeur
    if operateur == '≠':
        return serie != valeur
    if not est_numerique(serie) or isinstance(valeur, str):
        raise ValueError("Les comparaisons > ≥ < ≤ nécessitent une colonne et une valeur numériques.")
    return {'>': serie > valeur, '≥': serie >= valeur,
            '<': serie < valeur, '≤': serie <= valeur}[operateur]


def filtrer_lignes(df, col, operateur, valeur, action):
    """Garde ou supprime les lignes qui respectent une condition."""
    masque = masque_condition(df, col, operateur, valeur)
    if action == 'Supprimer':
        masque = ~masque
    resultat = df[masque].reset_index(drop=True)
    return resultat, f"{len(df) - len(resultat)} ligne(s) supprimée(s), {len(resultat)} restante(s)"


def trier(df, col, croissant):
    sens = 'croissant' if croissant else 'décroissant'
    return df.sort_values(col, ascending=croissant).reset_index(drop=True), f"tri {sens}"


def echantillonner(df, nb_lignes, graine):
    """Tirage aléatoire de quelques lignes (réduction du nombre d'exemples)."""
    nb_lignes = min(nb_lignes, len(df))
    return (df.sample(n=nb_lignes, random_state=graine).reset_index(drop=True),
            f"échantillon aléatoire de {nb_lignes} ligne(s)")


def supprimer_lignes_incompletes(df):
    avant = len(df)
    df = df.dropna().reset_index(drop=True)
    return df, f"{avant - len(df)} ligne(s) avec au moins une valeur manquante supprimée(s)"


# =====================================================================
# 11. ÉQUILIBRAGE ET RÉDUCTION DE DIMENSION
# =====================================================================

def equilibrer_classes(df, cible, methode, graine):
    """Sur-échantillonnage : on duplique des exemples des classes rares.
    Sous-échantillonnage : on retire des exemples des classes fréquentes."""
    df = df.dropna(subset=[cible])
    effectifs = df[cible].value_counts()
    taille = effectifs.max() if methode == 'Sur-échantillonnage' else effectifs.min()
    morceaux = [groupe.sample(n=taille, replace=len(groupe) < taille, random_state=graine)
                for _, groupe in df.groupby(cible)]
    df = pd.concat(morceaux).sample(frac=1, random_state=graine).reset_index(drop=True)
    return df, f"{methode.lower()} : {len(effectifs)} classes × {taille} lignes"


def selection_par_correlation(df, cible, nb_garder):
    """Garde seulement les k variables numériques les plus corrélées à la cible."""
    if not est_numerique(df[cible]):
        raise ValueError("La cible doit être numérique (encodez-la d'abord).")
    numeriques = [c for c in df.columns if c != cible and est_numerique(df[c])]
    correlations = df[numeriques].corrwith(df[cible]).abs().sort_values(ascending=False)
    gardees = list(correlations.index[:nb_garder])
    supprimees = [c for c in numeriques if c not in gardees]
    return df.drop(columns=supprimees), f"variables gardées : {', '.join(gardees)}"


def supprimer_variables_redondantes(df, seuil, cible=None):
    """Si deux variables sont corrélées à plus de |seuil|, on supprime la seconde."""
    numeriques = [c for c in df.columns if c != cible and est_numerique(df[c])]
    corr = df[numeriques].corr().abs()
    a_supprimer = []
    for i, c1 in enumerate(numeriques):
        for c2 in numeriques[i + 1:]:
            if c1 not in a_supprimer and c2 not in a_supprimer and corr.loc[c1, c2] > seuil:
                a_supprimer.append(c2)
    texte = ', '.join(a_supprimer) if a_supprimer else 'aucune'
    return df.drop(columns=a_supprimer), f"variables redondantes supprimées : {texte}"


def appliquer_acp(df, colonnes, nb_composantes):
    """ACP : remplace les colonnes choisies par des composantes principales (CP1, CP2...).
    Les colonnes sont standardisées avant le calcul."""
    from sklearn.decomposition import PCA

    X = df[colonnes]
    if X.isnull().any().any():
        raise ValueError("L'ACP n'accepte pas de valeurs manquantes.")
    if (X.std() == 0).any():
        raise ValueError("Une des colonnes est constante : retirez-la de l'ACP.")
    X_std = (X - X.mean()) / X.std()
    acp = PCA(n_components=nb_composantes).fit(X_std)
    composantes = pd.DataFrame(acp.transform(X_std), index=df.index,
                               columns=[f"CP{i + 1}" for i in range(nb_composantes)])
    df = pd.concat([df.drop(columns=colonnes), composantes], axis=1)
    variance = acp.explained_variance_ratio_.sum()
    return df, (f"{len(colonnes)} colonnes → {nb_composantes} composantes "
                f"({variance:.1%} de la variance conservée)")
