"""Relevé Search Console : pour les 28 derniers jours connus et les 28 d'avant, les clics,
impressions, taux de clic et positions moyennes, par page, par requête et par couple
(page, requête). Lancé chaque nuit par .github/workflows/search-console.yml ; le résultat
(un fichier JSON) est gardé comme « artifact » de ce workflow, pas dans le dépôt.

    GSC_SERVICE_ACCOUNT_JSON='{…}' python seo/search_console.py seo/donnees/search-console.json

GSC_SERVICE_ACCOUNT_JSON est la clé du compte de service Google, ajouté en lecture seule
(« Accès restreint ») à la propriété Search Console : un secret du dépôt GitHub, jamais un
fichier du dépôt. GSC_SITE (facultatif) choisit la propriété ; sinon, la première qui
contient ximaths.fr, de préférence la propriété de domaine.

Les données de Google arrivent avec deux ou trois jours de retard : la période s'arrête
trois jours avant aujourd'hui.
"""

import json
import os
import sys
import urllib.parse
from datetime import date, datetime, timedelta, timezone

import requests
from google.auth.transport.requests import Request
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
API = "https://searchconsole.googleapis.com/webmasters/v3"
DOMAIN = "ximaths.fr"
PAGE_SIZE = 25000
DELAY_DAYS = 3
PERIOD_DAYS = 28


def session():
    info = json.loads(os.environ["GSC_SERVICE_ACCOUNT_JSON"])
    credentials = service_account.Credentials.from_service_account_info(info, scopes=SCOPES)
    credentials.refresh(Request())
    http = requests.Session()
    http.headers["Authorization"] = f"Bearer {credentials.token}"
    return http


def pick_site(http):
    wanted = os.environ.get("GSC_SITE")
    if wanted:
        return wanted
    response = http.get(f"{API}/sites", timeout=30)
    response.raise_for_status()
    sites = [entry["siteUrl"] for entry in response.json().get("siteEntry", []) if DOMAIN in entry["siteUrl"]]
    if not sites:
        sys.exit(f"Le compte de service n'a accès à aucune propriété {DOMAIN} : ajoute-le dans la Search Console.")
    # La propriété de domaine couvre www, http et https.
    return sorted(sites, key=lambda site: not site.startswith("sc-domain:"))[0]


def query(http, site, start, end, dimensions):
    """Toutes les lignes (Google renvoie au plus 25 000 lignes par appel)."""
    url = f"{API}/sites/{urllib.parse.quote(site, safe='')}/searchAnalytics/query"
    rows, offset = [], 0
    while True:
        body = {
            "startDate": start.isoformat(),
            "endDate": end.isoformat(),
            "dimensions": dimensions,
            "rowLimit": PAGE_SIZE,
            "startRow": offset,
        }
        response = http.post(url, json=body, timeout=60)
        response.raise_for_status()
        batch = response.json().get("rows", [])
        rows += batch
        if len(batch) < PAGE_SIZE:
            return rows
        offset += PAGE_SIZE


def shape(rows, dimensions):
    """Les lignes de Google, avec des noms lisibles et des nombres arrondis."""
    names = {"page": "adresse", "query": "requete"}
    shaped = []
    for row in rows:
        item = {names[dimension]: key for dimension, key in zip(dimensions, row["keys"])}
        item.update(
            clics=row["clicks"],
            impressions=row["impressions"],
            ctr=round(row["ctr"], 4),
            position=round(row["position"], 1),
        )
        shaped.append(item)
    return shaped


def periods(today):
    end = today - timedelta(days=DELAY_DAYS)
    recent = (end - timedelta(days=PERIOD_DAYS - 1), end)
    previous_end = recent[0] - timedelta(days=1)
    previous = (previous_end - timedelta(days=PERIOD_DAYS - 1), previous_end)
    return {"recente": recent, "precedente": previous}


def main(output):
    http = session()
    site = pick_site(http)
    report = {
        "site": site,
        "genere_le": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "periodes": {},
        "pages": {},
        "requetes": {},
        "pages_requetes": {},
    }
    for name, (start, end) in periods(date.today()).items():
        report["periodes"][name] = {"debut": start.isoformat(), "fin": end.isoformat()}
        for key, dimensions in (("pages", ["page"]), ("requetes", ["query"]), ("pages_requetes", ["page", "query"])):
            report[key][name] = shape(query(http, site, start, end, dimensions), dimensions)
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=1)
    recent = report["pages"]["recente"]
    print(
        f"{site} : {len(recent)} pages vues dans Google, "
        f"{sum(row['clics'] for row in recent)} clics, {sum(row['impressions'] for row in recent)} impressions "
        f"({report['periodes']['recente']['debut']} → {report['periodes']['recente']['fin']})."
    )


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "seo/donnees/search-console.json")
