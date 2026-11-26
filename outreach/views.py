from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import OutreachEvent
from .forms import OutreachEventForm


def event_list(request):
    event_type = request.GET.get('type', '').strip()
    status_filter = request.GET.get('status', '').strip()

    events = OutreachEvent.objects.filter(status__in=[OutreachEvent.Status.PUBLISHED, OutreachEvent.Status.COMPLETED])

    if event_type:
        events = events.filter(event_type=event_type)
    if status_filter:
        events = events.filter(status=status_filter)

    context = {
        'events': events,
        'selected_type': event_type,
        'selected_status': status_filter,
        'event_types': OutreachEvent.EventType.choices,
    }
    return render(request, 'outreach/event_list.html', context)


def event_detail(request, pk):
    event = get_object_or_404(OutreachEvent, pk=pk)
    if event.status == OutreachEvent.Status.DRAFT and not request.user.is_authenticated:
        return render(request, 'outreach/unauthorized_draft.html', status=403)
    return render(request, 'outreach/event_detail.html', {'event': event})


@login_required
def submit_event(request):
    if request.method == 'POST':
        form = OutreachEventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            if request.user.has_perm('outreach.change_outreachevent') or request.user.is_staff:
                event.status = OutreachEvent.Status.PUBLISHED
            else:
                event.status = OutreachEvent.Status.DRAFT
            event.save()
            messages.success(
                request,
                f"Outreach event '{event.title}' submitted successfully! Status: {event.status}."
            )
            return redirect('outreach:event_list')
    else:
        form = OutreachEventForm()

    return render(request, 'outreach/event_form.html', {'form': form})
