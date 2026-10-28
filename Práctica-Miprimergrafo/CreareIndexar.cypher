// Asegurar que cada ciudad tenga un nombre único
CREATE CONSTRAINT ciudad_nombre_unico IF NOT EXISTS
FOR (c:Ciudad)
REQUIRE c.nombre IS UNIQUE;

// Crear índice en la propiedad distancia de las carreteras para optimizar consultas de peso
CREATE INDEX carretera_distancia_idx IF NOT EXISTS
FOR ()-[r:CONECTA_CON]-()
ON (r.distancia);