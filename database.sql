-- 1. Tabla de Servidores (Entidad principal)
CREATE TABLE Servidores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    ip TEXT,
    estado TEXT -- Ejemplo: 'Activo', 'Mantenimiento'
);

-- 2. Tabla de Componentes (Relación Hardware-Software)
CREATE TABLE Componentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    servidor_id INTEGER,
    tipo TEXT, -- CPU, RAM, Almacenamiento
    capacidad TEXT,
    FOREIGN KEY (servidor_id) REFERENCES Servidores(id)
);

-- 3. Tabla de Logs (Para la automatización)
CREATE TABLE Logs_Historial (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    evento TEXT,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-[span_4](start_span)- 4. TRIGGER [span_4](end_span)
-- Este trigger registra un mensaje automático cada vez que cambias un servidor
CREATE TRIGGER registro_cambios_servidor
AFTER UPDATE ON Servidores
BEGIN
    INSERT INTO Logs_Historial (evento) 
    VALUES ('Se detectó un cambio en el Servidor ID: ' || NEW.id);
END;