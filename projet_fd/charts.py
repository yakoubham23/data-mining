"""
charts.py — Tous les graphiques de l'application (matplotlib).
Chaque fonction renvoie une figure, affichée ensuite avec st.pyplot(fig).
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from sklearn.tree import plot_tree

# Style commun à tous les graphiques
plt.rcParams.update({
    'figure.dpi': 110,
    'axes.grid': True,
    'grid.alpha': 0.3,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.titleweight': 'bold',
})
BLEU, ORANGE, ROUGE, VERT = '#2563eb', '#f97316', '#dc2626', '#16a34a'
PALETTE = [BLEU, ORANGE, VERT, '#9333ea', ROUGE, '#0891b2', '#ca8a04']


def definir_theme(sombre):
    """Adapte les couleurs des graphiques au mode clair ou sombre de l'application."""
    if sombre:
        fond, texte, grille = '#0f172a', '#e2e8f0', '#475569'
    else:
        fond, texte, grille = '#ffffff', '#0f172a', '#cbd5e1'
    plt.rcParams.update({
        'figure.facecolor': fond, 'axes.facecolor': fond, 'savefig.facecolor': fond,
        'text.color': texte, 'axes.labelcolor': texte, 'axes.titlecolor': texte,
        'xtick.color': texte, 'ytick.color': texte, 'axes.edgecolor': grille,
        'grid.color': grille, 'legend.facecolor': fond, 'legend.edgecolor': grille,
        'patch.edgecolor': texte,
    })


# =====================================================================
# EXPLORATION
# =====================================================================

def histogramme_boxplot(serie):
    """Histogramme + boxplot d'une colonne numérique."""
    valeurs = serie.dropna()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={'width_ratios': [2, 1]})

    ax1.hist(valeurs, bins=30, color=BLEU, edgecolor='white', alpha=0.85)
    ax1.axvline(valeurs.mean(), color=ROUGE, linestyle='--', label=f'Moyenne = {valeurs.mean():.2f}')
    ax1.axvline(valeurs.median(), color=VERT, linestyle='--', label=f'Médiane = {valeurs.median():.2f}')
    ax1.set_title(f"Distribution de « {serie.name} »")
    ax1.set_ylabel("Effectif")
    ax1.legend()

    ax2.boxplot(valeurs, vert=True, patch_artist=True, widths=0.5,
                boxprops=dict(facecolor='#bfdbfe', color=BLEU),
                medianprops=dict(color=ROUGE, linewidth=2),
                flierprops=dict(marker='o', markerfacecolor=ORANGE, markersize=5, alpha=0.7))
    ax2.set_title("Boxplot (points = outliers)")
    ax2.set_xticks([])
    fig.tight_layout()
    return fig


def barres_categories(serie, titre=None):
    """Diagramme en barres des effectifs de chaque catégorie."""
    effectifs = serie.value_counts().head(20)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    barres = ax.bar(effectifs.index.astype(str), effectifs.values,
                    color=PALETTE[:len(effectifs)] if len(effectifs) <= 7 else BLEU)
    pourcents = effectifs / serie.count() * 100
    ax.bar_label(barres, labels=[f"{n}\n({p:.1f}%)" for n, p in zip(effectifs, pourcents)], fontsize=9)
    ax.set_title(titre or f"Répartition de « {serie.name} »")
    ax.set_ylabel("Effectif")
    ax.set_ylim(0, effectifs.max() * 1.25)
    plt.setp(ax.get_xticklabels(), rotation=30 if len(effectifs) > 4 else 0, ha='right' if len(effectifs) > 4 else 'center')
    fig.tight_layout()
    return fig


def heatmap_correlation(df_numerique):
    """Matrice de corrélation de Pearson avec la valeur dans chaque case."""
    # Si le dataset est à très haute dimension (ex: 784 pixels), limiter aux 25 variables à plus forte variance
    if df_numerique.shape[1] > 30:
        variances = df_numerique.var()
        top_cols = variances.nlargest(25).index
        df_numerique = df_numerique[top_cols]

    corr = df_numerique.corr()
    n = len(corr)
    taille = min(12, max(6, n * 0.45))
    fig, ax = plt.subplots(figsize=(taille + 1.5, taille))
    im = ax.imshow(corr, cmap='coolwarm', vmin=-1, vmax=1)
    ax.set_xticks(range(n), corr.columns, rotation=45, ha='right')
    ax.set_yticks(range(n), corr.columns)
    ax.grid(False)
    if n <= 25:
        for i in range(n):
            for j in range(n):
                r = corr.iloc[i, j]
                ax.text(j, i, f"{r:.2f}", ha='center', va='center', fontsize=7,
                        color='white' if abs(r) > 0.6 else 'black')
    fig.colorbar(im, label='r de Pearson', shrink=0.8)
    ax.set_title("Matrice de corrélation")
    fig.tight_layout()
    return fig


