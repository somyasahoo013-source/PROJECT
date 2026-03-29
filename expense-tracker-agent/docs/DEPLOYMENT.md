# Deployment Guide

## Local

1. Copy `backend/.env.example` to `backend/.env`.
2. Copy `frontend/.env.example` to `frontend/.env`.
3. Start PostgreSQL locally or run `docker compose up`.
4. Backend:
   - `cd backend`
   - `pip install -r requirements.txt`
   - `uvicorn app.main:app --reload`
5. Frontend:
   - `cd frontend`
   - `npm install`
   - `npm run dev`

## Cloud

### Backend

- Deploy FastAPI on Render, Railway, Fly.io, or ECS.
- Use a managed PostgreSQL instance.
- Add `OPENAI_API_KEY`, `DATABASE_URL`, and `SECRET_KEY` as secrets.
- Put the app behind HTTPS and a reverse proxy.

### Frontend

- Deploy Vite static output on Vercel, Netlify, or Cloudflare Pages.
- Set `VITE_API_BASE_URL` to your production API domain.

### Production hardening

- Move OCR jobs to a worker queue like Celery or RQ.
- Store receipts in S3-compatible object storage.
- Add Redis for caching and session revocation.
- Replace JSON embeddings with `pgvector`.
- Add monitoring with Sentry and OpenTelemetry.
