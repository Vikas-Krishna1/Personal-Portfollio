from django.core.management.base import BaseCommand

from portfollio.models import Project
from portfollio.services.github import refresh_project_language_stats


class Command(BaseCommand):
    help = "Refresh cached programming-language statistics from GitHub."

    def handle(self, *args, **options):
        projects = Project.objects.exclude(github_url="")

        if not projects.exists():
            self.stdout.write(
                self.style.WARNING("No projects have GitHub URLs.")
            )
            return

        successful = 0
        failed = 0

        for project in projects:
            self.stdout.write(
                f"\nRefreshing: {project.title}"
            )

            try:
                stats = refresh_project_language_stats(project)

                if stats:
                    for language, byte_count in stats.items():
                        self.stdout.write(
                            f"  {language}: {byte_count:,} bytes"
                        )
                else:
                    self.stdout.write(
                        "  No language statistics returned."
                    )

                successful += 1

            except Exception as error:
                failed += 1
                self.stderr.write(
                    self.style.ERROR(
                        f"  Failed: {error}"
                    )
                )

        self.stdout.write("\nRefresh complete.")
        self.stdout.write(
            self.style.SUCCESS(f"Successful: {successful}")
        )

        if failed:
            self.stdout.write(
                self.style.ERROR(f"Failed: {failed}")
            )