# Roperb Dental Clinic — WhatsApp Chatbot

Python WhatsApp chatbot for Roperb Dental Clinic: bookings, reminders, FAQs,
analytics, and human escalation. Demo is on the Twilio WhatsApp Sandbox;
production migrates to Meta Cloud API direct when the client number lands.

## Stack

FastAPI · PostgreSQL · Redis · Arq (queue + cron) · OpenAI · Google Calendar ·
Twilio (demo) → Meta WhatsApp Cloud API (prod). Admin UI is FastAPI + Jinja +
HTMX. Hosted on Railway.

## Local development

### One-time setup

```powershell
# 1. Start Postgres + Redis
docker compose up -d

# 2. Create venv and install deps
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt

# 3. Configure
copy .env.example .env
#   then edit .env to fill in:
#   - SESSION_SECRET (run: python -c "import secrets; print(secrets.token_urlsafe(32))")
#   - TWILIO_ACCOUNT_SID + TWILIO_AUTH_TOKEN (from https://console.twilio.com/)
#   - OPENAI_API_KEY
#   - TWILIO_WEBHOOK_URL (set after starting ngrok — see below)
```

### Run the app

You need three terminals:

```powershell
# terminal 1 — FastAPI
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload

# terminal 2 — Arq worker (processes inbound messages)
.\.venv\Scripts\Activate.ps1
arq app.queue.worker.WorkerSettings

# terminal 3 — ngrok (public HTTPS tunnel for Twilio webhooks)
ngrok http 8000
```

### Wire up the Twilio Sandbox

1. Copy your ngrok HTTPS URL (e.g. `https://abc123.ngrok-free.app`).
2. Set `TWILIO_WEBHOOK_URL=https://abc123.ngrok-free.app/webhook/twilio` in `.env` and restart uvicorn.
3. In the [Twilio WhatsApp Sandbox console](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn):
   - Set **"WHEN A MESSAGE COMES IN"** to `https://abc123.ngrok-free.app/webhook/twilio` (HTTP `POST`).
   - Save.
4. Join the sandbox from your phone by sending the `join <code>` message to `+1 415 523 8886` (per the console instructions).
5. Send any message to that number — you should receive `echo: <your message>` back.

If you get a 403 in the worker logs, the signature didn't validate. Most common
cause: `TWILIO_WEBHOOK_URL` doesn't match the URL Twilio is calling exactly
(check scheme, host, path, no trailing slash).

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Project plan

Full architecture and phase plan live at
`%USERPROFILE%\.claude\plans\let-s-plan-together-what-jiggly-owl.md`.
