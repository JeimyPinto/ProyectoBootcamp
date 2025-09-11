"""
Script de limpieza para el archivo de instituciones educativas.
Procesa datos de directorio institucional con separación de zonas múltiples,
imputación de valores faltantes y estandarización de nombres.
"""

import pandas as pd
import sys
import os

# Agregar el directorio utils al path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from data_utils import get_data_path, standardize_institution_names, split_multiple_zones

def main():
    print("="*60)
    print("SCRIPT DE LIMPIEZA DE INSTITUCIONES EDUCATIVAS")
    print("="*60)
    
    operations = []
    
    # ================= PASO 1: Carga de datos =================
    file_path = get_data_path("instituciones_raw.csv", "raw")
    df = pd.read_csv(file_path, encoding="utf-8")
    operations.append(f"Datos cargados desde: {file_path}")
    print(f"Archivo cargado: {file_path}")
    print(f"Filas iniciales: {len(df)}")
    print(f"Columnas iniciales: {len(df.columns)}")
    
    # ================= PASO 2: Eliminación de columnas irrelevantes =================
    cols_to_drop = ["RECTOR", "CORR. ELECT."]
    existing_cols_to_drop = [col for col in cols_to_drop if col in df.columns]
    if existing_cols_to_drop:
        df = df.drop(columns=existing_cols_to_drop)
        operations.append(f"Eliminadas columnas: {existing_cols_to_drop}")
        print(f"Columnas eliminadas: {existing_cols_to_drop}")
    
    # ================= PASO 3: Separación de zonas múltiples =================
    if "ZONA" in df.columns:
        df = split_multiple_zones(df, "ZONA", separator="-")
        operations.append("Zonas múltiples separadas en filas individuales")
        print("Zonas múltiples procesadas")
    
    # ================= PASO 4: Imputación de valores faltantes =================
    # Completar valores faltantes en ZONA con la moda
    if "ZONA" in df.columns:
        moda_zona = df["ZONA"].mode()[0] if not df["ZONA"].mode().empty else "RURAL"
        df["ZONA"] = df["ZONA"].fillna(moda_zona)
        operations.append(f"Valores faltantes en ZONA completados con: {moda_zona}")
        print(f"Valores faltantes en ZONA completados con: {moda_zona}")
    
    # ================= PASO 5: Estandarización de nombres =================
    # Buscar la columna de instituciones (puede tener diferentes nombres)
    institution_column = None
    possible_names = ["INSTITUCION EDUCATIVA", "NOMBRE_INSTITUCION", "INSTITUCIÓN EDUCATIVA"]
    for name in possible_names:
        if name in df.columns:
            institution_column = name
            break
    
    if institution_column:
        df = standardize_institution_names(df, institution_column)
        operations.append(f"Nombres de instituciones estandarizados en columna: {institution_column}")
        print(f"Nombres estandarizados en columna: {institution_column}")
    
    # ================= PASO 6: Renombrar columnas si es necesario =================
    if "VALOR" in df.columns and "ZONA" not in df.columns:
        df = df.rename(columns={"VALOR": "ZONA"})
        operations.append("Columna VALOR renombrada a ZONA")
        print("Columna VALOR renombrada a ZONA")
    
    # ================= PASO 7: Mostrar estadísticas =================
    print("\n=== ESTADÍSTICAS DEL DATASET LIMPIO ===")
    print(f"Forma del dataset: {df.shape}")
    
    if "ZONA" in df.columns:
        print("\nDistribución de ZONA:")
        zona_counts = df["ZONA"].value_counts()
        for zona, count in zona_counts.items():
            print(f"  {zona}: {count}")
    
    # ================= PASO 8: Guardado del archivo limpio =================
    output_path = get_data_path("instituciones_limpio.csv", "processed")
    df.to_csv(output_path, index=False, encoding="utf-8")
    operations.append(f"Archivo guardado en: {output_path}")
    print(f"\nArchivo limpio guardado en: {output_path}")
    
    # ================= PASO 9: Resumen del proceso =================
    print("\n" + "="*60)
    print("RESUMEN DEL PROCESO DE LIMPIEZA")
    print("="*60)
    for i, operation in enumerate(operations, 1):
        print(f"{i}. {operation}")
    print(f"\nFilas finales: {len(df)}")
    print(f"Columnas finales: {len(df.columns)}")
    print("="*60)

if __name__ == "__main__":
    main()
