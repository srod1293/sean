from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class FileChange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    path: str = Field(min_length=4, max_length=500)
    operation: Literal["create", "update"]
    content: str = Field(min_length=1)


class WritePackage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    commit_message: str = Field(min_length=5, max_length=120)
    files: list[FileChange] = Field(min_length=1)


class PublishRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    approval_token: str = Field(min_length=20)
    package: WritePackage
