from __future__ import annotations

import base64
from typing import Any
from urllib.parse import quote

import httpx
from fastapi import HTTPException

from .config import Settings


class GitHubClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {settings.github_token}",
            "X-GitHub-Api-Version": settings.github_api_version,
            "User-Agent": "career-development-gpt-wrapper",
        }

    async def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        async with httpx.AsyncClient(timeout=35.0, headers=self.headers) as client:
            response = await client.request(method, f"{self.base_url}{path}", **kwargs)

        if response.status_code >= 400:
            try:
                message = response.json().get("message", response.text)
            except ValueError:
                message = response.text
            mapped = 404 if response.status_code == 404 else 409 if response.status_code in {409, 422} else 502
            raise HTTPException(status_code=mapped, detail=f"GitHub API error ({response.status_code}): {message}")

        if response.status_code == 204:
            return None
        return response.json()

    @property
    def repo_path(self) -> str:
        return f"/repos/{self.settings.github_owner}/{self.settings.github_repo}"

    async def get_repository(self) -> dict[str, Any]:
        return await self._request("GET", self.repo_path)

    async def get_branch_ref(self) -> dict[str, Any]:
        branch = quote(self.settings.github_branch, safe="")
        return await self._request("GET", f"{self.repo_path}/git/ref/heads/{branch}")

    async def get_commit(self, commit_sha: str) -> dict[str, Any]:
        return await self._request("GET", f"{self.repo_path}/git/commits/{commit_sha}")

    async def get_recursive_tree(self, tree_sha: str) -> dict[str, Any]:
        return await self._request("GET", f"{self.repo_path}/git/trees/{tree_sha}", params={"recursive": "1"})

    async def get_repository_state(self) -> tuple[str, str, dict[str, dict[str, Any]]]:
        ref = await self.get_branch_ref()
        commit_sha = ref["object"]["sha"]
        commit = await self.get_commit(commit_sha)
        tree_sha = commit["tree"]["sha"]
        tree = await self.get_recursive_tree(tree_sha)
        if tree.get("truncated"):
            raise HTTPException(status_code=502, detail="GitHub tree response was truncated")
        file_map = {
            item["path"]: item
            for item in tree.get("tree", [])
            if item.get("type") == "blob"
        }
        return commit_sha, tree_sha, file_map

    async def read_file(self, path: str) -> dict[str, Any]:
        encoded_path = quote(path, safe="/")
        data = await self._request(
            "GET",
            f"{self.repo_path}/contents/{encoded_path}",
            params={"ref": self.settings.github_branch},
        )
        if data.get("type") != "file":
            raise HTTPException(status_code=400, detail="Requested path is not a file")
        if data.get("encoding") != "base64":
            raise HTTPException(status_code=502, detail="GitHub returned an unsupported file encoding")
        try:
            content = base64.b64decode(data["content"]).decode("utf-8")
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=502, detail="File could not be decoded as UTF-8 Markdown") from exc
        return {"path": path, "sha": data["sha"], "content": content}

    async def create_tree(self, base_tree_sha: str, files: list[dict[str, str]]) -> dict[str, Any]:
        entries = [
            {
                "path": item["path"],
                "mode": "100644",
                "type": "blob",
                "content": item["content"],
            }
            for item in files
        ]
        return await self._request(
            "POST",
            f"{self.repo_path}/git/trees",
            json={"base_tree": base_tree_sha, "tree": entries},
        )

    async def create_commit(self, message: str, tree_sha: str, parent_sha: str) -> dict[str, Any]:
        return await self._request(
            "POST",
            f"{self.repo_path}/git/commits",
            json={"message": message, "tree": tree_sha, "parents": [parent_sha]},
        )

    async def update_branch_ref(self, commit_sha: str) -> dict[str, Any]:
        branch = quote(self.settings.github_branch, safe="")
        return await self._request(
            "PATCH",
            f"{self.repo_path}/git/refs/heads/{branch}",
            json={"sha": commit_sha, "force": False},
        )
