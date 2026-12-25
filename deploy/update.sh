#!/usr/bin/env bash
# Met le site à jour avec la dernière version du code, sans perdre de données :
#
#   sudo ./deploy/update.sh
#
# Les migrations passent avant le redémarrage de l'API (service « migrate »).
set -euo pipefail

cd "$(dirname "$0")/.."
[ "$(id -u)" -eq 0 ] || { echo "Lance le script avec sudo : sudo ./deploy/update.sh" >&2; exit 1; }
[ -f .env.prod ] || { echo "Pas de .env.prod : installe d'abord avec ./deploy/install.sh" >&2; exit 1; }

# Une sauvegarde juste avant, au cas où.
[ -x /etc/cron.daily/ximaths-sauvegarde ] && /etc/cron.daily/ximaths-sauvegarde

avant=$(git rev-parse HEAD)
git pull --ff-only
# Sans buildx, Compose construit avec son propre moteur (voir install.sh).
docker buildx version >/dev/null 2>&1 || export COMPOSE_BAKE=false
compose=(docker compose -f docker-compose.prod.yml --env-file .env.prod)
repond() {
  "${compose[@]}" exec -T backend python -c 'import urllib.request as u; u.urlopen(u.Request("http://127.0.0.1:8000/api/health", headers={"Host": "backend"}), timeout=3)' >/dev/null 2>&1 \
    && "${compose[@]}" exec -T frontend wget -q -T 5 -O /dev/null http://127.0.0.1:3000/cgu
}
# Les images en service, gardées sous le nom « precedente » : ./deploy/retour.sh y revient en
# quelques secondes si la nouvelle version ne va pas. Seulement si elles marchent, et si le code
# change : relancer ce script après un échec ne doit pas effacer la dernière bonne version.
if [ "$avant" != "$(git rev-parse HEAD)" ] && repond; then
  for service in backend scheduler frontend; do
    conteneur=$("${compose[@]}" ps -aq "$service" | head -n 1)
    [ -n "$conteneur" ] || continue
    docker tag "$(docker inspect -f '{{.Image}}' "$conteneur")" "ximaths-$service:precedente"
  done
  printf '%s\n' "$avant" > /var/lib/ximaths-version-precedente
fi
# On construit tout avant de toucher au site : il reste en ligne pendant ce temps. Caddy fait
# ensuite patienter les visites, les quelques secondes où l'API puis le front redémarrent.
"${compose[@]}" build
"${compose[@]}" up -d
echo "Vérification du site…"
for essai in $(seq 1 30); do
  if repond; then
    break
  fi
  if [ "$essai" -eq 30 ]; then
    echo "[!] Le site ne répond pas avec la nouvelle version. Pour revenir à la précédente : sudo ./deploy/retour.sh" >&2
    exit 1
  fi
  sleep 2
done
# Caddy ne relit pas son Caddyfile tout seul, et « up » ne le redémarre pas : le conteneur
# verrait encore l'ancien fichier (www, en-têtes…).
if ! git diff --quiet "$avant" HEAD -- Caddyfile; then
  docker compose -f docker-compose.prod.yml --env-file .env.prod restart caddy
fi
# Exercices ajoutés à la rédaction depuis la dernière fois ; les autres ne bougent pas.
docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T backend python manage.py import_exercises
# Pages anglaises ajoutées ou changées : Bing les lit sans attendre (IndexNow, voir
# backend/courses/indexnow.py). Les textes français le préviennent, eux, quand on les publie.
cle=$(grep -oE '^KEY = "[0-9a-f]{32}"' backend/courses/indexnow.py | cut -d'"' -f2 || true)
domaine=$(grep '^SITE_DOMAIN=' .env.prod | tail -n 1 | cut -d= -f2- || true)
pages=$(git diff --name-only --diff-filter=AM "$avant" HEAD -- frontend/content/en | sed -n 's#^frontend/content/en/\(.*\)\.md$#\1#p')
if [ -n "$cle" ] && [ -n "$domaine" ] && [ -n "$pages" ]; then
  adresses=$(printf '"https://%s/en/%s"\n' $(printf "$domaine %s " $pages) | paste -sd, -)
  if printf '{"host":"%s","key":"%s","keyLocation":"https://%s/%s.txt","urlList":[%s]}' \
      "$domaine" "$cle" "$domaine" "$cle" "$adresses" \
      | curl -fsS -m 20 -o /dev/null -X POST -H 'Content-Type: application/json; charset=utf-8' \
        --data @- https://api.indexnow.org/indexnow; then
    echo "Bing prévenu : $(printf '%s\n' $pages | wc -l) page(s) anglaise(s)."
  else
    echo "[!] IndexNow n'a pas répondu ; Bing passera de lui-même."
  fi
fi
docker image prune -f >/dev/null
# Mesure d'audience pas encore en route : on la lance, une fois (voir deploy/statistiques.sh).
if ! grep -q '^UMAMI_WEBSITE_ID=.' .env.prod; then
  ./deploy/statistiques.sh || echo "[!] Mesure d'audience pas en route : relance sudo ./deploy/statistiques.sh"
fi
# La sauvegarde nocturne passe par deploy/sauvegarde.sh, qui garde aussi les photos des copies.
cat > /etc/cron.daily/ximaths-sauvegarde <<EOF
#!/bin/sh
# Sauvegarde nocturne de XiMaths (installée par deploy/update.sh) : voir deploy/sauvegarde.sh.
exec "$(pwd)/deploy/sauvegarde.sh"
EOF
chmod 755 /etc/cron.daily/ximaths-sauvegarde
echo "À jour."
