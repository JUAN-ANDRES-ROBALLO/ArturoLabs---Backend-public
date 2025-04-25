-- Script para crear la base de datos CN

  
-- Usar la base de datos CN
\c ArturoLabsDB

-- Tabla Tutor
CREATE TABLE IF NOT EXISTS Tutor (
    CI INT PRIMARY KEY,
    Nombre VARCHAR(100) NOT NULL,
    Apellido VARCHAR(100) NOT NULL,
    Fec_Nac DATE NOT NULL,
    sexo CHAR(1) NOT NULL,
    Calle VARCHAR(100),
    num_puer VARCHAR(10),
    Localidad VARCHAR(100),
    email VARCHAR(100),
    Telefono VARCHAR(20)
);

-- Tabla Niño
CREATE TABLE IF NOT EXISTS Niño (
    CI INT PRIMARY KEY,
    Nombre VARCHAR(100) NOT NULL,
    Apellido VARCHAR(100) NOT NULL,
    Fec_Nac DATE NOT NULL,
    sexo CHAR(1) NOT NULL,
    nacionalidad VARCHAR(100) NOT NULL
);

-- Tabla Contraseña
CREATE TABLE IF NOT EXISTS Contraseña (
    Tutor_CI INT PRIMARY KEY,
    pass VARCHAR(255) NOT NULL,
    fec_set DATE NOT NULL,
    fec_cad DATE,
    FOREIGN KEY (Tutor_CI) REFERENCES Tutor(CI)
);

-- Tabla Responsable (Tabla de unión para la relación N:M entre Tutor y Niño)
CREATE TABLE IF NOT EXISTS Responsable (
    Tutor_CI INT NOT NULL,
    Niño_CI INT NOT NULL,
    PRIMARY KEY (Tutor_CI, Niño_CI),
    FOREIGN KEY (Tutor_CI) REFERENCES Tutor(CI) ON DELETE CASCADE,
    FOREIGN KEY (Niño_CI) REFERENCES Niño(CI) ON DELETE CASCADE
);

-- Constraints CHECK para fechas razonables (ejemplo básico)
ALTER TABLE Tutor
ADD CONSTRAINT CHK_Tutor_FecNac CHECK (Fec_Nac <= CURRENT_DATE);

ALTER TABLE Niño
ADD CONSTRAINT CHK_Niño_FecNac CHECK (Fec_Nac <= CURRENT_DATE);

ALTER TABLE Contraseña
ADD CONSTRAINT CHK_Contraseña_FecSet CHECK (fec_set <= CURRENT_TIMESTAMP);

ALTER TABLE Contraseña
ADD CONSTRAINT CHK_Contraseña_FecCad CHECK (fec_cad >= fec_set OR fec_cad IS NULL);