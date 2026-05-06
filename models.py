from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# TABLA INTERMEDIA N-M: Libro <-> Genero
libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = "autores"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))
    
    # Relación 1-N con eliminación en cascada
    libros = db.relationship("Libro", back_populates="autor", cascade="all, delete-orphan")

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer)
    
    # Clave foránea hacia Autor
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"), nullable=False)
    autor = db.relationship("Autor", back_populates="libros")
    
    # Relación N-M con Géneros
    generos = db.relationship("Genero", secondary=libro_genero, back_populates="libros")

class Genero(db.Model):
    __tablename__ = "generos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    
    libros = db.relationship("Libro", secondary=libro_genero, back_populates="generos")