from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from recipes_app.models import Recipe


class RecipeAPITestCaseHappy(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        self.recipe = Recipe.objects.create(
            title='Kuchen mit Kuchengeschmack',
            description='Einfach Kuchen mit Kuchengeschmack backen',
            author=self.user,
        )
        self.list_url = reverse('recipes-list')
        self.detail_url = reverse('recipes-detail', kwargs={'pk': self.recipe.id})

    def test_get_recipes_list_authenticated(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_recipe_authenticated(self):
        data = {
            'title': 'Kuchen mit Kuchengeschmack',
            'description': 'Einfach Kuchen mit Kuchengeschmack backen',
            'author': self.user.id,
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_recipe_detail_authenticated(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class RecipeAPITestCaseUnhappy(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.recipe = Recipe.objects.create(
            title='Kuchen mit Kuchengeschmack',
            description='Einfach Kuchen mit Kuchengeschmack backen',
            author=self.user,
        )
        self.list_url = reverse('recipes-list')
        self.detail_url = reverse('recipes-detail', kwargs={'pk': self.recipe.id})

    def test_get_recipes_list_unauthenticated(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_recipe_unauthenticated(self):
        data = {
            'title': 'Kuchen mit Kuchengeschmack',
            'description': 'Einfach Kuchen mit Kuchengeschmack backen',
            'author': self.user.id,
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_recipe_detail_unauthenticated(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)