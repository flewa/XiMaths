"""Ce que la routine SEO fait aujourd'hui, tiré du relevé Search Console
(seo/search_console.py) et des journaux de la routine. Rien d'autre que Python.

    python seo/opportunites.py rapport [seo/donnees/search-console.json]
    python seo/opportunites.py urls --depuis <commit> [--verifier]

`rapport` écrit, en Markdown : les pages à refaire, les titres à réécrire, les requêtes
orphelines (le site sort dans Google, mais sans page faite pour elles) et les changements des
semaines passées à juger. `urls` liste les adresses des textes ajoutés ou changés depuis un
commit : celles à faire indexer à la main dans la Search Console (10 par jour au plus).

Seuls les textes de la rédaction sont proposés à la refonte (démonstrations, fiches,
pages anglaises) : les exercices et les copies sont écrits par les membres.
"""

import argparse
import csv
import json
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "backend" / "courses" / "notes"
ENGLISH = ROOT / "frontend" / "content" / "en"
TITLE_LOG = ROOT / "seo" / "journal-titres.csv"
REWRITE_LOG = ROOT / "seo" / "journal-refontes.csv"
SITE = "https://ximaths.fr"

# Taux de clic moyen selon la position dans Google (moyennes publiées, toutes requêtes
# confondues) : un repère pour repérer les titres qui attirent peu, pas une vérité. Entre deux
# positions, on interpole.
CTR_CURVE = [(1, 0.28), (2, 0.16), (3, 0.11), (4, 0.08), (5, 0.06), (6, 0.045), (7, 0.035), (8, 0.03),
             (9, 0.025), (10, 0.02), (15, 0.01), (20, 0.006), (30, 0.003)]
MIN_IMPRESSIONS = 30  # En dessous, un taux de clic ne veut rien dire.
MIN_ORPHAN_IMPRESSIONS = 10
WEAK_TITLE = 0.6  # Titre à réécrire : moins de 60 % du taux de clic attendu à sa position.
REWRITE_PAUSE = timedelta(days=28)  # Une refonte se juge au bout de 28 jours ; on n'y retouche pas avant.
TITLE_PAUSE = timedelta(days=21)
DAILY_URLS = 10  # Demandes d'indexation à la main : Google en limite le nombre.


def expected_ctr(position):
    if position <= CTR_CURVE[0][0]:
        return CTR_CURVE[0][1]
    for (p1, c1), (p2, c2) in zip(CTR_CURVE, CTR_CURVE[1:]):
        if position <= p2:
            return c1 + (c2 - c1) * (position - p1) / (p2 - p1)
    return 0.002


def text_for(address):
    """Le fichier du texte servi à cette adresse, ou None si ce n'est pas un texte de la rédaction."""
    parts = [part for part in urlsplit(address).path.split("/") if part]
    if len(parts) != 2:
        return None
    folder, slug = parts
    if folder in ("demonstrations", "articles"):
        candidates = [NOTES / folder / f"{slug}.md"]
    elif folder == "rappels":
        candidates = [NOTES / cycle / f"{slug}.md" for cycle in ("sup", "spe", "licence")]
    elif folder == "en":
        candidates = [ENGLISH / f"{slug}.md"]
    else:
        return None
    return next((path for path in candidates if path.exists()), None)


def address_for(path):
    """L'adresse d'un texte de la rédaction, ou None."""
    path = (ROOT / path).resolve()
    if path.suffix != ".md":
        return None
    if path.parent == ENGLISH:
        return f"{SITE}/en/{path.stem}"
    if path.parent in (NOTES / "demonstrations", NOTES / "articles"):
        return f"{SITE}/{path.parent.name}/{path.stem}"
    if path.parent.parent == NOTES:
        return f"{SITE}/rappels/{path.stem}"
    return None


