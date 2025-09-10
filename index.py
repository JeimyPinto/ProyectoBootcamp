import pandas as pd

import os

# Ruta absoluta al archivo CSV dentro de la carpeta del script
csv_path = os.path.join(os.path.dirname(__file__), "Programa_conexión_total_del_Departamento_de_Caldas_20250901.csv")

df = pd.read_csv(csv_path)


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

# ================= PASO 2: Estandarización de valores numéricos =================

# Solo columnas de costos para limpieza y conversión
cost_cols = [
    "COSTO DE INSTALACIÓN (SIN IVA)",
    "COSTO DE INSTALACIÓN (CON IVA)",
    "COSTO DE SERVICIO (SIN IVA)",
    "COSTO DE SERVICIO (CON IVA)",
    "VALOR TOTAL"
]
for col in cost_cols:
    if col in df.columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.replace(" ", "", regex=False)
        )

# Conversión de tipos de datos solo para columnas de costos
for col in cost_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Limpieza y conversión de 'MATRICULA' y 'ANCHO DE BANDA /MB'
extra_num_cols = ["MATRICULA", "ANCHO DE BANDA /MB"]
for col in extra_num_cols:
    if col in df.columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.replace(" ", "", regex=False)
            # Si el archivo usa punto decimal, no se reemplaza. Si usa coma, agregar reemplazo aquí.
        )
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Estandarización de nombres en columna de instituciones
df["NOMBRE INSTITUCIÓN EDUCATIVA"] = df["NOMBRE INSTITUCIÓN EDUCATIVA"].replace(
    "INSTITUCION EDUCATIVA NUESTRA SENORA DEL ROSARIO",
    "INSTITUCION EDUCATIVA NUESTRA SEÑORA DEL ROSARIO"
)
df["NOMBRE INSTITUCIÓN EDUCATIVA"] = df["NOMBRE INSTITUCIÓN EDUCATIVA"].str.replace(
    r"^INSTITUCION EDUCATIVA\s+", "", regex=True
)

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