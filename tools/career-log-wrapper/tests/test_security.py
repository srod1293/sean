import time

import pytest
from fastapi import HTTPException

from app.models import FileChange, WritePackage
from app.security import (
    create_approval_token,
    find_high_confidence_secrets,
    normalize_and_validate_path,
    package_hash,
    verify_approval_token,
)

PREFIXES = ("docs/career-development/", "templates/career-development/")


def test_allowed_markdown_path() -> None:
    path = normalize_and_validate_path(
        "docs/career-development/training/2026/2026-07-13-example.md",
        PREFIXES,
    )
    assert path.endswith("example.md")


@pytest.mark.parametrize(
    "path",
    [
        "../README.md",
        ".github/workflows/test.md",
        "docs/ai-platforms/test.md",
        "docs/career-development/test.txt",
        "/docs/career-development/test.md",
    ],
)
def test_blocked_paths(path: str) -> None:
    with pytest.raises(HTTPException):
        normalize_and_validate_path(path, PREFIXES)


def test_package_hash_is_order_independent() -> None:
    first = WritePackage(
        commit_message="docs(career): test package",
        files=[
            FileChange(path="docs/career-development/b.md", operation="create", content="B"),
            FileChange(path="docs/career-development/a.md", operation="create", content="A"),
        ],
    )
    second = WritePackage(
        commit_message="docs(career): test package",
        files=list(reversed(first.files)),
    )
    assert package_hash(first) == package_hash(second)


def test_approval_token_round_trip() -> None:
    payload = {"package_hash": "abc", "exp": int(time.time()) + 60}
    token = create_approval_token(payload, "secret")
    assert verify_approval_token(token, "secret")["package_hash"] == "abc"


def test_secret_detection() -> None:
    assert "github_token" in find_high_confidence_secrets("token=ghp_abcdefghijklmnopqrstuvwxyz1234567890")
    assert "private_key" in find_high_confidence_secrets("-----BEGIN PRIVATE KEY-----")
