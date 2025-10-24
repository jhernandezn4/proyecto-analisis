from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


class ProductoBase(BaseModel):
    """Schema base para Producto con campos comunes."""
    nombre: str = Field(..., min_length=1, max_length=255, description="Nombre del producto")
    codigo: str = Field(..., min_length=1, max_length=50, description="Código único del producto")
    descripcion: str = Field(..., min_length=1, max_length=500, description="Descripción del producto")
    precio: float = Field(..., gt=0, description="Precio del producto (debe ser mayor a 0)")
    cantidad_stock: int = Field(..., ge=0, description="Cantidad en stock (debe ser >= 0)")
    activo: bool = Field(default=True, description="Estado del producto (activo/inactivo)")

    @field_validator('nombre', 'codigo', 'descripcion')
    @classmethod
    def validar_no_vacio(cls, v):
        """Validar que los campos de texto no estén vacíos o solo contengan espacios."""
        if not v or not v.strip():
            raise ValueError('El campo no puede estar vacío')
        return v.strip()

    @field_validator('precio')
    @classmethod
    def validar_precio(cls, v):
        """Validar que el precio sea un número positivo y razonable."""
        if v <= 0:
            raise ValueError('El precio debe ser mayor a 0')
        if v > 999999.99:
            raise ValueError('El precio es demasiado alto (máximo: 999,999.99)')
        return round(v, 2)

    @field_validator('cantidad_stock')
    @classmethod
    def validar_stock(cls, v):
        """Validar que el stock sea un número entero no negativo."""
        if v < 0:
            raise ValueError('La cantidad en stock no puede ser negativa')
        if v > 999999:
            raise ValueError('La cantidad en stock es demasiado alta (máximo: 999,999)')
        return v


class ProductoCreate(ProductoBase):
    """Schema para crear un producto (incluye todos los campos obligatorios)."""
    pass


class ProductoUpdate(BaseModel):
    """Schema para actualizar un producto (todos los campos son opcionales)."""
    nombre: Optional[str] = Field(None, min_length=1, max_length=255, description="Nombre del producto")
    codigo: Optional[str] = Field(None, min_length=1, max_length=50, description="Código del producto")
    descripcion: Optional[str] = Field(None, min_length=1, max_length=500, description="Descripción del producto")
    precio: Optional[float] = Field(None, gt=0, description="Precio del producto")
    cantidad_stock: Optional[int] = Field(None, ge=0, description="Cantidad en stock")
    activo: Optional[bool] = Field(None, description="Estado del producto")

    @field_validator('nombre', 'codigo', 'descripcion')
    @classmethod
    def validar_no_vacio(cls, v):
        """Validar que los campos de texto no estén vacíos si se proporcionan."""
        if v is not None and (not v or not v.strip()):
            raise ValueError('El campo no puede estar vacío')
        return v.strip() if v else v

    @field_validator('precio')
    @classmethod
    def validar_precio(cls, v):
        """Validar el precio si se proporciona."""
        if v is not None:
            if v <= 0:
                raise ValueError('El precio debe ser mayor a 0')
            if v > 999999.99:
                raise ValueError('El precio es demasiado alto (máximo: 999,999.99)')
            return round(v, 2)
        return v

    @field_validator('cantidad_stock')
    @classmethod
    def validar_stock(cls, v):
        """Validar el stock si se proporciona."""
        if v is not None:
            if v < 0:
                raise ValueError('La cantidad en stock no puede ser negativa')
            if v > 999999:
                raise ValueError('La cantidad en stock es demasiado alta (máximo: 999,999)')
        return v


class ProductoResponse(ProductoBase):
    """Schema para la respuesta de un producto (incluye campos generados)."""
    id: int = Field(..., description="ID único del producto")
    fecha_creacion: datetime = Field(..., description="Fecha de creación del producto")

    class Config:
        from_attributes = True  # Permite la conversión desde modelos ORM


class ProductoListResponse(BaseModel):
    """Schema para respuesta de lista de productos."""
    total: int = Field(..., description="Número total de productos")
    productos: list[ProductoResponse] = Field(..., description="Lista de productos")

    class Config:
        from_attributes = True
