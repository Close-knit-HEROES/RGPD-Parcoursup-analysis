import os
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

st.title("Statistiques CRM")
st.caption("Données CRM du brief après traitement P6")

chemin_base = os.environ.get("CRM_SQLITE_PATH")
if not chemin_base or not Path(chemin_base).is_file():
    st.warning("Configure CRM_SQLITE_PATH avec le chemin de la base CRM traitée.")
    st.stop()

uri_base = Path(chemin_base).resolve().as_uri() + "?mode=ro"

try:
    with closing(sqlite3.connect(uri_base, uri=True)) as con:
        df_crm = pd.read_sql_query(
            "SELECT statut_client, montant_total_eur FROM clients_analyse",
            con,
        )
except (sqlite3.Error, pd.errors.DatabaseError):
    st.error("Impossible de lire la table clients_analyse dans la base configurée.")
    st.stop()

nb_clients = int((df_crm["statut_client"] == "client").sum())
nb_prospects = int((df_crm["statut_client"] == "prospect").sum())
total_achats = df_crm["montant_total_eur"].sum()

st.divider()
st.header("Les chiffres du CRM")


def carte_crm(titre, valeur, couleur):
    st.html(f"""
        <div style="
            background-color: {couleur};
            padding: 18px;
            border-radius: 14px;
            border: 1px solid #D0D8DE;
            color: #203E48;
        ">
            <div style="font-size: 14px; font-weight: 600;">{titre}</div>
            <div style="font-size: 26px; font-weight: 700; margin-top: 10px;">
                {valeur}
            </div>
        </div>
    """)


col_clients, col_prospects, col_achats = st.columns(3)
with col_clients:
    carte_crm("Clients", f"{nb_clients:,}".replace(",", " "), "#EDE8F2")
with col_prospects:
    carte_crm("Prospects", f"{nb_prospects:,}".replace(",", " "), "#E4ECE9")
with col_achats:
    montant = f"{total_achats:,.2f}".replace(",", " ").replace(".", ",")
    carte_crm("Total des achats", f"{montant} €", "#E4ECEE")

st.divider()
st.subheader("Répartition des fiches CRM")

repartition = pd.DataFrame({
    "Statut": ["Clients", "Prospects"],
    "Nombre de fiches": [nb_clients, nb_prospects],
})

graphique = px.pie(
    repartition,
    names="Statut",
    values="Nombre de fiches",
    hole=0.65,
    color="Statut",
    color_discrete_map={
        "Clients": "#C2B3D5",
        "Prospects": "#A8C5B8",
    },
)

graphique.update_traces(
    textposition="inside",
    textinfo="percent",
    marker=dict(
        line=dict(color="#FFFFFF", width=2)
    ),
)

graphique.update_layout(
    font_color="#203E48",
    height=380,
    annotations=[
        dict(
            text=f"<b>{len(df_crm)}</b><br>Fiches CRM",
            x=0.5,
            y=0.5,
            font_size=22,
            showarrow=False,
        )
    ],
)

st.plotly_chart(graphique, use_container_width=True)

st.divider()

st.subheader("Protection des données personnelles")

st.info(
    "Les indicateurs présentés sont calculés à partir "
    "de la table clients_analyse, issue de la procédure P6. "
    "Aucun nom, prénom, e-mail ou numéro de téléphone "
    "n'est affiché dans cette page."
)

with st.expander("Comprendre la pseudonymisation"):
    st.markdown("""
    - Remplacement des identifiants par des pseudonymes.
    - Exclusion des données directement identifiantes.
    - Utilisation de statistiques agrégées.
    - Conservation du secret de pseudonymisation hors du dépôt Git.

    Les données pseudonymisées restent des données
    personnelles soumises au RGPD.
    """)