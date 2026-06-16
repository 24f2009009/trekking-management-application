# Trekking Management Application

* **Name:** Anuj Raj Kanwaria
* **Email:** 24f2009009@ds.study.iitm.ac.in

A full-stack Trekking Management Application built using Flask, Vue 3, SQLite, Redis, and Celery.

The application provides separate workflows for:

* Admin
* Trek Staff
* Trekkers (Users)

It supports trek management, booking management, staff assignment, reporting, caching, background jobs, and email notifications.

---

## Tech Stack

### Backend

* Flask
* SQLite
* Flask-SQLAlchemy
* Flask-JWT-Extended
* Flask-Caching
* Redis
* Celery

### Frontend

* Vue 3
* Vite
* Vue Router
* Pinia
* Bootstrap
* Axios
* Chart.js

### Other Services

* Redis
* Celery Worker
* Celery Beat
* Mailpit

---

## Repository Structure

```text
trekking-management-app/
│
├── backend/
│   ├── README.md
│   └── ...
│
├── frontend/
│   ├── README.md
│   └── ...
│
└── README.md
```

---

## Prerequisites

Install the following before running the project:

* Python 3.12+
* Node.js v22+
* npm
* Redis
* Mailpit
* uv

---

## Running the Project

The application requires multiple services.

### 1. Start Redis

```bash
redis-server
```

---

### 2. Start Mailpit

```bash
mailpit
```

Mailpit UI:

```text
http://localhost:8025
```

SMTP Server:

```text
Host: localhost
Port: 1025
```

---

### 3. Start Backend

Open a terminal:

```bash
cd backend

uv venv

source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

Run Flask:

```bash
uv run app.py
```

Backend URL:

```text
http://localhost:5001
```

---

### 4. Start Celery Worker

Open another terminal:

```bash
cd backend

source .venv/bin/activate
```

```bash
celery -A celery_worker.celery_app worker --loglevel=info
```

---

### 5. Start Celery Beat

Open another terminal:

```bash
cd backend

source .venv/bin/activate
```

```bash
celery -A celery_worker:celery_app beat --loglevel=info
```

---

### 6. Start Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run Vite:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## Default Admin Account

The admin account is automatically created when the backend runs for the first time.

```text
Email: admin1@mail.com
Password: admin1
```

---

## First Startup Order

Start services in the following order:

1. Redis
2. Mailpit
3. Flask Backend
4. Celery Worker
5. Celery Beat
6. Vue Frontend

---

## Database

SQLite database is automatically created on first backend startup.

Database location:

```text
backend/instance/database.sqlite3
```

No manual database setup is required.