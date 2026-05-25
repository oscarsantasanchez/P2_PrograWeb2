from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    precio: float = Field(ge=0)
    activo: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductRead(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
