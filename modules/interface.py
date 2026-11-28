import streamlit as st


def entete(titre, description, rubrique="BELL’IA · HORIZON 2027"):
    with st.container(key="hero"):
        st.markdown(f'<div class="eyebrow">{rubrique}</div>', unsafe_allow_html=True)
        st.title(titre)
        st.write(description)


def etape(numero, titre):
    st.subheader(f"{numero:02d} · {titre}")


def revoquer(cle):
    st.session_state[cle] = False


def garder(*cles):
    """Préserve les valeurs des widgets lorsque la navigation les masque."""
    for cle in cles:
        if cle in st.session_state:
            st.session_state[cle] = st.session_state[cle]
