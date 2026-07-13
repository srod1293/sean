from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _required(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


@dataclass(frozen=True)
class Settings:
    github_token: str
    wrapper_api_key: str
    approval_signing_secret: str
    github_owner: str
    github_repo: str
    github_branch: str
    github_api_version: str
    allowed_prefixes: tuple[str, ...]
    approval_ttl_seconds: int
    max_package_chars: int
    max_files_per_package: int

    @property
    def repository_full_name(self) -> str:
        return f"{self.github_owner}/{self.github_repo}"


def load_settings() -> Settings:
    prefixes = tuple(
        prefix.strip().replace("\\", "/")
        for prefix in os.getenv(
            "ALLOWED_PREFIXES",
            "docs/career-development/,templates/career-development/",
        ).split(",")
        if prefix.strip()
    )
    if not prefixes:
        raise RuntimeError("ALLOWED_PREFIXES must contain at least one path prefix")

    normalized = tuple(prefix if prefix.endswith("/") else f"{prefix}/" for prefix in prefixes)

    return Settings(
        github_token=_required("GITHUB_TOKEN"),
        wrapper_api_key=_required("WRAPPER_API_KEY"),
        approval_signing_secret=_required("APPROVAL_SIGNING_SECRET"),
        github_owner=os.getenv("GITHUB_OWNER", "seanrpar").strip(),
        github_repo=os.getenv("GITHUB_REPO", "SEAN-1").strip(),
        github_branch=os.getenv("GITHUB_BRANCH", "main").strip(),
        github_api_version=os.getenv("GITHUB_API_VERSION", "2026-03-10").strip(),
        allowed_prefixes=normalized,
        approval_ttl_seconds=int(os.getenv("APPROVAL_TTL_SECONDS", "900")),
        max_package_chars=int(os.getenv("MAX_PACKAGE_CHARS", "80000")),
        max_files_per_package=int(os.getenv("MAX_FILES_PER_PACKAGE", "6")),
    )
