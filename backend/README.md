# Porichoy SAAS Backend API

A production-ready **FastAPI** backend powering the Porichoy Identity Platform — a SAAS service for creating, customizing, and publishing professional resumes and portfolios.

---

## Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI + Uvicorn |
| ORM | SQLAlchemy 2.0 |
| Migrations | Alembic |
| Validation | Pydantic v2 |
| Auth | JWT (python-jose) + bcrypt (passlib) |
| Database | SQLite (dev) → PostgreSQL (prod) |
| File Storage | Local FS → S3-compatible (future) |

---

## Quick Start

```bash
# 1. Clone and enter backend
cd d:/porichoy/backend

# 2. Copy and configure .env
copy .env.example .env
# Edit .env — set SECRET_KEY, ADMIN_EMAIL, etc.

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn app.main:app --reload --port 8000
```

The server auto-creates all DB tables and seeds an admin user on first run.

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health**: http://localhost:8000/health

---

## Authentication

The API supports **two authentication methods** — both work on all protected endpoints:

### 1. JWT Bearer (for apps with user login)
```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```
Obtain via `POST /api/v1/auth/login`.

### 2. API Key (for SAAS integrations / server-to-server)
```http
X-API-Key: pk_aBcDeFgHiJkLmNoPqRsTuVwXyZ1234567890
```
Generate via `POST /api/v1/api-keys` (after logging in once).
⚠️ The full key is shown **only once** — store it securely.

---

## API Reference

### Auth  `/api/v1/auth`
| Method | Path | Auth | Description |
|---|---|---|---|
| `POST` | `/register` | — | Create a new user account |
| `POST` | `/login` | — | Get JWT access + refresh token |
| `POST` | `/refresh` | — | Refresh expired access token |
| `GET` | `/me` | ✅ | Get current user profile |
| `PATCH` | `/me` | ✅ | Update name or password |

### API Keys  `/api/v1/api-keys`
| Method | Path | Auth | Description |
|---|---|---|---|
| `POST` | `/` | ✅ | Generate a new API key |
| `GET` | `/` | ✅ | List all your active API keys |
| `DELETE` | `/{key_id}` | ✅ | Revoke an API key |

### Templates  `/api/v1/templates`
| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/` | — | List public templates (filterable by category) |
| `GET` | `/{id}` | — | Get full template (with canvas_data) |
| `GET` | `/slug/{slug}` | — | Get template by slug |
| `POST` | `/` | Admin | Create a new template |
| `POST` | `/{id}/thumbnail` | Admin | Upload template thumbnail image |
| `PATCH` | `/{id}` | Admin | Update template metadata |
| `DELETE` | `/{id}` | Admin | Soft-delete a template |

### Designs  `/api/v1/designs`
| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/` | ✅ | List all your designs |
| `POST` | `/` | ✅ | Create design (optionally from a template) |
| `GET` | `/{id}` | ✅ | Get full design |
| `PATCH` | `/{id}` | ✅ | Update design content |
| `POST` | `/{id}/publish` | ✅ | Publish to a public URL |
| `POST` | `/{id}/unpublish` | ✅ | Make private again |
| `DELETE` | `/{id}` | ✅ | Delete a design |
| `GET` | `/public/{slug}` | — | View a published design (no auth) |

---

## Project Structure

```
backend/
├── app/
│   ├── main.py              # App factory, CORS, lifespan
│   ├── api/
│   │   └── v1/
│   │       ├── router.py    # Mount all sub-routers
│   │       ├── auth.py      # Register / Login / Profile
│   │       ├── api_keys.py  # API Key management
│   │       ├── templates.py # Template CRUD + upload
│   │       └── designs.py   # Design CRUD + publish
│   ├── core/
│   │   ├── config.py        # Pydantic settings from .env
│   │   ├── security.py      # JWT, bcrypt, API key utils
│   │   └── dependencies.py  # FastAPI auth dependencies
│   ├── models/              # SQLAlchemy ORM models
│   ├── schemas/             # Pydantic request/response schemas
│   ├── crud/                # DB abstraction layer
│   └── db/
│       ├── database.py      # Engine, session, Base
│       └── init_db.py       # Table creation + admin seed
├── uploads/                 # Uploaded thumbnails (gitignored)
├── porichoy.db              # SQLite DB (dev)
├── .env                     # Local config (gitignored)
├── .env.example             # Template for new devs
└── requirements.txt
```

---

## Migrating to PostgreSQL

1. Install: `pip install psycopg2-binary`
2. In `.env`: `DATABASE_URL=postgresql+psycopg2://user:pass@localhost:5432/porichoy`
3. Run: `uvicorn app.main:app --reload`

No other changes needed — SQLAlchemy handles the rest.

---

## Example: SAAS Integration Flow

```bash
# Step 1: Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "dev@company.com", "password": "MyPass123", "full_name": "Dev User"}'

# Step 2: Login to get JWT
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "dev@company.com", "password": "MyPass123"}'

# Step 3: Create an API key (use the JWT from step 2)
curl -X POST http://localhost:8000/api/v1/api-keys \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"label": "My App Integration", "scopes": "*"}'

# Step 4: Use the API key for all future calls
curl http://localhost:8000/api/v1/templates \
  -H "X-API-Key: pk_xxxxxxxxxxxxxxxx"

# Step 5: Create a design from a template
curl -X POST http://localhost:8000/api/v1/designs \
  -H "X-API-Key: pk_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{"title": "My Resume", "category": "resume", "template_id": 1, "user_data": {"name": "John Doe", "email": "john@example.com"}}'
```
