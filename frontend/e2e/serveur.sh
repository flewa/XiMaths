#!/usr/bin/env bash
# L'API des parcours : une base neuve à chaque fois, avec les comptes et exercices de démonstration.
set -euo pipefail
cd "$(dirname "$0")/../../backend"
dossier=$(mktemp -d)
trap 'rm -rf "$dossier"' EXIT
export DATABASE_URL="sqlite:///$dossier/e2e.sqlite3" MEDIA_ROOT="$dossier/media" FRONTEND_URL=http://localhost:3010
export CSRF_TRUSTED_ORIGINS=http://localhost:3010,http://localhost:3011
python=.venv/bin/python
[ -x "$python" ] || python="uv run python"
$python manage.py migrate -v 0
$python manage.py seed_demo >/dev/null
$python manage.py import_course_notes >/dev/null
$python manage.py shell -v 0 -c 'from courses.models import CourseNote; from django.utils import timezone; CourseNote.objects.update(published_at=timezone.now())'
# Un exercice rangé dans un chapitre précis, comme en vrai : sa fiche le propose.
$python manage.py shell -v 0 -c 'from catalog.models import Topic; from content.models import Exercise; Exercise.objects.get(title="Une série de Riemann").topics.add(Topic.objects.get(slug="series-numeriques"))'
# Un exercice d'une banque publique, avec son numéro, sa licence et son corrigé.
$python manage.py shell -v 0 -c 'from content.editorial import EXERCISES as WITH_CORRECTIONS; from content.editorial.ccinp import EXERCISES; from content.management.commands.import_exercises import correction_of, origin, payload; from content.models import Exercise; from content.api import draft_fields; from django.utils import timezone; spec = EXERCISES[40]; fields, levels, topics = draft_fields(payload(spec)); e = Exercise.objects.create(status="published", published_at=timezone.now(), correction=correction_of(next(s for s in WITH_CORRECTIONS if s.get("bank_number") == 41)), **fields, **origin(spec)); e.levels.set(levels); e.topics.set(topics)'
# Plus de badges que la page n'en montre : le « +2 » du profil passe aussi au contrôle d'accessibilité.
$python manage.py shell -v 0 -c 'from accounts.models import User; from gamification.badges import BADGES_BY_SLUG; from gamification.models import UserBadge; camille = User.objects.get(username="camille"); [UserBadge.objects.get_or_create(user=camille, badge=slug) for slug in list(BADGES_BY_SLUG)[:7]]'
# Un modérateur qui n'administre pas le site : le compte « moderateur » fait les deux.
$python manage.py shell -v 0 -c 'from accounts.models import User; from django.utils import timezone; User.objects.create_user("sacha", "sacha@demo.ximaths.test", "demo-ximaths-2026", trust_level=User.TrustLevel.MODERATOR, email_verified_at=timezone.now())'
# Les emails s'écrivent dans ce journal : les parcours y lisent le lien de confirmation.
$python -u manage.py runserver --noreload 8000 2>&1 | tee ../frontend/e2e/api.log
