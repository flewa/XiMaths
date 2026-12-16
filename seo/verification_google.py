"""Fait du compte de service un propriétaire validé de ximaths.fr dans la Search Console,
sans passer par « Ajouter un utilisateur ». Depuis avril 2026, la Search Console refuse
souvent d'y ajouter un compte de service récent (« adresse e-mail introuvable ») ; le compte
prouve alors lui-même qu'il gère le site, comme le propriétaire l'a fait pour lui. Lancé par
.github/workflows/search-console.yml (« Run workflow ») ; voir seo/PROCEDURE.md.

Deux propriétés possibles, chacune avec sa preuve :

- la propriété https://ximaths.fr/ (préfixe d'URL), par un fichier sur le site :
  « jeton » donne le nom et le contenu du fichier à mettre dans frontend/public ; une fois le
  site déployé avec ce fichier, « validation » demande à Google de le lire ;
- la propriété de domaine ximaths.fr, par un enregistrement TXT dans la zone DNS du domaine :
  « jeton-dns » donne la valeur de l'enregistrement ; une fois l'enregistrement ajouté chez
  l'hébergeur du domaine, « validation-dns » demande à Google de le lire. C'est la propriété
  à viser quand le propriétaire a validé son domaine par DNS : les chiffres sont chez elle,
  et un nouveau propriétaire les voit tous, historique compris.

    GSC_SERVICE_ACCOUNT_JSON='{…}' python seo/verification_google.py jeton|validation
    GSC_SERVICE_ACCOUNT_JSON='{…}' python seo/verification_google.py jeton-dns|validation-dns

Il faut activer « Google Site Verification API » dans le projet Google Cloud du compte de
service. Les journaux des workflows d'un dépôt public sont publics : rien de ce qui est
affiché ici ne doit nommer un propriétaire (Google renvoie la liste de leurs adresses à la
validation, elle n'est pas affichée).
"""

import json
import os
import re
import sys
import urllib.parse

SITE = os.environ.get("GSC_VERIFICATION_SITE", "https://ximaths.fr/")
DOMAIN = "ximaths.fr"
SCOPES = [
    "https://www.googleapis.com/auth/siteverification",
    "https://www.googleapis.com/auth/webmasters",
]
VERIFICATION_API = "https://www.googleapis.com/siteVerification/v1"
SEARCH_CONSOLE_API = "https://searchconsole.googleapis.com/webmasters/v3"
METHOD = "FILE"
# Ce que Google vérifie (site), comment (method) et la propriété Search Console qui en découle.
TARGETS = {
    "fichier": {"site": {"type": "SITE", "identifier": SITE}, "method": METHOD, "property": SITE},
    "dns": {
        "site": {"type": "INET_DOMAIN", "identifier": DOMAIN},
        "method": "DNS_TXT",
        "property": f"sc-domain:{DOMAIN}",
    },
}
DNS_TOKEN = re.compile(r"google-site-verification=[A-Za-z0-9_-]+")


def session():
    # Importés ici : les tests (et la CI, qui ne les installe pas) n'en ont pas besoin.
    import requests
    from google.auth.transport.requests import Request
    from google.oauth2 import service_account

    info = json.loads(os.environ["GSC_SERVICE_ACCOUNT_JSON"])
    credentials = service_account.Credentials.from_service_account_info(info, scopes=SCOPES)
    credentials.refresh(Request())
    http = requests.Session()
    http.headers["Authorization"] = f"Bearer {credentials.token}"
    return http


def verification_file(token):
    """Le fichier que Google lira : son nom est le jeton, son contenu le rappelle."""
    if not token.startswith("google") or not token.endswith(".html") or "/" in token:
        raise ValueError(f"Jeton inattendu : {token!r}")
    return token, f"google-site-verification: {token}"


def dns_record(token):
    """La valeur de l'enregistrement TXT : Google la donne telle quelle."""
    if not DNS_TOKEN.fullmatch(token):
        raise ValueError(f"Jeton inattendu : {token!r}")
    return token


