from datetime import date
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User, Group
from repository.models import Category, ResearchPaper
from repository.forms import ResearchPaperForm


class RepositoryTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(
            name="Glaciology",
            description="Study of ice sheets"
        )
        self.published_paper = ResearchPaper.objects.create(
            title="Thwaites Glacier Ice Dynamics",
            abstract="Detailed study of ice stream acceleration.",
            author="Dr. Ice",
            category=self.category,
            publication_date=date(2025, 1, 1),
            keywords="glacier, ice, Antarctica",
            status=ResearchPaper.Status.PUBLISHED
        )
        self.draft_paper = ResearchPaper.objects.create(
            title="Unpublished Polar Observations",
            abstract="Draft data awaiting peer review.",
            author="Observer X",
            category=self.category,
            publication_date=date(2025, 2, 1),
            keywords="draft, secrets",
            status=ResearchPaper.Status.DRAFT
        )

        # Users
        self.user = User.objects.create_user(username='contributor1', password='password123')
        self.staff_user = User.objects.create_user(username='editor1', password='password123', is_staff=True)

    def test_category_creation_and_slug(self):
        self.assertEqual(self.category.slug, "glaciology")
        self.assertEqual(str(self.category), "Glaciology")

    def test_research_paper_string_representation(self):
        self.assertIn("Thwaites Glacier Ice Dynamics", str(self.published_paper))

    def test_published_papers_in_list_view(self):
        response = self.client.get(reverse('repository:research_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Thwaites Glacier Ice Dynamics")
        # Draft paper should not appear in public listing
        self.assertNotContains(response, "Unpublished Polar Observations")

    def test_search_functionality(self):
        # Search match
        response = self.client.get(reverse('repository:research_list'), {'q': 'Thwaites'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Thwaites Glacier Ice Dynamics")

        # Empty search results
        response_empty = self.client.get(reverse('repository:research_list'), {'q': 'NonExistentTerm12345'})
        self.assertEqual(response_empty.status_code, 200)
        self.assertContains(response_empty, "No research papers found matching your criteria.")

    def test_category_filtering(self):
        other_cat = Category.objects.create(name="Biology")
        response = self.client.get(reverse('repository:research_list'), {'category': other_cat.slug})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Thwaites Glacier Ice Dynamics")

        response_matched = self.client.get(reverse('repository:research_list'), {'category': self.category.slug})
        self.assertEqual(response_matched.status_code, 200)
        self.assertContains(response_matched, "Thwaites Glacier Ice Dynamics")

    def test_research_detail_view_published(self):
        response = self.client.get(self.published_paper.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.published_paper.title)
        self.assertContains(response, self.published_paper.abstract)

    def test_research_detail_draft_unauthorized(self):
        # Anonymous user viewing draft
        response = self.client.get(self.draft_paper.get_absolute_url())
        self.assertEqual(response.status_code, 403)
        self.assertContains(response, "Content Unavailable", status_code=403)

    def test_research_detail_404_for_nonexistent(self):
        response = self.client.get(reverse('repository:research_detail', kwargs={'pk': 99999}))
        self.assertEqual(response.status_code, 404)

    def test_anonymous_user_redirected_from_submit(self):
        response = self.client.get(reverse('repository:submit_research'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('accounts:login'), response.url)

    def test_authenticated_user_submission_defaults_to_draft(self):
        self.client.login(username='contributor1', password='password123')
        payload = {
            'title': 'New Arctic Permafrost Thawing Analysis',
            'abstract': 'Investigating active layer thickness in northern tundra.',
            'author': 'contributor1',
            'category': self.category.id,
            'publication_date': '2025-05-10',
            'keywords': 'permafrost, Arctic, carbon release',
            'source_url': 'https://example.org/permafrost'
        }
        response = self.client.post(reverse('repository:submit_research'), payload, follow=True)
        self.assertEqual(response.status_code, 200)

        created_paper = ResearchPaper.objects.get(title='New Arctic Permafrost Thawing Analysis')
        self.assertEqual(created_paper.status, ResearchPaper.Status.DRAFT)

    def test_invalid_form_submission(self):
        self.client.login(username='contributor1', password='password123')
        # Title too short (< 3 chars) and missing required fields
        payload = {
            'title': 'No',
            'abstract': '',
            'author': '',
            'category': self.category.id,
            'publication_date': 'invalid-date',
            'keywords': ''
        }
        response = self.client.post(reverse('repository:submit_research'), payload)
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'title', 'Title must be at least 3 characters long.')

    def test_cookie_remember_category(self):
        response = self.client.get(
            reverse('repository:research_list'),
            {'category': self.category.slug, 'remember_category': 'yes'}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.cookies['preferred_category'].value, self.category.slug)
