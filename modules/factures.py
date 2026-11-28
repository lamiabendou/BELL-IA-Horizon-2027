import pandas as pd
import streamlit as st

from data.demo import CATEGORIES, EXEMPLES
from modules.exports import excel
from modules.interface import entete, etape, revoquer
from modules.metier import A_VERIFIER, CHAMPS, controles, euros, extraire, proposer

VALIDATION = "fac_validation"


def changer_source(texte=None):
    etat = st.session_state
    if texte is not None:
        etat.facture_texte = texte
    etat.pop("fac_source", None)
    revoquer(VALIDATION)


def importer():
    etat = st.session_state
    fichier = etat.fac_fichier
    if fichier is None:
        return
    contenu = fichier.getvalue()
    try:
        texte = contenu.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            texte = contenu.decode("cp1252")
        except UnicodeDecodeError:
            etat.fac_erreur = "Encodage non reconnu. Enregistrez le fichier texte en UTF-8."
            changer_source("")
            return
    if "\x00" in texte:
        etat.fac_erreur = "Ce fichier ne contient pas du texte exploitable. Utilisez un fichier TXT UTF-8."
        changer_source("")
        return
    etat.pop("fac_erreur", None)
    changer_source(texte)


def charger_exemple():
    etat = st.session_state
    etat.pop("fac_erreur", None)
    changer_source(EXEMPLES[etat.fac_exemple])


def afficher():
    etat = st.session_state
    entete("Traitement des factures",
           "Extrayez les données, examinez les contrôles et préparez une pré-imputation avant export.",
           "SERVICE COMPTABLE")
    st.caption("Données fictives uniquement · Import TXT · Extraction locale par libellés")
    with st.container(border=True, key="carte-facture-import"):
        etape(1, "Importation de la facture")
        importation, exemple = st.columns(2)
        with importation:
            st.file_uploader("Importer une facture fictive (.txt)", type=["txt"], key="fac_fichier",
                             on_change=importer)
        with exemple:
            st.selectbox("Scénario de démonstration", list(EXEMPLES), key="fac_exemple")
            st.button("Charger la facture fictive", on_click=charger_exemple, icon=":material/folder_open:")
        if etat.get("fac_erreur"):
            st.error(etat.fac_erreur)
        texte = st.text_area("Contenu de la facture", key="facture_texte", height=230,
                             on_change=changer_source, placeholder="Fournisseur : …\nNuméro : …\nDate : …")
    with st.container(border=True, key="carte-facture-extraction"):
        etape(2, "Extraction des informations")
        if st.button("Extraire les informations", type="primary", icon=":material/document_scanner:"):
            changer_source()
            if texte.strip():
                etat.fac_source = texte
                etat.fac_revision = etat.get("fac_revision", 0) + 1
                etat.fac_base = extraire(texte)
                etat.pop("fac_donnees", None)
                etat.pop("fac_categorie", None)
                etat.pop("fac_proposition", None)
            else:
                st.warning("Chargez une facture fictive ou renseignez son contenu.")
        if etat.get("fac_source") != texte:
            st.caption("Les contrôles et l’export seront disponibles après l’extraction.")
            return

        st.caption("Double-cliquez sur une valeur pour la corriger.")
        tableau = pd.DataFrame({"Champ": CHAMPS, "Valeur": [etat.fac_base[champ] for champ in CHAMPS]})
        edite = st.data_editor(tableau, disabled=["Champ"], hide_index=True, width="stretch",
                               height=320, key=f"fac_editeur_{etat.fac_revision}",
                               on_change=revoquer, args=(VALIDATION,),
                               column_config={"Valeur": st.column_config.TextColumn("Valeur modifiable", width="large")})
        donnees = {champ: str(valeur).strip() if pd.notna(valeur) else ""
                   for champ, valeur in zip(CHAMPS, edite["Valeur"])}
        if etat.get("fac_donnees") != donnees:
            revoquer(VALIDATION)
            etat.fac_donnees = donnees
        montants, coherence, ecart, doublon, manquants = controles(donnees)
        taux = (len(CHAMPS) - len(manquants)) / len(CHAMPS)
        st.progress(taux, text=f"Complétude · {taux:.0%} des champs renseignés")
        if manquants:
            st.warning("Champs manquants · " + ", ".join(manquants))
    with st.container(border=True, key="carte-facture-montants"):
        etape(3, "Contrôle de cohérence financière")
        for colonne, (libelle, valeur) in zip(st.columns(3), montants.items()):
            colonne.metric(libelle, euros(valeur) if valeur is not None else "Indisponible", border=True)
        if coherence == "Cohérent":
            st.success(f"HT + TVA = TTC à 0,01 € près · Écart de {euros(ecart)}.")
        elif ecart is None:
            st.warning("Contrôle non vérifiable. Vérifiez les montants saisis.")
        else:
            st.error(f"Incohérence entre HT + TVA et TTC · Écart de {euros(ecart)}.")
    with st.container(border=True, key="carte-facture-doublon"):
        etape(4, "Détection des doublons potentiels")
        if doublon == "Oui":
            st.error("Doublon potentiel · Cette référence figure dans l’historique fictif.")
        elif doublon == "Non":
            st.success("Aucun doublon détecté dans l’historique fictif.")
        else:
            st.warning("Doublon non vérifié · Le numéro de facture est manquant.")
    with st.container(border=True, key="carte-facture-imputation"):
        etape(5, "Pré-imputation analytique")
        proposition = proposer(donnees["Nature"])
        if etat.get("fac_proposition") != proposition:
            etat.fac_proposition = proposition
            etat.fac_categorie = proposition
        st.caption(f"Catégorie suggérée par les règles métier · {proposition}")
        categorie = st.selectbox("Catégorie analytique à retenir", [*CATEGORIES, A_VERIFIER],
                                 key="fac_categorie", on_change=revoquer, args=(VALIDATION,))
    with st.container(border=True, key="carte-facture-revue"):
        etape(6, "Validation humaine")
        st.table(pd.DataFrame([
            ("Complétude", f"{taux:.0%}"),
            ("Cohérence financière", coherence),
            ("Doublon potentiel", doublon),
            ("Catégorie retenue", categorie),
        ], columns=["Contrôle", "Résultat"]).set_index("Contrôle"))
        st.caption("Examinez les anomalies signalées avant de confirmer la revue comptable.")
        validation = st.checkbox("Je confirme avoir vérifié la facture et ses contrôles.", key=VALIDATION)
    with st.container(border=True, key="carte-facture-export"):
        etape(7, "Export Excel")
        if validation:
            st.success("Revue humaine confirmée.")
            st.download_button("Télécharger la facture Excel",
                               excel(donnees, categorie, montants, coherence, ecart, doublon, manquants),
                               "BELLIA_Facture_Validee.xlsx",
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               icon=":material/download:", on_click="ignore")
        else:
            st.caption("Le téléchargement est disponible après validation humaine.")
