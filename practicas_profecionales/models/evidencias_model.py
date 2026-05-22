from BDConexion import get_connection

class Evidencia:
    @staticmethod
    def get_by_estudiante(id_estudiante):
        """
        Devuelve una lista de evidencias para un estudiante.
        Cada evidencia es un diccionario con claves: id_evidencia, titulo, descripcion, archivo, fecha_subida.
        """
        evidencias = []
        try:
            connection = get_connection()
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT id_evidencia, titulo, descripcion, archivo, fecha_subida
                    FROM evidencias
                    WHERE id_estudiante = %s
                    ORDER BY fecha_subida DESC
                """, (id_estudiante,))
                evidencias = cursor.fetchall()
            connection.close()
        except Exception as e:
            print("Error al obtener evidencias:", e)
        return evidencias
