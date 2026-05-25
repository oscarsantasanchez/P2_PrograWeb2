from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    def __init__(self, db: Session):
        self.products = ProductRepository(db)

    def list_products(self) -> list[Product]:
        return self.products.list_all()

    def create_product(self, payload: ProductCreate) -> Product:
        product = Product(**payload.model_dump())
        return self.products.create(product)

    def update_product(self, product_id: int, payload: ProductUpdate) -> Product:
        product = self.products.get_by_id(product_id)
        if product is None:
            raise NotFoundError("Producto no encontrado")

        product.nombre = payload.nombre
        product.precio = payload.precio
        product.activo = payload.activo
        return self.products.update(product)

    def delete_product(self, product_id: int) -> None:
        product = self.products.get_by_id(product_id)
        if product is None:
            raise NotFoundError("Producto no encontrado")
        self.products.delete(product)
