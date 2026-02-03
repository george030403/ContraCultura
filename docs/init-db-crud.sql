-- =============================================================================
-- Script de inicializacion - CRUD Productos ContraCultura
-- Taller Acceso a Datos - SQL Directo (sin ORM)
-- =============================================================================

-- Crear base de datos si no existe
CREATE DATABASE IF NOT EXISTS contracultura 
    CHARACTER SET utf8mb4 
    COLLATE utf8mb4_unicode_ci;

USE contracultura;

-- -----------------------------------------------------------------------------
-- Tabla: productos
-- Descripcion: Catalogo de productos de la tienda ContraCultura
-- -----------------------------------------------------------------------------
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS productos;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(200) NOT NULL,
    descripcion TEXT,
    categoria VARCHAR(100) NOT NULL,
    precio DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    artista VARCHAR(150),
    genero VARCHAR(100),
    anio_lanzamiento INT,
    formato VARCHAR(50),
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_categoria (categoria),
    INDEX idx_artista (artista),
    INDEX idx_genero (genero),
    INDEX idx_activo (activo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- Datos de ejemplo
-- -----------------------------------------------------------------------------
INSERT INTO productos (nombre, descripcion, categoria, precio, stock, artista, genero, anio_lanzamiento, formato, activo) VALUES
('Nevermind', 'Segundo album de estudio de Nirvana. Incluye Smells Like Teen Spirit.', 'vinilo', 34.99, 15, 'Nirvana', 'Grunge', 1991, 'LP', TRUE),
('London Calling', 'Album doble de The Clash, considerado uno de los mejores discos de rock.', 'vinilo', 39.99, 8, 'The Clash', 'Punk Rock', 1979, '2xLP', TRUE),
('Unknown Pleasures', 'Album debut de Joy Division con su iconica portada.', 'vinilo', 29.99, 12, 'Joy Division', 'Post-Punk', 1979, 'LP', TRUE),
('The Dark Side of the Moon', 'Obra maestra conceptual de Pink Floyd.', 'vinilo', 44.99, 6, 'Pink Floyd', 'Rock Progresivo', 1973, 'LP', TRUE),
('OK Computer', 'Tercer album de Radiohead, un hito del rock alternativo.', 'vinilo', 36.99, 10, 'Radiohead', 'Rock Alternativo', 1997, 'LP', TRUE),
('Hybrid Theory', 'Album debut de Linkin Park. Nu Metal clasico.', 'cd', 14.99, 25, 'Linkin Park', 'Nu Metal', 2000, 'CD', TRUE),
('American Idiot', 'Opera rock de Green Day, critica social americana.', 'cd', 12.99, 20, 'Green Day', 'Punk Rock', 2004, 'CD', TRUE),
('Is This It', 'Album debut de The Strokes que revitalizo el rock.', 'cd', 11.99, 18, 'The Strokes', 'Indie Rock', 2001, 'CD', TRUE),
('In Utero', 'Tercer y ultimo album de estudio de Nirvana.', 'cassette', 15.99, 5, 'Nirvana', 'Grunge', 1993, 'Cassette', TRUE),
('Doolittle', 'Segundo album de Pixies, influyente en el rock alternativo.', 'cassette', 13.99, 7, 'Pixies', 'Rock Alternativo', 1989, 'Cassette', TRUE),
('Camiseta Joy Division - Unknown Pleasures', 'Camiseta negra con el iconico diseno de ondas. Talla M.', 'merchandising', 24.99, 30, 'Joy Division', NULL, NULL, 'Talla M', TRUE),
('Camiseta Nirvana - Smiley', 'Camiseta clasica con el logo smiley de Nirvana. Talla L.', 'merchandising', 22.99, 25, 'Nirvana', NULL, NULL, 'Talla L', TRUE),
('Parche The Clash', 'Parche bordado con logo de The Clash para chaqueta.', 'merchandising', 5.99, 50, 'The Clash', NULL, NULL, 'Parche', TRUE),
('Poster Ramones - Logo', 'Poster 60x90cm con el clasico logo de Ramones.', 'poster', 9.99, 40, 'Ramones', 'Punk Rock', NULL, '60x90cm', TRUE),
('Poster Pink Floyd - The Wall', 'Poster artistico de The Wall. 70x100cm.', 'poster', 12.99, 35, 'Pink Floyd', 'Rock Progresivo', NULL, '70x100cm', TRUE),
('Abbey Road (Descatalogado)', 'Edicion especial descatalogada.', 'vinilo', 99.99, 0, 'The Beatles', 'Rock', 1969, 'LP', FALSE);

SELECT 'Base de datos creada correctamente' AS mensaje;
SELECT COUNT(*) AS total_productos FROM productos;
SELECT categoria, COUNT(*) AS cantidad FROM productos GROUP BY categoria;