def variance_acp(X, nb_choisi):
    """Part de variance expliquée par chaque composante de l'ACP (+ cumul)."""
    from sklearn.decomposition import PCA
    X_std = (X - X.mean()) / X.std()
    ratios = PCA().fit(X_std).explained_variance_ratio_
    pos = np.arange(1, len(ratios) + 1)

    fig, ax = plt.subplots(figsize=(8, 3.8))
    couleurs = [BLEU if i <= nb_choisi else '#cbd5e1' for i in pos]
    ax.bar(pos, ratios * 100, color=couleurs, label='Variance de la composante')
    ax.plot(pos, np.cumsum(ratios) * 100, marker='o', color=ORANGE, label='Variance cumulée')
    ax.axhline(80, color='gray', linestyle=':', linewidth=1)
    ax.annotate(f"{np.cumsum(ratios)[nb_choisi - 1]:.1%} conservés",
                (nb_choisi, np.cumsum(ratios)[nb_choisi - 1] * 100),
                textcoords='offset points', xytext=(10, -15), color=ORANGE, fontweight='bold')
    ax.set_xticks(pos, [f"CP{i}" for i in pos])
    ax.set_ylabel("% de variance")
    ax.set_ylim(0, 105)
    ax.set_title("Variance expliquée par les composantes")
    ax.legend(loc='center right', fontsize=8)
    fig.tight_layout()
    return fig


# =====================================================================
# CLASSIFICATION
# =====================================================================

def matrice_confusion(cm, classes, titre="Matrice de confusion"):
    fig, ax = plt.subplots(figsize=(1.3 * len(classes) + 3, 1.1 * len(classes) + 2.5))
    ax.imshow(cm, cmap='Blues')
    ax.grid(False)
    for i in range(len(classes)):
        for j in range(len(classes)):
            ax.text(j, i, cm[i, j], ha='center', va='center', fontsize=16, fontweight='bold',
                    color='white' if cm[i, j] > cm.max() / 2 else 'black')
    noms = [str(c) for c in classes]
    ax.set_xticks(range(len(classes)), noms, rotation=20 if len(classes) > 2 else 0)
    ax.set_yticks(range(len(classes)), noms)
    ax.set_xlabel("Classe prédite")
    ax.set_ylabel("Classe réelle")
    ax.set_title(titre)
    fig.tight_layout()
    return fig


def courbe_k(accuracies, k_choisi):
    """Accuracy du k-NN en fonction de k."""
    meilleur_k = accuracies.idxmax()
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.plot(accuracies.index, accuracies.values, marker='o', color=BLEU, markersize=5)
    ax.scatter([meilleur_k], [accuracies.max()], s=160, color=VERT, zorder=5,
               label=f"Meilleur k = {meilleur_k} ({accuracies.max():.1%})")
    if k_choisi in accuracies.index:
        ax.scatter([k_choisi], [accuracies[k_choisi]], s=110, color=ORANGE, zorder=6,
                   marker='D', label=f"k choisi = {k_choisi} ({accuracies[k_choisi]:.1%})")
    ax.set_xlabel("Nombre de voisins k")
    ax.set_ylabel("Accuracy (test)")
    ax.set_title("Accuracy du k-NN selon la valeur de k")
    ax.legend()
    fig.tight_layout()
    return fig


def arbre_decision(modele, variables, profondeur_affichee=None):
    """Dessin de l'arbre de décision adapté pour éviter tout chevauchement."""
    nb_classes = len(modele.classes_)
    if profondeur_affichee is None:
        profondeur_affichee = 2 if nb_classes > 4 else 4
    profondeur = min(modele.get_depth(), profondeur_affichee)
    
    # Largeur et proportions adaptées au nombre de classes et de nœuds
    largeur = min(32, max(14, (5 if nb_classes > 4 else 3.5) * (2 ** min(profondeur, 4))))
    hauteur = max(5, 3.0 * (profondeur + 1))
    fig, ax = plt.subplots(figsize=(largeur, hauteur), dpi=130)
    plot_tree(modele, feature_names=list(variables), class_names=[str(c) for c in modele.classes_],
              filled=True, rounded=True, fontsize=9 if profondeur <= 3 else 7,
              max_depth=profondeur_affichee, impurity=True,
              proportion=(nb_classes > 4), precision=2, ax=ax)
    fig.tight_layout()
    return fig


def importance_variables(modele, variables):
    importances = np.array(modele.feature_importances_)
    ordre = np.argsort(importances)
    if len(variables) > 20:
        # Pour les datasets à haute dimension, n'afficher que le Top 15
        ordre = ordre[-15:]
        titre = "Top 15 des variables les plus importantes dans l'arbre"
    else:
        titre = "Importance des variables dans l'arbre"

    fig, ax = plt.subplots(figsize=(8, max(3.5, 0.42 * len(ordre))))
    ax.barh(np.array(variables)[ordre], importances[ordre], color=BLEU)
    ax.set_xlabel("Importance (réduction d'impureté)")
    ax.set_title(titre)
    fig.tight_layout()
    return fig


