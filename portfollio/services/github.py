import json
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


GITHUB_API_BASE = "https://api.github.com"


def get_repository_coordinates(github_url):
    """
    Extract the GitHub owner and repository name from a repository URL.
    """
    parsed = urlparse(github_url)

    if parsed.hostname not in {"github.com", "www.github.com"}:
        raise ValueError("URL is not a GitHub repository URL.")

    parts = [part for part in parsed.path.strip("/").split("/") if part]

    if len(parts) < 2:
        raise ValueError("Invalid GitHub repository URL.")

    owner, repository = parts[:2]
    repository = repository.removesuffix(".git")

    if not owner or not repository:
        raise ValueError("Missing GitHub owner or repository name.")

    return owner, repository


def fetch_repository_languages(github_url):
    """
    Fetch language byte counts from GitHub's public REST API.
    """
    owner, repository = get_repository_coordinates(github_url)

    api_url = (
        f"{GITHUB_API_BASE}/repos/"
        f"{owner}/{repository}/languages"
    )

    request = Request(
        api_url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Vikas-Krishna-Portfolio",
        },
    )

    with urlopen(request, timeout=15) as response:
        if response.status != 200:
            raise ValueError(
                f"GitHub returned HTTP {response.status}."
            )

        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict):
        raise ValueError("Unexpected GitHub API response.")

    language_stats = {}

    for language, byte_count in data.items():
        if (
            isinstance(language, str)
            and isinstance(byte_count, int)
            and not isinstance(byte_count, bool)
            and byte_count >= 0
        ):
            language_stats[language] = byte_count

    return language_stats


def refresh_project_language_stats(project):
    """
    Fetch and persist language statistics for one project.

    Existing cached statistics remain untouched if the request fails.
    """
    if not project.github_url:
        raise ValueError(
            f"{project.title} does not have a GitHub URL."
        )

    language_stats = fetch_repository_languages(project.github_url)

    project.language_stats = language_stats
    project.language_stats_updated_at = datetime.now(timezone.utc)

    project.save(
        update_fields=[
            "language_stats",
            "language_stats_updated_at",
        ]
    )

    return language_stats