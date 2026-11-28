from decimal import Decimal

CAS = ("Comptes rendus de chantier", "Traitement des factures")
# Volume mensuel, durée avant et après en minutes, coût horaire en euros.
HYPOTHESES = ((100, 45, 18, 35), (500, 10, 3, 30))
INVESTISSEMENT_HT = 30_000
EXPLOITATION_ANNUELLE_HT = 6_000
PART_ANNEE_1 = Decimal("0.50")
HORIZON_ANNEES = 3

HEURES = tuple(Decimal(volume * 12 * (avant - apres)) / 60
               for volume, avant, apres, _ in HYPOTHESES)
GAINS = tuple(heures * cout for heures, (_, _, _, cout) in zip(HEURES, HYPOTHESES))

annees_equivalentes = PART_ANNEE_1 + HORIZON_ANNEES - 1
gains_cumules = sum(GAINS) * annees_equivalentes
couts_cumules = INVESTISSEMENT_HT + EXPLOITATION_ANNUELLE_HT * annees_equivalentes
roi_pourcent = 100 * (gains_cumules - couts_cumules) / couts_cumules
ROI = f"{roi_pourcent:.2f} %".replace(".", ",")

gain_net_annuel = sum(GAINS) - EXPLOITATION_ANNUELLE_HT
gain_net_annee_1 = gain_net_annuel * PART_ANNEE_1
# L’investissement reste partiellement à couvrir après la première année.
mois_retour = 12 + (INVESTISSEMENT_HT - gain_net_annee_1) / (gain_net_annuel / 12)
RETOUR = f"≈ {mois_retour:.0f} mois"

CHANTIER = {
    "cr_chantier": "Construction du groupe scolaire Horizon",
    "cr_responsable": "Conducteur de travaux A",
    "cr_lieu": "Tours",
    "cr_notes": """Travaux : finalisation du coffrage du bâtiment A.
Travaux : livraison des matériaux de maçonnerie.
Incident : retard de livraison des menuiseries.
Sécurité : balisage à renforcer dans la zone de stockage.
Décision : reprogrammer la pose des menuiseries.
Action : contacter le fournisseur avant vendredi.
Action : vérifier le balisage avant la prochaine visite.""",
}

FACTURE = """FACTURE FOURNISSEUR

Fournisseur : Matériaux Horizon
Numéro : FAC-2027-001
Date : 15/01/2027
Chantier : Groupe scolaire Horizon
Nature : Fourniture de matériaux de maçonnerie
Montant HT : 2500.00
TVA : 500.00
Montant TTC : 3000.00
"""
EXEMPLES = {
    "Facture correcte": FACTURE,
    "Incohérence financière": FACTURE.replace("3000.00", "3100.00"),
    "Doublon potentiel": FACTURE.replace("FAC-2027-001", "FAC-2026-001"),
    "Informations manquantes": FACTURE.replace("Matériaux Horizon", "")
    .replace("Groupe scolaire Horizon", "").replace("TVA : 500.00", ""),
}
HISTORIQUE = {"FAC-2026-001", "FAC-2026-002", "FAC-2026-003"}
CATEGORIES = {
    "Matériaux de construction": [
        "béton", "ciment", "brique",
        "acier", "sable", "gravier",
        "matériaux", "ferraillage"
    ],
    "Location de matériel": [
        "location", "grue", "pelleteuse",
        "échafaudage", "engin"
    ],
    "Sous-traitance": [
        "sous-traitance", "électricité",
        "plomberie", "peinture",
        "travaux électriques"
    ],
    "Transport et logistique": [
        "transport", "livraison",
        "carburant", "logistique"
    ],
    "Sécurité et EPI": [
        "casque", "gants", "sécurité",
        "epi", "chaussures"
    ]
}
