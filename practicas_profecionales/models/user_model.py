from BDConexion import get_connection

class Usuario:
    @staticmethod
    def login(correo, contrasena):
        correo = correo.strip().lower()  # normaliza el correo
        contrasena = contrasena.strip()  # evita espacios accidentales

        db = get_connection()
        cursor = db.cursor(dictionary=True)

        try:
            query = """
                SELECT id_usuario, nombre, rol 
                FROM usuarios 
                WHERE LOWER(correo) = %s AND contrasena = %s
            """

            cursor.execute(query, (correo, contrasena))
            user = cursor.fetchone()

            print("DEBUG SQL LOGIN RESULT →", user)  # deja esto mientras pruebas

            return user

        finally:
            cursor.close()
            db.close()
