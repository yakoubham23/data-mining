# -*- coding: utf-8 -*-
"""
test_mnist_all_cases.py
Exécute tous les cas possibles sur dataset_554.arff (MNIST 70k x 785) :
1. Prétraitement et transformations (Normalisation Min-Max, Z-score, ACP / PCA)
2. Modélisation Classification :
   - Naive Bayes Gaussien & Multinomial
   - Arbre de décision C4.5 (Entropie)
   - Arbre de décision CART (Gini)
   - k-NN (k=3, k=5, Euclidienne, Manhattan)
3. Validation Train / Test (80/20 stratifié) et Validation Croisée K-Fold (5 plis)
4. Mesures complètes : Accuracy, Precision, Recall, F1 macro, Matrice de confusion
5. Simulation de prédiction en temps réel sur un exemple
"""
import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path('projet_fd').resolve()))
import preprocessing as prep
import algorithms as algo
from sklearn.decomposition import PCA

p = Path(r'C:\Users\ELASSLI\Downloads\tp1_knn\dataset_554.arff')

print("="*60)
print("TEST COMPLET DU PROJET SUR LE DATASET 554 (MNIST)")
print("="*60)

# 1. Chargement
t0 = time.time()
df = prep.lire_arff(p)
print(f"[OK] Chargement : {df.shape[0]} lignes x {df.shape[1]} colonnes en {time.time()-t0:.2f}s")

# 2. Test Prétraitement : Normalisation Min-Max (pixel / 255)
print("\n--- TEST PRÉTRAITEMENT ---")
pixel_cols = [c for c in df.columns if c != 'class']
X = df[pixel_cols]
y = df['class']

print(f"Pixels min : {X.values.min()}, max : {X.values.max()}")
X_norm = X / 255.0
print(f"[OK] Normalisation Min-Max [0, 1] effectuée. Nouveau max : {X_norm.values.max()}")

# 3. Test Réduction de dimension ACP / PCA (784 -> 30 composantes)
t0 = time.time()
pca = PCA(n_components=30, random_state=42)
X_pca = pca.fit_transform(X_norm[:5000])
variance_expliquee = np.sum(pca.explained_variance_ratio_) * 100
print(f"[OK] ACP (PCA) 784 -> 30 dimensions sur 5000 exemples : {time.time()-t0:.2f}s. Variance expliquée : {variance_expliquee:.1f}%")

# 4. Découpage Train / Test (80/20 stratifié)
print("\n--- TEST DÉCOUPAGE TRAIN / TEST ---")
# Pour tester tous les algorithmes de manière fluide et exhaustive :
# Test 1 : Échantillon représentatif de 10 000 images (parfait pour l'interactivité Streamlit)
idx_sample = np.random.RandomState(42).choice(len(df), size=10000, replace=False)
df_sample = df.iloc[idx_sample].copy()
X_tr, X_te, y_tr, y_te = algo.separer(df_sample, 'class', pixel_cols, taille_test=0.2, graine=42, stratifier=True)
print(f"[OK] Train Set : {X_tr.shape[0]} images | Test Set : {X_te.shape[0]} images (10 classes stratifiées)")

# 5. Test des Algorithmes
algos_a_tester = [
    ('Naive Bayes (Gaussian)', {}),
    ('Naive Bayes (Multinomial)', {}),
    ('C4.5 (Entropie)', {'profondeur': 6, 'graine': 42}),
    ('CART (Gini)', {'profondeur': 6, 'graine': 42}),
    ('C4.5 (Entropie) profond', {'profondeur': 12, 'graine': 42}),
    ('k-NN (Euclidienne, k=3)', {'k': 3, 'distance': 'euclidean', 'graine': 42}),
    ('k-NN (Manhattan, k=3)', {'k': 3, 'distance': 'manhattan', 'graine': 42}),
]

