from django.shortcuts import render
from repository.models import ResearchPaper
from education.models import EducationalResource
from media_library.models import MediaItem
from outreach.models import OutreachEvent


def home(request):
    research_count = ResearchPaper.objects.filter(status=ResearchPaper.Status.PUBLISHED).count()
    education_count = EducationalResource.objects.filter(status=EducationalResource.Status.PUBLISHED).count()
    media_count = MediaItem.objects.filter(status=MediaItem.Status.PUBLISHED).count()
    events_count = OutreachEvent.objects.filter(status=OutreachEvent.Status.PUBLISHED).count()

    recent_papers = ResearchPaper.objects.filter(status=ResearchPaper.Status.PUBLISHED)[:3]
    recent_resources = EducationalResource.objects.filter(status=EducationalResource.Status.PUBLISHED)[:3]
    recent_media = MediaItem.objects.filter(status=MediaItem.Status.PUBLISHED)[:3]
    upcoming_events = OutreachEvent.objects.filter(status=OutreachEvent.Status.PUBLISHED)[:3]

    context = {
        'research_count': research_count,
        'education_count': education_count,
        'media_count': media_count,
        'events_count': events_count,
        'recent_papers': recent_papers,
        'recent_resources': recent_resources,
        'recent_media': recent_media,
        'upcoming_events': upcoming_events,
    }
    return render(request, 'home.html', context)


def about(request):
    research_count = ResearchPaper.objects.filter(status=ResearchPaper.Status.PUBLISHED).count()
    education_count = EducationalResource.objects.filter(status=EducationalResource.Status.PUBLISHED).count()
    media_count = MediaItem.objects.filter(status=MediaItem.Status.PUBLISHED).count()
    events_count = OutreachEvent.objects.filter(status=OutreachEvent.Status.PUBLISHED).count()

    context = {
        'research_count': research_count,
        'education_count': education_count,
        'media_count': media_count,
        'events_count': events_count,
    }
    return render(request, 'about.html', context)
