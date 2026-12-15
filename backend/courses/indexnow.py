"""IndexNow : prévient Bing (et les moteurs qui partagent ses signaux : Yandex, Seznam, Naver)
qu'une page vient de paraître ou de changer, pour qu'il la lise sans attendre son passage.
Google ne lit pas IndexNow : pour lui, on demande l'indexation dans la Search Console.

La clé n'est pas un secret : le protocole la publie à la racine du site
(frontend/public/<clé>.txt), où le moteur vérifie que l'envoi vient bien du site."""

import json
import logging
import threading
import urllib.request

from django.conf import settings

KEY = "92a803b9bc81b0b8eb8a40c103d5abb7"
ENDPOINT = "https://api.indexnow.org/indexnow"

logger = logging.getLogger(__name__)


def notify(paths):
    """Envoie les adresses (chemins du site) à IndexNow. Ne lève jamais : un moteur absent ne
    doit pas empêcher de publier. Renvoie True si l'envoi a été accepté."""
    if not settings.INDEXNOW_ENABLED or not paths:
        return False
    site = settings.FRONTEND_URL.rstrip("/")
    payload = {
        "host": site.split("://", 1)[-1],
        "key": KEY,
        "keyLocation": f"{site}/{KEY}.txt",
        "urlList": [f"{site}{path}" for path in paths],
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return 200 <= response.status < 300
    except Exception as error:  # Réseau, refus du moteur : on note et on passe.
        logger.warning("IndexNow : envoi refusé ou impossible (%s).", error)
        return False


def notify_later(paths):
    """Comme notify, sans faire attendre la publication."""
    if settings.INDEXNOW_ENABLED and paths:
        threading.Thread(target=notify, args=(list(paths),), daemon=True).start()
