from django import forms
from .models import EducationalResource


class EducationalResourceForm(forms.ModelForm):
    class Meta:
        model = EducationalResource
        fields = ['title', 'content', 'category', 'resource_type', 'difficulty_level', 'author']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 6}),
            'author': forms.TextInput(attrs={'placeholder': 'Your name or organization'}),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if len(title) < 3:
            raise forms.ValidationError("Title must be at least 3 characters long.")
        return title
