from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.exceptions import AuthenticationError, AuthorizationError
from app.core.security import decode_token
from app.db.session import get_db
from app.models.user import User
from app.repositories.user_repository import UserRepository

security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(security)],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    if credentials is None:
        raise AuthenticationError("No se ha enviado el token de acceso")

    payload = decode_token(credentials.credentials)
    user_id = payload.get("id")
    if user_id is None:
        raise AuthenticationError("Token sin identificador de usuario")

    user = UserRepository(db).get_by_id(int(user_id))
    if user is None:
        raise AuthenticationError("El usuario del token ya no existe")
    return user


def require_admin(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    if current_user.role != "admin":
        raise AuthorizationError("Se requiere rol admin para esta operación")
    return current_user
