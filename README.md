# Roperb Dental Clinic — WhatsApp Chatbot

Python WhatsApp chatbot for Roperb Dental Clinic: bookings, reminders, FAQs,
analytics, and human escalation. Shares the existing WA Business number via
Meta Cloud API Coexistence.

## Stack

FastAPI · PostgreSQL · Redis · Arq (queue + cron) · OpenAI · Google Calendar ·
Meta WhatsApp Cloud API. Admin UI is FastAPI + Jinja + HTMX. Hosted on Railway.

## Local development

```bash
# 1. Start Postgres + Redis
docker compose up -d

# 2. Install dependencies
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements-dev.txt

# 3. Configure
copy .env.example .env             # then fill in

# 4. Run migrations (once models exist)
alembic upgrade head

# 5. Run the API
uvicorn app.main:app --reload

# 6. Run the Arq worker (separate shell)
arq app.queue.worker.WorkerSettings
```

## Project layout

See the approved plan at
`%USERPROFILE%\.claude\plans\let-s-plan-together-what-jiggly-owl.md`
for full architecture and phase-by-phase build plan.
