from BDConexion import get_connection
from datetime import datetime

class Bitacora:
    @staticmethod
    def guardar(fecha, descripcion, archivo, id_estudiante):
        db = get_connection()
        cursor = db.cursor()

        sql = """
            INSERT INTO bitacora (fecha, descripcion, archivo, id_estudiante, fecha_creacion)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        fecha_creacion = datetime.now()

        cursor.execute(sql, (fecha, descripcion, archivo, id_estudiante, fecha_creacion))
        db.commit()

        cursor.close()
        db.close()

    @staticmethod
    def get_by_estudiante(id_estudiante):
        db = get_connection()
        cursor = db.cursor(dictionary=True)

        sql = """
            SELECT id_bitacora, fecha, descripcion, archivo, fecha_creacion
            FROM bitacora
            WHERE id_estudiante = %s
            ORDER BY fecha_creacion DESC
        """
        cursor.execute(sql, (id_estudiante,))
        bitacora = cursor.fetchall()

        cursor.close()
        db.close()
        return bitacora
