from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=80)
    role: Literal["user", "admin"] = "user"


class UserCreate(UserBase):
    password: str = Field(min_length=6, max_length=128)


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=80)
    password: str | None = Field(default=None, min_length=6, max_length=128)
    role: Literal["user", "admin"] | None = None


class UserRead(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
