from flask import Blueprint, session, redirect, url_for, render_template
from models.tutor_model import Tutor

tutor_bp = Blueprint('tutor', __name__, url_prefix='/tutor')

@tutor_bp.route("/")
def dashboard():
    # Validación de sesión y rol
    if 'id_usuario' not in session or session.get('rol') != 'tutor':
        return redirect(url_for('auth.login'))

    id_user = session['id_usuario']

    # Obtener datos del tutor, estudiantes y evidencias
    tutor_data, estudiantes, evidencias_dict = Tutor.get_data(id_user)

    # Renderizar la vista con toda la información
    return render_template(
        "vistaTutor.html",
        tutor=tutor_data,
        estudiantes=estudiantes,
        evidencias_dict=evidencias_dict
    )
