"""Corrigés des exercices de la rédaction, un fichier par lot : titre de l'exercice, puis corrigé en
Markdown et LaTeX. Ceux de la banque du CCINP sont rangés par numéro.

`import_exercises` les publie avec l'énoncé. Ils ne sont envoyés qu'au membre qui les ouvre, et qui ne
peut alors plus envoyer de copie sur l'exercice (content/correction.py)."""

from importlib import import_module
from pkgutil import iter_modules


def _all():
    """{titre ou numéro du CCINP : corrigé}, tous fichiers réunis."""
    found = {}
    for module in iter_modules(__path__):
        corriges = import_module(f"{__name__}.{module.name}").CORRIGES
        twice = sorted(map(str, set(found) & set(corriges)))
        if twice:
            raise ValueError(f"Corrigés en double : {twice}")
        found |= corriges
    return found


def with_corrections(specs):
    """Les exercices, avec leur corrigé quand il est écrit."""
    corriges = _all()
    corrected = []
    for spec in specs:
        text = corriges.pop(spec.get("bank_number") or spec["title"], None)
        corrected.append({**spec, "correction": text} if text else spec)
    if corriges:
        raise ValueError(f"Corrigés sans exercice : {sorted(map(str, corriges))}")
    return corrected
