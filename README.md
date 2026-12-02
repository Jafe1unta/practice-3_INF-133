# practice-3_INF-133
# Práctica Nro 3: API REST con Flask, MySQL y Autenticación JWT

Apellidos: Mendoza Churqui
Nombres: Jafet Abdias
Paralelo: B
CI: 9865829
Fecha: 1 de diciembre de 2026

## Requisitos previos
Python 3.10 o superior
XAMPP (Apache y MySQL en ejecución)

## Pasos de ejecución

### 1. Preparar la base de datos
1. Iniciar los servicios **Apache** y **MySQL** en el panel de XAMPP.
2. Abrir `http://localhost/phpmyadmin` e importar el archivo `.sql` adjunto en este repositorio (`academico.sql` / `academico1.sql`), el cual contiene las tablas `carreras`, `estudiantes` y `usuarios`.

### 2. Configurar el entorno virtual e instalar dependencias
En una terminal ubicada dentro de la carpeta del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
*(En Windows PowerShell activar con: `.venv\Scripts\Activate.ps1`)*.

### 3. Configurar las variables de entorno (`.env`)
Crear un archivo llamado `.env` en la raíz del proyecto con el siguiente contenido:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=academico
JWT_SECRET=clave_super_secreta_inf133_practica3
```
*(Nota: Ajustar `DB_NAME=academico1` si se importó con ese nombre).*

### 4. Registrar los usuarios iniciales (opcional si ya se importó el `.sql`)
```bash
python crear_usuario.py
```

### 5. Ejecutar la API
```bash
python app.py
```
El servidor quedará disponible en `http://127.0.0.1:5000`.

---

## Usuarios de prueba

| Usuario | Contraseña | Rol | Permisos |
| :--- | :--- | :--- | :--- |
| `admin` | `admin` *(o `admin123`)* | `admin` | Consultar (`GET`), Crear (`POST`), Editar (`PUT`) y Eliminar (`DELETE`) |
| `editor` | `editor` *(o `editor123`)* | `editor` | Consultar (`GET`), Crear (`POST`) y Editar (`PUT`) |

---

## Endpoints principales
* `POST /api/login` — Autenticación y obtención de `access_token` (expira en 30 minutos).
* `GET /api/estudiantes` — Listado público de estudiantes (no requiere token).
* `POST /api/estudiantes` — Registrar estudiante (requiere token `editor` o `admin`).
* `PUT /api/estudiantes/<int:id>` — Editar estudiante (requiere token `editor` o `admin`).
* `DELETE /api/estudiantes/<int:id>` — Eliminar estudiante (requiere token `admin`).
