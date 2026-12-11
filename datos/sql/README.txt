Scripts MySQL de Control de Vehículos, Mantenciones y JsonPlaceholder.

Base del taller:
1. Ejecutar 01_esquema_mysql.sql.
2. Ejecutar 02_datos_demo.sql.
3. No ejecutar 03_alter_tabla_usuarios.sql sobre una base nueva.
4. Ejecutar 04_migracion_imagen_url.sql solo si corresponde a una base antigua.

Esquema de la guía docente JsonPlaceholder:
1. Ejecutar 05_jsonplaceholder_create_db.sql.
2. Ejecutar 06_jsonplaceholder_ddl.sql.
3. Ejecutar 07_jsonplaceholder_create_user.sql solo si se necesita un usuario MySQL separado. Cambiar su clave antes de usarlo.

El esquema JsonPlaceholder conserva las entidades de la guía:
Geo, Address, Company, User, Post, Comment, Album, Photo y Todo.
Sus módulos individuales están en datos/modelos/:
address.py, album.py, comment.py, company.py, geo.py, photo.py, post.py, todo.py y user.py.

La integración HTTP de JsonPlaceholder está en integraciones/jsonplaceholder.py.
Las operaciones GET, POST, PUT y DELETE se exponen desde la API en /api/v1/jsonplaceholder/posts.

El esquema del taller define la tabla usuarios con RUT y correo únicos, hash de contraseña y rol. No hay usuarios ni contraseñas precargadas. La aplicación registra el primer administrador solo cuando la tabla de usuarios está vacía.
