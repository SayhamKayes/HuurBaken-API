# Huurbaken Backend (`rental` Django + DRF API)

Production-ready Django REST API for **Huurbaken** supporting local SQLite development (`rental_env`) and **Render** deployment with PostgreSQL, WhiteNoise, and Gunicorn.

## Deploy on Render (Blueprint or Manual Web Service)
1. Push this `Backend/` directory to its own GitHub repository.
2. In Render Dashboard → **New + → Blueprint** (uses `render.yaml`) OR **Web Service**:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn rental.wsgi:application --bind 0.0.0.0:$PORT --workers 2`
3. Set Environment Variables on Render:
   - `DEBUG=False`
   - `SECRET_KEY=<random-secret>`
   - `DATABASE_URL=<your-render-postgres-url>`
   - `CORS_ALLOWED_ORIGINS=https://your-frontend.vercel.app,https://your-admin.vercel.app`
   - `CSRF_TRUSTED_ORIGINS=https://your-backend.onrender.com,https://your-frontend.vercel.app,https://your-admin.vercel.app`
   - `ADMIN_USERNAME=admin`
   - `ADMIN_PASSWORD=<strong-password>`

