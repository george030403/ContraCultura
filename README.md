# ContraCultura 🎸

Sistema CRUD web completo para gestión de productos musicales. Desarrollado con FastAPI, MySQL y SQL directo (sin ORM).

## 🚀 Características

- **CRUD Completo**: Crear, leer, actualizar y eliminar productos
- **SQL Directo**: Sin ORM, usando sentencias SQL nativas
- **Validaciones Pydantic**: Validación robusta de datos
- **Interfaz Web**: Páginas HTML modernas y responsivas
- **API REST**: Endpoints JSON documentados con Swagger
- **Base de datos MySQL**: Con datos de ejemplo incluidos

## 🛠️ Tecnologías

- **Backend**: FastAPI, Python 3.13
- **Base de datos**: MySQL (vía XAMPP)
- **Frontend**: HTML5, CSS3, JavaScript
- **Validaciones**: Pydantic
- **Servidor**: Uvicorn

## ⚡ Instalación y Ejecución

1. **Clonar el repositorio**:
```bash
git clone https://github.com/TU_USUARIO/contracultura.git
cd contracultura
```

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Configurar base de datos**:
```bash
# Crear base de datos en MySQL
mysql -u root < docs/init-db-crud.sql
```

4. **Configurar variables de entorno** (crear archivo `.env`):
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_password
DB_NAME=contracultura
```

5. **Ejecutar la aplicación**:
```bash
uvicorn app.main:app --reload --port 8000
```

6. **Abrir en navegador**: http://127.0.0.1:8000

## 📚 Documentación API

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 🎵 Estructura del Proyecto

```
ContraCultura/
├── app/
│   ├── main.py                    # Aplicación FastAPI
│   ├── database.py                # Conexión MySQL
│   ├── models/
│   │   └── producto.py            # Modelos Pydantic
│   ├── repository/
│   │   └── producto_repository.py # SQL directo
│   ├── routers/
│   │   ├── productos.py           # API endpoints
│   │   └── pages.py               # Rutas HTML
│   ├── templates/                 # Plantillas HTML
│   └── static/                    # CSS, JS, imágenes
├── docs/
│   └── init-db-crud.sql           # Script BD
└── requirements.txt               # Dependencias
```

## 🎯 Uso

### Páginas Web
- **Inicio**: Dashboard con estadísticas
- **Productos**: Catálogo con filtros y búsqueda
- **Crear/Editar**: Formularios de gestión

### API Endpoints
- `GET /productos/` - Listar productos
- `POST /productos/` - Crear producto
- `GET /productos/{id}` - Obtener producto
- `PUT /productos/{id}` - Actualizar producto
- `DELETE /productos/{id}` - Eliminar producto

## 📦 Categorías Soportadas

- 🎵 Vinilos
- 💿 CDs
- 📼 Cassettes
- 👕 Merchandising
- 🖼️ Posters

## 🤝 Contribuir

1. Fork el proyecto
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Añadir nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## 📄 Licencia

MIT License - ver archivo [LICENSE](LICENSE) para detalles.

---

Desarrollado para el taller de **Acceso a Datos** - Febrero 2026 🎸 - API CRUD de Productos 🎸

**Taller de Acceso a Datos** - CRUD con SQL Directo (sin ORM)

Este proyecto implementa una API REST completa para gestionar un catálogo de productos (discos, vinilos, merchandising) usando **FastAPI** y **MySQL** con sentencias SQL nativas.

---

## 📋 Características

- ✅ **CRUD Completo**: Crear, Leer, Actualizar y Eliminar productos
- ✅ **SQL Directo**: Sin ORM, usando `mysql-connector-python` (equivalente a JDBC en Java)
- ✅ **Validaciones con Pydantic**: Tipos, campos obligatorios, rangos y restricciones
- ✅ **Documentación Swagger/OpenAPI**: Endpoints documentados automáticamente
- ✅ **Separación de responsabilidades**: Repository pattern para acceso a datos
- ✅ **Paginación y filtros**: Listados eficientes
- ✅ **Soft Delete**: Eliminación lógica o física

---

## 🏗️ Estructura del Proyecto

```
ContraCultura/
├── app/
│   ├── main.py                 # Punto de entrada FastAPI
│   ├── database.py             # Conexión a MySQL (DB-API 2.0)
│   ├── models/
│   │   └── producto.py         # Modelos Pydantic (validaciones)
│   ├── repository/
│   │   └── producto_repository.py  # SQL directo (SELECT, INSERT, UPDATE, DELETE)
│   ├── routers/
│   │   └── productos.py        # Endpoints CRUD
│   ├── static/                 # Archivos estáticos
│   └── templates/              # Plantillas HTML
├── docs/
│   └── init-db-crud.sql        # Script SQL para crear la tabla
├── .env.example                # Ejemplo de configuración
├── requirements.txt            # Dependencias
└── README.md
```

---

## ⚡ Instalación y Ejecución

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd ContraCultura
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos

```bash
# Copiar archivo de configuración
copy .env.example .env

