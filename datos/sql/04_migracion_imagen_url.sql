USE control_vehiculos;

-- Ejecutar solo si la base existente aún no tiene esta columna.
ALTER TABLE vehiculos
    ADD COLUMN imagen_url VARCHAR(2048) NULL
    COMMENT 'Referencia URL de imagen externa; nunca almacena binarios';
