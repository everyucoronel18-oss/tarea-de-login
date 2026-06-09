from blueprintapp import create_app, db
from blueprintapp.auth.models import Usuario

app = create_app()

with app.app_context():
    db.create_all()
    # Crear usuario admin por defecto si no existe
    if not Usuario.query.filter_by(username='admin').first():
        admin = Usuario(username='admin', email='admin@equipotrabajo.com')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Usuario admin creado: admin / admin123")

if __name__ == '__main__':
    app.run(debug=True)
