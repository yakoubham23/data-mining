"""
algorithms.py — Les algorithmes des TP1 à TP4 et les mesures d'évaluation.

  TP1 : k plus proches voisins (k-NN)
  TP2 : Naive Bayes (Gaussian / Multinomial)
  TP3 : Arbres de décision C4.5 (entropie) et CART (Gini)
  TP4 : Régression linéaire simple et multiple
"""
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, KFold, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, mean_absolute_error,
                             mean_squared_error, r2_score)

from preprocessing import est_numerique

ALGOS_CLASSIFICATION = ['k-NN', 'Naive Bayes (Gaussian)', 'Naive Bayes (Multinomial)',
                        'C4.5 (Entropie)', 'CART (Gini)']
ALGOS_REGRESSION = ['Régression linéaire simple', 'Régression linéaire multiple']


# =====================================================================
# 1. PRÉPARATION DES DONNÉES
# =====================================================================

def detecter_probleme(serie):
    """Classification si la cible est du texte ou a peu de valeurs différentes,
    sinon régression (valeur numérique continue)."""
    if not est_numerique(serie) or serie.nunique() <= 10:
        return 'Classification'
    return 'Régression'


def verifier_donnees(df, cible, variables):
    """Renvoie la liste des problèmes qui empêchent d'entraîner un modèle."""
    problemes = []
    texte = [v for v in variables if not est_numerique(df[v])]
    if texte:
        problemes.append(f"Colonnes non numériques (à encoder) : {', '.join(texte)}")
    vides = [c for c in variables + [cible] if df[c].isnull().any()]
    if vides:
        problemes.append(f"Colonnes avec valeurs manquantes : {', '.join(vides)}")
    if not variables:
        problemes.append("Aucune variable explicative sélectionnée.")
    return problemes


def separer(df, cible, variables, taille_test, graine, stratifier):
    """Sépare les données en Training Set et Testing Set."""
    X = df[variables]
    y = df[cible]
    strat = y if stratifier else None
    try:
        return train_test_split(X, y, test_size=taille_test, random_state=graine, stratify=strat)
    except ValueError:
        # La stratification échoue si une classe a moins de 2 exemples
        return train_test_split(X, y, test_size=taille_test, random_state=graine)


# =====================================================================
# 2. CRÉATION DES MODÈLES
# =====================================================================

def creer_modele(nom, params):
    """Crée le modèle scikit-learn correspondant à l'algorithme choisi."""
    if nom == 'k-NN':
        return KNeighborsClassifier(n_neighbors=params.get('k', 5),
                                    metric=params.get('distance', 'euclidean'))
    if nom == 'Naive Bayes (Gaussian)':
        return GaussianNB()
    if nom == 'Naive Bayes (Multinomial)':
        return MultinomialNB()
    if nom == 'C4.5 (Entropie)':
        return DecisionTreeClassifier(criterion='entropy', max_depth=params.get('profondeur'),
                                      random_state=params.get('graine', 42))
    if nom == 'CART (Gini)':
        return DecisionTreeClassifier(criterion='gini', max_depth=params.get('profondeur'),
                                      random_state=params.get('graine', 42))
    if nom in ALGOS_REGRESSION:
        return LinearRegression()
    raise ValueError(f"Algorithme inconnu : {nom}")


def entrainer(nom, params, X_train, y_train):
    if nom == 'Naive Bayes (Multinomial)' and (X_train < 0).any().any():
        raise ValueError("Multinomial Naive Bayes n'accepte pas de valeurs négatives. "
                         "Utilisez la normalisation Min-Max (et non le Z-score).")
    modele = creer_modele(nom, params)
    modele.fit(X_train, y_train)
    return modele


# =====================================================================
# 3. MESURES D'ÉVALUATION
# =====================================================================

def mesures_classification(y_vrai, y_pred):
    """Accuracy, Precision, Recall, F1.
    - 2 classes : calculées pour la classe positive (la 2e par ordre alphabétique)
    - plus de 2 classes : moyenne des classes (macro)"""
    classes = sorted(pd.unique(pd.concat([pd.Series(y_vrai), pd.Series(y_pred)])), key=str)
    if len(classes) == 2:
        options = {'average': 'binary', 'pos_label': classes[1]}
    else:
        options = {'average': 'macro'}
    return {
        'Accuracy': accuracy_score(y_vrai, y_pred),
        'Precision': precision_score(y_vrai, y_pred, zero_division=0, **options),
        'Recall': recall_score(y_vrai, y_pred, zero_division=0, **options),
        'F1-score': f1_score(y_vrai, y_pred, zero_division=0, **options),
    }


def matrice_confusion(y_vrai, y_pred, classes):
    return confusion_matrix(y_vrai, y_pred, labels=classes)


def mesures_regression(y_vrai, y_pred):
    mse = mean_squared_error(y_vrai, y_pred)
    return {
        'MAE': mean_absolute_error(y_vrai, y_pred),
        'MSE': mse,
        'RMSE': np.sqrt(mse),
        'R²': r2_score(y_vrai, y_pred),
    }


