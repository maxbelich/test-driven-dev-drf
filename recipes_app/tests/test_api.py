from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from recipes_app.models import Recipe


class RecipeAPITestCaseHappy(APITestCase):
    def test_get_recipes_list(self):
        url = reverse('recipes-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_recipe_authenticated(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        url = reverse('recipes-list')
        data = {
            'title': 'Kuchen mit Kuchengeschmack',
            'description': 'Einfach Kuchen mit Kuchengeschmack backen',
            'author': user.id,
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_recipe_detail_authenticated(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        recipe = Recipe.objects.create(
            title='Kuchen mit Kuchengeschmack',
            description='Einfach Kuchen mit Kuchengeschmack backen',
            author=user,
        )
        url = reverse('recipes-detail', kwargs={'pk': recipe.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class RecipeAPITestCaseUnhappy(APITestCase):
    def test_create_recipe_unauthenticated(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        url = reverse('recipes-list')
        data = {
            'title': 'Kuchen mit Kuchengeschmack',
            'description': 'Einfach Kuchen mit Kuchengeschmack backen',
            'author': user.id,
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)