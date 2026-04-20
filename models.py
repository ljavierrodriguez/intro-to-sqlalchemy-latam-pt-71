from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=False)
    active = db.Column(db.Boolean, default=True)
    perfil = db.relationship('Perfil', cascade='delete, all', backref='usuario', uselist=False)
    
    def to_dict(self): 
        return {
            "nombre": self.nombre,
            "username": self.username,
            "activo": self.active,
            "biografia": self.perfil.biografia,
            "github": self.perfil.github
        }
    
    
class Perfil(db.Model):
    __tablename__ = 'perfiles'
    id = db.Column(db.Integer, primary_key=True)
    biografia = db.Column(db.String(500), nullable=True, default="")
    instagram = db.Column(db.String(100), nullable=True, default="")
    twitter = db.Column(db.String(100), nullable=True, default="")
    facebook = db.Column(db.String(100), nullable=True, default="")
    github = db.Column(db.String(100), nullable=True, default="")
    linkedin = db.Column(db.String(100), nullable=True, default="")
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    
    
class Pedido(db.Model):
    __tablename__ = 'pedidos'
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime(), nullable=False)
    subtotal = db.Column(db.Float(), default=0)
    iva = db.Column(db.Float(), default=0)
    total = db.Column(db.Float(), default=0)
    descuento = db.Column(db.Float(), default=0)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    
    
class Producto(db.Model):
    __tablename__ = 'productos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float(), default=0)
    
    
class DetallePedido(db.Model):
    __tablename__ = 'detalle_pedidos'
    id = db.Column(db.Integer, primary_key=True)
    cantidad = db.Column(db.Float(), default=0)
    precio_unitario = db.Column(db.Float(), default=0)
    subtotal = db.Column(db.Float(), default=0)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    
    pedido = db.relationship('Pedido', backref="detalle_pedidos") # { pedido }
    producto = db.relationship('Producto', backref="detalle_pedidos") # { producto }
    