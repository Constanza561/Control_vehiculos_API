# Política de imágenes

El proyecto no incluye imágenes binarias dentro del repositorio. Para evitar aumentar innecesariamente el tamaño del proyecto, cada vehículo puede guardar una referencia `imagen_url` hacia un recurso externo autorizado.

La API valida y conserva la URL en `vehiculos.imagen_url`. Se recomienda usar imágenes con licencia compatible, HTTPS y proveedores estables. El endpoint `POST /api/v1/vehiculos/{id_vehiculo}/imagen` permite validar una referencia; para asociarla permanentemente se utiliza el campo `imagen_url` al crear o actualizar el vehículo.