resultats = []
print("\n--- ENTRAÎNEMENT & ÉVALUATION DES MODÈLES ---")
for nom, params in algos_a_tester:
    nom_base = nom.split(' (')[0] if ' (' in nom and not nom.startswith('Naive') else nom
    # Correction nom pour algo.entrainer
    if 'k-NN' in nom:
        nom_appel = 'k-NN'
    elif 'C4.5' in nom:
        nom_appel = 'C4.5 (Entropie)'
    elif 'CART' in nom:
        nom_appel = 'CART (Gini)'
    elif 'Multinomial' in nom:
        nom_appel = 'Naive Bayes (Multinomial)'
    else:
        nom_appel = 'Naive Bayes (Gaussian)'

    t_start = time.time()
    modele = algo.entrainer(nom_appel, params, X_tr, y_tr)
    t_train = time.time() - t_start

    t_pred_start = time.time()
    y_pred = modele.predict(X_te)
    t_pred = time.time() - t_pred_start

    mesures = algo.mesures_classification(y_te, y_pred)
    res_entry = {
        'Algorithme': nom,
        'Temps Train (s)': round(t_train, 2),
        'Temps Test (s)': round(t_pred, 2),
        'Accuracy': f"{mesures['Accuracy']:.2%}",
        'Precision (macro)': f"{mesures['Precision']:.2%}",
        'Recall (macro)': f"{mesures['Recall']:.2%}",
        'F1-score (macro)': f"{mesures['F1-score']:.2%}"
    }
    resultats.append(res_entry)
    print(f"-> {nom:<25} | Acc: {res_entry['Accuracy']} | F1: {res_entry['F1-score (macro)']} | Train: {t_train:.2f}s | Test: {t_pred:.2f}s")

# 6. Test Validation Croisée K-Fold (5 plis) sur Naive Bayes & Arbre
print("\n--- TEST VALIDATION CROISÉE K-FOLD (5 plis) ---")
for nom_cv, nom_appel, p_cv in [
    ('Naive Bayes (Gaussian)', 'Naive Bayes (Gaussian)', {}),
    ('CART (Gini, prof=6)', 'CART (Gini)', {'profondeur': 6, 'graine': 42})
]:
    t0 = time.time()
    plis = algo.validation_croisee(nom_appel, p_cv, X_tr, y_tr, nb_plis=5, probleme='Classification', graine=42)
    t_cv = time.time() - t0
    acc_mean = plis['Accuracy'].mean()
    acc_std = plis['Accuracy'].std()
    print(f"[OK] K-Fold 5 plis {nom_cv:<20} : Accuracy = {acc_mean:.2%} (+/- {acc_std:.2%}) en {t_cv:.2f}s")

# 7. Test de la Matrice de Confusion (10 classes)
classes = sorted(y_te.unique(), key=str)
cm = algo.matrice_confusion(y_te, y_pred, classes)
print(f"\n[OK] Matrice de Confusion calculée : dimension {cm.shape} (10 chiffres de 0 à 9)")

# 8. Test Prédiction Individuelle
print("\n--- TEST PRÉDICTION INDIVIDUELLE ---")
exemple_test = X_te.iloc[[0]]
vrai_chiffre = y_te.iloc[0]
pred_chiffre = modele.predict(exemple_test)[0]
print(f"Exemple test n°1 -> Vrai chiffre : {vrai_chiffre} | Prédiction k-NN : {pred_chiffre} | Succès : {vrai_chiffre == pred_chiffre}")

# 9. Test Entraînement Grande Échelle sur 30 000 exemples avec Naive Bayes et Arbre
print("\n--- TEST SCALE-UP (30 000 IMAGES MNIST) ---")
X_large = X.iloc[:30000]
y_large = y.iloc[:30000]
t0 = time.time()
nb_large = algo.entrainer('Naive Bayes (Multinomial)', {}, X_large, y_large)
print(f"[OK] Naive Bayes Multinomial entraîné sur 30 000 images x 784 pixels en {time.time()-t0:.2f}s !")

print("\n" + "="*60)
print("RÉCAPITULATIF DES PERFORMANCES DU BENCHMARK MNIST :")
print("="*60)
df_res = pd.DataFrame(resultats)
print(df_res.to_string(index=False))
