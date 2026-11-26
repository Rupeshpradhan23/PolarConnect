from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User


class AccountsAndHomeTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testpolaruser', password='securepassword123')

    def test_home_page_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Integrated Polar Science Outreach")

    def test_login_and_logout_flow(self):
        # GET login page
        response = self.client.get(reverse('accounts:login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Account Login")

        # POST valid credentials
        post_response = self.client.post(reverse('accounts:login'), {
            'username': 'testpolaruser',
            'password': 'securepassword123'
        }, follow=True)
        self.assertEqual(post_response.status_code, 200)
        self.assertTrue(post_response.context['user'].is_authenticated)

        # Access profile
        profile_response = self.client.get(reverse('accounts:profile'))
        self.assertEqual(profile_response.status_code, 200)
        self.assertContains(profile_response, "Contributor Profile: testpolaruser")

        # Logout
        logout_response = self.client.get(reverse('accounts:logout'), follow=True)
        self.assertEqual(logout_response.status_code, 200)
        self.assertFalse(logout_response.context['user'].is_authenticated)

    def test_invalid_login(self):
        response = self.client.post(reverse('accounts:login'), {
            'username': 'testpolaruser',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid username or password.")
