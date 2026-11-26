from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from repository.models import Category
from .models import EducationalResource
from .forms import EducationalResourceForm


def resource_list(request):
    category_slug = request.GET.get('category', '').strip()
    difficulty = request.GET.get('difficulty', '').strip()
    categories = Category.objects.all()

    resources = EducationalResource.objects.filter(status=EducationalResource.Status.PUBLISHED)

    if category_slug:
        resources = resources.filter(category__slug=category_slug)
    if difficulty:
        resources = resources.filter(difficulty_level=difficulty)

    context = {
        'resources': resources,
        'categories': categories,
        'selected_category': category_slug,
        'selected_difficulty': difficulty,
        'difficulty_choices': EducationalResource.DifficultyLevel.choices,
    }
    return render(request, 'education/resource_list.html', context)


def resource_detail(request, pk):
    resource = get_object_or_404(EducationalResource, pk=pk)
    if resource.status != EducationalResource.Status.PUBLISHED and not request.user.is_authenticated:
        return render(request, 'education/unauthorized_draft.html', status=403)
    return render(request, 'education/resource_detail.html', {'resource': resource})


@login_required
def submit_resource(request):
    if request.method == 'POST':
        form = EducationalResourceForm(request.POST)
        if form.is_valid():
            resource = form.save(commit=False)
            if request.user.has_perm('education.change_educationalresource') or request.user.is_staff:
                resource.status = EducationalResource.Status.PUBLISHED
            else:
                resource.status = EducationalResource.Status.DRAFT
            resource.save()
            messages.success(
                request,
                f"Educational resource '{resource.title}' submitted successfully! Status: {resource.status}."
            )
            return redirect('education:resource_list')
    else:
        form = EducationalResourceForm()

    return render(request, 'education/resource_form.html', {'form': form})
