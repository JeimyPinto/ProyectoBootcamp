import pandas as pd
import os
import sys

# Agregar el directorio padre al path para importar utilidades
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_utils import (
    get_data_path, 
    clean_monetary_values, 
    standardize_institution_names,
    save_processed_data,
    print_processing_summary
)

# ================= CARGA DE DATOS =================
# Usar la función utilitaria para obtener la ruta del archivo
csv_path = get_data_path("Programa_conexión_total_del_Departamento_de_Caldas_20250901.csv", "raw")

print("=== INICIANDO LIMPIEZA DEL PROGRAMA CONEXIÓN TOTAL ===")
print(f"Cargando datos desde: {csv_path}")

df = pd.read_csv(csv_path)
original_shape = df.shape
operations = []

print(f"Datos cargados: {df.shape[0]} filas, {df.shape[1]} columnas")


# ================= PASO 1: Eliminación de columnas irrelevantes =================
cols_to_drop = [
    "AÑO",
    "CODMUNICIPIO",
    "COD DANE INSTITUCION",
    "CODIGO DANE SEDE",
    "DIRECCIÓN",
    "REUSO",
    "MESES DE SERVICIO",
    "FECHA INSTALACIÓN PROGRAMADA",
    "FECHA INICIO SERVICIO",
    "FECHA FIN SERVICIO",
    "TOTAL ALUMNOS AULA DE CLASE",
    "TOTAL ALUMNOS ADULTOS",
    "NÚMERO DEL CONTRATO",
]
df = df.drop(columns=cols_to_drop)
operations.append(f"Eliminadas {len(cols_to_drop)} columnas irrelevantes")
print(f"Columnas eliminadas: {len(cols_to_drop)}")

# ================= PASO 2: Estandarización de valores numéricos =================
# Columnas monetarias y numéricas para limpieza
numeric_cols = [
    "COSTO DE INSTALACIÓN (SIN IVA)",
    "COSTO DE INSTALACIÓN (CON IVA)",
    "COSTO DE SERVICIO (SIN IVA)",
    "COSTO DE SERVICIO (CON IVA)",
    "VALOR TOTAL",
    "MATRICULA",
    "ANCHO DE BANDA /MB"
]

df = clean_monetary_values(df, numeric_cols)
operations.append(f"Limpiados valores numéricos en {len(numeric_cols)} columnas")
print("Valores numéricos estandarizados")

# ================= PASO 3: Corrección puntual y estandarización de nombres =================
df = standardize_institution_names(df, "NOMBRE INSTITUCIÓN EDUCATIVA")

# Corrección específica
if "NOMBRE INSTITUCIÓN EDUCATIVA" in df.columns:
    df["NOMBRE INSTITUCIÓN EDUCATIVA"] = df["NOMBRE INSTITUCIÓN EDUCATIVA"].replace(
        "INSTITUCION EDUCATIVA NUESTRA SENORA DEL ROSARIO",
        "NUESTRA SEÑORA DEL ROSARIO"
    )
    operations.append("Nombres de instituciones estandarizados y corregidos")
    print("Nombres de instituciones educativas estandarizados")

# Mostrar las columnas y sus tipos de datos
print("\nColumnas y tipos de datos detectados por pandas:\n")
for col, dtype in zip(df.columns, df.dtypes):
    print(f"{col}: {dtype}")

# Mostrar datos después de la limpieza
print("\nDatos después de la limpieza:\n")
columnas_a_mostrar = [
    "MUNICIPIO",
    "NOMBRE INSTITUCIÓN EDUCATIVA",
    "NOMBRE SEDE EDUCATIVA",
    "ZONA",
    "TECNOLOGÍA ÚLTIMA MILLA",
    "ANCHO DE BANDA /MB",
    "COSTO DE INSTALACIÓN (SIN IVA)",
    "COSTO DE INSTALACIÓN (CON IVA)",
    "COSTO DE SERVICIO (SIN IVA)",
    "COSTO DE SERVICIO (CON IVA)",
    "VALOR TOTAL",
    "MATRICULA",
    "ESTADO SERVICIO"
]
print(df[columnas_a_mostrar].head())

# ================= PASO 4: Guardado del archivo limpio =================
output_path = get_data_path("conexion_total_limpio.csv", "processed")
df.to_csv(output_path, index=False, encoding="utf-8")
operations.append(f"Archivo guardado en: {output_path}")
print(f"\nArchivo limpio guardado en: {output_path}")

# ================= PASO 5: Resumen del proceso =================
print("\n" + "="*60)
print("RESUMEN DEL PROCESO DE LIMPIEZA")
print("="*60)
for i, operation in enumerate(operations, 1):
    print(f"{i}. {operation}")
print(f"\nFilas finales: {len(df)}")
print(f"Columnas finales: {len(df.columns)}")
print("="*60)