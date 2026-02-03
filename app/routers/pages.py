"""
Aquí están las rutas que muestran las páginas HTML.
Separado de la API para mantener todo organizado.
"""

from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.repository.producto_repository import ProductoRepository


# Dónde están nuestras plantillas HTML
templates = Jinja2Templates(directory="app/templates")

# Router para las páginas web
router = APIRouter(
    tags=["Páginas Web"],
    include_in_schema=False,  # No las mostramos en Swagger
)


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Página de inicio con las estadísticas."""
    return templates.TemplateResponse(
        "pages/index.html",
        {
            "request": request,
            "active_page": "home",
        }
    )


@router.get("/productos", response_class=HTMLResponse)
async def productos_lista(request: Request):
    """Página donde se ven todos los productos."""
    return templates.TemplateResponse(
        "pages/productos.html",
        {
            "request": request,
            "active_page": "productos",
        }
    )


# =============================================================================
# Formulario: Nuevo Producto
# =============================================================================

@router.get("/productos/nuevo", response_class=HTMLResponse)
async def producto_nuevo(request: Request):
    """Formulario para crear un nuevo producto."""
    return templates.TemplateResponse(
        "pages/producto_form.html",
        {
            "request": request,
            "active_page": "nuevo",
            "producto": None,
        }
    )


@router.get("/productos/{producto_id}", response_class=HTMLResponse)
async def producto_detalle(request: Request, producto_id: int):
    """Página que muestra los detalles de un producto."""
    try:
        producto = ProductoRepository.obtener_por_id(producto_id)
        
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        # Arreglar las fechas si vienen como texto
        from datetime import datetime
        if isinstance(producto.get("fecha_creacion"), str):
            producto["fecha_creacion"] = datetime.fromisoformat(producto["fecha_creacion"])
        if isinstance(producto.get("fecha_actualizacion"), str):
            producto["fecha_actualizacion"] = datetime.fromisoformat(producto["fecha_actualizacion"])
        
        return templates.TemplateResponse(
            "pages/producto_detalle.html",
            {
                "request": request,
                "active_page": "productos",
                "producto": producto,
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/productos/{producto_id}/editar", response_class=HTMLResponse)
async def producto_editar(request: Request, producto_id: int):
    """Formulario para editar un producto."""
    try:
        producto = ProductoRepository.obtener_por_id(producto_id)
        
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        return templates.TemplateResponse(
            "pages/producto_form.html",
            {
                "request": request,
                "active_page": "productos",
                "producto": producto,
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
