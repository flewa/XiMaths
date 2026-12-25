"""Recherche d'exercices par mots, sans tenir compte des accents, de la casse ni du pluriel.

Le tri se fait en Python plutôt qu'en SQL : SQLite (développement, tests) n'a pas de fonction
pour retirer les accents, et quelques milliers d'énoncés se parcourent en quelques millisecondes.
"""

import re
import unicodedata

# Au-delà, une recherche n'apporte rien de plus qu'une poignée de mots.
MAX_LENGTH = 100
LIGATURES = str.maketrans({"œ": "oe", "æ": "ae", "’": "'"})


def fold(text):
    """« Équations différentielles » devient « equations differentielles »."""
    decomposed = unicodedata.normalize("NFD", text.lower().translate(LIGATURES))
    return "".join(character for character in decomposed if not unicodedata.combining(character))


def _singulars(word):
    """Les singuliers possibles d'un mot qui ressemble à un pluriel : séries, noyaux, idéaux."""
    if len(word) < 4 or word[-1] not in "sx":
        return []
    return [word[:-1], f"{word[:-3]}al"] if word.endswith("aux") else [word[:-1]]


def matcher(query):
    """Dit si un texte déjà passé par `fold` contient chacun des mots cherchés."""
    patterns = []
    for word in fold(query[:MAX_LENGTH]).split():
        # Le mot tapé peut n'être qu'un début (« intég ») ; son singulier, lui, est un mot entier,
        # sans quoi « cours » trouverait « courbe ».
        choices = [re.escape(word), *(rf"\b{re.escape(singular)}\b" for singular in _singulars(word))]
        patterns.append(re.compile("|".join(choices)))
    return lambda text: all(pattern.search(text) for pattern in patterns)
