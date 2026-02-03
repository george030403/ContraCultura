"""
Aquí están todas las funciones para trabajar con productos en la base de datos.
Usamos SQL directo (sin ORM) para tener más control sobre las consultas.
"""

from typing import Optional
from mysql.connector import Error

from app.database import get_db_cursor


class ProductoRepository:
    """Todo lo relacionado con productos en la base de datos."""

    @staticmethod
    def crear(producto_data: dict) -> Optional[int]:
        """Crea un nuevo producto y devuelve su ID."""
        sql = """
            INSERT INTO productos (
                nombre, descripcion, categoria, precio, stock,
                artista, genero, anio_lanzamiento, formato, activo
            ) VALUES (
                %(nombre)s, %(descripcion)s, %(categoria)s, %(precio)s, %(stock)s,
                %(artista)s, %(genero)s, %(anio_lanzamiento)s, %(formato)s, %(activo)s
            )
        """
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, producto_data)
                conn.commit()
                return cursor.lastrowid
        except Error as e:
            print(f"Error al crear producto: {e}")
            raise

    @staticmethod
    def obtener_por_id(producto_id: int) -> Optional[dict]:
        """Busca un producto por su ID."""
        sql = """
            SELECT 
                id, nombre, descripcion, categoria, precio, stock,
                artista, genero, anio_lanzamiento, formato, activo,
                fecha_creacion, fecha_actualizacion
            FROM productos 
            WHERE id = %s
        """
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, (producto_id,))
                resultado = cursor.fetchone()
                return resultado
        except Error as e:
            print(f"Error al obtener producto: {e}")
            raise

    @staticmethod
    def obtener_todos(
        skip: int = 0,
        limit: int = 100,
        solo_activos: bool = True,
        categoria: Optional[str] = None,
        genero: Optional[str] = None,
        artista: Optional[str] = None
    ) -> list[dict]:
        """Trae una lista de productos. Puedes filtrar por categoría, género o artista."""
        sql = """
            SELECT 
                id, nombre, descripcion, categoria, precio, stock,
                artista, genero, anio_lanzamiento, formato, activo,
                fecha_creacion, fecha_actualizacion
            FROM productos 
            WHERE 1=1
        """
        params = []
        
        # Agregamos los filtros que necesitemos
        if solo_activos:
            sql += " AND activo = TRUE"
        
        if categoria:
            sql += " AND categoria = %s"
            params.append(categoria)
        
        if genero:
            sql += " AND genero = %s"
            params.append(genero)
        
        if artista:
            sql += " AND artista LIKE %s"
            params.append(f"%{artista}%")
        
        # Los más nuevos primero
        sql += " ORDER BY fecha_creacion DESC LIMIT %s OFFSET %s"
        params.extend([limit, skip])
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, params)
                resultados = cursor.fetchall()
                return resultados
        except Error as e:
            print(f"Error al obtener productos: {e}")
            raise

    @staticmethod
    def contar_todos(
        solo_activos: bool = True,
        categoria: Optional[str] = None,
        genero: Optional[str] = None
    ) -> int:
        """Cuenta cuántos productos hay (para la paginación)."""
        sql = "SELECT COUNT(*) as total FROM productos WHERE 1=1"
        params = []
        
        if solo_activos:
            sql += " AND activo = TRUE"
        
        if categoria:
            sql += " AND categoria = %s"
            params.append(categoria)
        
        if genero:
            sql += " AND genero = %s"
            params.append(genero)
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, params)
                resultado = cursor.fetchone()
                return resultado["total"] if resultado else 0
        except Error as e:
            print(f"Error al contar productos: {e}")
            raise

    @staticmethod
    def actualizar(producto_id: int, producto_data: dict) -> bool:
        """Actualiza un producto con los datos que le pases."""
        # Solo actualizamos los campos que nos envíen
        campos_actualizables = [
            "nombre", "descripcion", "categoria", "precio", "stock",
            "artista", "genero", "anio_lanzamiento", "formato", "activo"
        ]
        
        set_clauses = []
        params = []
        
        for campo in campos_actualizables:
            if campo in producto_data and producto_data[campo] is not None:
                set_clauses.append(f"{campo} = %s")
                params.append(producto_data[campo])
        
        if not set_clauses:
            return False  # No enviaron nada para actualizar
        
        sql = f"""
            UPDATE productos 
            SET {', '.join(set_clauses)}
            WHERE id = %s
        """
        params.append(producto_id)
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, params)
                conn.commit()
                return cursor.rowcount > 0
        except Error as e:
            print(f"Error al actualizar producto: {e}")
            raise

    @staticmethod
    def eliminar(producto_id: int) -> bool:
        """Borra un producto para siempre (no se puede recuperar)."""
        sql = "DELETE FROM productos WHERE id = %s"
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, (producto_id,))
                conn.commit()
                return cursor.rowcount > 0
        except Error as e:
            print(f"Error al eliminar producto: {e}")
            raise

    @staticmethod
    def desactivar(producto_id: int) -> bool:
        """Desactiva un producto (se puede reactivar después)."""
        sql = "UPDATE productos SET activo = FALSE WHERE id = %s"
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, (producto_id,))
                conn.commit()
                return cursor.rowcount > 0
        except Error as e:
            print(f"Error al desactivar producto: {e}")
            raise

    # Funciones extra que son útiles
    
    @staticmethod
    def obtener_categorias() -> list[str]:
        """Trae todas las categorías que tenemos (vinilo, cd, etc)."""
        sql = "SELECT DISTINCT categoria FROM productos WHERE activo = TRUE ORDER BY categoria"
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql)
                resultados = cursor.fetchall()
                return [r["categoria"] for r in resultados]
        except Error as e:
            print(f"Error al obtener categorías: {e}")
            raise

    @staticmethod
    def obtener_generos() -> list[str]:
        """Trae todos los géneros musicales (rock, pop, etc)."""
        sql = """
            SELECT DISTINCT genero 
            FROM productos 
            WHERE activo = TRUE AND genero IS NOT NULL 
            ORDER BY genero
        """
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql)
                resultados = cursor.fetchall()
                return [r["genero"] for r in resultados]
        except Error as e:
            print(f"Error al obtener géneros: {e}")
            raise

    @staticmethod
    def buscar(termino: str, limit: int = 20) -> list[dict]:
        """Busca productos por nombre, artista o descripción."""
        sql = """
            SELECT 
                id, nombre, descripcion, categoria, precio, stock,
                artista, genero, anio_lanzamiento, formato, activo,
                fecha_creacion, fecha_actualizacion
            FROM productos 
            WHERE activo = TRUE
              AND (
                  nombre LIKE %s 
                  OR artista LIKE %s 
                  OR descripcion LIKE %s
              )
            ORDER BY nombre
            LIMIT %s
        """
        termino_like = f"%{termino}%"
        
        try:
            with get_db_cursor() as (conn, cursor):
                cursor.execute(sql, (termino_like, termino_like, termino_like, limit))
                resultados = cursor.fetchall()
                return resultados
        except Error as e:
            print(f"Error al buscar productos: {e}")
            raise
