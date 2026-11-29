# Guide de Soutenance & Examen Oral — Data Mining (Streamlit)

> **Application Interactive de Fouille de Données**  
> *Auteurs : Hamraras Yakoub & Zeghib Abdennour*  
> *Dépôt GitHub : [github.com/yakoubham23/data-mining](https://github.com/yakoubham23/data-mining)*

---

## 1. Vue d'Ensemble & Architecture du Projet

L'application est un tableau de bord complet de **Fouille de Données (Data Mining)** développé en Python avec **Streamlit**. Elle synthétise l'ensemble des notions théoriques et pratiques des TP1 à TP4 :
- **TP1 (k-NN)** : Classification par vote majoritaire des $k$ plus proches voisins, choix de métriques de distance (Euclidienne, Manhattan) et impact de la normalisation.
- **TP2 (Naive Bayes)** : Classification probabiliste bayésienne naïve (Gaussienne pour les variables continues, Multinomiale pour les comptages), calcul des probabilités *a priori* et conditionnelles.
- **TP3 (Arbres de décision)** : Arbres CART (indice d'impureté de Gini) et C4.5 (entropie de Shannon et gain d'information), élagage par `max_depth` et calcul explicite de l'impureté à la racine.
- **TP4 (Régression linéaire)** : Régression linéaire simple (formule manuelle des moindres carrés comparée à scikit-learn) et multiple, analyse des résidus et standardisation des coefficients (+1 écart-type).
- **Projet Global (Atelier)** : Pipeline interactif de prétraitement non-destructif avec historique complet et capacité d'annulation (Undo / Rollback).

### Architecture Modulaire des Fichiers
| Fichier | Rôle dans l'Architecture | Responsabilité |
| :--- | :--- | :--- |
| **`app.py`** | Chef d'orchestre | Menu de navigation, état `st.session_state`, pages 1, 2, 4 et 5. |
| **`atelier.py`** | Page 3 (Atelier) | Nettoyage, normalisation, encodage, édition directe, historique annulable. |
| **`preprocessing.py`** | Moteur de traitement | Fonctions pures de transformation de données sans effet de bord. |
| **`algorithms.py`** | Moteur algorithmique | Entraînement des modèles, calculs manuels (moindres carrés, Gini, entropie), K-Fold. |
| **`charts.py`** | Moteur graphique | Génération des figures Matplotlib (mode clair et sombre). |
| **`theme.py`** | Gestion de style | Injection de règles CSS personnalisées pour l'interface. |

---

## 2. Le Fonctionnement Interne de Streamlit (Crucial pour l'Examen)

### Le Cycle d'Exécution ("Re-run")
Dans Streamlit, **tout le script s'exécute de haut en bas à chaque interaction utilisateur** (clic sur un bouton, déplacement d'un slider, sélection d'une option).
- **Conséquence :** Les variables Python standard sont recréées à chaque fois.
- **Solution :** Utilisation de `st.session_state`, un dictionnaire persistant en mémoire vive côté serveur lié à la session du navigateur.

### Les Clés Globales de `st.session_state`
- `st.session_state.df` : Le DataFrame actif de travail (modifié par l'Atelier).
- `st.session_state.df_original` : La copie brute du dataset importé (permet de réinitialiser instantanément les données).
- `st.session_state.nom` : Nom du fichier ou du dataset en cours.
- `st.session_state.historique` : Liste des étapes de prétraitement effectuées (pile pour l'annulation).
- `st.session_state.derniere_op` : Données avant/après sur la dernière colonne modifiée (pour comparaison).
- `st.session_state.resultat` : Dictionnaire contenant le dernier modèle entraîné, ses prédictions et sa signature.

---

## 3. Explication Ligne par Ligne de l'Interface (`app.py`)

### Lignes 1 à 35 : Imports et Configuration Initiale
- **Lignes 1-12** : Docstring décrivant la finalité de l'application et la liste des 5 pages.
- **Ligne 13** : `from pathlib import Path` — Manipulation propre et multiplateforme des chemins de fichiers.
- **Lignes 15-20** : Imports de `matplotlib.pyplot`, `numpy`, `pandas`, `streamlit` et des datasets d'exemple Scikit-Learn (`load_iris`, `load_diabetes`).
- **Lignes 21-25** : Imports de nos modules métier (`algo`, `atelier`, `charts`, `prep`, `theme`).
- **Ligne 27** : `DOSSIER = Path(__file__).parent` — Détermine le répertoire absolu du fichier. Garantit que le chargement relatif des datasets fonctionne quel que soit le dossier de lancement dans la console.
- **Ligne 29** : `st.set_page_config(...)` — Définit le titre de la page web, l'icône favicon et le mode `layout="wide"`. **Obligatoirement la première commande Streamlit appelée**.
- **Lignes 33-34** : Application du thème clair/sombre et affichage du bouton interrupteur.

### Lignes 41 à 80 : Fonctions Utilitaires & Gestion d'État
- **Lignes 41-44 (`afficher(fig)`)** :
  - `st.pyplot(fig, use_container_width=True)` : Affiche le graphique dans l'interface.
  - `plt.close(fig)` : **Question d'examen fréquente** : Ferme explicitement la figure Matplotlib pour libérer la mémoire RAM et éviter les fuites de mémoire (*Memory Leaks*).
- **Lignes 47-55 (`definir_dataset(df, nom)`)** :
  - `st.session_state.df_original = df.copy()` : Copie indépendante du dataset brut.
  - `st.session_state.df = df.copy()` : Initialisation du dataset de travail.
  - `st.session_state.historique = []` : Réinitialisation de la pile d'historique.
  - `st.session_state.resultat = None` : Invalidation du modèle précédent.
- **Lignes 57-68 (`@st.cache_data def dataset_exemple(nom)`)** :
  - Décorateur `@st.cache_data` : Met en cache le résultat de lecture pour éviter de recharger le disque dur à chaque interaction utilisateur.
- **Lignes 73-79 (`if 'df' not in st.session_state:`)** :
  - Initialisation défensive au premier démarrage. Sans cette condition, l'état serait réécrasé à `None` à chaque clic.

### Lignes 85 à 110 : Barre Latérale (Sidebar) et Navigation
- **Ligne 85 (`with st.sidebar:`)** : Encapsule les éléments dans le panneau latéral escamotable.
- **Lignes 88-91 (`st.radio`)** : Navigation entre les 5 pages.
  - `format_func=lambda p: p.replace('.', '\\.', 1)` : Échappe le point pour éviter que Markdown ne l'interprète comme une balise de liste HTML `<ol>`.
- **Lignes 99-101** : Affiche en direct le nom du fichier, les dimensions (`df.shape[0]` lignes, `df.shape[1]` colonnes) et le nombre d'opérations appliquées.
- **Lignes 103-105 (`st.download_button`)** : Exporte le DataFrame actif au format CSV en encodage UTF-8 sans l'index.
- **Lignes 106-108** : Bouton de réinitialisation qui restaure `df_original` et appelle `st.rerun()`.

### Lignes 115 à 162 : Page 1 — Chargement des Données
- **Lignes 122-123 (`st.file_uploader`)** : Drag & drop acceptant CSV, TXT, ARFF (Weka) et XLSX (Excel).
- **Ligne 125** : `if fichier is not None and st.session_state.get('fichier_charge') != (fichier.name, fichier.size):` — Mémorise le tuple `(nom, taille)` pour ne charger le fichier qu'une seule fois, protégeant ainsi les prétraitements ultérieurs d'un écrasement intempestif.
- **Lignes 126-134** : Structure `try...except...else`. **Pourquoi `st.rerun()` est dans le `else` ?** `st.rerun()` fonctionne en levant une exception interne (`RerunException`). Si elle était dans le `try`, le `except Exception:` l'intercepterait comme une erreur et afficherait un faux message d'échec !
- **Lignes 156-160** : Métriques clés (`st.metric`) : Lignes, Colonnes, Valeurs manquantes (`df.isnull().sum().sum()`), et visualisation des 100 premières lignes.

### Lignes 167 à 214 : Page 2 — Exploration Statistique (EDA)
- **Ligne 170** : Extraction des colonnes quantitatives par `prep.est_numerique()`.
- **Lignes 178-180 (`st.tabs`)** : 4 onglets :
  1. *Colonnes* : Type, valeurs renseignées, % de manquants et cardinalité.
  2. *Statistiques* : `df[numeriques].describe().T` affichant moyenne, médiane, écart-type, min, max.
  3. *Graphiques* : Histogramme KDE + Boxplot pour les variables continues, barres de comptage pour les variables qualitatives. Détection des outliers par la méthode IQR ($Q_1 - 1.5 \times IQR$, $Q_3 + 1.5 \times IQR$) et comptage des zéros.
  4. *Corrélations* : Heatmap de corrélation de Pearson pour analyser la colinéarité.

### Lignes 219 à 262 : Paramétrage Partagé Train / Test
- **Ligne 224** : Pré-sélectionne la variable cible probable via `prep.index_cible_probable(df)`.
- **Ligne 225** : Détection automatique du type de problème (Classification si non-numérique ou $\leq 10$ modalités, Régression sinon).
- **Lignes 234-241** : Découpage Train / Test réglable (slider part de test de 10% à 50%, graine `random_state=42` pour la reproductibilité, case à cocher pour la stratification).
- **Lignes 250-256** : Bloc de sécurité vérifiant l'absence de valeurs manquantes ou de texte non encodé avant d'autoriser l'apprentissage.

### Lignes 267 à 334 : Page 4 — Algorithmes & Entraînement
- **Lignes 280-300** : Panneau d'hyperparamètres dynamique selon l'algorithme ($k$ et distance pour k-NN ; élagage et `max_depth` pour C4.5/CART ; choix de la variable $X$ unique pour la régression simple).
- **Ligne 301-302 (La Signature de Validité)** :
  `signature = (nom, str(params), str(p), len(historique), df.shape)`
  Garantit que si l'utilisateur modifie un paramètre sans cliquer sur "Lancer l'algorithme", les anciens résultats sont immédiatement masqués pour éviter toute incohérence.
- **Lignes 304-315** : Séparation des données, entraînement via `algo.entrainer(...)`, prédiction sur $X_{test}$ et enregistrement du résultat dans `st.session_state.resultat`.
- **Ligne 324-326** : Avertissement pédagogique sur le *Data Leakage* (la normalisation a été réalisée sur l'ensemble des données avant le split).

### Lignes 335 à 359 : Validation Croisée K-Fold
- Encapsulée dans un `st.expander` pour un affichage propre.
- Découpe en $K$ plis (`StratifiedKFold` en classification, `KFold` en régression).
- Calcule et affiche la moyenne et l'écart-type ($\pm \sigma$) des performances pour évaluer la robustesse du modèle.

### Lignes 360 à 425 : Affichage des Résultats de Classification
- **Lignes 365-367** : Affichage des 4 métriques : Accuracy, Precision, Recall, F1-score (macro).
- **Lignes 374-375** : Matrice de confusion interactive.
- **Lignes 387-394 (k-NN)** : Courbe d'accuracy de $k=1$ à 30 pour visualiser le compromis biais/variance.
- **Lignes 396-407 (Naive Bayes)** : Affichage des probabilités *a priori* $P(C)$ et des moyennes $\mu$ des lois normales par classe.
- **Lignes 410-424 (Arbres C4.5 / CART)** : Affichage de la formule $\LaTeX$ de l'impureté (Gini ou Entropie de Shannon), valeur calculée à la racine, tracé de l'arbre et importance relative des variables.

### Lignes 426 à 470 : Affichage des Résultats de Régression
- Métriques d'erreur : MAE, MSE, RMSE, et coefficient $R^2$.
- **Régression simple** : Équation $Y = aX + b$, tableau comparant les moindres carrés manuels avec scikit-learn, et tracé de la droite sur les données Train/Test.
- **Régression multiple** : Équation complète, tableau des effets standardisés ($b_i \times \sigma_i$), nuage Réel vs Prédit et graphique d'analyse des résidus.

### Lignes 471 à 487 : Formulaire de Prédiction Interactive
- Utilisation de `st.form` pour ne déclencher le calcul que lors du clic sur le bouton de soumission.
- Valeurs pré-remplies avec la moyenne des variables pour une saisie rapide.

### Lignes 490 à 564 : Page 5 — Comparaison et Benchmarking
- Évalue tous les modèles compatibles sur le même découpage ou en validation croisée $K$-fold.
- Surligne automatiquement en vert la meilleure valeur de chaque métrique.
- Décerné le trophée 🏆 du meilleur modèle selon le F1-score ou le $R^2$.

### Lignes 569 à 580 : Routeur Final
- Dictionnaire associant chaque page à sa fonction (`Table Dispatcher`).
- Redirection automatique si aucune donnée n'est chargée.

---

## 4. Les 10 Questions Pièges Incontournables de l'Examen Oral

1. **Pourquoi utilise-t-on `st.session_state` plutôt que des variables globales Python ?**
   *Réponse :* Parce que Streamlit ré-exécute le script entier à chaque interaction. Les variables globales sont recréées à chaque tour. Seul `st.session_state` persiste dans la mémoire de session.

2. **Pourquoi normaliser avant le k-NN et pas pour un Arbre de décision ?**
   *Réponse :* Le k-NN se base sur des distances géométriques sensibles aux échelles de grandeur. Les arbres testent des seuils univariés indépendants de l'échelle ($X_i \leq s$).

3. **Qu'est-ce que le Data Leakage dans votre projet ?**
   *Réponse :* Si on normalise tout le dataset dans l'Atelier avant de séparer Train et Test, les statistiques du Test ont influencé le Train. En production, le scaler doit être ajusté uniquement sur le Train Set (`fit`) puis appliqué sur le Test (`transform`).

4. **Pourquoi l'Accuracy est-elle trompeuse sur des données déséquilibrées ?**
   *Réponse :* Avec 95% de classe 0 et 5% de classe 1, un modèle prédisant toujours 0 aura 95% d'accuracy mais sera incapable de détecter la classe 1. Le F1-score est indispensable pour mesurer l'équilibre précision/rappel.

5. **Pourquoi placer `st.rerun()` en dehors du bloc `try/except` ?**
   *Réponse :* `st.rerun()` fonctionne en levant une exception interne (`RerunException`). Si elle est placée dans un `try:`, elle est interceptée par `except Exception:` comme un bug.

6. **Comment fonctionne la détection des outliers par l'IQR ?**
   *Réponse :* On calcule $IQR = Q_3 - Q_1$. Les bornes de Tukey sont $[Q_1 - 1.5 \times IQR, Q_3 + 1.5 \times IQR]$. Toute valeur hors de cet intervalle est considérée comme aberrante.

7. **Pourquoi utiliser `st.form` pour la prédiction d'un exemple ?**
   *Réponse :* Pour éviter qu'un re-run ne soit déclenché à chaque chiffre modifié dans les champs de saisie. Le calcul n'est lancé qu'à la validation du formulaire.

8. **Quelle est la différence entre C4.5 et CART ?**
   *Réponse :* CART construit des arbres binaires basés sur l'impureté de Gini ($1 - \sum p_i^2$). C4.5 utilise l'Entropie de Shannon ($-\sum p_i \log_2 p_i$) et le Gain d'Information normalisé.

9. **À quoi sert le paramètre `random_state` ?**
   *Réponse :* Il initialise la graine du générateur pseudo-aléatoire, garantissant la reproductibilité stricte des découpages et des modèles lors de la soutenance.

10. **Quelle est la différence entre K-Fold standard et Stratified K-Fold ?**
    *Réponse :* `StratifiedKFold` garantit que chaque pli conserve exactement la même proportion de chaque classe que le jeu de données d'origine, évitant les plis sans représentants d'une classe minoritaire.
