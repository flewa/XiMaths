"""Contrôle des textes avant fusion : les règles de la routine SEO qu'un script peut vérifier.
Il ne remplace pas les tests du site (rendu des formules, PDF, liens anglais ↔ français) : il
ajoute ce qui compte pour Google et pour la justesse des calculs.

    python seo/controle.py --base origin/main     # textes ajoutés ou changés depuis main
    python seo/controle.py chemin/du/texte.md …   # textes donnés

Erreurs (le contrôle échoue) :
- titre pour Google (titre_seo, ou title d'une page anglaise) de plus de 60 caractères ;
- description hors de 110 à 160 caractères ;
- aucun lien vers une autre page du site ;
- reste de brouillon (TODO, lorem, « à compléter »…) ;
- corps du texte changé sans script de vérification des calculs (seo/verifications/<nom>.py,
  au nom du texte français). Une ligne « Voir aussi : » ou « See also: » de liens vers d'autres
  pages n'est pas un calcul : l'ajouter ou la changer ne demande pas de script.

Avertissements : tournures creuses, qu'on retire sauf exception justifiée.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "backend" / "courses" / "notes"
ENGLISH = ROOT / "frontend" / "content" / "en"
CHECKS = ROOT / "seo" / "verifications"
sys.path.insert(0, str(ROOT / "backend"))

from courses.sources import FOLDERS, parse  # noqa: E402  (sans Django : du Python seul)

TITLE_MAX = 60  # Le site ajoute « · XiMaths » ; Google coupe vers 60 à 65 caractères.
DESCRIPTION_RANGE = (110, 160)
DRAFT = re.compile(r"\bTODO\b|\bXXX\b|\blorem\b|à compléter|\[citation|\bTBD\b", re.IGNORECASE)
INTERNAL_LINK = re.compile(r"\]\(/[a-z]")
SEE_ALSO = re.compile(r"^[*_]*(?:voir aussi|see also)\b", re.IGNORECASE)
HOLLOW = {
    "fr": ["il est essentiel", "il est important de noter", "il convient de noter", "il est crucial",
           "dans cet article", "plongeons", "n'hésitez pas", "le secret", "incontournable",
           "en conclusion", "fascinant", "à l'ère", "dans le monde de", "révolutionn", "booster"],
    "en": ["delve", "it is important to note", "it's worth noting", "in this article", "unlock",
           "comprehensive guide", "in today's", "game-changer", "dive into", "crucial"],
}


def split(text):
    """(en-tête en dictionnaire, corps) d'un fichier Markdown à en-tête ---."""
    if not text.startswith("---\n"):
        return {}, text
    header, _, body = text[4:].partition("\n---\n")
    fields = {}
    for line in header.splitlines():
        key, colon, value = line.partition(":")
        if colon:
            fields[key.strip()] = value.strip()
    return fields, body


def substance(body):
    """Le corps sans ses lignes « Voir aussi » / « See also » : ce que la vérification des calculs couvre."""
    return "\n".join(line for line in body.strip().splitlines() if not SEE_ALSO.match(line.strip())).strip()


def previous_version(path, base):
    """Le texte du fichier dans `base`, ou None s'il n'y était pas."""
    if not base:
        return None
    result = subprocess.run(
        ["git", "show", f"{base}:{path.relative_to(ROOT).as_posix()}"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return result.stdout if result.returncode == 0 else None


def kind_of(path):
    """« fr » pour un texte français de la rédaction, « en » pour une page anglaise, sinon None."""
    if path.suffix != ".md":
        return None
    if path.parent == ENGLISH:
        return "en"
    if path.parent.parent == NOTES and path.parent.name in {folder for folder, _, _ in FOLDERS}:
        return "fr"
    return None


def check(path, base=None):
    """(erreurs, avertissements) pour un texte."""
    errors, warnings = [], []
    text = path.read_text(encoding="utf-8")
    fields, body = split(text)
    language = kind_of(path)
    if language == "fr":
        folder = path.parent.name
        kind, cycle = next((kind, cycle) for name, kind, cycle in FOLDERS if name == folder)
        try:
            parse(text, slug=path.stem, cycle=cycle, kind=kind)
        except ValueError as error:
            errors.append(str(error))
        title, french = fields.get("titre_seo", ""), path.stem
    else:
        title, french = fields.get("title", ""), fields.get("french", "")
        if not title:
            errors.append("il manque le titre (title).")
    if title and len(title) > TITLE_MAX:
        errors.append(f"titre pour Google de {len(title)} caractères (au plus {TITLE_MAX}) : « {title} ».")
    description = fields.get("description", "")
    if language == "en" and not description:
        errors.append("il manque la description.")
    if description and not DESCRIPTION_RANGE[0] <= len(description) <= DESCRIPTION_RANGE[1]:
        errors.append(
            f"description de {len(description)} caractères (de {DESCRIPTION_RANGE[0]} à {DESCRIPTION_RANGE[1]})."
        )
    if not INTERNAL_LINK.search(body):
        errors.append("aucun lien vers une autre page du site.")
    for match in DRAFT.finditer(text):
        errors.append(f"reste de brouillon : « {match.group(0)} ».")
    lowered = body.lower()
    for phrase in HOLLOW[language]:
        if phrase in lowered:
            warnings.append(f"tournure creuse : « {phrase} ».")
    before = previous_version(path, base)
    body_changed = before is None or substance(split(before)[1]) != substance(body)
    if body_changed and french and not (CHECKS / f"{french}.py").exists():
        errors.append(
            f"le texte a changé : il faut un script qui vérifie ses calculs, seo/verifications/{french}.py "
            "(un « assert » par résultat chiffré, exemple ou contre-exemple)."
        )
    return errors, warnings


def changed_files(base):
    output = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AM", base, "--", "backend/courses/notes", "frontend/content/en"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    return [ROOT / name for name in output.split()]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", help="commit ou branche de référence (par exemple origin/main)")
    parser.add_argument("fichiers", nargs="*")
    args = parser.parse_args(argv)
    paths = [Path(name).resolve() for name in args.fichiers] or (changed_files(args.base) if args.base else [])
    paths = [path for path in paths if kind_of(path)]
    if not paths:
        print("Aucun texte de la rédaction à contrôler.")
        return 0
    failed = False
    for path in paths:
        errors, warnings = check(path, args.base)
        name = path.relative_to(ROOT)
        for message in errors:
            print(f"[x] {name} : {message}")
        for message in warnings:
            print(f"[!] {name} : {message}")
        if not errors:
            print(f"[ok] {name}")
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
