# tutor_model.py
from BDConexion import get_connection

class Tutor:
    @staticmethod
    def get_data(id_tutor):
        """
        Retorna:
            tutor_data: información del tutor
            estudiantes: lista de estudiantes asignados
            evidencias_dict: diccionario {id_estudiante: [lista de evidencias]}
        """
        db = get_connection()
        cursor = db.cursor(dictionary=True)

        # Obtener estudiantes asignados al tutor
        cursor.execute("""
            SELECT e.id_estudiante, u.nombre AS nombre_estudiante, e.carrera
            FROM estudiantes e
            JOIN usuarios u ON e.id_usuario = u.id_usuario
            WHERE e.id_tutor = %s
        """, (id_tutor,))
        estudiantes = cursor.fetchall()

        # Crear un diccionario para evidencias por estudiante
        evidencias_dict = {}
        for est in estudiantes:
            cursor.execute("""
                SELECT id_evidencia, titulo, descripcion, archivo, fecha_subida
                FROM evidencias
                WHERE id_estudiante = %s
                ORDER BY fecha_subida DESC
            """, (est['id_estudiante'],))
            evidencias_dict[est['id_estudiante']] = cursor.fetchall()

        # Información del tutor
        cursor.execute("""
            SELECT id_usuario, nombre, correo, rol
            FROM usuarios
            WHERE id_usuario = %s
        """, (id_tutor,))
        tutor_data = cursor.fetchone()

        cursor.close()
        db.close()

        return tutor_data, estudiantes, evidencias_dict
