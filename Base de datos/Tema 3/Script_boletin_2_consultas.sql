CREATE TABLE Empleados (
    id_empleado INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    apellido VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    telefono VARCHAR(20),
    fecha_contratacion DATE,
    puesto_id VARCHAR(10),
    salario DECIMAL(10, 2),
    comision_pct DECIMAL(4, 2),
    manager_id INT,
    departamento_id INT
);


INSERT INTO Empleados (nombre, apellido, email, telefono, fecha_contratacion, puesto_id, salario, comision_pct, manager_id, departamento_id) VALUES
('Carlos', 'Sánchez', 'carlos.sanchez@empresa.com', '611223344', '2020-01-15', 'TI_PROG', 45000.00, 0.10, 100, 60),
('Ana', 'García', 'ana.garcia@empresa.com', '622334455', '2019-03-12', 'RH_REP', 38000.00, NULL, 101, 30),
('Luisa', 'Fernández', 'luisa.fernandez@empresa.com', '633445566', '2020-08-22', 'MKT_ASOC', 42000.00, 0.15, 102, 70),
('Javier', 'Rodríguez', 'javier.r@empresa.com', '644556677', '2018-05-30', 'VENT_REP', 50000.00, 0.25, 103, 80),
('Sofía', 'López', 'sofia.lopez@empresa.com', '655667788', '2021-11-10', 'TI_PROG', 48000.00, 0.10, 100, 60),
('Miguel', 'Martínez', 'miguel.m@empresa.com', '666778899', '2022-02-20', 'VENT_REP', 49000.00, 0.20, 103, 80),
('Elena', 'Gómez', 'elena.gomez@empresa.com', '677889900', '2017-07-19', 'AD_ASIST', 35000.00, NULL, 101, 10),
('David', 'Pérez', 'david.perez@empresa.com', '688990011', '2023-01-05', 'MKT_ESP', 55000.00, 0.18, 102, 70),
('Laura', 'Jiménez', 'laura.j@empresa.com', '699001122', '2019-09-01', 'TI_ANAL', 60000.00, NULL, 100, 60),
('Andrés', 'Ruiz', 'andres.ruiz@empresa.com', '600112233', '2022-06-15', 'VENT_MGR', 75000.00, 0.30, NULL, 80),
('Sara', 'García', 'sara.garcia@empresa.com', '612345678', '2021-04-25', 'RH_REP', 40000.00, NULL, 101, 30);

