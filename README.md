# Huurbaken — Backend API (`rental`)

> **Production-ready Django REST Framework backend for Huurbaken** — a fictional German principal real estate investment company that buys rented homes and multi-family buildings directly from property owners.

This repository powers both the **bilingual public website (`NL` / `EN`)** and the **standalone Admin Portal**, handling owner valuation leads, callback requests, dynamic homepage KPIs, and bilingual CMS content (case studies, testimonials, and FAQs).

---

## System Architecture

```mermaid
flowchart LR
    FE["Public Website (Frontend)<br/>React + TS · Vercel / :5173"]
    AD["Admin Portal (Admin)<br/>React + TS · Vercel / :5174"]
    API["Django REST API (Backend)<br/>Gunicorn + WhiteNoise · Render / :8000"]
    DB[("Database<br/>PostgreSQL on Render<br/>SQLite Locally")]

    FE -->|"GET /api/overview/<br/>POST /api/inquiries/*"| API
    AD -->|"Token Auth<br/>CRUD /api/admin/*"| API
    API --> DB
```

---

## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Framework** | Django `5.2` | Core web framework, ORM, migrations, Django Admin |
| **API** | Django REST Framework `3.18` | RESTful JSON API, validation serializers, throttling |
| **Auth** | DRF `TokenAuthentication` | Secure staff/superuser auth for the standalone Admin app |
| **CORS** | `django-cors-headers` | Cross-origin access for separate Frontend & Admin domains |
| **Database** | SQLite (Local) / PostgreSQL (Render) | Managed automatically via `dj-database-url` + `psycopg[binary]` |
| **Static Files** | `WhiteNoise` | Compressed manifest static serving on Render |
| **WSGI Server** | `Gunicorn` | Production Python WSGI server |
| **Config** | `python-dotenv` | Environment variable management via `.env` |

---

## Key Features

- **Modular Django Architecture:** Clean separation into `rental` (project config), `core` (shared abstract models & reference code generator), `inquiries` (lead capture), `properties` (bilingual content & dynamic KPIs), and `api` (public + admin REST endpoints).
- **Primary Conversion Endpoints:** Server-side validated `PropertyInquiry` (generates unique `HB-YYYY-XXXX` reference codes) and `CallbackRequest` (`CB-YYYY-XXXX`) with anti-spam honeypot protection and localized (`NL`/`EN`) confirmation messages.
- **Full Admin REST API (`/api/admin/*`):** Token-authenticated dashboard analytics, lead search/filtering, inline status updates, and full CRUD for Case Studies, Testimonials, FAQs, and live Homepage KPIs (`SiteMetrics`).
- **One-Command Seeding:** `python manage.py seed_huurbaken` idempotently seeds realistic bilingual test data, initial KPIs, sample leads, and a default staff admin user.
- **Render Production Ready:** Includes `render.yaml` Blueprint, executable `build.sh`, automatic `RENDER_EXTERNAL_HOSTNAME` detection, and HTTPS proxy headers.

---

## Folder Structure

```text
Backend/
├── api/                         # Aggregated public & admin REST endpoints + tests
│   ├── admin_views.py           # Token-protected Admin CRUD & dashboard views
│   ├── views.py                 # Health check & public bilingual overview API
│   ├── urls.py                  # All /api/* route definitions
│   └── tests.py                 # 13 automated unit & integration tests
├── core/                        # Shared TimeStampedModel & reference code helper
├── inquiries/                   # PropertyInquiry & CallbackRequest models + serializers
├── properties/                  # AcquiredProperty, Testimonial, FAQItem, SiteMetrics
│   └── management/commands/
│       └── seed_huurbaken.py    # Idempotent bilingual test-data & admin seeder
├── rental/                      # Django project settings, root URLs, WSGI/ASGI
├── rental_env/                  # Local Python virtual environment (gitignored)
├── .env.example                 # Environment variable template
├── .gitattributes               # Enforces Unix LF line endings for build.sh
├── build.sh                     # Render build script (pip, collectstatic, migrate, seed)
├── manage.py
├── render.yaml                  # Render Blueprint (Web Service + PostgreSQL)
└── requirements.txt
```

---

## API Reference

