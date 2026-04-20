import os
from flask import Flask, jsonify, request
from flask_migrate import Migrate
from flask_cors import CORS
from dotenv import load_dotenv
from models import db, Usuario, Perfil

load_dotenv()

app = Flask(__name__)

# Configurar nuestra app
app.config['DEBUG'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app) # vinculamos nuestras entidades a nuestra aplicacion
Migrate(app, db) # db init, db migrate, db upgrade, db downgrade
CORS(app) # Configuracion de Cors

@app.route('/')
def main():
    return jsonify({ "status": "API Flask con PostgreSQL"}), 200


@app.route('/api/register', methods=['POST'])
def registrar_usuario():
    
    data = request.get_json()
    
    usuario = Usuario()
    usuario.nombre = data['nombre']
    usuario.username = data['username']
    usuario.password = data['password']
    
    # Datos del perfil
    perfil = Perfil()
    
    # Asociando el perfil con el usuario usando el relationship
    usuario.perfil = perfil
    
    
    # INSERT INTO usuarios (nombre, username, password) VALUES ('John Doe', 'john.doe@gmail.com', '123456');
    # db.session.add(usuario) # INSERT
    # db.session.commit() # COMMIT
    
    # INSERT INTO perfiles (usuario_id) VALUES (1);
    # perfil = Perfil()
    # perfil.usuario_id = usuario.id
    
    # db.session.add(perfil) # INSERT INTO perfiles
    # db.session.commit() # COMMIT
    
    
    # Guardamos usando el relationship
    db.session.add(usuario)
    db.session.commit()
    
    if usuario:
        return jsonify({ "mensaje": "Usuario registrado con éxito!"}), 200
    else:
        return jsonify({"error": "Error al intentar registrar un usuario!"}), 400


@app.route('/api/usuario/<int:id>/perfil', methods=['GET'])
def perfil_usuario(id):
    
    # Buscar el usuario por el id
    usuario = Usuario.query.get(id) # SELECT * FROM usuarios WHERE id = ?;
    # perfil = Perfil.query.filter_by(usuario_id=usuario.id).first() # SELECT * FROM perfiles WHERE usuario_id = ?;
    '''
    data = {
        "nombre": usuario.nombre,
        "username": usuario.username,
        "activo": usuario.active,
        "biografia": usuario.perfil.biografia,
        "github": usuario.perfil.github
    }
    '''
    
    return jsonify(usuario.to_dict()), 200


@app.route('/api/usuario/<int:id>/perfil', methods=['PUT'])
def actualizar_perfil_usuario(id):
    
    # Capturar los datos para actualizar
    
    data = request.get_json()
    
    # Buscar el usuario por el id
    usuario = Usuario.query.get(id) # SELECT * FROM usuarios WHERE id = ?;
    #perfil = Perfil.query.filter_by(usuario_id=usuario.id).first() # SELECT * FROM perfiles WHERE usuario_id = ?;
    
    if 'nombre' in data:
        usuario.nombre = data['nombre']
    
    if 'biografia' in data:
        #perfil.biografia = data['biografia']
        usuario.perfil.biografia = data['biografia']
        
    if 'github' in data:
        usuario.perfil.github = data['github']
        
    db.session.commit()
    
    return jsonify(usuario.to_dict()), 200


@app.route('/api/usuario/<int:id>/cerrar', methods=['DELETE'])
def cerrar_cuenta(id):
    
    usuario = Usuario.query.get(id)
    
    if not usuario:
        return jsonify({ "error": "La cuenta que esta intentando cerrar no existe"}), 404
    
    #db.session.delete(usuario.perfil) # DELETE FROM perfiles WHERE usuario_id=?; 
    db.session.delete(usuario) # DELETE FROM usuarios WHERE id = ?;
    db.session.commit() # COMMIT
    
    return jsonify({ "mensaje": "Su cuenta ha sido cerrada correctamente"}), 200

if __name__ == '__main__':
    app.run()