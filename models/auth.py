"""Модели данных и ответов авторизации."""

from pydantic import BaseModel

class AuthRequest(BaseModel):
    username: str
    password: str

class AuthResponse(BaseModel):
    token: str

class AuthBadCredentialsResponse(BaseModel):
    reason: str = "Bad credentials"
