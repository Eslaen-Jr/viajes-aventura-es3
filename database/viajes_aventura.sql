-- =====================================================================
--  Base de datos del sistema "Viajes Aventura"
--  Basada en el modelo entidad-relación (informe/02_modelado.md, 2.3)
--  Probada en MariaDB / MySQL de XAMPP, administrado con phpMyAdmin.
--
--  Se ejecuta por partes desde la pestaña "SQL" de phpMyAdmin:
--    PARTE 1: crear la base de datos
--    PARTE 2: crear las tablas
--    PARTE 3: crear el usuario de la aplicación (permisos mínimos)
--    PARTE 4: datos de prueba
-- =====================================================================


-- ---------------------------------------------------------------------
-- PARTE 1: Base de datos
-- utf8mb4 guarda cualquier carácter (tildes, ñ, emojis).
-- ---------------------------------------------------------------------
CREATE DATABASE IF NOT EXISTS viajes_aventura
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_spanish_ci;

USE viajes_aventura;


-- ---------------------------------------------------------------------
-- PARTE 2: Tablas
-- ENGINE=InnoDB es obligatorio: es el motor que soporta claves
-- foráneas y transacciones (RNF-09).
-- Se crean en orden: primero las tablas a las que otras apuntan.
-- ---------------------------------------------------------------------

-- Datos comunes de clientes y administradores (superclase Usuario).
CREATE TABLE usuarios (
    id_usuario      INT AUTO_INCREMENT PRIMARY KEY,
    nombre          VARCHAR(50)  NOT NULL,
    apellido        VARCHAR(50)  NOT NULL,
    correo          VARCHAR(100) NOT NULL,
    password_hash   CHAR(64)     NOT NULL,   -- PBKDF2-SHA256 en hexadecimal (RNF-01)
    salt            CHAR(32)     NOT NULL,   -- 16 bytes aleatorios en hexadecimal
    rol             ENUM('CLIENTE','ADMIN') NOT NULL,
    fecha_registro  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_usuarios_correo UNIQUE (correo)          -- RN-06
) ENGINE=InnoDB;

-- Datos propios del cliente (subclase Cliente). Relación 1 a 0..1.
CREATE TABLE clientes (
    id_usuario  INT PRIMARY KEY,
    telefono    VARCHAR(15) NOT NULL,
    CONSTRAINT fk_clientes_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuarios (id_usuario) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE destinos (
    id_destino   INT AUTO_INCREMENT PRIMARY KEY,
    nombre       VARCHAR(80)   NOT NULL,
    pais         VARCHAR(60)   NOT NULL,
    ciudad       VARCHAR(60)   NOT NULL,
    descripcion  VARCHAR(255)  NOT NULL,
    costo_base   DECIMAL(10,2) NOT NULL,
    CONSTRAINT ck_destinos_costo CHECK (costo_base >= 0)
) ENGINE=InnoDB;

-- El costo del paquete NO se guarda: se calcula desde sus destinos (RN-05).
-- La regla "fecha de inicio futura" se valida en el código, porque
-- un CHECK no puede usar la fecha actual.
CREATE TABLE paquetes (
    id_paquete    INT AUTO_INCREMENT PRIMARY KEY,
    nombre        VARCHAR(100) NOT NULL,
    descripcion   VARCHAR(255) NOT NULL,
    fecha_inicio  DATE         NOT NULL,
    fecha_fin     DATE         NOT NULL,
    cupos         INT          NOT NULL,
    CONSTRAINT ck_paquetes_cupos  CHECK (cupos >= 0),                -- RN-01
    CONSTRAINT ck_paquetes_fechas CHECK (fecha_fin >= fecha_inicio)  -- RN-03
) ENGINE=InnoDB;

-- Tabla intermedia de la relación muchos a muchos paquete <-> destino.
CREATE TABLE paquete_destino (
    id_paquete  INT NOT NULL,
    id_destino  INT NOT NULL,
    PRIMARY KEY (id_paquete, id_destino),
    CONSTRAINT fk_pd_paquete FOREIGN KEY (id_paquete)
        REFERENCES paquetes (id_paquete) ON DELETE CASCADE,
    CONSTRAINT fk_pd_destino FOREIGN KEY (id_destino)
        REFERENCES destinos (id_destino) ON DELETE RESTRICT       -- RN-02
) ENGINE=InnoDB;

CREATE TABLE reservas (
    id_reserva          INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente          INT           NOT NULL,
    id_paquete          INT           NOT NULL,
    fecha_reserva       DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    cantidad_pasajeros  INT           NOT NULL,
    total               DECIMAL(12,2) NOT NULL,   -- precio pagado en ese momento
    estado              ENUM('CONFIRMADA','CANCELACION_SOLICITADA','CANCELADA')
                        NOT NULL DEFAULT 'CONFIRMADA',            -- RN-07
    CONSTRAINT ck_reservas_pasajeros CHECK (cantidad_pasajeros > 0),
    CONSTRAINT ck_reservas_total     CHECK (total >= 0),
    CONSTRAINT fk_reservas_cliente FOREIGN KEY (id_cliente)
        REFERENCES clientes (id_usuario) ON DELETE RESTRICT,
    CONSTRAINT fk_reservas_paquete FOREIGN KEY (id_paquete)
        REFERENCES paquetes (id_paquete) ON DELETE RESTRICT       -- RN-04
) ENGINE=InnoDB;


-- ---------------------------------------------------------------------
-- PARTE 3: Usuario de la aplicación (principio de mínimo privilegio)
-- El programa NO se conecta como root: usa un usuario que solo puede
-- leer y modificar datos de esta base, sin poder borrar tablas ni
-- tocar otras bases. Su contraseña va en el archivo .env (RNF-04).
-- Reemplazar CAMBIAR_ESTA_CLAVE por una contraseña propia antes de ejecutar.
-- ---------------------------------------------------------------------
CREATE USER IF NOT EXISTS 'viajes_app'@'localhost' IDENTIFIED BY 'CAMBIAR_ESTA_CLAVE';
GRANT SELECT, INSERT, UPDATE, DELETE ON viajes_aventura.* TO 'viajes_app'@'localhost';
FLUSH PRIVILEGES;


-- ---------------------------------------------------------------------
-- PARTE 4: Datos de prueba
-- Los usuarios NO se insertan aquí: su contraseña debe guardarse con
-- hash y salt, y eso lo genera el programa en Python (clase Seguridad).
-- El primer administrador se crea con el script codigo/crear_admin.py.
-- ---------------------------------------------------------------------
INSERT INTO destinos (nombre, pais, ciudad, descripcion, costo_base) VALUES
    ('Torres del Paine',  'Chile',     'Puerto Natales', 'Parque nacional con trekking y glaciares',     250000),
    ('Desierto de Atacama','Chile',    'San Pedro de Atacama', 'Valle de la Luna, géiseres y salares',  180000),
    ('Machu Picchu',      'Perú',      'Cusco',          'Ciudadela inca y Valle Sagrado',              320000),
    ('Bariloche',         'Argentina', 'San Carlos de Bariloche', 'Lagos, montañas y centro de esquí',  210000),
    ('Salar de Uyuni',    'Bolivia',   'Uyuni',          'El salar más grande del mundo',               150000);
