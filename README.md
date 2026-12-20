# 🏠 Nashville Housing Data Cleaning

Application Streamlit pour nettoyer et préparer le dataset Nashville Housing.

## Lancer l'application en local

Prérequis : installer `uv` si ce n'est pas déjà fait.

```
$ curl -LsSf https://astral.sh/uv/install.sh | sh
```

1. Installer les dépendances

   ```
   $ uv sync
   ```

2. Lancer l'application

   ```
   $ uv run streamlit run streamlit_app.py
   ```

## Déployer sur Streamlit Community Cloud

1. Pousser ce dossier dans un dépôt GitHub.
2. Sur Streamlit Community Cloud, choisir le dépôt et le fichier `streamlit_app.py`.
3. Déployer. `requirements.txt` installe les dépendances (`streamlit`, `pandas`, `numpy`).

Application en ligne : <https://nashville-data-cleaning.streamlit.app>

## Fichiers

- `streamlit_app.py` : l'application complète.
- `requirements.txt` : les dépendances pour Streamlit Community Cloud.
- `pyproject.toml` : les mêmes dépendances pour `uv`.
- `URL.txt` : l'adresse de l'application en ligne.
