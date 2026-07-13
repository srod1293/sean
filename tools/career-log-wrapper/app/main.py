from __future__ import annotations

import secrets
import time
from datetime import UTC, datetime
from pathlib import PurePosixPath

from fastapi import Depends, FastAPI, Header, HTTPException, Query, status

from .config import Settings, load_settings
from .github_client import GitHubClient
from .models import PublishRequest, WritePackage
from .security import (
    create_approval_token,
    find_high_confidence_secrets,
    normalize_and_validate_path,
    package_hash,
    verify_approval_token,
)

settings = load_settings()
github = GitHubClient(settings)

app = FastAPI(
    title="Career Development GitHub Wrapper API",
    version="1.0.0",
    description="Restricted GitHub wrapper for the Career Development Log Custom GPT.",
)


def require_api_key(authorization: str | None = Header(default=None)) -> None:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer API key")
    supplied = authorization.removeprefix("Bearer ").strip()
    if not secrets.compare_digest(supplied, settings.wrapper_api_key):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid bearer API key")


def validate_package(package: WritePackage) -> WritePackage:
    if len(package.files) > settings.max_files_per_package:
        raise HTTPException(status_code=400, detail=f"Package exceeds {settings.max_files_per_package} files")

    seen: set[str] = set()
    total_chars = len(package.commit_message)
    validated = []

    for item in package.files:
        normalized = normalize_and_validate_path(item.path, settings.allowed_prefixes)
        if normalized in seen:
            raise HTTPException(status_code=400, detail=f"Duplicate path in package: {normalized}")
        seen.add(normalized)

        findings = find_high_confidence_secrets(item.content)
        if findings:
            labels = ", ".join(sorted(set(findings)))
            raise HTTPException(status_code=400, detail=f"High-confidence secret pattern detected in {normalized}: {labels}")

        total_chars += len(normalized) + len(item.content) + len(item.operation)
        validated.append(item.model_copy(update={"path": normalized}))

    if total_chars > settings.max_package_chars:
        raise HTTPException(status_code=400, detail=f"Package exceeds {settings.max_package_chars} characters")

    return package.model_copy(update={"files": validated})


@app.get("/healthz", include_in_schema=False)
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/v1/repository/status", dependencies=[Depends(require_api_key)])
async def repository_status() -> dict[str, object]:
    repo = await github.get_repository()
    ref = await github.get_branch_ref()
    return {
        "owner": settings.github_owner,
        "repository": settings.github_repo,
        "branch": settings.github_branch,
        "visibility": repo.get("visibility", "private" if repo.get("private") else "public"),
        "head_sha": ref["object"]["sha"],
        "allowed_prefixes": list(settings.allowed_prefixes),
    }


@app.get("/v1/files", dependencies=[Depends(require_api_key)])
async def list_files(
    path: str = Query(default="docs/career-development/", min_length=1, max_length=500),
) -> dict[str, object]:
    normalized_prefix = path.strip().replace("\\", "/")
    if normalized_prefix.startswith("/"):
        raise HTTPException(status_code=400, detail="List path must be repository-relative")
    pure = PurePosixPath(normalized_prefix)
    if any(part in {"", ".", ".."} for part in pure.parts):
        raise HTTPException(status_code=400, detail="Path traversal is not allowed")
    normalized_prefix = str(pure)
    if not normalized_prefix.endswith("/"):
        normalized_prefix += "/"
    if not any(normalized_prefix.startswith(prefix) for prefix in settings.allowed_prefixes):
        raise HTTPException(status_code=400, detail="Requested list path is outside allowed prefixes")

    _, _, file_map = await github.get_repository_state()
    matches = [
        {"path": item_path, "sha": item.get("sha", ""), "size": item.get("size", 0)}
        for item_path, item in sorted(file_map.items())
        if item_path.startswith(normalized_prefix) and item_path.lower().endswith(".md")
    ]
    return {
        "repository": settings.repository_full_name,
        "branch": settings.github_branch,
        "path": normalized_prefix,
        "files": matches,
    }


