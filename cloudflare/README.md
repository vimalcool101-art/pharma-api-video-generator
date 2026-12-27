# Cloudflare setup — Pharma/API YouTube automation

This is a deliberately limited starter deployment. It exposes a public health check and a token-protected status endpoint. It does not upload, schedule, or publish YouTube videos.

## 1. Create a least-privilege Cloudflare API token

In Cloudflare Dashboard, open Manage Account → Account API Tokens → Create Token. Use the Edit Cloudflare Workers template (or the narrowest equivalent permission available). Restrict it to the intended account. Do not use the Global API Key.

## 2. Add GitHub Actions secrets

In this repository, open Settings → Secrets and variables → Actions → New repository secret and add:

- CLOUDFLARE_API_TOKEN: the Cloudflare API token.
- CLOUDFLARE_ACCOUNT_ID: your Cloudflare account ID.

Never commit either value or paste it into an issue, chat, source file, or workflow log.

## 3. Deploy manually

Open Actions → Deploy Cloudflare YouTube Automation Worker → Run workflow and run it on the main branch. This workflow is manual-only; ordinary commits do not deploy this Worker.

After a successful run, Cloudflare will show the Worker URL, usually:
https://pharma-api-youtube-automation.<your-subdomain>.workers.dev

Test:
- GET /health — public health check.
- GET /api/status — requires Authorization: Bearer <ADMIN_ACCESS_TOKEN>.

## 4. Set the admin token

Generate a long random token locally (for example, with a password manager). In Cloudflare Dashboard, open Workers & Pages → pharma-api-youtube-automation → Settings → Variables and Secrets → Add → Secret. Set the name to ADMIN_ACCESS_TOKEN and paste the generated value. Do not send the value to anyone.

## Current scope and safety

- YouTube OAuth and API integration are not configured yet.
- D1 database and R2 media storage are not provisioned or bound yet.
- Video uploads, scheduling and public publishing are disabled.
- Do not enable public publishing without a separate approval workflow and explicit approval for each video.
- Review Cloudflare's current plan limits before creating resources that may incur charges.
