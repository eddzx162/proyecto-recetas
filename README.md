# Recipe Generator API

## Instalación

pip install -r requirements.txt

## Ejecutar

uvicorn app.main:app --reload

## Docker

docker compose up --build

## Variables de entorno

Ver .env.example

## Endpoints

/auth/register
/auth/login

/ingredients
/recipes
/recipes/generate
/recipes/generated