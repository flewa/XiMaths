#!/usr/bin/env bash
# Revient à la version d'avant la dernière mise à jour, en quelques secondes et sans rien perdre :
#
#   sudo ./deploy/retour.sh
#
# deploy/update.sh garde les images de la version en service avant de les remplacer. La base n'est
# pas touchée : si la mise à jour l'a modifiée et que l'ancienne version ne s'en sort pas, restaure
# la sauvegarde faite juste avant (README, « Restaurer une sauvegarde »). La prochaine mise à jour
# (update.sh) repart du dernier code, comme d'habitude.
set -euo pipefail

cd "$(dirname "$0")/.."
[ "$(id -u)" -eq 0 ] || { echo "Lance le script avec sudo : sudo ./deploy/retour.sh" >&2; exit 1; }
compose=(docker compose -f docker-compose.prod.yml --env-file .env.prod)

for service in backend scheduler frontend; do
  docker image inspect "ximaths-$service:precedente" >/dev/null 2>&1 \
    || { echo "Pas de version précédente gardée pour « $service » : elle l'est à partir de la prochaine mise à jour." >&2; exit 1; }
done
# Le nom que Compose donne à l'image de chaque service reçoit l'ancienne image. « migrate » garde
# la nouvelle : les migrations déjà passées restent passées.
projet=$("${compose[@]}" config --format json | python3 -c 'import json, sys; print(json.load(sys.stdin)["name"])')
for service in backend scheduler frontend; do
  docker tag "ximaths-$service:precedente" "$projet-$service:latest"
done
"${compose[@]}" up -d --no-build --no-deps --force-recreate backend scheduler frontend
[ ! -s /var/lib/ximaths-version-precedente ] || cp /var/lib/ximaths-version-precedente /var/lib/ximaths-version
echo "Version précédente remise en ligne ($(cut -c1-7 /var/lib/ximaths-version-precedente 2>/dev/null || echo inconnue))."
