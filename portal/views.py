from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import (
    Article,
    OrganizationProfile,
    BoardMember,
    OfficeLocation
)


def home(request):
    articles = Article.objects.filter(
        status='published',
        published_at__lte=timezone.now()
    ).order_by('-published_at')[:6]

    profile = OrganizationProfile.objects.first()

    return render(request, 'portal/home.html', {
        'articles': articles,
        'profile': profile,
    })


def news_list(request):
    articles = Article.objects.filter(
        status='published',
        published_at__lte=timezone.now()
    ).order_by('-published_at')

    return render(request, 'portal/news_list.html', {
        'articles': articles,
    })


def news_detail(request, slug):
    article = get_object_or_404(
        Article,
        slug=slug,
        status='published',
        published_at__lte=timezone.now()
    )

    return render(request, 'portal/news_detail.html', {
        'article': article,
    })


def about(request):
    profile = OrganizationProfile.objects.first()

    return render(request, 'portal/about.html', {
        'profile': profile,
    })


def team(request):
    members = BoardMember.objects.all()

    return render(request, 'portal/team.html', {
        'members': members,
    })


def location(request):
    office = OfficeLocation.objects.first()

    return render(request, 'portal/location.html', {
        'office': office,
    })
# Create your views here.
