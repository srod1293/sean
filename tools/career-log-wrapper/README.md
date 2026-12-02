# Career Log Wrapper API

A narrow FastAPI service that connects the Career Development Log Custom GPT to a configured GitHub repository and branch.

## Security model

The service:

- authenticates the GPT with a separate wrapper API bearer key;
- keeps the GitHub token server-side;
- uses environment variables to configure the repository owner, name, and target branch;
- permits Markdown writes only under approved prefixes;
- rejects deletes, path traversal, and force pushes;
- blocks common high-confidence credential patterns;
- prepares an HMAC-signed exact-package approval token;
- rejects any package changed after preparation;
- rejects publishing when the target branch changed after preparation;
- creates one Git commit containing all approved file changes.

## Environment variables

Copy `.env.example` to `.env` for local use. Do not commit `.env`.

Required:

- `GITHUB_TOKEN`
- `WRAPPER_API_KEY`
- `APPROVAL_SIGNING_SECRET`

Repository settings with application defaults:

- `GITHUB_OWNER` sets the repository owner.
- `GITHUB_REPO` sets the repository name.
- `GITHUB_BRANCH` sets the target branch.
- `ALLOWED_PREFIXES` sets the comma-separated repository-relative path prefixes the wrapper permits.

## GitHub token permissions

Use a fine-grained personal access token restricted to the configured repository with repository **Contents: Read and write**. Do not grant Workflows permission because this wrapper rejects `.github/` paths.

## Run locally on Windows PowerShell

From the repository root, use Python 3.12 to match the Dockerfile. The commands require access to the dependencies listed in [requirements.txt](requirements.txt).

```powershell
Set-Location tools/career-log-wrapper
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
python -m pytest
```

## Docker

From `tools/career-log-wrapper`, with Docker running and a local `.env` configured:

```powershell
docker build -t career-log-wrapper .
docker run --rm -p 8000:8000 --env-file .env career-log-wrapper
```

## Deployment prerequisites

FastAPI exposes a generated schema at `/openapi.json` on a running wrapper. The repository does not include a static GPT Action schema or a verified hosted endpoint. GPT Action setup requires an approved HTTPS host and review of the generated schema for the target deployment, including bearer authentication and the intended operations, before enabling writes.

## Production notes

- Keep the GPT private during initial testing.
- Add host-level rate limiting.
- Rotate the wrapper key and GitHub token periodically.
- Do not log request bodies in production because they may contain career records.
- Restrict application logs to paths, hashes, result codes, and commit SHAs.
- Use one application instance or an external lock if concurrent publishing becomes possible.

---

