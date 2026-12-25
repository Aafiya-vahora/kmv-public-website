# Keesha Mortgage Vault (KMV) - Public Website

Week 1 (M1): project setup, base templates and landing showcase.

**Stack:** Django 5.1, Tailwind CSS 3.4, PostgreSQL

## Pages and endpoints

| URL | Description |
|---|---|
| `/` | Home page (hero, service cards, comparison table, testimonials) |
| `/about/` | About Keesha and regulatory information |
| `/api/v1/health/` | Health check, returns `{"status": "ok"}` |

> Biography, address, FCA FRN, phone, email and testimonials are **sample content** and must be replaced with real details.

## Setup

1. Create and activate a virtual environment (Python 3.13):
   ```
   py -3.13 -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   npm install
   ```
3. Create a PostgreSQL database named `kmv_db`.
4. Copy `.env.example` to `.env` and set your PostgreSQL password.
5. Create the tables and sample services:
   ```
   python manage.py migrate
   python manage.py seed_services
   ```
6. Build the CSS:
   ```
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css
   ```
7. Start the server:
   ```
   python manage.py runserver
   ```
8. Open http://127.0.0.1:8000/ and check http://127.0.0.1:8000/api/v1/health/

## Project structure

- `config/` Django settings and main URLs
- `apps/core/` health check API
- `apps/public/` home and about pages, Service model
- `apps/portal/`, `apps/broker/` reserved for later weeks
- `templates/` base template and page templates
- `static/` Tailwind input and built CSS
- `docs/ACCESS_PLAN.md` account and access plan (public, customer and staff access)