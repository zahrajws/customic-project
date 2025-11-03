from django.test import TestCase
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import MockupTask
from .tasks import process_mockup_task

class MockupAPITests(APITestCase):
    
    def test_create_mockup_task(self):
        url = reverse('mockup-generate')
        data = {
            'text': 'Test Text',
            'font': 'arial',
            'text_color': '#FF0000',
            'shirt_color': ['white', 'black']
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_202_ACCEPTED)
        self.assertIn('task_id', response.data)
    
    def test_get_task_status(self):
        task = MockupTask.objects.create(text="Test")
        url = reverse('mockup-status', args=[str(task.id)])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_history(self):
        url = reverse('mockup-history')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

class CeleryTaskTests(TestCase):
    def test_process_mockup_task(self):
        task = MockupTask.objects.create(text="Test")
        result = process_mockup_task(str(task.id))
        self.assertIn("پردازش شد", result)