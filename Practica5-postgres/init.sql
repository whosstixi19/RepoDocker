-- Script de inicializacion de la base de datos
-- Se ejecuta automaticamente al crear el contenedor por primera vez

CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email) VALUES
    ('Alice', 'alice@example.com'),
    ('Bob', 'bob@example.com'),
    ('Charlie', 'charlie@example.com');

-- Verificacion: listar usuarios insertados
SELECT 'init.sql ejecutado correctamente' AS mensaje;
SELECT COUNT(*) AS total_usuarios FROM usuarios;
