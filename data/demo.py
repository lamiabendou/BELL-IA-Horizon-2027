CAS = ("Comptes rendus de chantier", "Traitement des factures")
HEURES = (528, 1176)
GAINS = (18480, 41160)
ROI = "210,63 %"
RETOUR = "2,36 mois"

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
