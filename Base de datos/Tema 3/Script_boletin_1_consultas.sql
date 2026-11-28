CREATE TABLE Libros (
    id INT PRIMARY KEY AUTO_INCREMENT,
    titulo VARCHAR(100) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    genero VARCHAR(50),
    anio_publicacion INT,
    editorial VARCHAR(50),
    numero_paginas INT
);


INSERT INTO Libros (titulo, autor, genero, anio_publicacion, editorial, numero_paginas) VALUES
('Cien años de soledad', 'Gabriel García Márquez', 'Realismo Mágico', 1967, 'Sudamericana', 496),
('El Señor de los Anillos', 'J.R.R. Tolkien', 'Fantasía', 1954, 'Minotauro', 1178),
('1984', 'George Orwell', 'Ciencia Ficción', 1949, 'Debolsillo', 328),
('Un mundo feliz', 'Aldous Huxley', 'Ciencia Ficción', 1932, 'Debolsillo', 256),
('El amor en los tiempos del cólera', 'Gabriel García Márquez', 'Realismo Mágico', 1985, 'Sudamericana', 368),
('El Hobbit', 'J.R.R. Tolkien', 'Fantasía', 1937, 'Minotauro', 310),
('La Sombra del Viento', 'Carlos Ruiz Zafón', 'Novela Histórica', 2001, 'Planeta', 576),
('Dune', 'Frank Herbert', 'Ciencia Ficción', 1965, 'Acervo', 412),
('Orgullo y Prejuicio', 'Jane Austen', 'Novela Romántica', 1813, 'Alianza Editorial', 416),
('Crónica de una muerte anunciada', 'Gabriel García Márquez', 'Realismo Mágico', 1981, 'Bruguera', 128),
('El Silmarillion', 'J.R.R. Tolkien', 'Fantasía', 1977, 'Minotauro', 365),
('Fahrenheit 451', 'Ray Bradbury', 'Ciencia Ficción', 1953, 'Debolsillo', 192);

