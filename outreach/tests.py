from datetime import timedelta
from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from outreach.models import OutreachEvent


class OutreachTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.event = OutreachEvent.objects.create(
            title="Polar Warming Interactive Webinar",
            description="Discussion with scientists at Arctic bases.",
            event_type=OutreachEvent.EventType.WEBINAR,
            event_date=timezone.now() + timedelta(days=7),
            location="Online / Zoom",
            organizer="Polar Society",
            status=OutreachEvent.Status.PUBLISHED
        )

    def test_event_list_and_detail(self):
        response = self.client.get(reverse('outreach:event_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Polar Warming Interactive Webinar")

        detail_response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, "Polar Society")
