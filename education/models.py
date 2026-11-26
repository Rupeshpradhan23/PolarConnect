from django.db import models
from django.core.exceptions import ValidationError
from django.urls import reverse
from repository.models import Category


class EducationalResource(models.Model):
    class ResourceType(models.TextChoices):
        ARTICLE = 'Article', 'Article'
        LEARNING_MATERIAL = 'Learning Material', 'Learning Material'
        GUIDE = 'Guide', 'Guide'
        INFOGRAPHIC = 'Infographic', 'Infographic'
        CURRICULUM = 'Curriculum', 'Curriculum'

    class DifficultyLevel(models.TextChoices):
        BEGINNER = 'Beginner', 'Beginner'
        INTERMEDIATE = 'Intermediate', 'Intermediate'
        ADVANCED = 'Advanced', 'Advanced'

    class Status(models.TextChoices):
        DRAFT = 'Draft', 'Draft'
        PUBLISHED = 'Published', 'Published'

    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='educational_resources'
    )
    resource_type = models.CharField(
        max_length=30,
        choices=ResourceType.choices,
        default=ResourceType.ARTICLE
    )
    difficulty_level = models.CharField(
        max_length=20,
        choices=DifficultyLevel.choices,
        default=DifficultyLevel.BEGINNER
    )
    author = models.CharField(max_length=200, help_text="Author or Contributor name")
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
        if self.title and len(self.title.strip()) < 3:
            raise ValidationError({'title': "Title must be at least 3 characters long."})

    def get_absolute_url(self):
        return reverse('education:resource_detail', kwargs={'pk': self.pk})

    def __str__(self):
        return f"{self.title} [{self.difficulty_level}]"