### Public Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Service status & endpoint index |
| `GET` | `/api/health/` | Health check (`{"status": "ok"}`) |
| `GET` | `/api/overview/` | Dynamic homepage KPIs, featured acquisitions, testimonials, and FAQs (`NL` & `EN`) |
| `POST` | `/api/inquiries/valuation/` | Submit 3-step property owner inquiry (returns `HB-YYYY-XXXX`) |
| `POST` | `/api/inquiries/callback/` | Submit quick callback request (returns `CB-YYYY-XXXX`) |
| `GET` | `/api/properties/acquisitions/` | List featured acquired properties |
| `GET` | `/api/properties/testimonials/` | List owner testimonials |
| `GET` | `/api/properties/faqs/` | List bilingual FAQs |

### Admin Endpoints (Header: `Authorization: Token <token>`)
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/admin/auth/login/` | Authenticate staff user & receive DRF token |
| `POST` | `/api/admin/auth/logout/` | Revoke current admin token |
| `GET` | `/api/admin/auth/me/` | Verify active admin session |
| `GET` | `/api/admin/dashboard/` | Aggregated KPIs, status breakdowns, recent leads & callbacks |
| `GET / PATCH / DELETE` | `/api/admin/inquiries/` & `/<id>/` | Search, filter, update status/notes, or delete owner inquiries |
| `GET / PATCH / DELETE` | `/api/admin/callbacks/` & `/<id>/` | Search, filter, update status, or delete callbacks |
| `GET / POST / PATCH / DELETE` | `/api/admin/acquisitions/` & `/<id>/` | Manage bilingual case studies |
| `GET / POST / PATCH / DELETE` | `/api/admin/testimonials/` & `/<id>/` | Manage bilingual testimonials |
| `GET / POST / PATCH / DELETE` | `/api/admin/faqs/` & `/<id>/` | Manage bilingual FAQs |
| `GET / PATCH` | `/api/admin/metrics/` | Update live homepage KPI numbers |

---

## Localhost Setup

### Prerequisites
- **Python 3.12+** (tested on Python 3.14)
- **Git**

### 1. Clone & Create Virtual Environment (`rental_env`)
```powershell
git clone https://github.com/<YOUR_USERNAME>/huurbaken-backend.git
cd huurbaken-backend

# Create virtual environment named rental_env
python -m venv rental_env

# Activate (Windows PowerShell)
.\rental_env\Scripts\Activate.ps1

# Activate (macOS / Linux)
# source rental_env/bin/activate
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
Recommended local `.env`:
```env
DEBUG=True
SECRET_KEY=huurbaken-local-dev-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173,http://localhost:5174,http://127.0.0.1:5174
ADMIN_USERNAME=admin
ADMIN_PASSWORD=Huurbaken@2026
ADMIN_EMAIL=admin@huurbaken.de
```

### 4. Migrate, Seed Test Data & Run Server
```powershell
python manage.py migrate
python manage.py seed_huurbaken
python manage.py runserver
```

- **API Root:** `http://127.0.0.1:8000/`
- **Django Admin:** `http://127.0.0.1:8000/admin/`
- **Default Admin Login:** `admin` / `Huurbaken@2026`

### 5. Run Automated Tests
```powershell
python manage.py test -v 2
```

---

## Environment Variables

| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `DEBUG` | No | `True` | Set to `False` in production |
| `SECRET_KEY` | Yes (Prod) | Dev fallback | Cryptographic Django secret key |
| `DATABASE_URL` | Prod | Local SQLite | PostgreSQL connection URL (auto-set by Render) |
| `ALLOWED_HOSTS` | Yes (Prod) | `localhost,127.0.0.1` | Comma-separated hostnames (`RENDER_EXTERNAL_HOSTNAME` auto-appended) |
| `CORS_ALLOWED_ORIGINS` | Yes (Prod) | Local ports 5173/5174 | Comma-separated Frontend & Admin URLs |
| `CSRF_TRUSTED_ORIGINS` | Yes (Prod) | `""` | Comma-separated HTTPS origins for Render + Vercel |
| `ADMIN_USERNAME` | No | `admin` | Initial seeded superuser username |
| `ADMIN_PASSWORD` | No | `Huurbaken@2026` | Initial seeded superuser password |
| `ADMIN_EMAIL` | No | `admin@huurbaken.de` | Initial seeded superuser email |

---

## Deploying to Render

1. Push this repository to GitHub.
2. In Render Dashboard, click **New + → Blueprint** and connect this repo (uses `render.yaml` to provision both PostgreSQL and the Python Web Service automatically), **or** create a Web Service manually with:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn rental.wsgi:application --bind 0.0.0.0:$PORT --workers 2`
3. After deploying the Frontend and Admin apps on Vercel, update `CORS_ALLOWED_ORIGINS` and `CSRF_TRUSTED_ORIGINS` in Render Environment Variables to include both live Vercel/custom domains.
