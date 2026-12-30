
from django.db import models
from django.utils import timezone
from django.core.validators import FileExtensionValidator


class Technology(models.Model):
    CATEGORY_CHOICES = [
        ("language", "Programming Language"),
        ("framework", "Framework"),
        ("database", "Database"),
        ("tool", "Tool / Platform"),
        ("hardware", "Hardware"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="other",
    )

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["category", "name"]


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("software", "Software Engineering"),
        ("aerospace", "Aerospace"),
        ("systems", "Systems Engineering"),
        ("embedded", "Embedded Systems"),
        ("robotics", "Robotics"),
        ("infrastructure", "IT / Infrastructure"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="software",
    )

    short_description = models.CharField(
        max_length=240,
        blank=True,
    )
    description = models.TextField()
    role = models.CharField(max_length=120, blank=True)

    technologies = models.ManyToManyField(
        Technology,
        blank=True,
        related_name="projects",
    )

    image = models.ImageField(upload_to="portfolio/images/")

    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    language_stats = models.JSONField(
        default=dict,
        blank=True,
        help_text="Cached GitHub language byte counts.",
    )

    language_stats_updated_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Last successful GitHub language statistics refresh.",
    )

    problem = models.TextField(blank=True)
    approach = models.TextField(blank=True)
    architecture = models.TextField(blank=True)
    engineering_decisions = models.TextField(blank=True)
    outcomes = models.TextField(blank=True)

    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    project_date = models.DateField(
        null=True,
        blank=True,
        help_text="Date the project was completed or substantially developed.",
    )

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def language_distribution(self):
        stats = self.language_stats or {}

        valid_stats = {
            language: count
            for language, count in stats.items()
            if isinstance(count, (int, float))
            and not isinstance(count, bool)
            and count > 0
        }

        total_bytes = sum(valid_stats.values())

        if total_bytes == 0:
            return []

        return [
            {
                "name": language,
                "bytes": byte_count,
                "percentage": round(byte_count / total_bytes * 100, 1),
            }
            for language, byte_count in sorted(
                valid_stats.items(),
                key=lambda item: item[1],
                reverse=True,
            )
        ]

    @property
    def technology_groups(self):
        grouped = {
            category: []
            for category, _ in Technology.CATEGORY_CHOICES
        }

        for technology in self.technologies.all():
            grouped[technology.category].append(technology)

        return [
            {
                "label": label,
                "items": grouped[category],
            }
            for category, label in Technology.CATEGORY_CHOICES
            if grouped[category]
        ]

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["sort_order", "-created_at"]


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery",
    )

    image = models.ImageField(upload_to="portfolio/gallery/")
    caption = models.CharField(max_length=200, blank=True)
    is_cover = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.project.title} — Image {self.pk}"

    class Meta:
        ordering = ["sort_order", "id"]

class Experience(models.Model):
    CATEGORY_CHOICES = [
        ("employment", "Employment"),
        ("research", "Research"),
        ("aerospace", "Aerospace"),
        ("leadership", "Leadership"),
        ("volunteer", "Volunteer"),
        ("other", "Other"),
    ]

    role = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="employment",
    )

    location = models.CharField(max_length=150, blank=True)
    description = models.TextField(
        blank=True,
        help_text="A short overview of this experience.",
    )
    responsibilities = models.TextField(
        blank=True,
        help_text="Enter one responsibility or achievement per line.",
    )

    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)

    organization_url = models.URLField(blank=True)

    published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.role} — {self.organization}"

    class Meta:
        ordering = ["sort_order", "-start_date", "-id"]
        verbose_name_plural = "Experience"


class Education(models.Model):
    institution = models.CharField(max_length=180)
    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=150, blank=True)

    location = models.CharField(max_length=150, blank=True)
    description = models.TextField(
        blank=True,
        help_text="Additional academic details, coursework, or honors.",
    )

    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)

    institution_url = models.URLField(blank=True)

    published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.degree} — {self.institution}"

    class Meta:
        ordering = ["sort_order", "-start_date", "-id"]


class Certification(models.Model):
    name = models.CharField(max_length=180)
    issuer = models.CharField(max_length=150)

    issue_date = models.DateField(null=True, blank=True)
    expiration_date = models.DateField(null=True, blank=True)

    credential_id = models.CharField(max_length=150, blank=True)
    credential_url = models.URLField(blank=True)

    description = models.TextField(blank=True)

    published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} — {self.issuer}"

    class Meta:
        ordering = ["sort_order", "-issue_date", "-id"]
class Resume(models.Model):
    title = models.CharField(
        max_length=120,
        default="Professional Resume",
    )
    file = models.FileField(
        upload_to="portfolio/resumes/",
        validators=[FileExtensionValidator(["pdf"])],
        help_text="Upload your resume as a PDF.",
    )
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.is_active:
            Resume.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-updated_at"]