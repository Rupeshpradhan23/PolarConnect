from django.shortcuts import render
from repository.models import Category
from .models import MediaItem


def media_list(request):
    media_type = request.GET.get('type', '').strip()
    category_slug = request.GET.get('category', '').strip()
    categories = Category.objects.all()

    items = MediaItem.objects.filter(status=MediaItem.Status.PUBLISHED)

    if media_type:
        items = items.filter(media_type=media_type)
    if category_slug:
        items = items.filter(category__slug=category_slug)

    context = {
        'media_items': items,
        'categories': categories,
        'selected_type': media_type,
        'selected_category': category_slug,
        'media_types': MediaItem.MediaType.choices,
    }
    return render(request, 'media_library/media_list.html', context)
