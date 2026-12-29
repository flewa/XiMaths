"""Écriture abrégée des exercices d'oral de MP et MPI (lots 11, 12 et 13)."""

CONCOURS = {"Mines": "Mines-Ponts", "Centrale": "Centrale-Supélec"}
LEVELS = ["MP", "MPI", "L3"]


def oral(title, concours, year, difficulty, topics, statement, *hints, answer=""):
    """Un exercice d'oral, avec son concours et son année en source. `topics` : les notions,
    séparées par des espaces. `year` vaut None quand le recueil ne la donne pas."""
    # La filière MPI passe les concours depuis 2023.
    filieres = "MP/MPI" if year and year >= 2023 else "MP"
    return {
        "title": title,
        "statement": statement,
        "hints": list(hints),
        "final_answer": answer,
        "difficulty": difficulty,
        "primary_level": "MP",
        "levels": LEVELS,
        "topics": topics.split(),
        "source_type": "inspire",
        "source_reference": " ".join(filter(None, ["oral", CONCOURS[concours], filieres, str(year or "")])),
    }
