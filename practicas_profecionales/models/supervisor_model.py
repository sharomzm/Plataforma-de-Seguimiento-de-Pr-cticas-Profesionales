# supervisor_model.py
from BDConexion import get_connection
from models.archivos_model import Archivos

class Supervisor:

    @staticmethod
    def get_data(id_usuario):
        """
        Retorna los datos del supervisor, sus archivos y los estudiantes a cargo
        incluyendo el nombre del tutor si existe.
        """
        db = get_connection()
        cursor = db.cursor(dictionary=True)

        # Datos del supervisor
        cursor.execute("""
            SELECT u.id_usuario, u.nombre, u.correo, u.rol
            FROM usuarios u
            WHERE u.id_usuario = %s AND u.rol = 'supervisor'
        """, (id_usuario,))
        supervisor_data = cursor.fetchone()

        # Archivos asociados al supervisor
        archivos = Archivos.listar_por_usuario(id_usuario)

        # Estudiantes a cargo con nombre de tutor
        cursor.execute("""
            SELECT e.id_estudiante,
                   u_est.nombre AS nombre_estudiante,
                   u_tut.nombre AS nombre_tutor,
                   e.carrera,
                   e.id_empresa
            FROM estudiantes e
            JOIN usuarios u_est ON e.id_usuario = u_est.id_usuario
            LEFT JOIN usuarios u_tut ON e.id_tutor = u_tut.id_usuario
            WHERE e.id_supervisor = %s
        """, (id_usuario,))
        supervisiones = cursor.fetchall()

        cursor.close()
        db.close()

        return supervisor_data, archivos, supervisiones
