import pandas as pd
import streamlit as st

from modules.interface import entete

INTEGRE = "Intégré au prototype"
DEPLOYER = "À déployer"
REALISER = "À réaliser"
MESURES = (
    ("Données fictives et traitement local par règles", INTEGRE),
    ("Confirmation humaine avant chaque export", INTEGRE),
    ("Authentification et habilitations effectives", DEPLOYER),
    ("Chiffrement et hébergement sécurisé en Europe", DEPLOYER),
    ("Journalisation persistante et intégration au SI", DEPLOYER),
    ("Évaluation RGPD et audit de sécurité", REALISER),
)
DROITS = (
    ("Conducteur de travaux", "Créer et valider", "Aucun accès", "Périmètre autorisé"),
    ("Service comptable", "Aucun accès", "Traiter et valider", "Périmètre autorisé"),
    ("Direction", "Consulter", "Consulter", "Vue globale"),
    ("Administrateur SI", "Administrer", "Administrer", "Administrer"),
)


def afficher():
    entete("Sécurité et gouvernance",
           "Consultez les mesures en place pour la démonstration et les chantiers à mener avant la mise en production.")
    st.subheader("État des mesures")
    styles = {INTEGRE: "success", DEPLOYER: "pending", REALISER: "review"}
    with st.container(border=True, key="carte-gouvernance-etat"):
        for libelle, statut in MESURES:
            gauche, droite = st.columns([3, 2])
            gauche.write(libelle)
            droite.markdown(f'<span class="badge {styles[statut]}">{statut}</span>',
                            unsafe_allow_html=True)
    cartes = (
        ("Confidentialité", "Les données fictives sont traitées localement en mémoire. "
         "Les exports sont enregistrés à l’initiative de l’utilisateur. "
         "En production, définir la conservation, la suppression et les règles de transfert."),
        ("Protection des données et RGPD", "Avant le déploiement, définir les finalités, "
         "les bases légales, la minimisation et les modalités d’exercice des droits. "
         "Évaluer la nécessité d’une analyse d’impact."),
        ("Supervision humaine", "Les modules exigent une confirmation avant export. "
         "Toute modification du document, des données ou de l’imputation impose une nouvelle revue."),
        ("Traçabilité et audit", "Les exports portent une mention de validation déclarative. "
         "Prévoir un journal horodaté des traitements et des validations, "
         "un historique des modifications et un suivi des incidents."),
    )
    for debut in (0, 2):
        for colonne, (titre, description) in zip(st.columns(2), cartes[debut:debut + 2]):
            with colonne, st.container(border=True, key=f"carte-gouvernance-{debut}-{titre.split()[0].lower()}"):
                st.markdown(f"#### {titre}")
                st.write(description)

    st.subheader("Matrice des droits d’accès")
    st.caption("Habilitations proposées pour la future solution.")
    st.dataframe(pd.DataFrame(DROITS, columns=["Profil", "Comptes rendus", "Factures", "Pilotage"]),
                 hide_index=True, width="stretch")
    st.subheader("Périmètre du prototype")
    st.info("La démonstration repose sur des règles locales. L’import se limite aux factures TXT. "
            "OCR, IA générative, authentification, chiffrement applicatif et journalisation persistante "
            "restent hors périmètre. L’évaluation de conformité RGPD reste à réaliser.")
