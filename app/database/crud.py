from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database.models import Producto
from app.schemas import ProductoCreate, ProductoUpdate
from fastapi import HTTPException, status
from typing import List, Optional


def crear_producto(db: Session, producto: ProductoCreate) -> Producto:
    """
    Crear un nuevo producto en la base de datos.
    
    Reglas de negocio:
    1. Todos los campos obligatorios deben estar presentes
    2. El nombre y código deben ser únicos
    3. El precio debe ser mayor a 0
    4. La cantidad en stock debe ser mayor o igual a 0
    """
    # Validar que el precio sea mayor a 0
    if producto.precio <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El precio debe ser mayor a 0"
        )
    
    # Validar que la cantidad en stock sea mayor o igual a 0
    if producto.cantidad_stock < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La cantidad en stock no puede ser negativa"
        )
    
    # Crear el producto
    db_producto = Producto(**producto.model_dump())
    
    try:
        db.add(db_producto)
        db.commit()
        db.refresh(db_producto)
        return db_producto
    except IntegrityError as e:
        db.rollback()
        if "nombre" in str(e.orig):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un producto con el nombre '{producto.nombre}'"
            )
        elif "codigo" in str(e.orig):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un producto con el código '{producto.codigo}'"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Error al crear el producto. Verifica que los datos sean únicos."
            )


def obtener_producto(db: Session, producto_id: int) -> Optional[Producto]:
    """Obtener un producto por su ID."""
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {producto_id} no encontrado"
        )
    return producto


def obtener_productos(db: Session, skip: int = 0, limit: int = 100, activo: Optional[bool] = None) -> List[Producto]:
    """
    Obtener todos los productos con opción de filtrado por estado.
    
    Parámetros:
    - skip: Número de registros a saltar (paginación)
    - limit: Número máximo de registros a devolver
    - activo: Filtrar por estado activo/inactivo (opcional)
    """
    query = db.query(Producto)
    
    if activo is not None:
        query = query.filter(Producto.activo == activo)
    
    return query.offset(skip).limit(limit).all()


def actualizar_producto(db: Session, producto_id: int, producto_update: ProductoUpdate) -> Producto:
    """
    Actualizar un producto existente.
    
    Reglas de negocio:
    1. El producto debe existir
    2. Si se actualiza el precio, debe ser mayor a 0
    3. Si se actualiza la cantidad en stock, debe ser mayor o igual a 0
    4. El nombre y código deben ser únicos si se actualizan
    """
    db_producto = obtener_producto(db, producto_id)
    
    # Obtener los datos a actualizar (excluir None)
    update_data = producto_update.model_dump(exclude_unset=True)
    
    # Validaciones
    if "precio" in update_data and update_data["precio"] is not None:
        if update_data["precio"] <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio debe ser mayor a 0"
            )
    
    if "cantidad_stock" in update_data and update_data["cantidad_stock"] is not None:
        if update_data["cantidad_stock"] < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="La cantidad en stock no puede ser negativa"
            )
    
    # Actualizar los campos
    for field, value in update_data.items():
        setattr(db_producto, field, value)
    
    try:
        db.commit()
        db.refresh(db_producto)
        return db_producto
    except IntegrityError as e:
        db.rollback()
        if "nombre" in str(e.orig):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un producto con el nombre '{update_data.get('nombre')}'"
            )
        elif "codigo" in str(e.orig):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un producto con el código '{update_data.get('codigo')}'"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Error al actualizar el producto"
            )


def eliminar_producto(db: Session, producto_id: int) -> Producto:
    """
    Eliminar un producto de la base de datos.
    
    Regla de negocio:
    - El producto debe existir
    """
    db_producto = obtener_producto(db, producto_id)
    
    db.delete(db_producto)
    db.commit()
    
    return db_producto
