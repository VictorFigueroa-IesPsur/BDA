#!/usr/bin/env python3
# Script para generar 10.000 registros para HBase

OUTPUT_FILE = "inserts_10000.txt"
TOTAL_RECORDS = 10000
TABLE_NAME = "test"
COLUMN_FAMILY = "cf"
COLUMN_QUALIFIER = "data"

print(f"Generando {TOTAL_RECORDS} comandos 'put' en '{OUTPUT_FILE}'...")

with open(OUTPUT_FILE, "w", buffering=1024 * 1024) as f:
    for i in range(1, TOTAL_RECORDS + 1):
        # Clave correlativa formateada (row_00001 ... row_10000)
        row_key = f"row_{i:05d}"
        # Carga útil de ejemplo
        val = f"payload_simulated_data_block_{i:05d}_test_value"
        f.write(f"put '{TABLE_NAME}', '{row_key}', '{COLUMN_FAMILY}:{COLUMN_QUALIFIER}', '{val}'\n")

print("Archivo generado exitosamente.")