def explain(response, what, target="fichier"):
    """Un message d'erreur sans le détail de Google, qui peut nommer le projet ou des comptes."""
    try:
        error = response.json().get("error", {})
    except ValueError:
        error = {}
    reasons = {detail.get("reason") for detail in error.get("details", []) if isinstance(detail, dict)}
    reasons |= {item.get("reason") for item in error.get("errors", []) if isinstance(item, dict)}
    if "SERVICE_DISABLED" in reasons or "accessNotConfigured" in reasons:
        hint = (
            "l'API n'est pas activée dans le projet Google Cloud : « API et services », "
            "« Bibliothèque », « Google Site Verification API » (et « Google Search Console "
            "API »), « Activer », puis relancer dans quelques minutes."
        )
    elif response.status_code in (400, 403) and what == "validation" and target == "dns":
        hint = (
            "Google n'a pas trouvé l'enregistrement TXT du domaine : est-il dans la zone DNS "
            "de ximaths.fr (type TXT, sous-domaine vide) ? Une modification du DNS peut mettre "
            "quelques heures à se propager : relancer plus tard."
        )
    elif response.status_code in (400, 403) and what == "validation":
        hint = (
            "Google n'a pas trouvé le fichier de validation sur le site : est-il dans "
            "frontend/public, et le site est-il déployé ?"
        )
    else:
        hint = error.get("status") or "voir le code HTTP"
    return f"{what} : refusé par Google (HTTP {response.status_code}) : {hint}"


def site_body(target="fichier"):
    return {"site": TARGETS[target]["site"]}


def get_token(http, target="fichier"):
    response = http.post(
        f"{VERIFICATION_API}/token",
        json={**site_body(target), "verificationMethod": TARGETS[target]["method"]},
        timeout=30,
    )
    if not response.ok:
        sys.exit(explain(response, "jeton", target))
    return response.json()["token"]


def verify(http, target="fichier"):
    response = http.post(
        f"{VERIFICATION_API}/webResource",
        params={"verificationMethod": TARGETS[target]["method"]},
        json=site_body(target),
        timeout=60,
    )
    if not response.ok:
        sys.exit(explain(response, "validation", target))
    # La Search Console du compte de service : la propriété s'y ajoute (sans effet si elle y est).
    prop = urllib.parse.quote(TARGETS[target]["property"], safe="")
    response = http.put(f"{SEARCH_CONSOLE_API}/sites/{prop}", timeout=30)
    if not response.ok:
        sys.exit(explain(response, "ajout à la Search Console"))
    response = http.get(f"{SEARCH_CONSOLE_API}/sites", timeout=30)
    if not response.ok:
        sys.exit(explain(response, "liste des propriétés"))
    return [(entry["siteUrl"], entry["permissionLevel"]) for entry in response.json().get("siteEntry", [])]


def summary(lines):
    """Affiché dans le journal et, sur GitHub, dans le résumé du run."""
    text = "\n".join(lines)
    print(text)
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(text + "\n")


STEPS = ("jeton", "validation", "jeton-dns", "validation-dns")


def main(argv):
    if len(argv) != 2 or argv[1] not in STEPS:
        sys.exit("Usage : verification_google.py " + "|".join(STEPS))
    step = argv[1]
    target = "dns" if step.endswith("-dns") else "fichier"
    http = session()
    if step == "jeton":
        name, content = verification_file(get_token(http))
        summary([
            f"Fichier de validation pour {SITE} :",
            "",
            f"- nom : `frontend/public/{name}`",
            f"- contenu : `{content}`",
        ])
    elif step == "jeton-dns":
        value = dns_record(get_token(http, "dns"))
        summary([
            f"Enregistrement à ajouter dans la zone DNS de {DOMAIN} (chez OVH : Domaines, {DOMAIN}, "
            "Zone DNS, Ajouter une entrée) :",
            "",
            "- type : `TXT`",
            "- sous-domaine : laisser vide",
            f"- valeur : `{value}`",
            "",
            "Garder l'enregistrement google-site-verification déjà présent : chaque propriétaire a le sien.",
        ])
    else:
        sites = verify(http, target)
        what = SITE if target == "fichier" else f"{DOMAIN} (propriété de domaine)"
        summary([f"{what} : le compte de service est propriétaire validé.", ""]
                + [f"- {site} : {level}" for site, level in sites])


if __name__ == "__main__":
    main(sys.argv)
