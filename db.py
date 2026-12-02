import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "academico")
    )
def obtener_usuario(username):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT * FROM usuarios WHERE username = %s"
        cursor.execute(sql, (username,))
        usuario = cursor.fetchone()
        conexion.commit()
        return usuario
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def crear_usuario(username, password_hash, rol):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)"
        cursor.execute(sql, (username, password_hash, rol))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def listar_estudiantes():
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = """
            SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, c.nombre AS carrera
            FROM estudiantes e
            JOIN carreras c ON e.carrera_id = c.id
            ORDER BY e.id ASC
        """
        cursor.execute(sql)
        resultados = cursor.fetchall()
        conexion.commit()
        return resultados
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def obtener_estudiante_id(id):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT * FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        resultado = cursor.fetchone()
        conexion.commit()
        return resultado
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def existe_carrera(carrera_id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "SELECT COUNT(*) FROM carreras WHERE id = %s"
        cursor.execute(sql, (carrera_id,))
        existe = cursor.fetchone()[0] > 0
        conexion.commit()
        return existe
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def existe_correo(correo, exclude_id=None):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        if exclude_id is None:
            sql = "SELECT COUNT(*) FROM estudiantes WHERE correo = %s"
            cursor.execute(sql, (correo,))
        else:
            sql = "SELECT COUNT(*) FROM estudiantes WHERE correo = %s AND id != %s"
            cursor.execute(sql, (correo, exclude_id))
        existe = cursor.fetchone()[0] > 0
        conexion.commit()
        return existe
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def crear_estudiante(nombre, apellido, correo, carrera_id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id))
        nuevo_id = cursor.lastrowid
        conexion.commit()
        return nuevo_id
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def editar_estudiante(id, nombre, apellido, correo, carrera_id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "UPDATE estudiantes SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s WHERE id = %s"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id, id))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def eliminar_estudiante(id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()
