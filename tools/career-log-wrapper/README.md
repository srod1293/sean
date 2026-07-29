# Career Log Wrapper API

A narrow FastAPI service that connects the Career Development Log Custom GPT to `seanrpar/sean/main`.

## Security model

The service:

- authenticates the GPT with a separate wrapper API bearer key;
- keeps the GitHub token server-side;
- hard-codes owner, repository, and branch through environment variables;
- permits Markdown writes only under approved prefixes;
- rejects deletes, path traversal, and force pushes;
- blocks common high-confidence credential patterns;
- prepares an HMAC-signed exact-package approval token;
- rejects any package changed after preparation;
- rejects publishing when `main` changed after preparation;
- creates one Git commit containing all approved file changes.

## Environment variables

Copy `.env.example` to `.env` for local use. Do not commit `.env`.

Required:

- `GITHUB_TOKEN`
- `WRAPPER_API_KEY`
- `APPROVAL_SIGNING_SECRET`

Configured defaults:

- `GITHUB_OWNER=seanrpar`
- `GITHUB_REPO=sean`
- `GITHUB_BRANCH=main`
- `ALLOWED_PREFIXES=docs/career-development/,templates/career-development/`

## GitHub token permissions

Use a fine-grained personal access token restricted to `sean` with repository **Contents: Read and write**. Do not grant Workflows permission because this wrapper rejects `.github/` paths.

## Run locally on Windows PowerShell

```powershell
cd wrapper-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Fill in the three required secrets in .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Local API documentation:

```text
http://127.0.0.1:8000/docs
```

## Run tests

```powershell
pytest
```

## Docker

```powershell
docker build -t career-log-wrapper .
docker run --rm -p 8000:8000 --env-file .env career-log-wrapper
```

## Deploy

Deploy the Docker image or Python service to an HTTPS host that supports:

- TLS 1.2 or later on port 443;
- environment-variable secrets;
- request/response payloads below 100,000 characters;
- responses within 45 seconds;
- outbound HTTPS access to `api.github.com`.

Once deployed:

1. replace `https://YOUR-WRAPPER-DOMAIN.example.com` in `../openapi/action-schema.yaml`;
2. configure GPT Action authentication as **API Key** with **Bearer** auth;
3. enter the value of `WRAPPER_API_KEY` in the GPT editor;
4. paste the schema into the GPT Action editor;
5. test every operation before enabling live writes.

## Production notes

- Keep the GPT private during initial testing.
- Add host-level rate limiting.
- Rotate the wrapper key and GitHub token periodically.
- Do not log request bodies in production because they may contain career records.
- Restrict application logs to paths, hashes, result codes, and commit SHAs.
- Use one application instance or an external lock if concurrent publishing becomes possible.

---

