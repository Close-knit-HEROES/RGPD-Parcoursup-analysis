import pandas as pd
from auth import load_auth_config

config = load_auth_config()

if config is None or config.error:
    print("Configuration indisponible")
else:
    print("Nombre de comptes configurés :", len(config.users))

    utilisateurs = []

    for record in config.users.values():
        utilisateurs.append({
            "username": record.username,
            "display_name": record.display_name,
            "role": record.role
        })

    print("Nombre de comptes préparés :", len(utilisateurs))

    usernames = [user["username"] for user in utilisateurs]

    print("Nombre d'identifiants uniques :", len(set(usernames)))
    print("Nombre de doublons :", len(usernames) - len(set(usernames))) 

    print("Nombre d'identifiants vides :",
          sum(not username for username in usernames))

    df_journal = pd.read_csv("S51_rgpd/Data/journal_connexions.csv", sep=";")

    print("Nombre de connexions :", len(df_journal))

    comptes_connus = df_journal["identifiant_saisi"].isin(usernames)

    print("Nombre de tentatives rattachables :", comptes_connus.sum())
    print("Nombre de tentatives non rattachables :", (~comptes_connus).sum())