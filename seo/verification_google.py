"""Fait du compte de service un propriétaire validé de https://ximaths.fr/ dans la Search
Console, sans passer par « Ajouter un utilisateur ». Depuis avril 2026, la Search Console
refuse souvent d'y ajouter un compte de service récent (« adresse e-mail introuvable ») ; le
compte prouve alors lui-même qu'il gère le site, avec un fichier de validation, comme le
propriétaire l'a fait pour lui. Lancé par .github/workflows/search-console.yml (« Run
workflow », étape « jeton » puis « validation ») ; voir seo/PROCEDURE.md.

    GSC_SERVICE_ACCOUNT_JSON='{…}' python seo/verification_google.py jeton
    GSC_SERVICE_ACCOUNT_JSON='{…}' python seo/verification_google.py validation

« jeton » donne le nom et le contenu du fichier à mettre dans frontend/public ; une fois le
site déployé avec ce fichier, « validation » demande à Google de le lire.

Il faut activer « Google Site Verification API » dans le projet Google Cloud du compte de
service. Les journaux des workflows d'un dépôt public sont publics : rien de ce qui est
affiché ici ne doit nommer un propriétaire (Google renvoie la liste de leurs adresses à la
validation, elle n'est pas affichée).
"""

import json
import os
import sys
import urllib.parse

SITE = os.environ.get("GSC_VERIFICATION_SITE", "https://ximaths.fr/")
SCOPES = [
    "https://www.googleapis.com/auth/siteverification",
    "https://www.googleapis.com/auth/webmasters",
]
VERIFICATION_API = "https://www.googleapis.com/siteVerification/v1"
SEARCH_CONSOLE_API = "https://searchconsole.googleapis.com/webmasters/v3"
METHOD = "FILE"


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


def explain(response, what):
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
    elif response.status_code in (400, 403) and what == "validation":
        hint = (
            "Google n'a pas trouvé le fichier de validation sur le site : est-il dans "
            "frontend/public, et le site est-il déployé ?"
        )
    else:
        hint = error.get("status") or "voir le code HTTP"
    return f"{what} : refusé par Google (HTTP {response.status_code}) : {hint}"


def site_body():
    return {"site": {"type": "SITE", "identifier": SITE}}


def get_token(http):
    response = http.post(
        f"{VERIFICATION_API}/token", json={**site_body(), "verificationMethod": METHOD}, timeout=30
    )
    if not response.ok:
        sys.exit(explain(response, "jeton"))
    return response.json()["token"]


def verify(http):
    response = http.post(
        f"{VERIFICATION_API}/webResource",
        params={"verificationMethod": METHOD},
        json=site_body(),
        timeout=60,
    )
    if not response.ok:
        sys.exit(explain(response, "validation"))
    # La Search Console du compte de service : la propriété s'y ajoute (sans effet si elle y est).
    response = http.put(f"{SEARCH_CONSOLE_API}/sites/{urllib.parse.quote(SITE, safe='')}", timeout=30)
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


def main(argv):
    if len(argv) != 2 or argv[1] not in ("jeton", "validation"):
        sys.exit("Usage : verification_google.py jeton|validation")
    http = session()
    if argv[1] == "jeton":
        name, content = verification_file(get_token(http))
        summary([
            f"Fichier de validation pour {SITE} :",
            "",
            f"- nom : `frontend/public/{name}`",
            f"- contenu : `{content}`",
        ])
    else:
        sites = verify(http)
        summary([f"{SITE} : le compte de service est propriétaire validé.", ""]
                + [f"- {site} : {level}" for site, level in sites])


if __name__ == "__main__":
    main(sys.argv)
