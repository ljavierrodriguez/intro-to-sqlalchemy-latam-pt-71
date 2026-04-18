import os
from flask import Flask, jsonify
from dotenv import load_dotenv
from models import db

load_dotenv()

app = Flask(__name__)

# Configurar nuestra app
app.config['DEBUG'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app) # vinculamos nuestras entidades a nuestra aplicacion

@app.route('/')
def main():
    return jsonify({ "status": "API Flask con PostgreSQL"}), 200


if __name__ == '__main__':
    app.run()