@app.get("/v1/file", dependencies=[Depends(require_api_key)])
async def read_file(path: str = Query(min_length=4, max_length=500)) -> dict[str, str]:
    normalized = normalize_and_validate_path(path, settings.allowed_prefixes)
    result = await github.read_file(normalized)
    if len(result["content"]) > settings.max_package_chars:
        raise HTTPException(status_code=400, detail="File is too large to return through a GPT Action")
    return result


@app.post("/v1/write-packages/prepare", dependencies=[Depends(require_api_key)])
async def prepare_write_package(package: WritePackage) -> dict[str, object]:
    package = validate_package(package)
    base_commit_sha, _, file_map = await github.get_repository_state()

    prepared_files: list[dict[str, object]] = []
    for item in package.files:
        existing = file_map.get(item.path)
        if item.operation == "create" and existing is not None:
            raise HTTPException(status_code=409, detail=f"Create conflict: file already exists: {item.path}")
        if item.operation == "update" and existing is None:
            raise HTTPException(status_code=409, detail=f"Update conflict: file does not exist: {item.path}")
        prepared_files.append(
            {
                "path": item.path,
                "operation": item.operation,
                "current_sha": existing.get("sha") if existing else None,
            }
        )

    digest = package_hash(package)
    now = int(time.time())
    expires = now + settings.approval_ttl_seconds
    token_payload = {
        "v": 1,
        "repository": settings.repository_full_name,
        "branch": settings.github_branch,
        "base_commit_sha": base_commit_sha,
        "package_hash": digest,
        "iat": now,
        "exp": expires,
    }
    token = create_approval_token(token_payload, settings.approval_signing_secret)

    return {
        "repository": settings.repository_full_name,
        "branch": settings.github_branch,
        "base_commit_sha": base_commit_sha,
        "package_hash": digest,
        "expires_at": datetime.fromtimestamp(expires, tz=UTC).isoformat(),
        "approval_token": token,
        "files": prepared_files,
    }


@app.post("/v1/write-packages/publish", dependencies=[Depends(require_api_key)])
async def publish_write_package(request: PublishRequest) -> dict[str, object]:
    package = validate_package(request.package)
    token = verify_approval_token(request.approval_token, settings.approval_signing_secret)

    expected_repository = settings.repository_full_name
    if token.get("repository") != expected_repository or token.get("branch") != settings.github_branch:
        raise HTTPException(status_code=409, detail="Approval token targets a different repository or branch")

    digest = package_hash(package)
    if token.get("package_hash") != digest:
        raise HTTPException(status_code=409, detail="Package changed after preparation; prepare and approve it again")

    current_commit_sha, current_tree_sha, file_map = await github.get_repository_state()
    if token.get("base_commit_sha") != current_commit_sha:
        raise HTTPException(status_code=409, detail="Main branch changed after preparation; regenerate and approve the package again")

    for item in package.files:
        existing = file_map.get(item.path)
        if item.operation == "create" and existing is not None:
            raise HTTPException(status_code=409, detail=f"Create conflict: file now exists: {item.path}")
        if item.operation == "update" and existing is None:
            raise HTTPException(status_code=409, detail=f"Update conflict: file no longer exists: {item.path}")

    tree = await github.create_tree(
        current_tree_sha,
        [{"path": item.path, "content": item.content} for item in package.files],
    )
    commit = await github.create_commit(package.commit_message, tree["sha"], current_commit_sha)
    await github.update_branch_ref(commit["sha"])

    return {
        "repository": expected_repository,
        "branch": settings.github_branch,
        "commit_sha": commit["sha"],
        "commit_url": f"https://github.com/{expected_repository}/commit/{commit['sha']}",
        "files": [
            {"path": item.path, "operation": item.operation}
            for item in package.files
        ],
    }
