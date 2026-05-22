# BDConexion.py
import mysql.connector

def get_connection():
    """
    Crea y devuelve una conexión nueva a la base de datos.
    """
    return mysql.connector.connect(
        host='localhost',
        port=3307,
        user='root',
        password='',
        database='practicas_profesionales'
    )

# Alias para compatibilidad con proyectos que utilizan get_db()
def get_db():
    return get_connection()
# Alias para compatibilidad con proyectos que utilizan close_db()
def close_db(conn):
    if conn:
        conn.close()