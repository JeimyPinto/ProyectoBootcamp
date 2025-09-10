import pandas as pd
import os

# Usar el archivo CSV creado con los datos de instituciones
csv_path = os.path.join(os.path.dirname(__file__), "instituciones_raw.csv")

# ================= PASO 1: Extracción de información desde la fuente oficial =================
print("Cargando datos desde archivo CSV local...")
df = pd.read_csv(csv_path)

# ================= PASO 2: Definición de encabezados de columnas =================
# Tomar la primera fila como encabezados si es necesario
# (Esto se hace automáticamente si los encabezados están en la primera fila)
print("Columnas detectadas:", df.columns.tolist())

# ================= PASO 3: Eliminación de columnas irrelevantes =================
cols_to_drop = ["RECTOR", "CORR. ELECT."]
# Verificar qué columnas existen antes de eliminar
existing_cols_to_drop = [col for col in cols_to_drop if col in df.columns]
if existing_cols_to_drop:
    df = df.drop(columns=existing_cols_to_drop)
    print(f"Columnas eliminadas: {existing_cols_to_drop}")

# ================= PASO 4: Completar valores faltantes en la columna ZONA =================
if "ZONA" in df.columns:
    # Calcular la moda (valor más frecuente) en la columna ZONA
    moda_zona = df["ZONA"].mode()[0] if not df["ZONA"].mode().empty else "RURAL"
    print(f"Moda de la columna ZONA: {moda_zona}")
    
    # Rellenar valores faltantes con la moda
    df["ZONA"] = df["ZONA"].fillna(moda_zona)
    print(f"Valores faltantes en ZONA completados con: {moda_zona}")

# ================= PASO 5: Normalización y separación de valores múltiples en la columna ZONA =================
if "ZONA" in df.columns:
    # Crear una lista para almacenar todas las filas expandidas
    expanded_rows = []
    
    for index, row in df.iterrows():
        zona_value = str(row["ZONA"])
        
        # Si la zona contiene múltiples valores separados por "-"
        if "-" in zona_value:
            zonas = zona_value.split("-")
            # Crear una fila para cada zona
            for zona in zonas:
                new_row = row.copy()
                new_row["ZONA"] = zona.strip()
                expanded_rows.append(new_row)
        else:
            # Si no hay múltiples valores, mantener la fila original
            expanded_rows.append(row)
    
    # Crear un nuevo DataFrame con las filas expandidas
    df = pd.DataFrame(expanded_rows).reset_index(drop=True)
    print("Valores múltiples en ZONA separados correctamente")

# ================= PASO 6: Depuración de nombres en la columna INSTITUCIÓN EDUCATIVA =================
# ================= PASO 6: Depuración de nombres en la columna INSTITUCIÓN EDUCATIVA =================
if "INSTITUCION EDUCATIVA" in df.columns:
    # Eliminar el prefijo "INSTITUCIÓN EDUCATIVA" o "INSTITUCION EDUCATIVA"
    df["INSTITUCION EDUCATIVA"] = df["INSTITUCION EDUCATIVA"].str.replace(
        r"^INSTITUCI[OÓ]N EDUCATIVA\s+", "", regex=True
    )
    df["INSTITUCION EDUCATIVA"] = df["INSTITUCION EDUCATIVA"].str.replace(
        r"^INST\. EDUC\.\s+", "", regex=True
    )
    df["INSTITUCION EDUCATIVA"] = df["INSTITUCION EDUCATIVA"].str.replace(
        r"^I\.E\.\s+", "", regex=True
    )
    print("Prefijos eliminados de la columna INSTITUCION EDUCATIVA")

# ================= PASO 7: Renombrar columna VALOR a ZONA (si existe) =================
if "VALOR" in df.columns:
    df = df.rename(columns={"VALOR": "ZONA"})
    print("Columna VALOR renombrada a ZONA")

# Mostrar el resultado final
print("\n=== DATASET LIMPIO ===")
print(f"Forma del dataset: {df.shape}")
print("\nColumnas finales:", df.columns.tolist())
print("\nPrimeras filas:")
print(df.head(10))

# Mostrar estadísticas de la columna ZONA
if "ZONA" in df.columns:
    print("\nDistribución de ZONA:")
    print(df["ZONA"].value_counts())

# Guardar el dataset limpio
output_path = os.path.join(os.path.dirname(__file__), "instituciones_limpias.csv")
df.to_csv(output_path, index=False)
print(f"\nDataset limpio guardado en: {output_path}")
