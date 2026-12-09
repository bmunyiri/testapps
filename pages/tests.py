from django.test import TestCase
from django.urls import reverse

class AboutPageTests(TestCase):

    def test_url_exists_at_correct_location(self):
        # Option 1: Use the exact path that works in your browser
        response = self.client.get("/pages/about/")

        # Option 2 (Better): Use reverse() to dynamically get the URL
        # response = self.client.get(reverse('about'))

        self.assertEqual(response.status_code, 200)
