from io import BytesIO

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from modules.metier import SECTIONS

MARINE = "002060"
BLEU = "2563EB"
GRIS = "64748B"


def word(rapport):
    document = Document()
    document.core_properties.author = "BELL’IA — Horizon 2027"
    document.core_properties.title = "Compte rendu de visite de chantier"
    page = document.sections[0]
    page.left_margin = page.right_margin = Cm(2)
    page.top_margin = page.bottom_margin = Cm(2.2)
    normal = document.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string("172B4D")
    for nom, couleur, taille in [
        ("Title", MARINE, 26), ("Heading 1", MARINE, 20), ("Heading 2", BLEU, 13),
    ]:
        police = document.styles[nom].font
        police.name = "Calibri"
        police.color.rgb = RGBColor.from_string(couleur)
        police.size = Pt(taille)
    document.add_heading("BELL’IA  |  HORIZON 2027", 0)
    document.add_paragraph("Bellanger Construction · Direction des travaux")
    for ligne in rapport.splitlines():
        ligne = ligne.strip()
        if ligne == "COMPTE RENDU DE VISITE DE CHANTIER":
            document.add_heading("Compte rendu de visite de chantier", 1)
        elif ligne in {titre.upper() for titre in SECTIONS}:
            document.add_heading(ligne.capitalize(), 2)
        elif ligne.startswith("- "):
            document.add_paragraph(ligne[2:], style="List Bullet")
        elif ligne:
            document.add_paragraph(ligne)
    mentions = page.footer.paragraphs[0].add_run(
        "Démonstration · Données fictives · Validation humaine déclarée"
    )
    mentions.font.size = Pt(9)
    mentions.font.color.rgb = RGBColor.from_string(GRIS)
    flux = BytesIO()
    document.save(flux)
    return flux.getvalue()


def excel(donnees, categorie, montants, coherence, ecart, doublon, manquants):
    classeur = Workbook()
    classeur.properties.creator = "BELL’IA — Horizon 2027"
    feuille = classeur.active
    feuille.title = "Facture"
    valeurs = {
        **donnees, "Catégorie analytique": categorie, "Doublon potentiel": doublon,
        "Statut": "Validé manuellement", "Mode": "Démonstration",
    }
    feuille.append(list(valeurs))
    feuille.append([montants.get(champ) if montants.get(champ) is not None else valeur
                    for champ, valeur in valeurs.items()])
    for cellule in feuille[2]:
        if isinstance(cellule.value, str):
            cellule.data_type = "s"
        elif cellule.value is not None:
            cellule.number_format = '#,##0.00 "€"'
    controles = classeur.create_sheet("Contrôles")
    for ligne in (
        ("Contrôle", "Résultat"),
        ("Complétude", (len(donnees) - len(manquants)) / len(donnees)),
        ("Champs manquants", ", ".join(manquants) or "Aucun"),
        ("Cohérence HT + TVA", coherence),
        ("Écart absolu", ecart),
        ("Doublon potentiel", doublon),
        ("Supervision", "Validation humaine déclarée"),
    ):
        controles.append(ligne)
    controles["B2"].number_format = "0%"
    controles["B5"].number_format = '#,##0.00 "€"'
    for onglet in classeur:
        onglet.freeze_panes = "A2"
        onglet.auto_filter.ref = onglet.dimensions
        onglet.sheet_view.showGridLines = False
        onglet.row_dimensions[1].height = 26
        for colonne in onglet.columns:
            entete, *corps = colonne
            onglet.column_dimensions[entete.column_letter].width = min(
                52, max(17, *(len(str(cellule.value or "")) + 3 for cellule in colonne))
            )
            entete.fill = PatternFill("solid", fgColor=MARINE)
            entete.font = Font(bold=True, color="FFFFFF")
            entete.alignment = Alignment(vertical="center")
            for cellule in corps:
                cellule.fill = PatternFill("solid", fgColor="EDF4FC")
                cellule.alignment = Alignment(wrap_text=True, vertical="center")
                onglet.row_dimensions[cellule.row].height = 34
    flux = BytesIO()
    classeur.save(flux)
    return flux.getvalue()
