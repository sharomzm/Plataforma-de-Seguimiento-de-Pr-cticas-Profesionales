from flask import Blueprint, session, redirect, url_for, render_template
from models.estudiante_model import Estudiante

estudiante_bp = Blueprint('estudiante', __name__, url_prefix='/estudiante')

@estudiante_bp.route("/")
def dashboard():
    if 'id_usuario' not in session or session.get('rol') != 'estudiante':
        return redirect(url_for('auth.login'))

    id_user = session['id_usuario']
    estudiante_data, evidencias = Estudiante.get_data(id_user)

    return render_template("vistaAlumno.html",
                           estudiante=estudiante_data,
                           evidencias=evidencias)