def read_log(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def last_change(log, today):
    """Pour chaque adresse, le nombre de jours depuis son dernier changement noté."""
    latest = {}
    for entry in log:
        day = date.fromisoformat(entry["date"])
        latest[entry["adresse"]] = max(day, latest.get(entry["adresse"], day))
    return {address: today - day for address, day in latest.items()}


def missed_clicks(row):
    return row["impressions"] * max(0.0, expected_ctr(row["position"]) - row["ctr"])


def rewrite_candidates(pages, rewrites, today, limit=5):
    """Pages qui ont de la marge : vues souvent, entre la 4e et la 20e place, cliquées moins
    qu'attendu. Classées par clics manqués."""
    recent = last_change(rewrites, today)
    found = [
        row for row in pages
        if text_for(row["adresse"])
        and row["impressions"] >= MIN_IMPRESSIONS
        and 4 <= row["position"] <= 20
        and row["ctr"] < expected_ctr(row["position"])
        and recent.get(row["adresse"], REWRITE_PAUSE) >= REWRITE_PAUSE
    ]
    return sorted(found, key=missed_clicks, reverse=True)[:limit]


def title_candidates(pages, titles, today, limit=5):
    """Pages bien placées (20 premières) dont le titre attire peu : moins de 60 % du taux de
    clic attendu à leur position."""
    recent = last_change(titles, today)
    found = [
        row for row in pages
        if text_for(row["adresse"])
        and row["impressions"] >= MIN_IMPRESSIONS
        and row["position"] <= 20
        and row["ctr"] < WEAK_TITLE * expected_ctr(row["position"])
        and recent.get(row["adresse"], TITLE_PAUSE) >= TITLE_PAUSE
    ]
    return sorted(found, key=missed_clicks, reverse=True)[:limit]


def orphan_queries(pairs, limit=15):
    """Requêtes pour lesquelles Google montre le site, mais sans texte fait pour elles : la
    meilleure page est l'accueil, un chapitre, un exercice… ou loin derrière (au-delà de 15)."""
    best = {}
    impressions = {}
    for row in pairs:
        query = row["requete"]
        impressions[query] = impressions.get(query, 0) + row["impressions"]
        if query not in best or row["position"] < best[query]["position"]:
            best[query] = row
    found = []
    for query, row in best.items():
        if impressions[query] < MIN_ORPHAN_IMPRESSIONS:
            continue
        if text_for(row["adresse"]) and row["position"] <= 15:
            continue
        found.append({"requete": query, "impressions": impressions[query], "adresse": row["adresse"], "position": row["position"]})
    return sorted(found, key=lambda item: item["impressions"], reverse=True)[:limit]


def judge(log, pages, period_start, kind):
    """Les changements dont la période relevée commence après eux : on peut les juger.
    Titres : le taux de clic ; refontes : les clics et la position."""
    by_address = {row["adresse"]: row for row in pages}
    verdicts = []
    for entry in log:
        if entry.get("verdict") or date.fromisoformat(entry["date"]) >= period_start:
            continue
        now = by_address.get(entry["adresse"], {"clics": 0, "impressions": 0, "ctr": 0.0, "position": 0.0})
        if kind == "titre":
            before = float(entry["ctr_avant"] or 0)
            if before > 0 and now["ctr"] <= before * 2 / 3:
                verdict = "perdu : reprendre l'ancien titre"
            elif now["ctr"] >= before * 1.1 and now["ctr"] > 0:
                verdict = "gagné"
            else:
                verdict = "neutre"
        else:
            clicks_before = int(float(entry["clics_avant"] or 0))
            position_before = float(entry["position_avant"] or 0)
            gained = now["clics"] - clicks_before
            moved = position_before - now["position"] if now["position"] and position_before else 0
            if (gained >= 3 and now["clics"] >= 1.2 * clicks_before) or moved >= 2:
                verdict = "gagnée"
            elif (gained <= -3 and now["clics"] <= 0.8 * clicks_before) or moved <= -2:
                verdict = "perdue : à corriger"
            else:
                verdict = "neutre"
        verdicts.append({**entry, "maintenant": now, "verdict": verdict})
    return verdicts


def percent(value):
    return f"{100 * value:.1f} %".replace(".", ",")


def top_queries(pairs, address, count=5):
    rows = [row for row in pairs if row["adresse"] == address]
    return sorted(rows, key=lambda row: row["impressions"], reverse=True)[:count]


def report(data, today=None):
    today = today or date.today()
    pages = data["pages"]["recente"]
    previous = data["pages"].get("precedente", [])
    pairs = data["pages_requetes"]["recente"]
    period = data["periodes"]["recente"]
    period_start = date.fromisoformat(period["debut"])
    rewrites, titles = read_log(REWRITE_LOG), read_log(TITLE_LOG)
    lines = [f"# Opportunités SEO du {today.isoformat()}", ""]

    def totals(rows):
        return sum(row["clics"] for row in rows), sum(row["impressions"] for row in rows)

    clicks, shown = totals(pages)
    clicks_before, shown_before = totals(previous)
    lines += [
        f"Période : {period['debut']} → {period['fin']} ({data['site']}).",
        f"Clics : {clicks} (avant : {clicks_before}). Impressions : {shown} (avant : {shown_before}).",
        "",
        "## Pages à refaire",
        "",
    ]
    for row in rewrite_candidates(pages, rewrites, today) or []:
        lines.append(
            f"- {row['adresse']} — {row['impressions']} impressions, position {row['position']}, "
            f"taux de clic {percent(row['ctr'])} (attendu ≈ {percent(expected_ctr(row['position']))}), "
            f"≈ {missed_clicks(row):.0f} clics manqués. Fichier : {text_for(row['adresse']).relative_to(ROOT)}"
        )
        for pair in top_queries(pairs, row["adresse"]):
            lines.append(f"  - « {pair['requete']} » : {pair['impressions']} impressions, position {pair['position']}")
    if lines[-1] == "":
        lines.append("Aucune pour l'instant.")
    lines += ["", "## Titres à réécrire", ""]
    start = len(lines)
    for row in title_candidates(pages, titles, today):
        main = top_queries(pairs, row["adresse"], 1)
        query = f" Requête principale : « {main[0]['requete']} »." if main else ""
        lines.append(
            f"- {row['adresse']} — position {row['position']}, taux de clic {percent(row['ctr'])} "
            f"(attendu ≈ {percent(expected_ctr(row['position']))}), {row['impressions']} impressions.{query}"
        )
    if len(lines) == start:
        lines.append("Aucun pour l'instant.")
    lines += ["", "## Requêtes orphelines", ""]
    start = len(lines)
    for item in orphan_queries(pairs):
        lines.append(f"- « {item['requete']} » : {item['impressions']} impressions ; meilleure page {item['adresse']} (position {item['position']})")
    if len(lines) == start:
        lines.append("Aucune pour l'instant.")
    lines += ["", "## Changements à juger", ""]
    start = len(lines)
    for entry in judge(titles, pages, period_start, "titre"):
        lines.append(
            f"- Titre du {entry['date']}, {entry['adresse']} : taux de clic {percent(float(entry['ctr_avant'] or 0))} → "
            f"{percent(entry['maintenant']['ctr'])}. Verdict : {entry['verdict']}."
        )
    for entry in judge(rewrites, pages, period_start, "refonte"):
        lines.append(
            f"- Refonte du {entry['date']}, {entry['adresse']} : {entry['clics_avant']} → {entry['maintenant']['clics']} clics, "
            f"position {entry['position_avant']} → {entry['maintenant']['position']}. Verdict : {entry['verdict']}."
        )
    if len(lines) == start:
        lines.append("Rien à juger : un changement se juge quand toute la période relevée lui est postérieure.")
    return "\n".join(lines) + "\n"


def changed_texts(since):
    """Les textes de la rédaction ajoutés, puis changés, depuis un commit."""
    found = []
    for flag in ("A", "M"):
        output = subprocess.run(
            ["git", "diff", "--name-only", f"--diff-filter={flag}", since, "HEAD", "--",
             "backend/courses/notes", "frontend/content/en"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout
        found += [address for address in map(address_for, output.split()) if address and address not in found]
    return found


def online(address):
    try:
        with urllib.request.urlopen(urllib.request.Request(address), timeout=20) as response:
            return response.status == 200
    except (urllib.error.URLError, TimeoutError):
        return False


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    report_parser = commands.add_parser("rapport")
    report_parser.add_argument("donnees", nargs="?", default=str(ROOT / "seo" / "donnees" / "search-console.json"))
    urls_parser = commands.add_parser("urls")
    urls_parser.add_argument("--depuis", required=True, help="commit de départ (le déploiement précédent)")
    urls_parser.add_argument("--verifier", action="store_true", help="ne garder que les pages en ligne")
    args = parser.parse_args(argv)
    if args.command == "rapport":
        with open(args.donnees, encoding="utf-8") as handle:
            sys.stdout.write(report(json.load(handle)))
        return
    addresses = changed_texts(args.depuis)
    if args.verifier:
        offline = [address for address in addresses if not online(address)]
        addresses = [address for address in addresses if address not in offline]
        for address in offline:
            print(f"# pas en ligne (brouillon à publier dans l'admin ?) : {address}")
    print("\n".join(addresses[:DAILY_URLS]))


if __name__ == "__main__":
    main()
