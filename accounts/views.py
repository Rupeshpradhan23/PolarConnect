from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from repository.models import ResearchPaper
from education.models import EducationalResource
from outreach.models import OutreachEvent


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            next_url = request.GET.get('next') or request.POST.get('next') or 'home'
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    if request.method in ['POST', 'GET']:
        logout(request)
        messages.info(request, "You have been logged out.")
    return redirect('home')


@login_required
def user_profile(request):
    # Summary of submissions authored or by user
    user = request.user
    user_papers = ResearchPaper.objects.filter(author__icontains=user.username)
    user_resources = EducationalResource.objects.filter(author__icontains=user.username)
    user_events = OutreachEvent.objects.filter(organizer__icontains=user.username)

    context = {
        'user': user,
        'user_papers': user_papers,
        'user_resources': user_resources,
        'user_events': user_events,
    }
    return render(request, 'accounts/profile.html', context)