# Editar .env con tus credenciales de MySQL
```

Contenido del `.env`:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_password
DB_NAME=contracultura
```

### 5. Crear la base de datos y tabla

Ejecuta el script SQL en MySQL:

```bash
mysql -u root -p < docs/init-db-crud.sql
```

O desde MySQL Workbench/CLI:
```sql
source docs/init-db-crud.sql;
```

### 6. Iniciar el servidor

```bash
uvicorn app.main:app --reload
```

---

## 🌐 Acceso a la API

| URL | Descripción |
|-----|-------------|
| http://127.0.0.1:8000 | API Base |
| http://127.0.0.1:8000/docs | **Swagger UI** (documentación interactiva) |
| http://127.0.0.1:8000/redoc | ReDoc (documentación alternativa) |

---

## 📚 Endpoints de la API

### Productos (CRUD)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/productos/` | Crear un nuevo producto |
| `GET` | `/productos/` | Listar todos los productos (paginado) |
| `GET` | `/productos/{id}` | Obtener un producto por ID |
| `GET` | `/productos/buscar?q=texto` | Buscar productos |
| `GET` | `/productos/categorias` | Listar categorías |
| `GET` | `/productos/generos` | Listar géneros musicales |
| `PUT` | `/productos/{id}` | Actualizar un producto |
| `PATCH` | `/productos/{id}` | Actualizar parcialmente |
| `DELETE` | `/productos/{id}` | Eliminar un producto |

### Sistema

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/` | Mensaje de bienvenida |
| `GET` | `/ping` | Health check simple |
| `GET` | `/health` | Estado del sistema y BD |

---

## 🧪 Ejemplos de Uso

### Crear producto (POST)

```json
POST /productos/
{
  "nombre": "Master of Puppets",
  "descripcion": "Tercer álbum de Metallica",
  "categoria": "vinilo",
  "precio": 39.99,
  "stock": 10,
  "artista": "Metallica",
  "genero": "Metal",
  "año_lanzamiento": 1986,
  "formato": "LP"
}
```

### Listar con filtros (GET)

```
GET /productos/?categoria=vinilo&genero=Grunge&pagina=1&por_pagina=10
```

### Actualizar producto (PUT)

```json
PUT /productos/1
{
  "precio": 29.99,
  "stock": 5
}
```

### Eliminar producto (DELETE)

```
DELETE /productos/1?soft_delete=true   # Desactivar (lógico)
DELETE /productos/1?soft_delete=false  # Eliminar permanente
```

---

## 🔧 Tecnologías Utilizadas

| Tecnología | Uso |
|------------|-----|
| **Python 3.11+** | Lenguaje de programación |
| **FastAPI** | Framework web moderno |
| **Pydantic** | Validación de datos |
| **MySQL** | Base de datos relacional |
| **mysql-connector-python** | Driver nativo (sin ORM) |
| **Uvicorn** | Servidor ASGI |

---

## 📝 Notas Técnicas

### Acceso a Datos sin ORM

Este proyecto utiliza **SQL nativo** con `mysql-connector-python`, siguiendo el estándar **DB-API 2.0** de Python (equivalente a **JDBC** en Java).

```python
# Ejemplo de INSERT con SQL directo
sql = """
    INSERT INTO productos (nombre, precio, categoria)
    VALUES (%s, %s, %s)
"""
cursor.execute(sql, (nombre, precio, categoria))
```

### Validaciones con Pydantic

```python
class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=200)
    precio: Decimal = Field(..., gt=0, le=99999.99)
    stock: int = Field(default=0, ge=0)
```

---

## 📄 Licencia

MIT License

MIT
