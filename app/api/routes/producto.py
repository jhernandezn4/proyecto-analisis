from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.db import get_db
from app.database import crud
from app.schemas import ProductoCreate, ProductoUpdate, ProductoResponse, ProductoListResponse

# Crear el router para productos
router = APIRouter(
    prefix="/productos",
    tags=["Productos"],
    responses={404: {"description": "No encontrado"}},
)


@router.post(
    "/",
    response_model=ProductoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo producto",
    description="""
    Crea un nuevo producto en el sistema de inventario.
    
    **Reglas de negocio:**
    - Todos los campos obligatorios deben estar presentes
    - El nombre debe ser único
    - El código debe ser único
    - El precio debe ser mayor a 0
    - La cantidad en stock debe ser mayor o igual a 0
    - El producto se crea activo por defecto
    """
)
def crear_producto(
    producto: ProductoCreate,
    db: Session = Depends(get_db)
):
    """
    Crear un nuevo producto con los siguientes campos:
    - **nombre**: Nombre del producto (obligatorio, único)
    - **codigo**: Código del producto (obligatorio, único)
    - **descripcion**: Descripción del producto (obligatorio)
    - **precio**: Precio del producto (obligatorio, > 0)
    - **cantidad_stock**: Cantidad en stock (obligatorio, >= 0)
    - **activo**: Estado del producto (por defecto: true)
    """
    return crud.crear_producto(db=db, producto=producto)


@router.get(
    "/",
    response_model=List[ProductoResponse],
    summary="Obtener todos los productos",
    description="""
    Obtiene una lista de todos los productos en el sistema.
    
    **Parámetros opcionales:**
    - **skip**: Número de registros a omitir (paginación)
    - **limit**: Número máximo de registros a retornar
    - **activo**: Filtrar por estado (true/false)
    """
)
def obtener_productos(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=500, description="Número máximo de registros"),
    activo: Optional[bool] = Query(None, description="Filtrar por estado activo/inactivo"),
    db: Session = Depends(get_db)
):
    """
    Retorna una lista de productos con opciones de paginación y filtrado.
    """
    productos = crud.obtener_productos(db=db, skip=skip, limit=limit, activo=activo)
    return productos


@router.get(
    "/{producto_id}",
    response_model=ProductoResponse,
    summary="Obtener un producto por ID",
    description="Obtiene la información detallada de un producto específico por su ID."
)
def obtener_producto(
    producto_id: int,
    db: Session = Depends(get_db)
):
    """
    Retorna la información de un producto específico.
    
    - **producto_id**: ID del producto a buscar
    """
    return crud.obtener_producto(db=db, producto_id=producto_id)


@router.put(
    "/{producto_id}",
    response_model=ProductoResponse,
    summary="Actualizar un producto",
    description="""
    Actualiza la información de un producto existente.
    
    **Reglas de negocio:**
    - El producto debe existir
    - Si se actualiza el precio, debe ser mayor a 0
    - Si se actualiza la cantidad en stock, debe ser mayor o igual a 0
    - El nombre y código deben ser únicos si se actualizan
    """
)
def actualizar_producto(
    producto_id: int,
    producto: ProductoUpdate,
    db: Session = Depends(get_db)
):
    """
    Actualiza uno o más campos de un producto existente.
    Todos los campos son opcionales.
    
    - **producto_id**: ID del producto a actualizar
    - **producto**: Objeto con los campos a actualizar
    """
    return crud.actualizar_producto(db=db, producto_id=producto_id, producto_update=producto)


@router.delete(
    "/{producto_id}",
    response_model=ProductoResponse,
    summary="Eliminar un producto",
    description="Elimina un producto del sistema de inventario."
)
def eliminar_producto(
    producto_id: int,
    db: Session = Depends(get_db)
):
    """
    Elimina un producto de la base de datos.
    
    - **producto_id**: ID del producto a eliminar
    """
    return crud.eliminar_producto(db=db, producto_id=producto_id)


# Endpoint adicional: Estadísticas
@router.get(
    "/stats/resumen",
    summary="Obtener estadísticas del inventario",
    description="Obtiene estadísticas generales del inventario."
)
def obtener_estadisticas(db: Session = Depends(get_db)):
    """
    Retorna estadísticas del inventario:
    - Total de productos
    - Productos activos
    - Productos inactivos
    - Valor total del inventario
    """
    from app.database.models import Producto
    from sqlalchemy import func
    
    total_productos = db.query(func.count(Producto.id)).scalar()
    productos_activos = db.query(func.count(Producto.id)).filter(Producto.activo == True).scalar()
    productos_inactivos = db.query(func.count(Producto.id)).filter(Producto.activo == False).scalar()
    
    # Valor total del inventario
    valor_total = db.query(
        func.sum(Producto.precio * Producto.cantidad_stock)
    ).scalar() or 0
    
    return {
        "total_productos": total_productos,
        "productos_activos": productos_activos,
        "productos_inactivos": productos_inactivos,
        "valor_total_inventario": round(valor_total, 2)
    }
