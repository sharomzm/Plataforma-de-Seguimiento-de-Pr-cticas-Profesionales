from flask import Blueprint, session, redirect, url_for, render_template
from models.supervisor_model import Supervisor

supervisor_bp = Blueprint('supervisor', __name__, url_prefix='/supervisor')

@supervisor_bp.route("/")
def dashboard():
    if 'id_usuario' not in session or session.get('rol') != 'supervisor':
        return redirect(url_for('auth.login'))

    id_user = session['id_usuario']
    supervisor_data, archivos, practicas = Supervisor.get_data(id_user)
    return render_template("vistaSupervisor.html",
                           supervisor=supervisor_data,
                           archivos_supervisor=archivos,
                           practicas=practicas)
