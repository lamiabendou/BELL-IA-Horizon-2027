from pathlib import Path

import streamlit as st

from data.demo import CAS
from modules import accueil, chantier, factures, gouvernance
from modules.interface import garder, revoquer

st.set_page_config(page_title="BELL’IA — Horizon 2027", layout="wide")
st.html(Path(__file__).parent / "assets" / "theme.css")

PAGES = ("Tableau de bord", *CAS, "Sécurité et gouvernance")
ICONS = ("space_dashboard", "assignment", "receipt_long", "shield")
etat = st.session_state
etat.setdefault("page", PAGES[0])

garder(*chantier.CHAMPS_SOURCE, "cr_resultat", "facture_texte", "fac_exemple", "fac_categorie")


def naviguer(page):
    if page == etat.page:
        return
    if etat.page == CAS[1] and "fac_source" in etat and "fac_donnees" in etat:
        etat.fac_base = etat.fac_donnees.copy()
        etat.fac_revision += 1
    revoquer(chantier.VALIDATION)
    revoquer(factures.VALIDATION)
    etat.page = page


with st.sidebar:
    st.markdown(
        '<div class="brand"><span class="brand-name">BELL<span>’IA</span></span>'
        '<span class="brand-sub">HORIZON 2027</span></div>',
        unsafe_allow_html=True,
    )
    for page, icone in zip(PAGES, ICONS):
        st.button(page, icon=f":material/{icone}:", width="stretch",
                  type="primary" if page == etat.page else "secondary",
                  key=f"nav_{icone}", on_click=naviguer, args=(page,))
    st.markdown(
        '<div class="sidebar-note"><span class="badge neutral">Mode démonstration</span>'
        '<strong>Bellanger Construction</strong><small>Données fictives</small></div>',
        unsafe_allow_html=True,
    )

if etat.page == PAGES[0]:
    accueil.afficher(naviguer)
else:
    {CAS[0]: chantier.afficher, CAS[1]: factures.afficher, PAGES[-1]: gouvernance.afficher}[etat.page]()

st.markdown('<footer>BELL’IA — Horizon 2027 <span>·</span> Démonstration sur données fictives</footer>',
            unsafe_allow_html=True)
