from flask import Flask, render_template
from models import db, Autor, Libro, Genero

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# 1. Función para crear la base de datos[cite: 2]
def init_db():
    with app.app_context():
        db.create_all()
        print("✅ Base de datos creada.")

# 2. Función para insertar datos mínimos[cite: 2]
def insertar_datos():
    with app.app_context():
        # Autores
        a1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
        a2 = Autor(nombre="J.K. Rowling", nacionalidad="Británica")
        a3 = Autor(nombre="Isaac Asimov", nacionalidad="Rusa/Estadounidense")

        # Géneros
        g1 = Genero(nombre="Ficción")
        g2 = Genero(nombre="Fantasía")
        g3 = Genero(nombre="Ciencia Ficción")
        g4 = Genero(nombre="Realismo Mágico")

        # Libros y sus asociaciones
        l1 = Libro(titulo="Cien años de soledad", anio=1967, autor=a1)
        l1.generos.extend([g1, g4])

        l2 = Libro(titulo="Harry Potter y la piedra filosofal", anio=1997, autor=a2)
        l2.generos.append(g2)

        l3 = Libro(titulo="Fundación", anio=1951, autor=a3)
        l3.generos.extend([g1, g3])

        l4 = Libro(titulo="Crónica de una muerte anunciada", anio=1981, autor=a1)
        l4.generos.append(g4)

        l5 = Libro(titulo="Yo, Robot", anio=1950, autor=a3)
        l5.generos.extend([g1, g3])

        db.session.add_all([a1, a2, a3, g1, g2, g3, g4, l1, l2, l3, l4, l5])
        db.session.commit()
        print("✅ Datos insertados.")

# 3. Función para consultar datos[cite: 2]
def consultar_datos():
    with app.app_context():
        print("\n--- AUTORES Y SUS LIBROS ---")
        autores = Autor.query.all()
        for a in autores:
            libros = ", ".join([l.titulo for l in a.libros])
            print(f"Autor: {a.nombre} | Libros: {libros}")

        print("\n--- GÉNEROS Y SUS LIBROS ---")
        generos = Genero.query.all()
        for g in generos:
            libros = ", ".join([l.titulo for l in g.libros])
            print(f"Género: {g.nombre} | Libros: {libros}")

# 4. Función para actualizar un libro[cite: 2]
def actualizar_datos():
    with app.app_context():
        libro = Libro.query.filter_by(titulo="Yo, Robot").first()
        if libro:
            libro.titulo = "Yo, Robot (Edición Especial)"
            db.session.commit()
            print("\n✅ Título del libro actualizado.")

# 5. Función para eliminar un autor (Cascada)[cite: 2]
def eliminar_datos():
    with app.app_context():
        autor = Autor.query.filter_by(nombre="J.K. Rowling").first()
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print(f"\n✅ Autor {autor.nombre} y sus libros eliminados en cascada.")

@app.route('/')
def index():
    autores = Autor.query.all()
    generos = Genero.query.all()
    return render_template('index.html', autores=autores, generos=generos)

if __name__ == "__main__":
    init_db()
    insertar_datos()
    consultar_datos()
    actualizar_datos()
    eliminar_datos()
    # app.run(debug=True) # Descomenta para ver en el navegador