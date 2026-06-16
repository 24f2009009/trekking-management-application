# Backend Setup

Flask backend for the Trekking Management Application.

---

## Requirements

* Python 3.12+
* Redis
* Mailpit
* uv

---

## Installation

Create a virtual environment:

```bash
uv venv
```

Activate it:

Linux/macOS:

```bash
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

---

## Running Redis

Redis is required for:

* Flask caching
* Celery broker
* Celery result backend

Start Redis:

```bash
redis-server
```

---

## Running Mailpit

Mailpit is used for local email testing.

Start Mailpit:

```bash
mailpit
```

Mailpit UI:

```text
http://localhost:8025
```

SMTP Configuration:

```text
Host: localhost
Port: 1025
```

---

## Running Flask

Start the application:

```bash
uv run app.py
```

Backend URL:

```text
http://localhost:5001
```

---

## Database Initialization

The database is created automatically when Flask starts.

Database file:

```text
instance/database.sqlite3
```

The default admin account is also created automatically.

```text
Email: admin1@mail.com
Password: admin1
```

---

## Running Celery Worker

Open a new terminal:

```bash
celery -A celery_worker.celery_app worker --loglevel=info
```

This processes:

* CSV exports
* Email jobs
* Background tasks

---

## Running Celery Beat

Open another terminal:

```bash
celery -A celery_worker:celery_app beat --loglevel=info
```

This schedules:

* Daily reminder emails
* Monthly reports

---

## Required Services

The backend expects the following services to be running:

| Service      | Port |
| ------------ | ---- |
| Flask        | 5001 |
| Redis        | 6379 |
| Mailpit SMTP | 1025 |
| Mailpit UI   | 8025 |

---

## Startup Checklist

```text
✓ Redis running
✓ Mailpit running
✓ Flask running
✓ Celery Worker running
✓ Celery Beat running
```
