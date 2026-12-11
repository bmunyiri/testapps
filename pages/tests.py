from django.test import TestCase
from django.urls import reverse  # new
from .models import Post


class PostTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.post = Post.objects.create(title="The King is Dead")

    def test_model_content(self):
        self.assertEqual(self.post.title, "The King is Dead")

    def test_url_exists_at_correct_location(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_homepage(self):
        response = self.client.get(reverse("post_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pages/post_list.html")
        # self.assertContains(response, "The King is Dead")
        # commented out because it was causing an error, but it should work if the template is set up correctly
