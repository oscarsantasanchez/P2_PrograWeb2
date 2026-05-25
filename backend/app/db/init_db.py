from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.product import Product
from app.models.user import User
from app.repositories.product_repository import ProductRepository
from app.repositories.user_repository import UserRepository


def seed_database(db: Session) -> None:
    users = UserRepository(db)
    products = ProductRepository(db)

    if users.get_by_username("admin") is None:
        users.create(
            User(
                username="admin",
                password_hash=hash_password("admin123"),
                role="admin",
            )
        )

    if users.get_by_username("usuario") is None:
        users.create(
            User(
                username="usuario",
                password_hash=hash_password("usuario123"),
                role="user",
            )
        )

    if not products.list_all():
        products.create(Product(nombre="Teclado mecánico", precio=89.99, activo=True))
        products.create(Product(nombre="Ratón inalámbrico", precio=29.95, activo=True))
        products.create(Product(nombre="Monitor 27 pulgadas", precio=219.0, activo=False))
