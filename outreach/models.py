from django.db import models
from django.core.exceptions import ValidationError
from django.urls import reverse


class OutreachEvent(models.Model):
    class EventType(models.TextChoices):
        WORKSHOP = 'Workshop', 'Workshop'
        WEBINAR = 'Webinar', 'Webinar'
        CAMPAIGN = 'Campaign', 'Campaign'
        EXHIBITION = 'Exhibition', 'Exhibition'
        OTHER = 'Other', 'Other'

    class Status(models.TextChoices):
        DRAFT = 'Draft', 'Draft'
        PUBLISHED = 'Published', 'Published'
        COMPLETED = 'Completed', 'Completed'

    title = models.CharField(max_length=255)
    description = models.TextField()
    event_type = models.CharField(
        max_length=20,
        choices=EventType.choices,
        default=EventType.WORKSHOP
    )
    event_date = models.DateTimeField()
    location = models.CharField(max_length=255, help_text="Physical venue or Online platform")
    organizer = models.CharField(max_length=200)
    registration_url = models.URLField(blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['event_date']

    def clean(self):
        super().clean()
        if self.title and len(self.title.strip()) < 3:
            raise ValidationError({'title': "Title must be at least 3 characters long."})

    def get_absolute_url(self):
        return reverse('outreach:event_detail', kwargs={'pk': self.pk})

    def __str__(self):
        return f"{self.title} ({self.event_date.strftime('%Y-%m-%d')})"
