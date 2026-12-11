CREATE USER IF NOT EXISTS 'jsonplaceholder_app'@'localhost'
    IDENTIFIED BY 'CAMBIAR_ESTA_CLAVE';

GRANT ALL PRIVILEGES ON jsonplaceholder.*
    TO 'jsonplaceholder_app'@'localhost';

FLUSH PRIVILEGES;

-- Cambia CAMBIAR_ESTA_CLAVE antes de usar este script en un entorno real.
