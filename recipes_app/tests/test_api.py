from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class RecipeAPITestCase(APITestCase):
    def test_get_recipes_list(self):
        url = reverse('recipes-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_recipe(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        url = reverse('recipes-list')
        data = {
            'title': 'Kuchen mit Kuschengeschmack',
            'description': 'Einfach Kuchen mit Kuschengeschmack backen',
            'author': user.id,
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)