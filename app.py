# Aplicacion de ejemplo  —  DELIBERADAMENTE VULNERABLE (solo laboratorio)
import sqlite3
import hashlib
import yaml
from flask import Flask, request
import config

app = Flask(__name__)


@app.route("/usuario")
def buscar_usuario():
    nombre = request.args.get("nombre", "")
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # VULNERABLE (SAST): inyeccion SQL por concatenacion de la entrada del usuario
    cur.execute("SELECT * FROM usuarios WHERE nombre = '" + nombre + "'")
    return str(cur.fetchall())


def hash_password(password):
    # VULNERABLE (SAST): MD5 es un hash rapido y roto para contrasenas
    return hashlib.md5(password.encode()).hexdigest()


@app.route("/config")
def cargar_config():
    datos = request.args.get("datos", "{}")
    # VULNERABLE (SAST): yaml.load sin Loader seguro
    return str(yaml.load(datos))


if __name__ == "__main__":
    app.run(debug=config.DEBUG)
