from datetime import date

import streamlit as st

from data.demo import CHANTIER
from modules.exports import word
from modules.interface import entete, etape, revoquer
from modules.metier import SECTIONS, rapport

CHAMPS_SOURCE = ("cr_chantier", "cr_responsable", "cr_lieu", "cr_date", "cr_notes")
VALIDATION = "cr_validation"


def exemple():
    st.session_state.update(CHANTIER, cr_date=date(2027, 1, 15))
    st.session_state.pop("cr_source", None)
    st.session_state.pop("cr_resultat", None)
    revoquer(VALIDATION)


def afficher():
    etat = st.session_state
    entete("Comptes rendus de chantier",
           "Structurez vos observations de visite, relisez le compte rendu et exportez-le au format Word.",
           "DIRECTION DES TRAVAUX")
    st.caption("Données fictives uniquement · Classification locale par libellés")
    st.button("Charger un exemple fictif", icon=":material/folder_open:", on_click=exemple)
    with st.container(border=True, key="carte-chantier-infos"):
        etape(1, "Informations générales")
        gauche, droite = st.columns(2)
        gauche.text_input("Nom du chantier", key="cr_chantier", on_change=revoquer, args=(VALIDATION,))
        droite.text_input("Responsable de la visite", key="cr_responsable", on_change=revoquer, args=(VALIDATION,))
        gauche.text_input("Localisation", key="cr_lieu", on_change=revoquer, args=(VALIDATION,))
        droite.date_input("Date de la visite", key="cr_date", format="DD/MM/YYYY",
                          on_change=revoquer, args=(VALIDATION,))
    with st.container(border=True, key="carte-chantier-notes"):
        etape(2, "Saisie des observations")
        st.text_area("Observations de chantier", key="cr_notes", height=180, on_change=revoquer,
                     args=(VALIDATION,), placeholder="Travaux : …\nIncident : …\nSécurité : …\nDécision : …\nAction : …",
                     help="Une observation par ligne. Vous pouvez coller le texte d’une dictée.")
    source = tuple(etat[champ] for champ in CHAMPS_SOURCE)
    with st.container(border=True, key="carte-chantier-revue"):
        etape(3, "Génération et validation")
        if st.button("Générer le compte rendu", type="primary", icon=":material/description:"):
            revoquer(VALIDATION)
            if not source[0].strip() or not source[-1].strip():
                st.error("Renseignez le nom du chantier et les observations.")
            else:
                etat["cr_source"] = source
                etat["cr_resultat"] = rapport(*source)
        disponible = etat.get("cr_source") == source and "cr_resultat" in etat
        if disponible:
            texte = st.text_area("Compte rendu modifiable", height=310, key="cr_resultat",
                                 on_change=revoquer, args=(VALIDATION,))
            titres = {titre.upper(): titre for titre in SECTIONS}
            with st.expander("Aperçu du document", expanded=True):
                for ligne in texte.splitlines():
                    if ligne.strip() in titres:
                        st.markdown(f"#### {titres[ligne.strip()]}")
                    elif ligne.strip():
                        st.text(ligne)
            champ_valide = st.checkbox("Je confirme avoir relu et validé le compte rendu.",
                                       key=VALIDATION, disabled=not texte.strip())
        else:
            champ_valide = False
            if "cr_source" in etat:
                st.warning("Les données de visite ont changé. Générez une nouvelle version.")
    with st.container(border=True, key="carte-chantier-export"):
        etape(4, "Export du document")
        if disponible and champ_valide and texte.strip():
            st.success("Compte rendu validé.")
            st.download_button("Télécharger le compte rendu Word", word(texte),
                               "BELLIA_Compte_Rendu_Chantier.docx",
                               "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                               icon=":material/download:", on_click="ignore")
        else:
            st.caption("Le téléchargement est disponible après validation humaine.")
