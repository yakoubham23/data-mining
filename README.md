# Data Mining (Fouille de Données) — Application & TPs

Ce dépôt regroupe les travaux pratiques (TPs 1 à 4), l'application interactive Streamlit de Data Mining, ainsi que tous les **supports d'examen et de soutenance orale** (explication du code ligne par ligne, diaporama PowerPoint et PDF optimisé pour smartphone).

---

## 📱 Documents de Révision pour l'Examen Oral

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
