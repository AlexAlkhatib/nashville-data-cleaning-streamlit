# ============================================================
# STREAMLIT APP - NASHVILLE HOUSING DATA CLEANING
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. CONFIGURATION DE LA PAGE
# ------------------------------------------------------------

st.set_page_config(
    page_title="Nashville Housing Data Cleaning",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Nashville Housing Data Cleaning")

st.write(
    "Cette application permet de nettoyer et préparer le dataset "
    "Nashville Housing. Le dataset original est chargé automatiquement "
    "depuis GitHub. Vous pouvez ensuite consulter et télécharger "
    "les données nettoyées."
)

st.divider()


# ------------------------------------------------------------
# 2. CHARGEMENT AUTOMATIQUE DU DATASET DEPUIS GITHUB
# ------------------------------------------------------------

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "AlexAlkhatib/nashville-data-cleaning/"
    "main/data/Nashville_Housing_Data_for_Data_Cleaning.csv"
)


@st.cache_data
def load_data():

    df = pd.read_csv(DATA_URL, low_memory=False)

    return df


# Chargement des données

try:

    with st.spinner("Chargement du dataset depuis GitHub..."):

        df = load_data()

    st.success("Dataset chargé automatiquement depuis GitHub !")

except Exception as e:

    st.error(f"Erreur lors du chargement du dataset : {e}")

    st.stop()


# ------------------------------------------------------------
# 3. APERÇU DES DONNÉES ORIGINALES
# ------------------------------------------------------------

st.header("📂 Dataset original")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Nombre de lignes", df.shape[0])

with col2:
    st.metric("Nombre de colonnes", df.shape[1])

with col3:
    st.metric(
        "Valeurs manquantes",
        int(df.isnull().sum().sum())
    )

st.subheader("Aperçu des données originales")

st.dataframe(
    df.head(10),
    use_container_width=True
)

st.divider()


# ------------------------------------------------------------
# 4. FONCTION DE NETTOYAGE DES DONNÉES
# ------------------------------------------------------------

def clean_data(df):

    # Copie des données originales
    df = df.copy()

    # 1. Conversion des dates

    df["SaleDateConverted"] = pd.to_datetime(
        df["SaleDate"],
        errors="coerce"
    )

    # 2. Gestion des adresses manquantes

    df["PropertyAddress"] = df["PropertyAddress"].replace(
        r"^\s*$",
        np.nan,
        regex=True
    )

    df["PropertyAddress"] = (
        df.groupby("ParcelID")["PropertyAddress"]
        .transform(lambda x: x.ffill().bfill())
    )

    # 3. Séparation de PropertyAddress

    property_split = (
        df["PropertyAddress"]
        .str.split(",", n=1, expand=True)
        .reindex(columns=[0, 1])
    )

    df["PropertySplitAddress"] = (
        property_split[0].str.strip()
    )

    df["PropertySplitCity"] = (
        property_split[1].str.strip()
    )

    # 4. Séparation de OwnerAddress

    owner_split = (
        df["OwnerAddress"]
        .str.split(",", n=2, expand=True)
        .reindex(columns=[0, 1, 2])
    )

    df["OwnerSplitAddress"] = (
        owner_split[0].str.strip()
    )

    df["OwnerSplitCity"] = (
        owner_split[1].str.strip()
    )

    df["OwnerSplitState"] = (
        owner_split[2].str.strip()
    )

    # 5. Standardisation de SoldAsVacant

    df["SoldAsVacant"] = (
        df["SoldAsVacant"]
        .replace({
            "Y": "Yes",
            "N": "No"
        })
    )

    # 6. Suppression des doublons

    initial_rows = df.shape[0]

    df = df.drop_duplicates(
        subset=[
            "ParcelID",
            "PropertyAddress",
            "SalePrice",
            "SaleDate",
            "LegalReference"
        ]
    )

    duplicates_removed = initial_rows - df.shape[0]

    # 7. Suppression des colonnes inutiles

    df.drop(
        columns=[
            "OwnerAddress",
            "TaxDistrict",
            "PropertyAddress",
            "SaleDate"
        ],
        inplace=True
    )

    return df, duplicates_removed


# ------------------------------------------------------------
# 5. VÉRIFICATION DES COLONNES
# ------------------------------------------------------------

required_columns = [
    "SaleDate",
    "PropertyAddress",
    "ParcelID",
    "OwnerAddress",
    "SoldAsVacant",
    "SalePrice",
    "LegalReference",
    "TaxDistrict"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(
        "Certaines colonnes nécessaires sont absentes : "
        + ", ".join(missing_columns)
    )

    st.stop()


# ------------------------------------------------------------
# 6. LANCEMENT DU NETTOYAGE
# ------------------------------------------------------------

st.header("🧹 Data Cleaning")

st.write(
    "Le processus comprend la standardisation des dates, "
    "la gestion des valeurs manquantes, la transformation "
    "des adresses, la standardisation des catégories "
    "et la suppression des doublons."
)

if st.button("🚀 Lancer le nettoyage", type="primary"):

    try:

        with st.spinner("Nettoyage des données en cours..."):

            df_cleaned, duplicates_removed = clean_data(df)

            st.session_state["df_cleaned"] = df_cleaned

            st.session_state["duplicates_removed"] = (
                duplicates_removed
            )

        st.success("Nettoyage effectué avec succès !")

    except Exception as e:

        st.error(f"Erreur pendant le nettoyage : {e}")


# ------------------------------------------------------------
# 7. AFFICHAGE DES DONNÉES NETTOYÉES
# ------------------------------------------------------------

if "df_cleaned" in st.session_state:

    df_cleaned = st.session_state["df_cleaned"]

    duplicates_removed = st.session_state[
        "duplicates_removed"
    ]

    st.divider()

    st.header("📊 Résultats du nettoyage")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Lignes originales",
            df.shape[0]
        )

    with col2:

        st.metric(
            "Lignes après nettoyage",
            df_cleaned.shape[0]
        )

    with col3:

        st.metric(
            "Doublons supprimés",
            duplicates_removed
        )

    st.subheader("Aperçu des données nettoyées")

    st.dataframe(
        df_cleaned.head(10),
        use_container_width=True
    )

    st.write(
        "Dimensions finales :",
        df_cleaned.shape
    )

    # --------------------------------------------------------
    # 8. TÉLÉCHARGEMENT DU DATASET NETTOYÉ
    # --------------------------------------------------------

    st.divider()

    st.header("⬇️ Télécharger les données nettoyées")

    csv = df_cleaned.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Télécharger le CSV nettoyé",
        data=csv,
        file_name="Nashville_Housing_Cleaned.csv",
        mime="text/csv"
    )

    st.success(
        "Votre dataset nettoyé est prêt à être téléchargé."
    )
