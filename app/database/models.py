from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.sql import func
from app.database.db import Base


class Producto(Base):
    """
    Modelo de la entidad Producto para el sistema de gestión de inventario.
    
    Campos:
    - id: Identificador único autoincremental
    - nombre: Nombre del producto (obligatorio, único)
    - codigo: Código del producto (obligatorio, único)
    - descripcion: Descripción detallada del producto (obligatorio)
    - precio: Precio del producto (obligatorio, debe ser mayor a 0)
    - cantidad_stock: Cantidad disponible en inventario (obligatorio, debe ser >= 0)
    - activo: Estado del producto (por defecto True)
    - fecha_creacion: Timestamp automático de creación
    """
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(255), nullable=False, unique=True, index=True)
    codigo = Column(String(50), nullable=False, unique=True, index=True)
    descripcion = Column(String(500), nullable=False)
    precio = Column(Float, nullable=False)
    cantidad_stock = Column(Integer, nullable=False, default=0)
    activo = Column(Boolean, default=True, nullable=False)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    def __repr__(self):
        return f"<Producto(id={self.id}, nombre='{self.nombre}', codigo='{self.codigo}', activo={self.activo})>"
