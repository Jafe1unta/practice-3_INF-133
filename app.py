import os
import re
from datetime import timedelta
from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
import db
from auth import rol_requerido

load_dotenv()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET", "clave_respaldo_jwt")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)

jwt = JWTManager(app)

@app.route("/api/login", methods=["POST"])
def login():
    datos = request.get_json(silent=True) or {}
    username = datos.get("username", "").strip()
    password = datos.get("password", "")

    usuario = db.obtener_usuario(username)
    if usuario is None or not check_password_hash(usuario["password_hash"], password):
        return jsonify({"error": "Credenciales incorrectas"}), 401

    token = create_access_token(
        identity=usuario["username"],
        additional_claims={"rol": usuario["rol"]}
    )
    return jsonify({"access_token": token}), 200

@app.route("/api/estudiantes", methods=["GET"])
def listar_estudiantes():
    estudiantes = db.listar_estudiantes()
    return jsonify(estudiantes), 200

@app.route("/api/estudiantes", methods=["POST"])
@rol_requerido("editor", "admin")
def crear_estudiante():
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    apellido = str(datos.get("apellido", "")).strip()
    correo = str(datos.get("correo", "")).strip()
    carrera_id = datos.get("carrera_id")

    if not nombre or not apellido or not correo or carrera_id is None:
        return jsonify({"error": "Todos los campos son obligatorios"}), 400
    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", correo):
        return jsonify({"error": "Formato de correo inválido"}), 400
    if not isinstance(carrera_id, int) and not str(carrera_id).isdigit():
        return jsonify({"error": "carrera_id debe ser un número entero"}), 400
    if not db.existe_carrera(int(carrera_id)):
        return jsonify({"error": "La carrera indicada no existe"}), 400
    if db.existe_correo(correo):
        return jsonify({"error": "El correo ya está registrado"}), 409

    nuevo_id = db.crear_estudiante(nombre, apellido, correo, int(carrera_id))
    return jsonify({"mensaje": "Estudiante creado", "id": nuevo_id}), 201

@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@rol_requerido("editor", "admin")
def editar_estudiante(id):
    if db.obtener_estudiante_id(id) is None:
        return jsonify({"error": "Estudiante no encontrado"}), 404

    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    apellido = str(datos.get("apellido", "")).strip()
    correo = str(datos.get("correo", "")).strip()
    carrera_id = datos.get("carrera_id")

    if not nombre or not apellido or not correo or carrera_id is None:
        return jsonify({"error": "Todos los campos son obligatorios"}), 400
    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", correo):
        return jsonify({"error": "Formato de correo inválido"}), 400
    if not isinstance(carrera_id, int) and not str(carrera_id).isdigit():
        return jsonify({"error": "carrera_id debe ser un número entero"}), 400
    if not db.existe_carrera(int(carrera_id)):
        return jsonify({"error": "La carrera indicada no existe"}), 400
    if db.existe_correo(correo, exclude_id=id):
        return jsonify({"error": "El correo ya está registrado por otro estudiante"}), 409

    db.editar_estudiante(id, nombre, apellido, correo, int(carrera_id))
    return jsonify({"mensaje": "Estudiante actualizado"}), 200

@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@rol_requerido("admin")
def eliminar_estudiante(id):
    if db.obtener_estudiante_id(id) is None:
        return jsonify({"error": "Estudiante no encontrado"}), 404

    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado"}), 200

if __name__ == "__main__":
    app.run(debug=True)
