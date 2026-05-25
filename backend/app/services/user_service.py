from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: Session):
        self.users = UserRepository(db)

    def list_users(self) -> list[User]:
        return self.users.list_all()

    def get_user(self, user_id: int) -> User:
        user = self.users.get_by_id(user_id)
        if user is None:
            raise NotFoundError("Usuario no encontrado")
        return user

    def create_user(self, payload: UserCreate) -> User:
        if self.users.get_by_username(payload.username) is not None:
            raise ConflictError("Ya existe un usuario con ese username")

        user = User(
            username=payload.username,
            password_hash=hash_password(payload.password),
            role=payload.role,
        )
        return self.users.create(user)

    def update_user(self, user_id: int, payload: UserUpdate) -> User:
        user = self.get_user(user_id)
        changes = payload.model_dump(exclude_unset=True)

        if "username" in changes and changes["username"] != user.username:
            if self.users.get_by_username(changes["username"]) is not None:
                raise ConflictError("Ya existe un usuario con ese username")
            user.username = changes["username"]

        if "password" in changes:
            user.password_hash = hash_password(changes["password"])

        if "role" in changes:
            user.role = changes["role"]

        return self.users.update(user)

    def delete_user(self, user_id: int) -> None:
        user = self.get_user(user_id)
        self.users.delete(user)
