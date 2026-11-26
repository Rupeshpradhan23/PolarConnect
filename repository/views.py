from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Category, ResearchPaper
from .forms import ResearchPaperForm


def research_list(request):
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    categories = Category.objects.all()

    papers = ResearchPaper.objects.filter(status=ResearchPaper.Status.PUBLISHED)

    # Cookie demo: remember preferred category filter if provided, or read from cookie
    remember_cookie = request.GET.get('remember_category')
    if category_slug:
        papers = papers.filter(category__slug=category_slug)
    elif not query and 'preferred_category' in request.COOKIES:
        preferred = request.COOKIES.get('preferred_category')
        if preferred and categories.filter(slug=preferred).exists():
            category_slug = preferred
            papers = papers.filter(category__slug=preferred)

    if query:
        papers = papers.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(keywords__icontains=query) |
            Q(abstract__icontains=query)
        )

    context = {
        'papers': papers,
        'categories': categories,
        'selected_category': category_slug,
        'query': query,
    }
    response = render(request, 'repository/research_list.html', context)
    if remember_cookie == 'yes' and category_slug:
        response.set_cookie('preferred_category', category_slug, max_age=60 * 60 * 24 * 30)
    elif remember_cookie == 'clear':
        response.delete_cookie('preferred_category')
    return response


def research_detail(request, pk):
    paper = get_object_or_404(ResearchPaper, pk=pk)
    # If not published, only authenticated staff/contributors can view
    if paper.status != ResearchPaper.Status.PUBLISHED and not request.user.is_authenticated:
        return render(request, 'repository/unauthorized_draft.html', status=403)
    return render(request, 'repository/research_detail.html', {'paper': paper})


@login_required
def submit_research(request):
    if request.method == 'POST':
        form = ResearchPaperForm(request.POST, request.FILES)
        if form.is_valid():
            paper = form.save(commit=False)
            # Contributor submissions default to Draft unless user has can_publish/staff permission
            if request.user.has_perm('repository.change_researchpaper') or request.user.is_staff:
                paper.status = ResearchPaper.Status.PUBLISHED
            else:
                paper.status = ResearchPaper.Status.DRAFT
            paper.save()
            messages.success(
                request,
                f"Research paper '{paper.title}' submitted successfully! Status: {paper.status}."
            )
            return redirect('repository:research_list')
    else:
        form = ResearchPaperForm()

    return render(request, 'repository/research_form.html', {'form': form})
