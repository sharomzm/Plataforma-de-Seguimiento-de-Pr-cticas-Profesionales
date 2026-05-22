from flask import Blueprint, render_template, request, redirect, session, url_for, flash
from models.user_model import Usuario

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form.get("usuario")
        contrasena = request.form.get("password")

        user_data = Usuario.login(correo, contrasena)

        print("DEBUG LOGIN →", user_data)  # <--- AGREGADO PARA VER QUÉ LLEGA

        if user_data:
            session.clear()
            session['logged_in'] = True
            session['id_usuario'] = user_data['id_usuario']
            session['rol'] = user_data['rol']
            session['usuario'] = user_data['nombre']

            # Redirección según rol
            if user_data['rol'] == 'estudiante':
                return redirect(url_for('estudiante.dashboard'))
            elif user_data['rol'] == 'tutor':
                return redirect(url_for('tutor.dashboard'))
            elif user_data['rol'] == 'supervisor':
                return redirect(url_for('supervisor.dashboard'))

        flash("Usuario o contraseña incorrectos", "error")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente", "success")
    return redirect(url_for('auth.login'))
