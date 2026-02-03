"""
Aquí manejamos la conexión a MySQL.
Usamos el conector nativo (sin ORM) para tener más control.
"""

import os
from contextlib import contextmanager
from typing import Generator

import mysql.connector
from mysql.connector import Error
from mysql.connector.connection import MySQLConnection
from mysql.connector.cursor import MySQLCursor
from dotenv import load_dotenv

# Leer configuración del archivo .env
load_dotenv()


def get_db_config() -> dict:
    """Trae la configuración de la base de datos del archivo .env"""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "contracultura"),
        "charset": "utf8mb4",
        "collation": "utf8mb4_unicode_ci",
        "autocommit": False,  # Controlamos las transacciones manualmente
    }


def get_connection() -> MySQLConnection:
    """Crea una nueva conexión a MySQL."""
    try:
        config = get_db_config()
        connection = mysql.connector.connect(**config)
        return connection
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        raise


@contextmanager
def get_db_cursor(dictionary: bool = True) -> Generator[tuple[MySQLConnection, MySQLCursor], None, None]:
    """
    Context manager que proporciona una conexión y cursor a la base de datos.
    Gestiona automáticamente el commit/rollback y cierre de recursos.
    
    Args:
        dictionary: Si True, el cursor retorna diccionarios en lugar de tuplas.
        
    Yields:
        tuple: (connection, cursor) para ejecutar operaciones SQL.
        
    Example:
        with get_db_cursor() as (conn, cursor):
            cursor.execute("SELECT * FROM productos")
            results = cursor.fetchall()
            conn.commit()
    """
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=dictionary)
        yield connection, cursor
        connection.commit()
    except Error as e:
        if connection:
            connection.rollback()
        print(f"Error en operación de base de datos: {e}")
        raise
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def test_connection() -> bool:
    """Verifica que podamos conectarnos a MySQL."""
    try:
        with get_db_cursor() as (conn, cursor):
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            return result is not None
    except Error:
        return False
