"""Textes de la rédaction : un fichier Markdown + LaTeX par texte. Les fiches de rappels sont
dans notes/sup/, notes/spe/ et notes/licence/ (le dossier donne le cycle), les démonstrations dans
notes/demonstrations/ (niveau deuxième année), les articles dans notes/articles/ (les textes que
la routine SEO ajoute, voir seo/PROCEDURE.md ; leur cycle ne sert pas). Le nom du fichier donne
l'adresse (/rappels/<nom>, /demonstrations/<nom> ou /articles/<nom>). Chaque fichier commence
par un en-tête :

    ---
    titre: Séries entières
    programmes: MP, PSI
    ordre: 3
    notion: series-entieres
    ---

`notion` (facultatif) est le chapitre ou la notion du site où le texte publié est proposé.
Une démonstration ajoute `statut` : au-programme, preuve-hors-programme ou hors-programme,
sa place par rapport au programme de prépa (MPSI, MP) ; un article peut l'ajouter quand il
démontre un théorème. Pour un article, `ordre` est son numéro : le plus grand est le plus récent.

`titre_seo` et `description` (facultatifs) sont le titre et le résumé que voient les moteurs
de recherche, à la place de ceux que le site compose. Ils ne touchent pas au texte : les
changer ne repasse pas une fiche publiée en brouillon (voir seo/PROCEDURE.md).
"""

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

NOTES_DIR = Path(__file__).resolve().parent / "notes"
CYCLES = ("sup", "spe", "lic")
# Dossier, nature des textes qu'il contient, cycle.
FOLDERS = (
    ("sup", "fiche", "sup"),
    ("spe", "fiche", "spe"),
    ("licence", "fiche", "lic"),
    ("demonstrations", "demonstration", "spe"),
    ("articles", "article", "spe"),
)
# Fiches retirées parce qu'elles doublaient une autre fiche : l'import les supprime, et le site
# redirige leur adresse (et celle de leur PDF) vers la fiche qui les remplace. La même liste
# est dans frontend/src/lib/retired-notes.json, lue par next.config.ts.
RETIRED = {
    "series-familles-sommables": "series-numeriques",
    "formulaire-criteres-convergence-series": "series-numeriques",
    "formulaire-nombres-complexes": "nombres-complexes",
    "formulaire-developpements-limites": "developpements-limites",
    "formulaire-series-entieres": "series-entieres",
    "formulaire-integrales-generalisees": "integrales-generalisees",
    "formulaire-lois-usuelles": "variables-aleatoires-discretes",
}
STATUSES = ("au-programme", "preuve-hors-programme", "hors-programme")
REQUIRED = {"titre", "programmes", "ordre"}
KNOWN = REQUIRED | {"notion", "statut", "titre_seo", "description"}
# Au-delà, Google coupe le titre ou le résumé (voir aussi seo/controle.py, plus strict).
SEO_TITLE_MAX = 70
DESCRIPTION_MAX = 200
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass(frozen=True)
class Source:
    slug: str
    cycle: str
    title: str
    programs: str
    position: int
    topic: str | None
    body: str
    kind: str = "fiche"
    status: str = ""
    seo_title: str = ""
    description: str = ""

    @property
    def digest(self):
        fields = (self.cycle, self.title, self.programs, str(self.position), self.topic or "", self.body)
        if self.kind != "fiche":
            fields += (self.kind, self.status)
        # Seulement s'ils sont là : l'empreinte des autres textes ne bouge pas.
        if self.seo_title or self.description:
            fields += ("seo", self.seo_title, self.description)
        return hashlib.sha256("\x1f".join(fields).encode()).hexdigest()


def parse(text, *, slug, cycle, kind="fiche"):
    """Un texte lu depuis son fichier ; ValueError si l'en-tête est incomplet ou inconnu."""
    if not SLUG.match(slug):
        raise ValueError(f"{slug} : nom de fichier invalide (minuscules, chiffres et tirets).")
    if not text.startswith("---\n"):
        raise ValueError(f"{slug} : l'en-tête (entre deux lignes ---) manque.")
    header, separator, body = text[4:].partition("\n---\n")
    if not separator:
        raise ValueError(f"{slug} : l'en-tête n'est pas fermé par une ligne ---.")
    fields = {}
    for line in header.splitlines():
        key, colon, value = line.partition(":")
        if not colon or key.strip() not in KNOWN:
            raise ValueError(f"{slug} : ligne d'en-tête inconnue « {line} ».")
        fields[key.strip()] = value.strip()
    missing = REQUIRED - fields.keys()
    if missing:
        raise ValueError(f"{slug} : il manque {', '.join(sorted(missing))} dans l'en-tête.")
    if not fields["ordre"].isdigit():
        raise ValueError(f"{slug} : « ordre » doit être un entier.")
    if not body.strip():
        raise ValueError(f"{slug} : la fiche est vide.")
    status = fields.get("statut", "")
    if kind == "demonstration" and status not in STATUSES:
        raise ValueError(f"{slug} : « statut » doit valoir {', '.join(STATUSES)}.")
    if kind == "article" and status and status not in STATUSES:
        raise ValueError(f"{slug} : « statut », s'il est là, doit valoir {', '.join(STATUSES)}.")
    if kind == "fiche" and status:
        raise ValueError(f"{slug} : « statut » est réservé aux démonstrations et aux articles.")
    seo_title = fields.get("titre_seo", "")
    description = fields.get("description", "")
    if len(seo_title) > SEO_TITLE_MAX:
        raise ValueError(f"{slug} : « titre_seo » dépasse {SEO_TITLE_MAX} caractères.")
    if len(description) > DESCRIPTION_MAX:
        raise ValueError(f"{slug} : « description » dépasse {DESCRIPTION_MAX} caractères.")
    return Source(
        slug=slug,
        cycle=cycle,
        title=fields["titre"],
        programs=fields["programmes"],
        position=int(fields["ordre"]),
        topic=fields.get("notion") or None,
        body=body.strip() + "\n",
        kind=kind,
        status=status,
        seo_title=seo_title,
        description=description,
    )


def load_sources(directory=NOTES_DIR):
    """Tous les textes : fiches de sup, de spé, de licence, démonstrations, puis articles, chacun
    dans l'ordre de son sommaire."""
    sources = []
    for folder, kind, cycle in FOLDERS:
        for path in sorted((directory / folder).glob("*.md")):
            sources.append(parse(path.read_text(encoding="utf-8"), slug=path.stem, cycle=cycle, kind=kind))
    slugs = [source.slug for source in sources]
    revived = sorted(set(slugs) & RETIRED.keys())
    if revived:
        raise ValueError(f"Fiches retirées revenues : {', '.join(revived)}. Retire-les de RETIRED ou supprime le fichier.")
    duplicates = sorted({slug for slug in slugs if slugs.count(slug) > 1})
    if duplicates:
        raise ValueError(f"Fiches en double : {', '.join(duplicates)}.")
    order = [(kind, cycle) for _, kind, cycle in FOLDERS]
    return sorted(sources, key=lambda source: (order.index((source.kind, source.cycle)), source.position, source.title))
