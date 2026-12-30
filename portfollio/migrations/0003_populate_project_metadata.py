from django.db import migrations
from django.utils.text import slugify


def populate_project_metadata(apps, schema_editor):
    Project = apps.get_model("portfollio", "Project")
    database = schema_editor.connection.alias

    used_slugs = set()

    for project in Project.objects.using(database).order_by("pk"):
        base_slug = slugify(project.title) or f"project-{project.pk}"
        slug = base_slug
        counter = 2

        while slug in used_slugs:
            slug = f"{base_slug}-{counter}"
            counter += 1

        used_slugs.add(slug)

        project.slug = slug

        # Preserve the existing GitHub URL.
        if project.url and not project.github_url:
            project.github_url = project.url

        project.save(
            using=database,
            update_fields=["slug", "github_url"],
        )


def reverse_populate_project_metadata(apps, schema_editor):
    Project = apps.get_model("portfollio", "Project")
    database = schema_editor.connection.alias

    for project in Project.objects.using(database).all():
        project.slug = ""
        project.github_url = ""
        project.save(
            using=database,
            update_fields=["slug", "github_url"],
        )


class Migration(migrations.Migration):

    dependencies = [
        ("portfollio", "0002_technology_alter_project_options_project_approach_and_more"),
    ]

    operations = [
        migrations.RunPython(
            populate_project_metadata,
            reverse_populate_project_metadata,
        ),
    ]