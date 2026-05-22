from BDConexion import get_connection

class Estudiante:
    @staticmethod
    def get_data(id_usuario):
        db = get_connection()
        cursor = db.cursor(dictionary=True)

        # Obtener datos del estudiante
        cursor.execute("""
            SELECT e.id_estudiante, u.nombre, u.correo, e.carrera
            FROM estudiantes e
            INNER JOIN usuarios u ON u.id_usuario = e.id_usuario
            WHERE e.id_usuario = %s
        """, (id_usuario,))
        estudiante_data = cursor.fetchone()

        # Obtener evidencias del estudiante
        cursor.execute("""
            SELECT id_evidencia, titulo, descripcion, archivo, fecha_subida
            FROM evidencias
            WHERE id_estudiante = %s
            ORDER BY fecha_subida DESC
        """, (estudiante_data['id_estudiante'],))
        evidencias = cursor.fetchall()

        cursor.close()
        db.close()

        return estudiante_data, evidencias
