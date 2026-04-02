# TaskFlow – Django Task Manager on Railway

A simple **Task Manager** web application built with **Django** and **PostgreSQL**, deployed on **Railway** PaaS.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.1-green)
![Railway](https://img.shields.io/badge/Deployed-Railway-purple)

## Features

- ✅ Full CRUD operations (Create, Read, Update, Delete)
- 📊 Dashboard with real-time task statistics
- 🔍 Filter tasks by status and priority
- 🔒 Secure environment variable management
- 🗄️ PostgreSQL database integration
- 🚀 CI/CD with GitHub Actions + Railway auto-deploy
- 📋 Structured logging for monitoring
- 🌙 Premium dark-mode UI

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Django 5.1 |
| Database | PostgreSQL (Railway-managed) |
| Server | Gunicorn |
| Static Files | WhiteNoise |
| CI/CD | GitHub Actions + Railway |
| Styling | Custom CSS (dark theme) |

## Database Schema

```
Task:
├── id           INTEGER (PK, auto-increment)
├── title        VARCHAR(200), NOT NULL
├── description  TEXT, optional
├── status       VARCHAR(20): pending / in_progress / completed
├── priority     VARCHAR(10): low / medium / high
├── created_at   DATETIME (auto)
└── updated_at   DATETIME (auto)
```

## Local Development

### Prerequisites
- Python 3.12+
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/Rail-paas-app.git
cd Rail-paas-app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env   # Edit .env with your values

# Run migrations
python manage.py migrate

# Seed sample data
python manage.py shell < seed.py

# Create admin superuser
python manage.py createsuperuser

# Start dev server
python manage.py runserver
```

Visit: `http://localhost:8000`

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | `your-random-secret-key` |
| `DEBUG` | Debug mode (set False in prod) | `False` |
| `DATABASE_URL` | PostgreSQL connection string | `postgres://user:pass@host:5432/db` |
| `ALLOWED_HOSTS` | Comma-separated hosts | `your-app.railway.app` |
| `CSRF_TRUSTED_ORIGINS` | Trusted origins for CSRF | `https://your-app.railway.app` |

> **Note:** On Railway, `DATABASE_URL` is automatically set when you provision a PostgreSQL database.

## Deployment on Railway

1. Push code to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Add PostgreSQL: New → Database → PostgreSQL
4. Set environment variables in the Railway dashboard
5. Railway will auto-build and deploy

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Task dashboard |
| GET | `/create/` | Create task form |
| POST | `/create/` | Submit new task |
| GET | `/update/<id>/` | Edit task form |
| POST | `/update/<id>/` | Submit task update |
| GET | `/delete/<id>/` | Delete confirmation |
| POST | `/delete/<id>/` | Confirm delete |
| GET | `/api/health/` | Health check (JSON) |
| GET | `/admin/` | Django admin panel |

## License

MIT
