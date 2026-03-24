# Logit Deployment on Railway

This project is deployed as **2 Railway services** from one repo:
- `logit-backend` (FastAPI)
- `logit-frontend` (Next.js)

## 1) Prerequisites

- Code pushed to GitHub
- Railway account linked to GitHub

## 2) Create Railway Project

1. In Railway, click **New Project** -> **Deploy from GitHub Repo**.
2. Select your `Logit` repository.

## 3) Create Backend Service

1. Add a new service from the same repo.
2. Set **Root Directory** to `backend`.
3. Railway should detect `railway.toml` and run:
   - Build: Nixpacks
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}`
4. Set backend environment variables:
   - `APP_ENV=production`
   - `APP_HOST=0.0.0.0`
   - `APP_PORT=8000`
   - `JWT_SECRET=<strong-secret>`
   - `JWT_ALGORITHM=HS256`
   - `JWT_EXPIRE_MINUTES=60`
   - `TELEGRAM_BOT_WEBHOOK_URL=<your-telegram-webhook-url>`
5. Deploy and copy the backend public URL (for example `https://logit-backend.up.railway.app`).

## 4) Create Frontend Service

1. Add another service from the same repo.
2. Set **Root Directory** to `frontend`.
3. Railway should detect `railway.toml` and run:
   - Build: Nixpacks (`npm install` + `npm run build`)
   - Start: `npm run start`
4. Set frontend environment variables:
   - `PORT=3000`
   - `NEXT_PUBLIC_API_BASE_URL=<backend-public-url>`
     - Example: `NEXT_PUBLIC_API_BASE_URL=https://logit-backend.up.railway.app`
5. Deploy.

## 5) Verify

- Open frontend URL and confirm loads render.
- Test backend health by opening:
  - `https://<backend-url>/docs`
- Call:
  - `POST /api/v1/verify-tax-id` with `{"tax_id":"UZ123"}` should return `VERIFIED`.

## 6) Common Fixes

- If frontend cannot reach backend: verify `NEXT_PUBLIC_API_BASE_URL` is exact and includes `https://`.
- If JWT errors appear: ensure `JWT_SECRET` is set in backend service.
- If Telegram notifications do not send: confirm `TELEGRAM_BOT_WEBHOOK_URL`.
