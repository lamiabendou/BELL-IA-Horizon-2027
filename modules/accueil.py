import plotly.graph_objects as go
import streamlit as st

from data.demo import CAS, GAINS, HEURES, RETOUR, ROI
from modules.interface import entete
from modules.metier import nombre

COULEURS = ("#002060", "#2563EB")


def graphique(valeurs, unite, mode):
    if mode == "Répartition":
        trace = go.Pie(labels=CAS, values=valeurs, hole=0.67, sort=False,
                       marker_colors=COULEURS, textinfo="percent",
                       hovertemplate="%{label}<br>%{text}<extra></extra>",
                       text=[f"{nombre(x)} {unite}" for x in valeurs])
        figure = go.Figure(trace)
        figure.add_annotation(text=f"<b>{nombre(sum(valeurs))} {unite}</b>", x=.5, y=.5,
                              showarrow=False, font_size=20)
    else:
        figure = go.Figure(go.Bar(x=["Comptes rendus", "Factures"], y=valeurs,
                                  marker_color=COULEURS, text=[f"{nombre(x)} {unite}" for x in valeurs],
                                  textposition="outside", hovertemplate="%{x}<br>%{text}<extra></extra>"))
        figure.update_yaxes(range=[0, float(max(valeurs)) * 1.24], tickformat="~s", title=unite)
    figure.update_layout(height=260, margin=dict(l=16, r=16, t=12, b=10),
                         legend=dict(orientation="h", x=.5, xanchor="center", y=-.12),
                         paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF",
                         font_color="#172B4D", separators=", ")
    st.plotly_chart(figure, theme=None, width="stretch",
                    config={"displayModeBar": False, "scrollZoom": False})


def afficher(naviguer):
    entete("BELL’IA — Horizon 2027",
           "Pilotez l’automatisation des comptes rendus de chantier et du traitement des factures.",
           "BELLANGER CONSTRUCTION  /  PILOTAGE")
    st.subheader("Impact prévisionnel")
    indicateurs = (
        ("Gains annuels bruts", f"{nombre(sum(GAINS))} €"),
        ("Temps économisé par an", f"{nombre(sum(HEURES))} h"),
        ("ROI prévisionnel sur 3 ans", ROI),
        ("Retour depuis le lancement", RETOUR),
    )
    with st.container(key="indicateurs"):
        for colonne, (titre, valeur) in zip(st.columns(4), indicateurs):
            colonne.metric(titre, valeur, label_visibility="collapsed")
            colonne.caption(titre)
    st.caption("Estimations de la proposition commerciale. Gains et heures en régime stabilisé, "
               "avec 50 % des gains et des coûts d’exploitation en première année.")

    st.subheader("Modules métier")
    descriptions = ("Structurez les notes de visite, validez le compte rendu et exportez-le au format Word.",
                    "Contrôlez les données d’une facture, proposez une imputation et exportez le dossier Excel.")
    for i, colonne in enumerate(st.columns(2)):
        with colonne, st.container(border=True, key=f"carte-module-{i}"):
            st.markdown(f"#### {CAS[i]}")
            st.write(descriptions[i])
            st.markdown(f"**{nombre(GAINS[i])} €** de gains bruts · **{nombre(HEURES[i])} h** par an")
            st.button(f"Ouvrir · {CAS[i]}", icon=":material/arrow_forward:", width="stretch",
                      on_click=naviguer, args=(CAS[i],))

    st.subheader("Répartition des gains et du temps")
    mode = st.radio("Vue graphique", ("Répartition", "Comparaison"), horizontal=True,
                    label_visibility="collapsed")
    for colonne, (titre, valeurs, unite) in zip(st.columns(2), (
        ("Gains financiers annuels bruts", GAINS, "€"), ("Heures économisées par an", HEURES, "h")
    )):
        with colonne, st.container(border=True, key=f"carte-graphique-{titre.split()[0].lower()}"):
            st.markdown(f"#### {titre}")
            graphique(valeurs, unite, mode)

    st.subheader("Démarche de déploiement")
    for colonne, (titre, description) in zip(st.columns(3), (
        ("Sécuriser", "Encadrer les usages et définir la protection des données."),
        ("Expérimenter", "Mesurer les résultats des deux cas d’usage lors du pilote."),
        ("Déployer", "Étendre les usages après validation métier et technique."),
    )):
        with colonne, st.container(border=True, key=f"carte-demarche-{titre.lower()}"):
            st.markdown(f"#### {titre}")
            st.write(description)
