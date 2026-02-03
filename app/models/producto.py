"""
Aquí definimos cómo deben ser los datos de los productos.
Pydantic se encarga de validar que todo esté bien antes de guardar en la BD.
"""

from datetime import datetime
from decimal import Decimal
from typing import Optional
from enum import Enum

from pydantic import BaseModel, Field, field_validator, ConfigDict


class CategoriaEnum(str, Enum):
    """Las categorías que manejamos en la tienda."""
    VINILO = "vinilo"
    CD = "cd"
    CASSETTE = "cassette"
    MERCHANDISING = "merchandising"
    POSTER = "poster"
    LIBRO = "libro"
    OTRO = "otro"


class GeneroMusicalEnum(str, Enum):
    """Todos los géneros musicales que tenemos."""
    ROCK = "Rock"
    PUNK_ROCK = "Punk Rock"
    POST_PUNK = "Post-Punk"
    GRUNGE = "Grunge"
    METAL = "Metal"
    NU_METAL = "Nu Metal"
    ROCK_ALTERNATIVO = "Rock Alternativo"
    INDIE_ROCK = "Indie Rock"
    ROCK_PROGRESIVO = "Rock Progresivo"
    ELECTRONICA = "Electrónica"
    HIP_HOP = "Hip-Hop"
    JAZZ = "Jazz"
    BLUES = "Blues"
    FOLK = "Folk"
    CLASICA = "Clásica"
    OTRO = "Otro"


class ProductoCreate(BaseModel):
    """Lo que necesitas enviar para crear un producto nuevo."""
    
    nombre: str = Field(
        ...,  # ... significa obligatorio
        min_length=2,
        max_length=200,
        description="Nombre del producto",
        json_schema_extra={"example": "Nevermind"}
    )
    
    descripcion: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Descripción detallada del producto",
        json_schema_extra={"example": "Segundo álbum de estudio de Nirvana"}
    )
    
    categoria: CategoriaEnum = Field(
        ...,
        description="Categoría del producto",
        json_schema_extra={"example": "vinilo"}
    )
    
    precio: Decimal = Field(
        ...,
        gt=0,  # Mayor que 0
        le=99999.99,  # Menor o igual que 99999.99
        decimal_places=2,
        description="Precio del producto en euros",
        json_schema_extra={"example": 34.99}
    )
    
    stock: int = Field(
        default=0,
        ge=0,  # Mayor o igual que 0
        le=999999,
        description="Cantidad disponible en inventario",
        json_schema_extra={"example": 15}
    )
    
    artista: Optional[str] = Field(
        default=None,
        max_length=150,
        description="Artista o banda",
        json_schema_extra={"example": "Nirvana"}
    )
    
    genero: Optional[str] = Field(
        default=None,
        max_length=100,
        description="Género musical",
        json_schema_extra={"example": "Grunge"}
    )
    
    anio_lanzamiento: Optional[int] = Field(
        default=None,
        ge=1900,
        le=2100,
        description="Año de lanzamiento original",
        json_schema_extra={"example": 1991}
    )
    
    formato: Optional[str] = Field(
        default=None,
        max_length=50,
        description="Formato del producto (LP, EP, Single, etc.)",
        json_schema_extra={"example": "LP"}
    )
    
    activo: bool = Field(
        default=True,
        description="Indica si el producto está activo/visible"
    )
    
    # Validador personalizado para el nombre
    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: str) -> str:
        """Valida que el nombre no sea solo espacios en blanco."""
        if not v.strip():
            raise ValueError("El nombre no puede estar vacío o contener solo espacios")
        return v.strip()
    
    # Validador para el precio
    @field_validator("precio", mode="before")
    @classmethod
    def validar_precio(cls, v):
        """Convierte y valida el precio."""
        if isinstance(v, str):
            v = Decimal(v)
        if v <= 0:
            raise ValueError("El precio debe ser mayor que 0")
        return v

    model_config = ConfigDict(
        str_strip_whitespace=True,  # Elimina espacios al inicio/final
        populate_by_name=True,  # Permite usar alias
    )


class ProductoUpdate(BaseModel):
    """
    Esquema para actualizar un producto.
    Todos los campos son opcionales (actualización parcial).
    """
    
    nombre: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=200,
        description="Nombre del producto"
    )
    
    descripcion: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Descripción detallada del producto"
    )
    
    categoria: Optional[CategoriaEnum] = Field(
        default=None,
        description="Categoría del producto"
    )
    
    precio: Optional[Decimal] = Field(
        default=None,
        gt=0,
        le=99999.99,
        decimal_places=2,
        description="Precio del producto en euros"
    )
    
    stock: Optional[int] = Field(
        default=None,
        ge=0,
        le=999999,
        description="Cantidad disponible en inventario"
    )
    
    artista: Optional[str] = Field(
        default=None,
        max_length=150,
        description="Artista o banda"
    )
    
    genero: Optional[str] = Field(
        default=None,
        max_length=100,
        description="Género musical"
    )
    
    anio_lanzamiento: Optional[int] = Field(
        default=None,
        ge=1900,
        le=2100,
        description="Año de lanzamiento original"
    )
    
    formato: Optional[str] = Field(
        default=None,
        max_length=50,
        description="Formato del producto"
    )
    
    activo: Optional[bool] = Field(
        default=None,
        description="Indica si el producto está activo/visible"
    )
    
    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        """Valida que el nombre no sea solo espacios en blanco."""
        if v is not None and not v.strip():
            raise ValueError("El nombre no puede estar vacío o contener solo espacios")
        return v.strip() if v else v

    model_config = ConfigDict(
        str_strip_whitespace=True,
        populate_by_name=True,
    )


class ProductoResponse(BaseModel):
    """Cómo se ve un producto cuando lo devolvemos."""
    
    id: int = Field(description="ID único del producto")
    nombre: str = Field(description="Nombre del producto")
    descripcion: Optional[str] = Field(description="Descripción del producto")
    categoria: str = Field(description="Categoría del producto")
    precio: Decimal = Field(description="Precio en euros")
    stock: int = Field(description="Cantidad en inventario")
    artista: Optional[str] = Field(description="Artista o banda")
    genero: Optional[str] = Field(description="Género musical")
    anio_lanzamiento: Optional[int] = Field(description="Año de lanzamiento")
    formato: Optional[str] = Field(description="Formato del producto")
    activo: bool = Field(description="Estado del producto")
    fecha_creacion: datetime = Field(description="Fecha de creación")
    fecha_actualizacion: datetime = Field(description="Última actualización")

    model_config = ConfigDict(
        from_attributes=True,  # Permite crear desde objetos ORM/dict
        json_encoders={
            datetime: lambda v: v.isoformat(),
            Decimal: lambda v: float(v),
        }
    )


class ProductoListResponse(BaseModel):
    """
    Esquema de respuesta para listados con paginación.
    """
    
    total: int = Field(description="Total de registros")
    pagina: int = Field(description="Página actual")
    por_pagina: int = Field(description="Registros por página")
    productos: list[ProductoResponse] = Field(description="Lista de productos")

    model_config = ConfigDict(from_attributes=True)


class MensajeResponse(BaseModel):
    """Para devolver mensajes simples como 'Producto creado'."""
    
    mensaje: str = Field(description="Mensaje informativo")
    id: Optional[int] = Field(default=None, description="ID del recurso afectado")


class ErrorResponse(BaseModel):
    """Para cuando algo sale mal."""
    
    detalle: str = Field(description="Descripción del error")
    codigo: Optional[str] = Field(default=None, description="Código de error")
