# KitchenMind Recipes

A full-stack recipe management application with a FastAPI backend and a dynamic Bootstrap frontend.  
Users can add, edit, delete, and view recipes with ingredient checkboxes, all powered by a PostgreSQL database.

---

## Features

- **FastAPI backend** for RESTful recipe and ingredient management
- **PostgreSQL** database using SQLModel ORM
- **Modern frontend**: HTML, Bootstrap, Axios, and dynamic JavaScript
- **Ingredient checkboxes** for flexible recipe management
- **Full CRUD:** Add, view, update, and delete recipes

---

## Technologies

- Python 3
- FastAPI
- SQLModel
- PostgreSQL
- Bootstrap 5
- JavaScript, Axios

---

## Getting Started

### Clone the Repository
git clone https://github.com/pjc-02/kitchenmind.git
cd kitchenmind

#### Start the FastAPI server:
cd recipe-backend-v1-0-0
uvicorn app.main:app --reload
Swagger docs available at [http://localhost:8000/docs](http://localhost:8000/docs)

### Frontend Setup

cd Recipe-frontend-v1-0-0
python -m http.server 8080
Visit [http://localhost:8080](http://localhost:8080).
Either open `recipes.html` in your browser, or serve it using a static server (such as python's `http.server` or an IDE "Live Server" extension).  
By default, the frontend expects FastAPI running at [http://localhost:8000](http://localhost:8000).

## API Endpoints

- **Recipes**
  - `GET /recipes/` — List all recipes
  - `GET /recipes/{id}` — Get recipe details (with ingredient names)
  - `POST /recipes/` — Create recipe (`title`, `description`, `instructions`, `ingredient_ids`)
  - `PUT /recipes/{id}` — Update recipe
  - `DELETE /recipes/{id}` — Delete recipe

- **Ingredients**
  - `GET /ingredients/` — List all ingredients
  - `GET /ingredients/{id}` — Get ingredient details
  - `POST /ingredients/` — Create ingredient (`name`, `quantity`, `expiry`, `store`)
  - `PUT /ingredients/{id}` — Update ingredient
  - `DELETE /ingredients/{id}` — Delete ingredient
