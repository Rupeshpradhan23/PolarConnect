from django.db import models
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ResearchPaper(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'Draft', 'Draft'
        PUBLISHED = 'Published', 'Published'

    title = models.CharField(max_length=255)
    abstract = models.TextField()
    author = models.CharField(max_length=200)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='research_papers'
    )
    publication_date = models.DateField()
    document = models.FileField(upload_to='research_documents/', blank=True, null=True)
    keywords = models.CharField(max_length=255, help_text="Comma-separated keywords")
    source_url = models.URLField(blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-publication_date', '-created_at']

    def clean(self):
        super().clean()
        if self.title and len(self.title.strip()) < 3:
            raise ValidationError({'title': "Title must be at least 3 characters long."})

    def get_absolute_url(self):
        return reverse('repository:research_detail', kwargs={'pk': self.pk})

    def __str__(self):
        return f"{self.title} ({self.author}, {self.publication_date.year})"
