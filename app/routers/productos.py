"""
Aquí están todos los endpoints de la API para productos.
Cada uno está documentado para que se vea bonito en Swagger.
"""

from typing import Optional

from fastapi import APIRouter, HTTPException, Query, status
from mysql.connector import Error

from app.models.producto import (
    ProductoCreate,
    ProductoUpdate,
    ProductoResponse,
    ProductoListResponse,
    MensajeResponse,
    CategoriaEnum,
)
from app.repository.producto_repository import ProductoRepository


# Configuración del router
router = APIRouter(
    prefix="/productos",
    tags=["Productos"],
    responses={
        404: {"description": "Producto no encontrado"},
        500: {"description": "Error interno del servidor"},
    },
)


@router.post(
    "/",
    response_model=MensajeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo producto",
    description="""
    Crea un nuevo producto en el catálogo.
    
    **Campos obligatorios:**
    - `nombre`: Nombre del producto (2-200 caracteres)
    - `categoria`: Categoría válida (vinilo, cd, cassette, etc.)
    - `precio`: Precio mayor que 0
    
    **Campos opcionales:**
    - `descripcion`: Descripción detallada
    - `stock`: Cantidad en inventario (default: 0)
    - `artista`: Artista o banda
    - `genero`: Género musical
    - `año_lanzamiento`: Año (1900-2100)
    - `formato`: Formato del producto
    - `activo`: Estado del producto (default: true)
    """,
)
def crear_producto(producto: ProductoCreate) -> MensajeResponse:
    """
    Endpoint para crear un nuevo producto.
    
    Args:
        producto: Datos del producto a crear (validados por Pydantic).
        
    Returns:
        MensajeResponse: Confirmación con el ID del producto creado.
        
    Raises:
        HTTPException 500: Si hay un error en la base de datos.
    """
    try:
        # Convertir el modelo Pydantic a diccionario
        producto_data = producto.model_dump()
        
        # Convertir el enum de categoría a string
        if producto_data.get("categoria"):
            producto_data["categoria"] = producto_data["categoria"].value
        
        # Llamar al repositorio para insertar
        nuevo_id = ProductoRepository.crear(producto_data)
        
        return MensajeResponse(
            mensaje=f"Producto '{producto.nombre}' creado correctamente",
            id=nuevo_id
        )
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al crear el producto: {str(e)}"
        )


@router.get(
    "/",
    response_model=ProductoListResponse,
    summary="Listar todos los productos",
    description="""
    Obtiene una lista paginada de productos con filtros opcionales.
    
    **Parámetros de paginación:**
    - `pagina`: Número de página (desde 1)
    - `por_pagina`: Productos por página (máx. 100)
    
    **Filtros disponibles:**
    - `categoria`: Filtrar por categoría exacta
    - `genero`: Filtrar por género musical
    - `artista`: Búsqueda parcial por artista
    - `solo_activos`: Mostrar solo productos activos
    """,
)
def listar_productos(
    pagina: int = Query(default=1, ge=1, description="Número de página"),
    por_pagina: int = Query(default=20, ge=1, le=100, description="Productos por página"),
    solo_activos: bool = Query(default=True, description="Solo productos activos"),
    categoria: Optional[str] = Query(default=None, description="Filtrar por categoría"),
    genero: Optional[str] = Query(default=None, description="Filtrar por género musical"),
    artista: Optional[str] = Query(default=None, description="Buscar por artista"),
) -> ProductoListResponse:
    """
    Endpoint para listar productos con paginación y filtros.
    
    Returns:
        ProductoListResponse: Lista paginada de productos.
    """
    try:
        # Calcular offset para la paginación
        skip = (pagina - 1) * por_pagina
        
        # Obtener productos del repositorio
        productos = ProductoRepository.obtener_todos(
            skip=skip,
            limit=por_pagina,
            solo_activos=solo_activos,
            categoria=categoria,
            genero=genero,
            artista=artista,
        )
        
        # Obtener total para la paginación
        total = ProductoRepository.contar_todos(
            solo_activos=solo_activos,
            categoria=categoria,
            genero=genero,
        )
        
        return ProductoListResponse(
            total=total,
            pagina=pagina,
            por_pagina=por_pagina,
            productos=[ProductoResponse(**p) for p in productos],
        )
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener productos: {str(e)}"
        )


@router.get(
    "/buscar",
    response_model=list[ProductoResponse],
    summary="Buscar productos",
    description="""
    Busca productos por término en nombre, artista o descripción.
    
    Realiza una búsqueda parcial (LIKE) en múltiples campos.
    """,
)
def buscar_productos(
    q: str = Query(..., min_length=2, description="Término de búsqueda"),
    limite: int = Query(default=20, ge=1, le=50, description="Máximo de resultados"),
) -> list[ProductoResponse]:
    """
    Endpoint para buscar productos.
    
    Args:
        q: Término de búsqueda (mínimo 2 caracteres).
        limite: Número máximo de resultados.
        
    Returns:
        list[ProductoResponse]: Lista de productos encontrados.
    """
    try:
        productos = ProductoRepository.buscar(termino=q, limit=limite)
        return [ProductoResponse(**p) for p in productos]
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error en la búsqueda: {str(e)}"
        )


@router.get(
    "/categorias",
    response_model=list[str],
    summary="Listar categorías disponibles",
    description="Obtiene todas las categorías de productos activos.",
)
def listar_categorias() -> list[str]:
    """
    Endpoint para obtener las categorías únicas.
    
    Returns:
        list[str]: Lista de categorías.
    """
    try:
        return ProductoRepository.obtener_categorias()
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener categorías: {str(e)}"
        )


