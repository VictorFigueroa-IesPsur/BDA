// 1. Cargar ciudades desde Ciudades.csv
LOAD CSV WITH HEADERS FROM 'https://raw.githubusercontent.com/VictorFigueroa-IesPsur/BDA/86467aa5883ceaa8d3386c9db75b87833c81b851/Pr%C3%A1ctica-Miprimergrafo/Ciudades.csv' AS row
MERGE (:Ciudad {nombre: trim(row.nombre)});

// 2. Cargar carreteras desde Carreteras.csv
LOAD CSV WITH HEADERS FROM 'https://raw.githubusercontent.com/VictorFigueroa-IesPsur/BDA/86467aa5883ceaa8d3386c9db75b87833c81b851/Pr%C3%A1ctica-Miprimergrafo/Carreteras.csv' AS row
MATCH (c1:Ciudad {nombre: trim(row.origen)})
MATCH (c2:Ciudad {nombre: trim(row.destino)})
MERGE (c1)-[:CONECTA_CON {distancia: toInteger(row.distancia)}]-(c2);