"""La statistique descriptive, au programme des premières années BCPST et ECG : une notion que le
catalogue n'avait pas."""

from django.db import migrations

NOTION = ("statistique-descriptive", "Statistique descriptive", "probabilites")


def add_notion(apps, schema_editor):
    Topic = apps.get_model("catalog", "Topic")
    slug, name, chapter = NOTION
    Topic.objects.update_or_create(slug=slug, defaults={"name": name, "parent": Topic.objects.get(slug=chapter)})


def remove_notion(apps, schema_editor):
    apps.get_model("catalog", "Topic").objects.filter(slug=NOTION[0]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0005_prepas_bcpst_ecg_bl"),
    ]

    operations = [
        migrations.RunPython(add_notion, remove_notion),
    ]
