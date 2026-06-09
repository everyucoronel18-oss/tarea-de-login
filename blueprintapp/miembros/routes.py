from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from blueprintapp import db
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro', __name__, template_folder='templates')

@bp_miembro.route('/')
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template('miembros/index.html', miembros=miembros)

@bp_miembro.route('/agregar', methods=['POST'])
@login_required
def agregar():
    nombre = request.form['nombre']
    correo = request.form['correo']
    nuevo = Miembro(nombre=nombre, correo=correo)
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('bp_miembro.index'))

@bp_miembro.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    miembro = Miembro.query.get(id)
    db.session.delete(miembro)
    db.session.commit()
    return redirect(url_for('bp_miembro.index'))

@bp_miembro.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    miembro = Miembro.query.get(id)
    if request.method == 'POST':
        miembro.nombre = request.form['nombre']
        miembro.correo = request.form['correo']
        db.session.commit()
        return redirect(url_for('bp_miembro.index'))
    return render_template('miembros/editar.html', miembro=miembro)
