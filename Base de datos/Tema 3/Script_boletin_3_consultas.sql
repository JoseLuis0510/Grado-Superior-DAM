-- Creación de la tabla de Departamentos
CREATE TABLE Departamentos (
    id_depto INT PRIMARY KEY,
    nombre_depto VARCHAR(50),
    ubicacion VARCHAR(50)
);

-- Creación de la tabla de Empleados
CREATE TABLE Empleados (
    id_empleado INT PRIMARY KEY,
    nombre VARCHAR(50),
    apellido VARCHAR(50),
    id_depto INT, -- Clave Foránea a Departamentos
    manager_id INT -- Clave Foránea a sí misma (para jefes)
);

-- Inserción de datos
INSERT INTO Departamentos (id_depto, nombre_depto, ubicacion) VALUES
(10, 'Tecnología', 'Edificio A'),
(20, 'Ventas', 'Edificio B'),
(30, 'Marketing', 'Edificio A'),
(40, 'Innovación', 'Edificio C');

INSERT INTO Empleados (id_empleado, nombre, apellido, id_depto, manager_id) VALUES
(1, 'Ana', 'Torres', 10, NULL), -- Directora, sin jefe
(2, 'Luis', 'Gómez', 10, 1),
(3, 'Sofía', 'Castro', 10, 2),
(4, 'Carlos', 'Ruiz', 20, 1),
(5, 'María', 'Jiménez', 20, 4),
(6, 'Pedro', 'Navarro', NULL, 4);


CREATE TABLE Proyectos (
    nombre_proyecto VARCHAR(50)
);

CREATE TABLE Roles (
    nombre_rol VARCHAR(50)
);

INSERT INTO Proyectos (nombre_proyecto) VALUES
('Proyecto Phoenix'),
('Proyecto Titán');

INSERT INTO Roles (nombre_rol) VALUES
('Jefe de Proyecto'),
('Analista'),
('Desarrollador');
