from flask import Flask, send_from_directory, session, redirect, url_for, flash
from controllers.auth_controller import auth_bp
from controllers.estudiante_controller import estudiante_bp
from controllers.tutor_controller import tutor_bp
from controllers.supervisor_controller import supervisor_bp
import os

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta'  # Asegúrate de tener esto configurado

# Registro de Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(estudiante_bp, url_prefix='/estudiante')
app.register_blueprint(tutor_bp, url_prefix='/tutor')
app.register_blueprint(supervisor_bp, url_prefix='/supervisor')

# Ruta para servir archivos de estudiantes
@app.route('/uploads/estudiantes/<filename>')
def uploaded_estudiante_file(filename):
    uploads_dir = os.path.join(app.root_path, 'uploads', 'estudiantes')
    return send_from_directory(uploads_dir, filename)

if __name__ == "__main__":
    app.run(debug=True)

