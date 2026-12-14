# Control de Vehículos API y cliente JsonPlaceholder

Proyecto desarrollado en Python que combina el sistema de control de vehículos y mantenciones con un cliente de consola para consumir la API pública JsonPlaceholder.

El proyecto mantiene una arquitectura por capas y separa el dominio del taller de las operaciones de consumo de la API externa.

## Funcionalidades principales

### Sistema de control de vehículos

- Gestión de vehículos.
- Registro de mantenciones.
- Consulta de historial de mantenciones.
- Consulta de mantenciones pendientes.
- Administración de usuarios.
- Persistencia mediante MySQL y Peewee.
- API REST desarrollada con FastAPI.
- Validación de datos del dominio.
- Registro de imágenes mediante URL externa.
- No se almacenan imágenes binarias en el repositorio.

### Cliente de consola JsonPlaceholder

El cliente permite trabajar con los siguientes recursos:

- `posts`
- `comments`
- `albums`
- `photos`
- `todos`
- `users`

Cada recurso cuenta con estas operaciones:

- GET para listar todos los objetos.
- GET por ID para consultar un objeto específico.
- POST para crear un objeto.
- PUT para actualizar un objeto.
- DELETE para eliminar un objeto.

Las solicitudes se realizan mediante la biblioteca `requests` contra:

```text
https://jsonplaceholder.typicode.com
```

## Recursos de JsonPlaceholder

| Recurso | URL | Campos principales |
|---|---|---|
| posts | `/posts` | userId, id, title, body |
| comments | `/comments` | postId, id, name, email, body |
| albums | `/albums` | userId, id, title |
| photos | `/photos` | albumId, id, title, url, thumbnailUrl |
| todos | `/todos` | userId, id, title, completed |
| users | `/users` | id, name, username, email, address, phone, website, company |

En el recurso `todos`, el campo `completed` se maneja como un valor booleano.

En el recurso `users`, los campos `address` y `company` corresponden a objetos anidados.

## Arquitectura del proyecto

```text
api/
├── app.py
├── routes.py
└── schemas.py

auxiliares/
├── menus.py
├── urls.py
├── seguridad.py
└── validaciones.py

datos/
├── conexion.py
├── jsonplaceholder_conexion.py
├── modelos/
├── repositorio/
└── sql/

integraciones/
└── jsonplaceholder.py

negocio/
├── negocio_posts.py
├── negocio_comments.py
├── negocio_albums.py
├── negocio_photos.py
├── negocio_todos.py
├── negocio_users.py
├── negocio_vehiculos.py
├── negocio_mantenciones.py
└── negocio_usuarios.py

presentacion/
├── menu_api.py
├── menu.py
├── presentacion_posts.py
├── presentacion_comments.py
├── presentacion_albums.py
├── presentacion_photos.py
├── presentacion_todos.py
├── presentacion_users.py
├── presentacion_vehiculos.py
├── presentacion_mantenciones.py
└── presentacion_usuarios.py

tests/
├── test_api.py
└── test_dominio.py

main.py
consola.py
requirements.txt
pytest.ini
```

## Requisitos

- Python 3.15.3 o superior.
- Git.
- Visual Studio Code recomendado.
- Conexión a Internet para consumir JsonPlaceholder.
- MySQL 8.0 o superior para utilizar el sistema original de vehículos.
- MySQL Workbench para ejecutar los scripts SQL del sistema original.

Para utilizar únicamente el cliente de JsonPlaceholder no es necesario iniciar MySQL.

## Instalación en Windows

Abre PowerShell dentro de la carpeta del proyecto y ejecuta:

```powershell
python -m venv .venv
```

Activa el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación, ejecuta:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Después activa nuevamente el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Comprueba que `requests` esté disponible:

```powershell
python -c "import requests; print('requests funciona correctamente')"
```

Comprueba que `prettytable` esté disponible:

```powershell
python -c "from prettytable import PrettyTable; print('prettytable funciona correctamente')"
```

## Ejecución de la Evaluación 4

La aplicación principal se inicia con:

```powershell
python main.py
```

El menú principal muestra los recursos de JsonPlaceholder:

```text
1. posts
2. comments
3. albums
4. photos
5. todos
6. users
0. Salir
```

Al seleccionar un recurso, se abre un submenú con las operaciones:

```text
1. GET: listar todos
2. GET por ID
3. POST: crear
4. PUT: actualizar
5. DELETE: eliminar
6. Volver
```

Para cerrar el programa, selecciona la opción `0`.

## Ejemplos de datos

### Crear un post

```json
{
  "userId": 1,
  "title": "Nuevo post de prueba",
  "body": "Contenido del post de prueba"
}
```

### Crear un comentario

```json
{
  "postId": 1,
  "name": "Comentario de prueba",
  "email": "correo@example.com",
  "body": "Contenido del comentario"
}
```

### Crear un álbum

```json
{
  "userId": 1,
  "title": "Álbum de prueba"
}
```

### Crear una fotografía

```json
{
  "albumId": 1,
  "title": "Fotografía de prueba",
  "url": "https://example.com/foto.jpg",
  "thumbnailUrl": "https://example.com/miniatura.jpg"
}
```

### Crear una tarea

