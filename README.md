# Movie Review

Django REST Framework backend for Movie Review system.

## Features
- Add movies: `POST /api/movies/`
- Add reviews: `POST /api/movies/1/reviews/`
- List reviews: `GET /api/movies/1/reviews/`
- Get rating: `GET /api/movies/1/rating/`
- Search: `GET /api/movies/?q=inception`

## Setup
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

text

## ER Diagram
<img width="1920" height="813" alt="image" src="https://github.com/user-attachments/assets/fc7a02f8-d3f4-4e26-af16-482df1e10a9b" />


## API Docs
http://localhost:8000/api/movies/
