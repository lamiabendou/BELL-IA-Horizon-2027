import re
from decimal import Decimal, DecimalException

from data.demo import CATEGORIES, HISTORIQUE

SECTIONS = (
    "Travaux réalisés", "Incidents et points de vigilance", "Sécurité",
    "Décisions prises", "Actions à suivre", "Autres observations",
)
PREFIXES = dict(zip(("travaux", "incident", "sécurité", "décision", "action"), SECTIONS))
CHAMPS = ("Fournisseur", "Numéro", "Date", "Chantier", "Nature", "Montant HT", "TVA", "Montant TTC")
MONTANTS = CHAMPS[-3:]
A_VERIFIER = "À vérifier manuellement"


def nombre(valeur):
    return f"{valeur:,}".replace(",", " ")


def euros(valeur):
    return f"{valeur:,.2f}".replace(",", " ").replace(".", ",") + " €"


def classer(notes):
    sections = {titre: [] for titre in SECTIONS}
    for ligne in notes.splitlines():
        ligne = ligne.strip()
        if ligne:
            prefixe, separateur, contenu = ligne.partition(":")
            titre = PREFIXES.get(prefixe.strip().casefold())
            if titre and separateur and contenu.strip():
                sections[titre].append(contenu.strip())
            else:
                sections[SECTIONS[-1]].append(ligne)
    return sections


def rapport(chantier, responsable, lieu, date_visite, notes):
    blocs = [
        "COMPTE RENDU DE VISITE DE CHANTIER",
        f"Chantier : {chantier}\nLocalisation : {lieu or 'Non renseignée'}\n"
        f"Date : {date_visite:%d/%m/%Y}\nResponsable : {responsable or 'Non renseigné'}",
    ]
    for titre, elements in classer(notes).items():
        lignes = [f"- {element}" for element in elements] or ["Non renseigné dans les notes."]
        blocs.append("\n".join([titre.upper(), *lignes]))
    return "\n\n".join(blocs)


def extraire(texte):
    valeurs = {}
    for ligne in texte.splitlines():
        libelle, separateur, valeur = ligne.partition(":")
        if separateur:
            valeurs.setdefault(libelle.strip().casefold(), valeur.strip())
    return {champ: valeurs.get(champ.casefold(), "") for champ in CHAMPS}


def montant(valeur):
    valeur = re.sub(r"\s|€|EUR", "", valeur, flags=re.IGNORECASE)
    if "," in valeur and "." in valeur:
        if valeur.rfind(",") > valeur.rfind("."):
            valeur = valeur.replace(".", "")
        else:
            valeur = valeur.replace(",", "")
    valeur = valeur.replace(",", ".")
    if not re.fullmatch(r"[+-]?(?:[0-9]{1,15}(?:\.[0-9]{1,2})?|\.[0-9]{1,2})", valeur):
        return None
    try:
        return Decimal(valeur)
    except DecimalException:
        return None


def controles(donnees):
    montants = {champ: montant(donnees[champ]) for champ in MONTANTS}
    ht, tva, ttc = montants.values()
    ecart = None if None in (ht, tva, ttc) else abs(ht + tva - ttc)
    coherence = "Non vérifiable" if ecart is None else (
        "Cohérent" if ecart <= Decimal("0.01") else "Incohérence"
    )
    numero = donnees["Numéro"].upper()
    doublon = "Non vérifié" if not numero else "Oui" if numero in HISTORIQUE else "Non"
    manquants = [champ for champ in CHAMPS if not donnees[champ]]
    return montants, coherence, ecart, doublon, manquants


def proposer(nature):
    nature = nature.casefold()
    matches = [
        categorie for categorie, mots in CATEGORIES.items()
        if any(mot in nature for mot in mots)
    ]
    return matches[0] if len(matches) == 1 else A_VERIFIER
