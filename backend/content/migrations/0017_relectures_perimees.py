from django.db import migrations
from django.db.models import F
from django.utils import timezone


def expire(apps, schema_editor):
    """Relectures choisies mais jamais rendues, sur des copies déjà décidées : elles quittent les files,
    comme le fait désormais chaque décision. Sans cela, l'équipe les verrait revenir."""
    Review = apps.get_model("content", "Review")
    Review.objects.filter(
        assigned=False, submitted_at=None, expired_at=None, round=F("solution__review_round")
    ).exclude(solution__status="under_review").update(expired_at=timezone.now())


class Migration(migrations.Migration):
    dependencies = [("content", "0016_relectures_de_l_equipe")]

    operations = [migrations.RunPython(expire, migrations.RunPython.noop)]
