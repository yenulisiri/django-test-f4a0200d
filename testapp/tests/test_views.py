from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_get_endpoint(self):
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add')
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 10.0)
        self.assertEqual(response.data[0]['num2'], 5.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 15.0)

        calculation = Calculation.objects.first()
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 15.0)

    def test_post_endpoint(self):
        url = reverse('calculation-list')
        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 10.5)
        self.assertEqual(response.data['num2'], 5.2)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 15.7)

        data = {
            'num1': 20.0,
            'num2': -7.5,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 20.0)
        self.assertEqual(response.data['num2'], -7.5)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 12.5)

        data = {
            'num1': 'abc',
            'num2': 5.0,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {
            'num1': 1.7976931348623157E+308,
            'num2': 1.7976931348623157E+308,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.3)

        data = {
            'num1': 7.8,
            'num2': -2.1,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 9.9)

        data = {
            'num1': 'abc',
            'num2': 5.2,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {
            'num1': 3.4028235e38,
            'num2': -3.4028235e38,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        data = {
            'num1': 2.5,
            'num2': 4.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)

        data = {
            'num1': 3.2,
            'num2': -2.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.4)

        data = {
            'num1': 5.0,
            'num2': 'abc',
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        data = {
            'num1': 1.7976931348623157e+308,
            'num2': 2.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        data = {
            'num1': 10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

        data = {
            'num1': -10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)

        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", response.data['error'])

        data = {
            'num1': 'abc',
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("num1", response.data)