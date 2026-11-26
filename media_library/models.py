from django.db import models
from django.core.exceptions import ValidationError
from repository.models import Category


class MediaItem(models.Model):
    class MediaType(models.TextChoices):
        IMAGE = 'Image', 'Image'
        VIDEO = 'Video', 'Video'
        AUDIO = 'Audio', 'Audio'
        DOCUMENTARY = 'Documentary', 'Documentary'

    class Status(models.TextChoices):
        DRAFT = 'Draft', 'Draft'
        PUBLISHED = 'Published', 'Published'

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    media_type = models.CharField(
        max_length=20,
        choices=MediaType.choices,
        default=MediaType.IMAGE
    )
    media_url = models.URLField(
        blank=True,
        null=True,
        help_text="Direct link or video streaming URL"
    )
    media_file = models.FileField(
        upload_to='media_uploads/',
        blank=True,
        null=True,
        help_text="Optional local file upload"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='media_items'
    )
    source = models.CharField(
        max_length=255,
        blank=True,
        help_text="Source or attribution (e.g., NASA, Polar Institute)"
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def clean(self):
        super().clean()
        if not self.media_url and not self.media_file:
            raise ValidationError("You must provide either a Media URL or upload a Media File.")

    def __str__(self):
        return f"{self.title} ({self.media_type})"