def carte_importance_mnist(modele):
    """Pour 784 pixels : dessine la carte de chaleur 28x28 des pixels importants."""
    importances = np.array(modele.feature_importances_).reshape(28, 28)
    fig, ax = plt.subplots(figsize=(4.5, 4))
    im = ax.imshow(importances, cmap='inferno')
    ax.set_title("Pixels utilisés par l'arbre (28×28)")
    ax.set_xticks([])
    ax.set_yticks([])
    fig.colorbar(im, ax=ax, shrink=0.8, label='Importance')
    fig.tight_layout()
    return fig


# =====================================================================
# RÉGRESSION
# =====================================================================

def droite_regression(x_train, y_train, x_test, y_test, a, b):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(x_train, y_train, s=18, alpha=0.5, color=BLEU, label='Training Set')
    ax.scatter(x_test, y_test, s=28, color=ORANGE, edgecolor='black', linewidth=0.4,
               label='Testing Set')
    xs = np.linspace(min(x_train.min(), x_test.min()), max(x_train.max(), x_test.max()), 100)
    ax.plot(xs, a * xs + b, color=ROUGE, linewidth=2.5, label=f"Y = {a:.3f} × X {b:+.3f}")
    ax.set_xlabel(x_train.name)
    ax.set_ylabel(y_train.name)
    ax.set_title(f"Régression linéaire simple : {y_train.name} en fonction de {x_train.name}")
    ax.legend()
    fig.tight_layout()
    return fig


def reel_vs_predit(y_test, y_pred, r2):
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    mini = min(np.min(y_test), np.min(y_pred))
    maxi = max(np.max(y_test), np.max(y_pred))
    ax.scatter(y_test, y_pred, s=30, alpha=0.75, color=BLEU, edgecolor='black', linewidth=0.3)
    ax.plot([mini, maxi], [mini, maxi], '--', color='gray', label='Prédiction parfaite')
    ax.set_xlabel("Valeur réelle")
    ax.set_ylabel("Valeur prédite")
    ax.set_title(f"Réel vs prédit (R² = {r2:.3f})")
    ax.legend()
    fig.tight_layout()
    return fig


def residus(y_test, y_pred):
    erreurs = np.asarray(y_test) - np.asarray(y_pred)
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    ax.hist(erreurs, bins=25, color=ORANGE, edgecolor='white')
    ax.axvline(0, color='black', linestyle='--')
    ax.set_xlabel("Erreur (réel − prédit)")
    ax.set_ylabel("Effectif")
    ax.set_title("Distribution des erreurs (résidus)")
    fig.tight_layout()
    return fig


def influence_coefficients(effets):
    """Effet de chaque variable (coefficient × écart-type)."""
    effets = effets.sort_values()
    fig, ax = plt.subplots(figsize=(8, max(3, 0.45 * len(effets))))
    ax.barh(effets.index, effets.values, color=[ROUGE if e < 0 else BLEU for e in effets])
    ax.axvline(0, color='black', linewidth=0.8)
    ax.set_xlabel("Variation de Y pour une hausse d'un écart-type")
    ax.set_title("Influence de chaque variable")
    fig.tight_layout()
    return fig


# =====================================================================
# COMPARAISON
# =====================================================================

def barres_plis(valeurs, mesure):
    """Valeur de la mesure sur chaque pli de la validation croisée."""
    fig, ax = plt.subplots(figsize=(9, 3.5))
    barres = ax.bar(valeurs.index, valeurs.values, color=BLEU)
    ax.bar_label(barres, fmt='%.3f', fontsize=9)
    ax.axhline(valeurs.mean(), color=ROUGE, linestyle='--', label=f"Moyenne = {valeurs.mean():.3f}")
    ax.set_ylabel(mesure)
    ax.set_title(f"{mesure} sur chaque pli")
    ax.legend(loc='lower right')
    fig.tight_layout()
    return fig


def barres_comparaison(resultats, titre):
    """Barres groupées : une couleur par algorithme, un groupe par mesure."""
    mesures = list(resultats.columns)
    n_algos = len(resultats)
    largeur = 0.8 / n_algos
    pos = np.arange(len(mesures))

    fig, ax = plt.subplots(figsize=(11, 4.8))
    for i, (algo, ligne) in enumerate(resultats.iterrows()):
        barres = ax.bar(pos + (i - (n_algos - 1) / 2) * largeur, ligne.values, largeur,
                        label=algo, color=PALETTE[i % len(PALETTE)])
        ax.bar_label(barres, fmt='%.2f', fontsize=7.5)
    ax.set_xticks(pos, mesures)
    ax.set_title(titre)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=min(n_algos, 3), frameon=False)
    fig.tight_layout()
    return fig
