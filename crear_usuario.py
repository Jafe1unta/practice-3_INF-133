from werkzeug.security import generate_password_hash
import db

def registrar():
    usuarios = [
        ("admin", "admin123", "admin"),
        ("editor", "editor123", "editor")
    ]
    for username, password, rol in usuarios:
        if db.obtener_usuario(username) is None:
            hash_pw = generate_password_hash(password)
            db.crear_usuario(username, hash_pw, rol)
            print(f"Usuario '{username}' ({rol}) creado.")
        else:
            print(f"Usuario '{username}' ya existe.")

if __name__ == "__main__":
    registrar()
