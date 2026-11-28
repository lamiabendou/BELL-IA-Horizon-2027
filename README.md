# BELL’IA — Horizon 2027

BELL’IA est un prototype Streamlit pour les métiers de la construction. Il montre comment structurer les notes de visite de chantier et assister le contrôle des factures à l’aide de règles déterministes. L’application est en français et le jeu de démonstration est fictif.

## Fonctionnalités

| Module | Parcours |
| --- | --- |
| Tableau de bord | Indicateurs prévisionnels, répartition interactive des gains et du temps, comparaison des cas d’usage. Les estimations du scénario réaliste en régime stabilisé restent à confirmer lors d’un pilote. |
| Comptes rendus | Saisie des observations, classification par libellés, relecture, édition et téléchargement Word après validation humaine. |
| Factures | Import TXT, extraction des champs, correction du tableau, contrôles de cohérence et de doublons, pré-imputation et export Excel après validation humaine. |
| Gouvernance | État des mesures, matrice d’habilitations proposée et périmètre d’une future mise en production. |

Le module factures contient quatre scénarios prêts à charger. La facture correcte est complète et équilibrée. Les autres exemples montrent un écart de 100 €, une référence connue de l’historique fictif ou des champs manquants. Toute modification des données ou de la catégorie impose une nouvelle validation.

## Installation locale

Utilisez **Python 3.12** et ouvrez le dossier du dépôt dans un terminal. Les commandes suivantes installent les dépendances dans le dossier local `.venv`.

**macOS et Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -E -m pip install -r requirements.txt
.venv/bin/python -E -m streamlit run app.py --server.address 127.0.0.1
```

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -E -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -E -m streamlit run app.py --server.address 127.0.0.1
```

Ouvrez [l’application locale](http://127.0.0.1:8501). Dans VS Code, choisissez l’interpréteur de `.venv` via **Python: Select Interpreter**. Si un terminal utilise Anaconda, conservez le chemin explicite vers `.venv`. Si un tableau remonte une erreur PyArrow, vérifiez la provenance du paquet avec `<python-de-.venv> -E -c "import pyarrow; print(pyarrow.__file__)"`. Le chemin doit se trouver sous `.venv`.

## Streamlit Community Cloud

Depuis le compte GitHub propriétaire du dépôt, connectez-vous à [Streamlit Community Cloud](https://share.streamlit.io/) puis sélectionnez **Create app**.

- **Repository** · `lamiabendou/BELLIA-Horizon-2027`
- **Branch** · `main`
- **Main file path** · `app.py`
- **Advanced settings** · Python **3.12**. Laissez **Secrets** vide.

Cliquez sur **Deploy**. Le service installe les versions fixées dans `requirements.txt` et lit le thème dans `.streamlit/config.toml`. Après le démarrage, ouvrez les quatre modules, vérifiez les tableaux et effectuez un téléchargement Word et Excel sur données fictives. [Documentation officielle de déploiement](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## Architecture

| Chemin | Rôle |
| --- | --- |
| `app.py` | Point d’entrée, navigation et état de session |
| `modules/` | Écrans, règles métier et génération des fichiers bureautiques |
| `data/demo.py` | Exemples fictifs et hypothèses affichées |
| `assets/theme.css`, `.streamlit/config.toml` | Interface et configuration Streamlit |
| `requirements.txt` | Dépendances Python fixées, dont PyArrow et Protobuf |

## Limites

L’extraction accepte des fichiers TXT d’au plus 1 Mo, avec un champ par ligne de la forme `Libellé : valeur`. La validation est déclarative et les brouillons restent en mémoire pendant la session. Sur Community Cloud, les données soumises sont traitées par le serveur d’hébergement. Utilisez uniquement des données fictives. Le prototype ne fournit ni OCR, ni IA générative, ni authentification métier, ni contrôle d’accès applicatif, ni journal d’audit persistant.
