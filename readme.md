# 🚀 Projet Final — Détection de Fraude
## Guide de déploiement

---

## 📁 Structure des fichiers

```
projet-fraude/
├── .streamlit
├   └─ config.toml
├── app.py                    ← Application Streamlit
├── Dataset.csv               ← Jeu de données (à placer ici)
├── project-final.ipynb ← Notebook complet
├── requirements.txt          ← Dépendances Python
└── README.md                 ← Ce fichier
```

---

## 🖥️ Usage en Local

### 1. Prérequis
- Python 3.9+
- pip

### 2. Installation

```bash
# Cloner ou extraire le projet
cd projet-fraude

# Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Lancer l'application

```bash
streamlit run app.py
```

L'application sera accessible sur → **http://localhost:8501**

---

## 🌐 Déploiement sur Streamlit Cloud

### Étape 1 — Préparer le dépôt GitHub

1. Créer un dépôt GitHub public (ex: `projet-fraude`)
2. Pousser ces fichiers :
   - `app.py`
   - `Dataset.csv`
   - `requirements.txt`

```bash
git init
git add app.py Dataset.csv requirements.txt
git commit -m "Initial commit - Projet Final"
git remote add origin https://github.com/TON_USERNAME/projet-fraude.git
git push -u origin main
```

### Étape 2 — Déployer sur Streamlit Cloud

1. Aller sur [share.streamlit.io](https://share.streamlit.io)
2. Se connecter avec GitHub
3. Cliquer **"New app"**
4. Sélectionner :
   - **Repository** : `TON_USERNAME/projet-fraude`
   - **Branch** : `main`
   - **Main file path** : `app.py`
5. Cliquer **"Deploy!"**

Votre app sera disponible à une URL du type :  
`https://ton-username-projet-fraude-app-xxxxx.streamlit.app`

---

## 📓 Utilisation du Notebook

```bash
# Installer Jupyter si nécessaire
pip install jupyter

# Lancer Jupyter
jupyter notebook Notebook_Projet_Final.ipynb
```

> ⚠️ Assurez-vous que `Dataset.csv` est dans le même dossier que le notebook.

---

## 📦 Contenu du Dashboard

| Section | Description |
|---|---|
| 🎛️ Filtres sidebar | Catégorie, canal, plage horaire, statut |
| 📊 KPIs | Total, fraudes, taux, montant moyen |
| 🥧 Pie chart | Répartition fraude / légitime |
| 📦 Barplot | Volume par catégorie de produit |
| 🕐 Line chart | Volume horaire par statut |
| 📡 Barplot groupé | Volume par canal de paiement |
| 💰 Histogramme log | Distribution des montants |
| 📦 Boxplot | Montants par catégorie |
| 🌞 Sunburst | Catégorie → Canal → Statut |
| 🔵 Scatter | Montant vs Valeur |
| 📋 Tableau | Aperçu des données filtrées |