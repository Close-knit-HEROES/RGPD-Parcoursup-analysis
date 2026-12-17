import pandas as pd
import streamlit as st

st.title("Statistiques CRM")
st.caption("Maquette avec données fictives")

df_crm = pd.DataFrame({
    "statut_client": ["client", "prospect", "client"],
    "montant_total_eur": [150, 0, 80],
})
nb_clients = (df_crm["statut_client"] == "client").sum()
st.metric("Clients",nb_clients)
nb_prospects = (df_crm["statut_client"] == "prospect").sum()
st.metric("Prospects",nb_prospects)
total_achats = df_crm["montant_total_eur"].sum()
st.metric("Total des achats (€)",total_achats)