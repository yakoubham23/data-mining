# Data Mining (Fouille de Données) — Application & TPs

Ce dépôt regroupe les travaux pratiques (TPs 1 à 4), l'application interactive Streamlit de Data Mining, ainsi que tous les **supports d'examen et de soutenance orale** (explication du code ligne par ligne, diaporama PowerPoint et PDF optimisé pour smartphone).

---

## 📱 Fiches PDF Colorées par Fichier (Spécial Smartphone)

Chaque fichier du projet possède son propre PDF illustré et coloré dans **`pdfs_revision/`** :

| N° | Document PDF | Contenu |
| :---: | :--- | :--- |
| **1** | **[01 — Architecture & Scénario MNIST](pdfs_revision/01_Architecture_et_Scenario_MNIST.pdf)** | Architecture MVC, cycle Streamlit, optimisations `dataset_554.arff` (128 Mo), scénario complet d'examen & pièges. |
| **2** | **[02 — Code `app.py` en détail](pdfs_revision/02_Code_app_py_En_Detail.pdf)** | Explication ligne par ligne de l'interface principale, `session_state`, cache, signatures & prédiction 28×28. |
| **3** | **[03 — Code `atelier.py` en détail](pdfs_revision/03_Code_atelier_py_En_Detail.pdf)** | Prétraitement non-destructif, pile d'historique, Rollback/Undo, `data_editor` & formules dynamiques. |
| **4** | **[04 — Code `preprocessing.py` en détail](pdfs_revision/04_Code_preprocessing_py_En_Detail.pdf)** | Lecture ARFF/CSV + cache `.pkl`, imputation, normalisation, outliers IQR, encodage & ACP. |
| **5** | **[05 — Code `algorithms.py` en détail](pdfs_revision/05_Code_algorithms_py_En_Detail.pdf)** | Modèles Scikit-Learn, calculs manuels (Gini, Entropie, Moindres Carrés) & Validation Croisée K-Fold. |
| **6** | **[06 — Code `charts.py` & `theme.py` en détail](pdfs_revision/06_Code_charts_et_theme_py_En_Detail.pdf)** | Graphiques Matplotlib haute dimension (arbre zoomé, carte 28×28) & injection CSS sombre. |
| **7** | **[07 — Maîtrise Complète du Dataset 554 (MNIST)](pdfs_revision/07_Maitrise_Complete_Dataset_554_MNIST.pdf)** | Origine, images 28×28, statistiques exactes (80.86% de 0, 65 colonnes mortes), comportement des algos & questions spéciales data. |

---

## 📱 Documents Généraux & Diaporama de Soutenance

| Document | Format | Description |
| :--- | :---: | :--- |
| **[Guide Mobile Interactif (Code Ligne par Ligne)](index.html)** | **HTML / Web** | Version responsive optimisée pour smartphone : code coloré (syntax highlighting), accordéons interactifs, 12 questions pièges. |
| **[Guide Mobile Examen (PDF)](Guide_Mobile_Examen.pdf)** | **PDF** | Version PDF stylisée et lisible directement sur téléphone. |
| **[Guide Complet (Markdown)](Guide_Examen_Explication_Code_Ligne_Par_Ligne.md)** | **Markdown** | Explication intégrale ligne par ligne de `app.py` (L. 1 à 580) et `atelier.py`. |
| **[Présentation Soutenance (PowerPoint)](Presentation_Projet_Data_Mining.pptx)** | **PPTX** | 16 diapositives 16:9 widescreen prêtes pour la projection orale. |
| **[Présentation Soutenance (PDF)](Presentation_Projet_Data_Mining.pdf)** | **PDF** | Version PDF de la présentation. |

---

## Structure du Répertoire

- **`projet_fd/`** : Application interactive Streamlit pour la fouille de données (prétraitement avancé, modélisation et visualisations).
- **`tp1/`** : TP1 - Algorithme des $k$ plus proches voisins ($k$-NN) appliqué au jeu de données *Diabetes (Pima Indians)*.
- **`tp2/`** : TP2 - Classification Bayésienne Naïve (Naïve Bayes).
- **`tp3/`** : TP3 - Arbres de décision (C4.5 et CART).
- **`tp4/`** : TP4 - Régression (Régression linéaire simple et multiple).
- **`streamlit_app.py`** & **`requirements.txt`** : Point d'entrée pour le déploiement sur Streamlit Community Cloud.

## Installation & Lancement Local

Pour lancer l'application Streamlit :

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
*(ou `streamlit run projet_fd/app.py`)*
