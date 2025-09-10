import pandas as pd
import os

print("=== INICIANDO SCRIPT DE LIMPIEZA ===")

# Usar el archivo CSV creado con los datos de instituciones
csv_path = os.path.join(os.path.dirname(__file__), "instituciones_raw.csv")
print(f"Ruta del archivo: {csv_path}")

# Cargar datos
print("Cargando datos...")
df = pd.read_csv(csv_path)
print(f"Datos cargados exitosamente. Forma: {df.shape}")
print(f"Columnas: {df.columns.tolist()}")

print("\n=== PROCESAMIENTO COMPLETADO ===")
