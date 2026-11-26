from django import forms
from .models import OutreachEvent


class OutreachEventForm(forms.ModelForm):
    class Meta:
        model = OutreachEvent
        fields = ['title', 'description', 'event_type', 'event_date', 'location', 'organizer', 'registration_url']
        widgets = {
            'event_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if len(title) < 3:
            raise forms.ValidationError("Title must be at least 3 characters long.")
        return title
