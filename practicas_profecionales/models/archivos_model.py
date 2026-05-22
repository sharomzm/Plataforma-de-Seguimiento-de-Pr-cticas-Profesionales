# archivos_model.py
from BDConexion import get_connection

class Archivos:

    @staticmethod
    def listar_por_usuario(id_usuario):
        """Retorna todos los archivos de un usuario específico."""
        db = get_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM archivos_genericos WHERE id_usuario = %s", (id_usuario,))
        archivos = cursor.fetchall()
        cursor.close()
        db.close()
        return archivos

    @staticmethod
    def agregar(id_usuario, rol, nombre_archivo, ruta_archivo):
        """Agrega un nuevo archivo para un usuario."""
        db = get_connection()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO archivos_genericos (id_usuario, rol, nombre_archivo, ruta_archivo) VALUES (%s, %s, %s, %s)",
            (id_usuario, rol, nombre_archivo, ruta_archivo)
        )
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def eliminar(id_archivo):
        """Elimina un archivo por su ID."""
        db = get_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM archivos_genericos WHERE id = %s", (id_archivo,))
        db.commit()
        cursor.close()
        db.close()
