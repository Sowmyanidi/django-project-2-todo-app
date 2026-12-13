from django.test import TestCase
from django.urls import reverse

class AddTaskTests(TestCase):
    def test_empty_task_shows_error_in_input_placeholder(self):
        response = self.client.post(reverse("addTask"), {"task": "   "})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'placeholder="Task cannot be empty"')
