#!/usr/bin/env bash
# L'API des parcours : une base neuve à chaque fois, avec les comptes et exercices de démonstration.
set -euo pipefail
cd "$(dirname "$0")/../../backend"
dossier=$(mktemp -d)
trap 'rm -rf "$dossier"' EXIT
export DATABASE_URL="sqlite:///$dossier/e2e.sqlite3" MEDIA_ROOT="$dossier/media" FRONTEND_URL=http://localhost:3010
export CSRF_TRUSTED_ORIGINS=http://localhost:3010
python=.venv/bin/python
[ -x "$python" ] || python="uv run python"
$python manage.py migrate -v 0
$python manage.py seed_demo >/dev/null
$python manage.py import_course_notes >/dev/null
$python manage.py shell -v 0 -c 'from courses.models import CourseNote; from django.utils import timezone; CourseNote.objects.update(published_at=timezone.now())'
# Les emails s'écrivent dans ce journal : les parcours y lisent le lien de confirmation.
$python -u manage.py runserver --noreload 8000 2>&1 | tee ../frontend/e2e/api.log
