# RecipeBook – TDD with Django REST Framework

A small recipe book backend built following a **Test-Driven Development (TDD)** workflow with **Django** and **Django REST Framework (DRF)**. The project focuses on API integration testing and token-based authentication covering both happy and unhappy paths.

## Quickstart

### macOS / Linux

```bash
git clone git@github.com:maxbelich/test-driven-dev-drf.git
cd test-driven-dev-drf
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py test
```

### Windows (PowerShell)

```powershell
git clone git@github.com:maxbelich/test-driven-dev-drf.git
cd test-driven-dev-drf
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py test
```

To start the development server (optional):

```bash
python manage.py runserver
```

## API Endpoints

All endpoints are protected by **TokenAuthentication** (`IsAuthenticated`). Authenticated requests must include the `Authorization: Token <token>` header.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/recipes/` | List all recipes |
| `POST` | `/api/recipes/` | Create a new recipe |
| `GET` | `/api/recipes/<id>/` | Retrieve a single recipe |
| `PUT` / `PATCH` | `/api/recipes/<id>/` | Update a recipe |
| `DELETE` | `/api/recipes/<id>/` | Delete a recipe |

## Tests

The integration tests in `recipes_app/tests/test_api.py` use `APITestCase` and are split into two test classes, each with its own `setUp()` method:

* **`RecipeAPITestCaseHappy`** - Tests authenticated requests using DRF token authentication (`GET` list → `200 OK`, `POST` create → `201 Created`, `GET` detail → `200 OK`).
* **`RecipeAPITestCaseUnhappy`** - Tests unauthenticated requests to ensure all endpoints reject unauthorized access (`GET` list, `POST` create, `GET` detail → `401 Unauthorized`).