@router.get(
    "/generos",
    response_model=list[str],
    summary="Listar géneros musicales",
    description="Obtiene todos los géneros musicales de productos activos.",
)
def listar_generos() -> list[str]:
    """
    Endpoint para obtener los géneros únicos.
    
    Returns:
        list[str]: Lista de géneros musicales.
    """
    try:
        return ProductoRepository.obtener_generos()
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener géneros: {str(e)}"
        )


@router.get(
    "/{producto_id}",
    response_model=ProductoResponse,
    summary="Obtener un producto por ID",
    description="Obtiene los detalles completos de un producto específico.",
    responses={
        200: {"description": "Producto encontrado"},
        404: {"description": "Producto no encontrado"},
    },
)
def obtener_producto(producto_id: int) -> ProductoResponse:
    """
    Endpoint para obtener un producto por su ID.
    
    Args:
        producto_id: ID del producto a buscar.
        
    Returns:
        ProductoResponse: Datos del producto.
        
    Raises:
        HTTPException 404: Si el producto no existe.
    """
    try:
        producto = ProductoRepository.obtener_por_id(producto_id)
        
        if not producto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {producto_id} no encontrado"
            )
        
        return ProductoResponse(**producto)
    except HTTPException:
        raise
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener el producto: {str(e)}"
        )


@router.put(
    "/{producto_id}",
    response_model=MensajeResponse,
    summary="Actualizar un producto",
    description="""
    Actualiza los datos de un producto existente.
    
    Solo se actualizan los campos proporcionados (actualización parcial).
    Los campos no incluidos en la petición mantienen su valor actual.
    """,
    responses={
        200: {"description": "Producto actualizado"},
        404: {"description": "Producto no encontrado"},
    },
)
def actualizar_producto(producto_id: int, producto: ProductoUpdate) -> MensajeResponse:
    """
    Endpoint para actualizar un producto.
    
    Args:
        producto_id: ID del producto a actualizar.
        producto: Datos a actualizar (solo campos con valor).
        
    Returns:
        MensajeResponse: Confirmación de la actualización.
        
    Raises:
        HTTPException 404: Si el producto no existe.
    """
    try:
        # Verificar que el producto existe
        producto_existente = ProductoRepository.obtener_por_id(producto_id)
        if not producto_existente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {producto_id} no encontrado"
            )
        
        # Convertir a diccionario excluyendo valores None
        producto_data = producto.model_dump(exclude_none=True)
        
        # Convertir enum si existe
        if producto_data.get("categoria"):
            producto_data["categoria"] = producto_data["categoria"].value
        
        if not producto_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No se proporcionaron campos para actualizar"
            )
        
        # Actualizar en la base de datos
        actualizado = ProductoRepository.actualizar(producto_id, producto_data)
        
        if actualizado:
            return MensajeResponse(
                mensaje=f"Producto con ID {producto_id} actualizado correctamente",
                id=producto_id
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="No se pudo actualizar el producto"
            )
    except HTTPException:
        raise
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al actualizar el producto: {str(e)}"
        )


@router.patch(
    "/{producto_id}",
    response_model=MensajeResponse,
    summary="Actualizar parcialmente un producto",
    description="Alias de PUT para actualización parcial (PATCH semántico).",
)
def actualizar_producto_parcial(producto_id: int, producto: ProductoUpdate) -> MensajeResponse:
    """
    Endpoint PATCH como alias de PUT para actualización parcial.
    """
    return actualizar_producto(producto_id, producto)


@router.delete(
    "/{producto_id}",
    response_model=MensajeResponse,
    summary="Eliminar un producto",
    description="""
    Elimina un producto de la base de datos.
    
    **Opciones:**
    - `soft_delete=true`: Desactiva el producto (eliminación lógica)
    - `soft_delete=false`: Elimina permanentemente (eliminación física)
    
    Por defecto realiza eliminación lógica (soft delete).
    """,
    responses={
        200: {"description": "Producto eliminado"},
        404: {"description": "Producto no encontrado"},
    },
)
def eliminar_producto(
    producto_id: int,
    soft_delete: bool = Query(
        default=True,
        description="True para desactivar, False para eliminar permanentemente"
    ),
) -> MensajeResponse:
    """
    Endpoint para eliminar un producto.
    
    Args:
        producto_id: ID del producto a eliminar.
        soft_delete: Si True, solo desactiva; si False, elimina permanentemente.
        
    Returns:
        MensajeResponse: Confirmación de la eliminación.
        
    Raises:
        HTTPException 404: Si el producto no existe.
    """
    try:
        # Verificar que el producto existe
        producto_existente = ProductoRepository.obtener_por_id(producto_id)
        if not producto_existente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {producto_id} no encontrado"
            )
        
        if soft_delete:
            # Eliminación lógica (desactivar)
            eliminado = ProductoRepository.desactivar(producto_id)
            mensaje = f"Producto con ID {producto_id} desactivado correctamente"
        else:
            # Eliminación física
            eliminado = ProductoRepository.eliminar(producto_id)
            mensaje = f"Producto con ID {producto_id} eliminado permanentemente"
        
        if eliminado:
            return MensajeResponse(mensaje=mensaje, id=producto_id)
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="No se pudo eliminar el producto"
            )
    except HTTPException:
        raise
    except Error as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al eliminar el producto: {str(e)}"
        )