# =====================================================================
# 4. CALCULS « À LA MAIN » (pour expliquer les algorithmes)
# =====================================================================

def entropie(y):
    """Entropie de Shannon : H = - Σ p_i × log2(p_i)   (utilisée par C4.5)."""
    p = pd.Series(y).value_counts(normalize=True)
    return float(-(p * np.log2(p)).sum())


def gini(y):
    """Indice de Gini : G = 1 - Σ p_i²   (utilisé par CART)."""
    p = pd.Series(y).value_counts(normalize=True)
    return float(1 - (p ** 2).sum())


def droite_moindres_carres(x, y):
    """Régression simple Y = aX + b par la méthode des moindres carrés."""
    a = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    b = y.mean() - a * x.mean()
    return float(a), float(b)


def accuracy_selon_k(X_train, y_train, X_test, y_test, distance, k_max=30):
    """Accuracy du k-NN pour k = 1, 2, ..., k_max (pour trouver le meilleur k)."""
    k_max = min(k_max, len(X_train))
    resultats = []
    for k in range(1, k_max + 1):
        modele = KNeighborsClassifier(n_neighbors=k, metric=distance).fit(X_train, y_train)
        resultats.append(accuracy_score(y_test, modele.predict(X_test)))
    return pd.Series(resultats, index=range(1, k_max + 1))


# =====================================================================
# 5. VALIDATION CROISÉE (k-fold)
# =====================================================================

def validation_croisee(nom, params, X, y, nb_plis, probleme, graine):
    """Découpe les données en nb_plis parties. Chaque partie sert une fois de Testing Set
    pendant que les autres servent de Training Set. Renvoie les mesures de chaque pli."""
    if probleme == 'Classification':
        decoupe = StratifiedKFold(n_splits=nb_plis, shuffle=True, random_state=graine)
        try:
            plis = list(decoupe.split(X, y))
        except ValueError:   # une classe trop petite pour être stratifiée
            plis = list(KFold(n_splits=nb_plis, shuffle=True, random_state=graine).split(X))
    else:
        plis = list(KFold(n_splits=nb_plis, shuffle=True, random_state=graine).split(X))

    lignes = []
    for numero, (idx_train, idx_test) in enumerate(plis, start=1):
        modele = entrainer(nom, params, X.iloc[idx_train], y.iloc[idx_train])
        y_pred = modele.predict(X.iloc[idx_test])
        if probleme == 'Classification':
            mesures = mesures_classification(y.iloc[idx_test], y_pred)
        else:
            mesures = mesures_regression(y.iloc[idx_test], y_pred)
        lignes.append({'Pli': f"Pli {numero}", **mesures})
    return pd.DataFrame(lignes).set_index('Pli')


def comparer_validation_croisee(X, y, params, nb_plis, probleme, graine):
    """Moyenne des mesures en validation croisée, pour chaque algorithme."""
    if probleme == 'Classification':
        algos = {nom: X.columns.tolist() for nom in ALGOS_CLASSIFICATION}
    else:
        meilleure_var = X.corrwith(y).abs().idxmax()
        algos = {'Régression linéaire simple': [meilleure_var],
                 'Régression linéaire multiple': X.columns.tolist()}

    lignes, erreurs = {}, {}
    for nom, variables in algos.items():
        etiquette = f"{nom} ({variables[0]})" if nom == 'Régression linéaire simple' else nom
        try:
            plis = validation_croisee(nom, params, X[variables], y, nb_plis, probleme, graine)
            lignes[etiquette] = plis.mean()
        except ValueError as e:
            erreurs[etiquette] = str(e)
    return pd.DataFrame(lignes).T, erreurs


# =====================================================================
# 6. COMPARAISON DE TOUS LES ALGORITHMES (Train / Test simple)
# =====================================================================

def comparer_classification(X_train, X_test, y_train, y_test, params):
    """Entraîne tous les algorithmes de classification et renvoie leurs mesures."""
    lignes, erreurs = {}, {}
    for nom in ALGOS_CLASSIFICATION:
        try:
            modele = entrainer(nom, params, X_train, y_train)
            lignes[nom] = mesures_classification(y_test, modele.predict(X_test))
        except ValueError as e:
            erreurs[nom] = str(e)
    return pd.DataFrame(lignes).T, erreurs


def comparer_regression(X_train, X_test, y_train, y_test):
    """Régression simple (avec la variable la plus corrélée) vs régression multiple."""
    correlations = X_train.corrwith(y_train).abs()
    meilleure_var = correlations.idxmax()

    simple = LinearRegression().fit(X_train[[meilleure_var]], y_train)
    multiple = LinearRegression().fit(X_train, y_train)

    resultats = pd.DataFrame({
        f'Régression simple ({meilleure_var})':
            mesures_regression(y_test, simple.predict(X_test[[meilleure_var]])),
        'Régression multiple':
            mesures_regression(y_test, multiple.predict(X_test)),
    }).T
    return resultats, meilleure_var
