USE control_vehiculos;

-- Ejecutar una sola vez sobre la base que ya contiene la tabla usuarios.
-- Los usuarios existentes quedan con rol OPERADOR por defecto.
ALTER TABLE usuarios
    MODIFY COLUMN rut VARCHAR(12) NOT NULL,
    MODIFY COLUMN nombre VARCHAR(80) NOT NULL,
    MODIFY COLUMN correo VARCHAR(120) NOT NULL,
    MODIFY COLUMN password_hash VARCHAR(255) NOT NULL,
    ADD COLUMN rol VARCHAR(20) NOT NULL DEFAULT 'OPERADOR',
    ENGINE=InnoDB;

-- Después de iniciar sesión con una cuenta confiable, se puede promover
-- una cuenta a ADMINISTRADOR desde MySQL Workbench si la base ya tenía usuarios.
