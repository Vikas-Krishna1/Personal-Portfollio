
from django.contrib import admin

from .models import (
    Certification,
    Education,
    Experience,
    Project,
    ProjectImage,
    Technology,
    Resume
)


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ("image", "caption", "is_cover", "sort_order")
    ordering = ("sort_order",)
    show_change_link = True


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "project_date",
        "featured",
        "published",
        "sort_order",
        "updated_at",
    )
    list_filter = (
        "category",
        "featured",
        "published",
        "technologies",
    )
    search_fields = (
        "title",
        "short_description",
        "description",
        "role",
        "technologies__name",
    )
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("technologies",)
    list_editable = ("featured", "published", "sort_order")
    readonly_fields = ("created_at", "updated_at")
    inlines = (ProjectImageInline,)
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        (
            "Project Identity",
            {"fields": ("title", "slug", "category", "role")},
        ),
        (
            "Descriptions",
            {"fields": ("short_description", "description")},
        ),
        (
            "Project Links",
            {"fields": ("github_url", "live_url")},
        ),
        ("Technology", {"fields": ("technologies",)}),
        (
            "Project Timeline",
            {
                "fields": ("project_date",),
                "description": (
                    "Enter the date the project was completed "
                    "or substantially developed."
                ),
            },
        ),
        (
            "Project Case Study",
            {
                "classes": ("collapse",),
                "fields": (
                    "problem",
                    "approach",
                    "architecture",
                    "engineering_decisions",
                    "outcomes",
                ),
            },
        ),
        (
            "Project Presentation",
            {"fields": ("image", "featured", "published", "sort_order")},
        ),
        (
            "Record Information",
            {
                "classes": ("collapse",),
                "fields": ("created_at", "updated_at"),
            },
        ),
    )


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    list_filter = ("category",)
    search_fields = ("name",)
    ordering = ("category", "name")


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ("project", "caption", "is_cover", "sort_order")
    list_filter = ("is_cover",)
    search_fields = ("project__title", "caption")
    ordering = ("project", "sort_order")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        "role",
        "organization",
        "category",
        "start_date",
        "end_date",
        "is_current",
        "published",
        "sort_order",
    )
    list_filter = ("category", "is_current", "published")
    search_fields = (
        "role",
        "organization",
        "description",
        "responsibilities",
    )
    list_editable = ("is_current", "published", "sort_order")
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        (
            "Position",
            {
                "fields": (
                    "role",
                    "organization",
                    "category",
                    "location",
                    "organization_url",
                )
            },
        ),
        (
            "Dates",
            {"fields": ("start_date", "end_date", "is_current")},
        ),
        (
            "Experience Details",
            {"fields": ("description", "responsibilities")},
        ),
        (
            "Publishing",
            {"fields": ("published", "sort_order")},
        ),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        "institution",
        "degree",
        "field_of_study",
        "start_date",
        "end_date",
        "is_current",
        "published",
        "sort_order",
    )
    list_filter = ("is_current", "published")
    search_fields = (
        "institution",
        "degree",
        "field_of_study",
        "description",
    )
    list_editable = ("is_current", "published", "sort_order")
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        (
            "Academic Program",
            {
                "fields": (
                    "institution",
                    "degree",
                    "field_of_study",
                    "location",
                    "institution_url",
                )
            },
        ),
        (
            "Dates",
            {"fields": ("start_date", "end_date", "is_current")},
        ),
        ("Additional Details", {"fields": ("description",)}),
        ("Publishing", {"fields": ("published", "sort_order")}),
    )


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "issuer",
        "issue_date",
        "expiration_date",
        "published",
        "sort_order",
    )
    list_filter = ("issuer", "published")
    search_fields = (
        "name",
        "issuer",
        "credential_id",
        "description",
    )
    list_editable = ("published", "sort_order")
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        (
            "Certification",
            {"fields": ("name", "issuer", "description")},
        ),
        (
            "Credential Information",
            {
                "fields": (
                    "issue_date",
                    "expiration_date",
                    "credential_id",
                    "credential_url",
                )
            },
        ),
        ("Publishing", {"fields": ("published", "sort_order")}),
    )
@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("title",)
    readonly_fields = ("updated_at",)

    fieldsets = (
        (
            "Resume",
            {"fields": ("title", "file", "is_active")},
        ),
        (
            "Record Information",
            {"fields": ("updated_at",)},
        ),
    )