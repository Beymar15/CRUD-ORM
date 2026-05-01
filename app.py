from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///almacen.db"

db = SQLAlchemy(app)
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, nullable = False)
    price = db.Column(db.Float, nullable = False)
    stock = db.Column(db.Integer, default = 0)

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, Stock:{self.stock})"
    

def init_db():
    with app.app_context():
        db.create_all()
        print("Tablas creadas correctamente.")


def insertar_productos():
    with app.app_context():
        producto1 = Product(name = "Mouse Gamer", price = 120, stock = 25)
        producto2 = Product(name = "Laptop", price = 3500.50, stock = 10)
        producto3 = Product(name = "Teclado", price=250.75, stock = 15)

        db.session.add(producto1)
        db.session.add(producto2)
        db.session.add(producto3)

        db.session.commit()

        print("Productos insertados correctamente")

def mostrar_productos():
    with app.app_context():
        productos = Product.query.all()

        print("Lista de productos")

        for item in productos:
            print(item)

def actualizar_producto():
    with app.app_context():
        product = Product.query.filter_by(id = 1).first()

        if product:
            product.name = "Laptop ASUS"
            product.price = 4200
            product.stock = 8

            db.session.commit()
            print("Producto actualizado")
        else:
            print("Producto no encontrado")

def eliminar_producto():
    with app.app_context():
        product = Product.query.filter_by(id = 1).first()

        if product:
            db.session.delete(product)
            db.session.commit()

            print("Producto eliminado")
        else:
            print("Producto no encontrado")

if __name__ == '__main__':
    init_db()
    #insertar_productos()
    #mostrar_productos()

    #actualizar_producto()

    #mostrar_productos()

    eliminar_producto()

    mostrar_productos()