```json
{
  "userId": 1,
  "title": "Tarea de prueba",
  "completed": false
}
```

### Crear un usuario

```json
{
  "name": "Usuario de prueba",
  "username": "usuario.prueba",
  "email": "usuario@example.com",
  "address": {
    "street": "Av. Principal 123",
    "suite": "Departamento 1",
    "city": "Santiago",
    "zipcode": "8320000",
    "geo": {
      "lat": "-33.4489",
      "lng": "-70.6693"
    }
  },
  "phone": "999999999",
  "website": "example.com",
  "company": {
    "name": "Empresa de prueba",
    "catchPhrase": "Soluciones digitales",
    "bs": "Tecnología"
  }
}
```

## Validación de respuestas HTTP

Los módulos de negocio validan que las respuestas se encuentren dentro del rango HTTP 2xx.

Se aceptan respuestas como:

```text
200 OK
201 Created
204 No Content
```

Las respuestas fuera del rango 2xx generan un error controlado con el código HTTP correspondiente.

## Pruebas manuales recomendadas

Para cada recurso se recomienda probar:

1. GET para listar todos.
2. GET por ID usando el valor `1`.
3. POST con datos válidos.
4. PUT usando el ID `1`.
5. DELETE usando el ID `1`.
6. Opción inválida, por ejemplo `99`.
7. ID inválido, por ejemplo `abc`.
8. ID inexistente, por ejemplo `99999`.
9. Campos obligatorios vacíos.
10. Valor inválido para el campo `completed`.

JsonPlaceholder es una API de prueba. Las operaciones POST, PUT y DELETE devuelven respuestas simuladas. Los cambios no necesariamente quedan almacenados de forma permanente en el servicio.

## Pruebas automáticas

Para ejecutar todas las pruebas:

```powershell
python -m pytest -q
```

Para revisar errores de sintaxis:

```powershell
python -m compileall -q api auxiliares datos negocio presentacion integraciones
```

Para ejecutar únicamente las pruebas de la API:

```powershell
python -m pytest tests/test_api.py -q
```

## API FastAPI del sistema de vehículos

Para iniciar la API REST propia:

```powershell
uvicorn api.app:app --reload
```

La documentación interactiva estará disponible en:

```text
http://127.0.0.1:8000/docs
```

La verificación de salud estará disponible en:

```text
http://127.0.0.1:8000/api/v1/salud
```

## Endpoints principales del sistema de vehículos

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/v1/vehiculos` | Listar vehículos |
| GET | `/api/v1/vehiculos/{id}` | Consultar un vehículo |
| POST | `/api/v1/vehiculos` | Crear un vehículo |
| PUT | `/api/v1/vehiculos/{id}` | Actualizar un vehículo |
| DELETE | `/api/v1/vehiculos/{id}` | Eliminar un vehículo |
| GET | `/api/v1/vehiculos/{id}/mantenciones` | Consultar historial |
| POST | `/api/v1/mantenciones` | Registrar una mantención |
| GET | `/api/v1/mantenciones/pendientes` | Listar mantenciones pendientes |
| PATCH | `/api/v1/mantenciones/{id}/completar` | Completar una mantención |
| GET | `/api/v1/catalogos` | Consultar catálogos |

## Base de datos MySQL

El sistema original utiliza MySQL y Peewee.

Los scripts SQL principales se encuentran en:

```text
datos/sql/
```

Scripts disponibles:

```text
01_esquema_mysql.sql
02_datos_demo.sql
03_alter_tabla_usuarios.sql
04_migracion_imagen_url.sql
05_jsonplaceholder_create_db.sql
06_jsonplaceholder_ddl.sql
07_jsonplaceholder_create_user.sql
```

Para utilizar únicamente el cliente de JsonPlaceholder no es necesario ejecutar los scripts SQL ni iniciar MySQL.

No se deben publicar credenciales ni archivos `.env`.

## Imágenes

Las imágenes de los vehículos se manejan mediante direcciones URL.

El sistema:

- Guarda la URL de la imagen.
- Devuelve la URL en las respuestas.
- No guarda imágenes binarias.
- No sube archivos de imagen al repositorio.
- No descarga automáticamente las imágenes.

## Sistema original de consola

El código original del sistema de vehículos se conserva en:

```text
consola.py
```

El menú de la Evaluación 4 se encuentra en:

```text
presentacion/menu_api.py
```

La ejecución principal de la Evaluación 4 se realiza mediante:

```powershell
python main.py
```

## Repositorio remoto

Repositorio oficial:

```text
https://github.com/Constanza561/Control_vehiculos_API
```

Rama de trabajo de la Evaluación 4:

```text
https://github.com/Constanza561/Control_vehiculos_API/tree/evaluacion-4
```

Antes de entregar, verifica que los cambios estén fusionados en la rama `main` si el docente revisará la rama principal.

## Seguridad

No subir al repositorio:

```text
.env
.venv/
__pycache__/
*.pyc
```

Antes de hacer commit, revisa los cambios con:

```powershell
git status
git diff
```

Para guardar y subir los cambios:

```powershell
git add README.md
git commit -m "Actualiza README para Evaluacion 4"
git push origin evaluacion-4
```
