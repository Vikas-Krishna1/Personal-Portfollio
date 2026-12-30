
from django.db.models import F
from django.shortcuts import render, get_object_or_404
from .models import Certification, Education, Experience, Project, Resume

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
    certifications = (
        Certification.objects.filter(published=True)
        .order_by("sort_order", F("issue_date").desc(nulls_last=True))
    )

    return render(
        request,
        "portfollio/home.html",
        {
            "projects": projects,
            "experiences": experiences,
            "education": education,
            "certifications": certifications,
            "resume": Resume.objects.filter(is_active=True).first(),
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
