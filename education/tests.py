from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from repository.models import Category
from education.models import EducationalResource


class EducationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name="Polar Ecosystems")
        self.resource = EducationalResource.objects.create(
            title="Penguin Adaptations in Sub-Zero Climates",
            content="Detailed explanation of down feathers and counter-current heat exchange.",
            category=self.category,
            resource_type=EducationalResource.ResourceType.ARTICLE,
            difficulty_level=EducationalResource.DifficultyLevel.BEGINNER,
            author="Polar Educator",
            status=EducationalResource.Status.PUBLISHED
        )
        self.draft_resource = EducationalResource.objects.create(
            title="Advanced Glacier Modeling Draft",
            content="Unfinished equations.",
            category=self.category,
            resource_type=EducationalResource.ResourceType.GUIDE,
            difficulty_level=EducationalResource.DifficultyLevel.ADVANCED,
            author="Dr. Math",
            status=EducationalResource.Status.DRAFT
        )
        self.user = User.objects.create_user(username='educator1', password='password123')

    def test_resource_list_view(self):
        response = self.client.get(reverse('education:resource_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Penguin Adaptations in Sub-Zero Climates")
        self.assertNotContains(response, "Advanced Glacier Modeling Draft")

    def test_resource_detail_view(self):
        response = self.client.get(self.resource.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "counter-current heat exchange")

    def test_resource_difficulty_filter(self):
        response = self.client.get(reverse('education:resource_list'), {'difficulty': 'Beginner'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Penguin Adaptations")

        response_none = self.client.get(reverse('education:resource_list'), {'difficulty': 'Advanced'})
        self.assertEqual(response_none.status_code, 200)
        self.assertNotContains(response_none, "Penguin Adaptations")

    def test_authenticated_submission(self):
        self.client.login(username='educator1', password='password123')
        payload = {
            'title': 'Tundra Plant Communities',
            'content': 'How mosses and lichens survive under snow.',
            'category': self.category.id,
            'resource_type': EducationalResource.ResourceType.LEARNING_MATERIAL,
            'difficulty_level': EducationalResource.DifficultyLevel.INTERMEDIATE,
            'author': 'educator1'
        }
        response = self.client.post(reverse('education:submit_resource'), payload, follow=True)
        self.assertEqual(response.status_code, 200)
        created = EducationalResource.objects.get(title='Tundra Plant Communities')
        self.assertEqual(created.status, EducationalResource.Status.DRAFT)
