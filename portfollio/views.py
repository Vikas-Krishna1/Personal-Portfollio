
from django.db.models import F
from django.shortcuts import render, get_object_or_404

from .models import Education, Experience, Project


def home(request):
    projects = (
        Project.objects.filter(published=True)
        .prefetch_related("technologies")
        .order_by(
            F("project_date").desc(nulls_last=True),
            "-created_at",
        )
    )

    experiences = (
        Experience.objects.filter(published=True)
        .order_by("sort_order", F("start_date").desc(nulls_last=True))
    )

    education = (
        Education.objects.filter(published=True)
        .order_by("sort_order", F("start_date").desc(nulls_last=True))
    )

    return render(
        request,
        "portfollio/home.html",
        {
            "projects": projects,
            "experiences": experiences,
            "education": education,
        },
    )


def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.filter(published=True)
        .prefetch_related("technologies", "gallery"),
        slug=slug,
    )

    return render(
        request,
        "portfollio/detail.html",
        {"project": project},
    )
