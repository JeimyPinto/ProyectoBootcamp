"""
Funciones utilitarias para el proyecto de análisis de brecha digital en Caldas.

Este módulo contiene funciones auxiliares que pueden ser reutilizadas
por los diferentes scripts de procesamiento de datos.
"""

import pandas as pd
import os
from typing import List, Dict, Any, Optional

def get_project_root() -> str:
    """
    Obtiene la ruta raíz del proyecto.
    
    Returns:
        str: Ruta absoluta al directorio raíz del proyecto
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Navegar dos niveles arriba desde src/utils
    project_root = os.path.dirname(os.path.dirname(current_dir))
    return project_root

def get_data_path(filename: str, data_type: str = "raw") -> str:
    """
    Construye la ruta completa a un archivo de datos.
    
    Args:
        filename (str): Nombre del archivo
        data_type (str): Tipo de datos ('raw', 'processed', 'external')
        
    Returns:
        str: Ruta completa al archivo
    """
    project_root = get_project_root()
    return os.path.join(project_root, "data", data_type, filename)

def clean_monetary_values(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
    """
    Limpia valores monetarios eliminando símbolos y convirtiendo a float.
    
    Args:
        df (pd.DataFrame): DataFrame a procesar
        columns (List[str]): Lista de columnas a limpiar
        
    Returns:
        pd.DataFrame: DataFrame con valores limpiados
    """
    df_copy = df.copy()
    
    for col in columns:
        if col in df_copy.columns:
            df_copy[col] = (
                df_copy[col]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.replace(" ", "", regex=False)
            )
            df_copy[col] = pd.to_numeric(df_copy[col], errors="coerce")
    
    return df_copy

def standardize_institution_names(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Estandariza nombres de instituciones educativas.
    
    Args:
        df (pd.DataFrame): DataFrame a procesar
        column (str): Nombre de la columna a estandarizar
        
    Returns:
        pd.DataFrame: DataFrame con nombres estandarizados
    """
    df_copy = df.copy()
    
    if column in df_copy.columns:
        # Eliminar prefijos comunes
        prefixes = [
            r"^INSTITUCI[OÓ]N EDUCATIVA\s+",
            r"^INST\. EDUC\.\s+",
            r"^I\.E\.\s+"
        ]
        
        for prefix in prefixes:
            df_copy[column] = df_copy[column].str.replace(prefix, "", regex=True)
    
    return df_copy

def split_multiple_zones(df: pd.DataFrame, zone_column: str = "ZONA") -> pd.DataFrame:
    """
    Separa registros con múltiples zonas (ej: URBANA-RURAL) en filas separadas.
    
    Args:
        df (pd.DataFrame): DataFrame a procesar
        zone_column (str): Nombre de la columna de zonas
        
    Returns:
        pd.DataFrame: DataFrame expandido con zonas separadas
    """
    expanded_rows = []
    
    for index, row in df.iterrows():
        if zone_column in row:
            zone_value = str(row[zone_column])
            
            if "-" in zone_value:
                zones = zone_value.split("-")
                for zone in zones:
                    new_row = row.copy()
                    new_row[zone_column] = zone.strip()
                    expanded_rows.append(new_row)
            else:
                expanded_rows.append(row)
        else:
            expanded_rows.append(row)
    
    return pd.DataFrame(expanded_rows).reset_index(drop=True)

def fill_missing_zones(df: pd.DataFrame, zone_column: str = "ZONA", 
                      default_value: str = "RURAL") -> pd.DataFrame:
    """
    Completa valores faltantes en la columna de zonas.
    
    Args:
        df (pd.DataFrame): DataFrame a procesar
        zone_column (str): Nombre de la columna de zonas
        default_value (str): Valor por defecto para rellenar
        
    Returns:
        pd.DataFrame: DataFrame con valores completados
    """
    df_copy = df.copy()
    
    if zone_column in df_copy.columns:
        # Usar la moda si hay datos, sino usar default_value
        mode_values = df_copy[zone_column].mode()
        fill_value = mode_values[0] if not mode_values.empty else default_value
        df_copy[zone_column] = df_copy[zone_column].fillna(fill_value)
    
    return df_copy

def generate_summary_stats(df: pd.DataFrame, group_by: str = "ZONA") -> Dict[str, Any]:
    """
    Genera estadísticas resumen del dataset.
    
    Args:
        df (pd.DataFrame): DataFrame a analizar
        group_by (str): Columna para agrupar estadísticas
        
    Returns:
        Dict[str, Any]: Diccionario con estadísticas resumen
    """
    stats = {
        "total_records": len(df),
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "data_types": df.dtypes.to_dict()
    }
    
    if group_by in df.columns:
        stats["group_counts"] = df[group_by].value_counts().to_dict()
        stats["group_percentages"] = (df[group_by].value_counts(normalize=True) * 100).to_dict()
    
    return stats

def save_processed_data(df: pd.DataFrame, filename: str, 
                       include_index: bool = False) -> str:
    """
    Guarda datos procesados en la carpeta correspondiente.
    
    Args:
        df (pd.DataFrame): DataFrame a guardar
        filename (str): Nombre del archivo (sin extensión)
        include_index (bool): Si incluir el índice en el archivo
        
    Returns:
        str: Ruta del archivo guardado
    """
    output_path = get_data_path(f"{filename}.csv", "processed")
    df.to_csv(output_path, index=include_index, encoding='utf-8')
    return output_path

def print_processing_summary(original_shape: tuple, final_shape: tuple, 
                           operations: List[str]) -> None:
    """
    Imprime un resumen del procesamiento realizado.
    
    Args:
        original_shape (tuple): Dimensiones originales (filas, columnas)
        final_shape (tuple): Dimensiones finales (filas, columnas)
        operations (List[str]): Lista de operaciones realizadas
    """
    print("=" * 50)
    print("RESUMEN DEL PROCESAMIENTO")
    print("=" * 50)
    print(f"Dimensiones originales: {original_shape}")
    print(f"Dimensiones finales: {final_shape}")
    print(f"Cambio en filas: {final_shape[0] - original_shape[0]:+d}")
    print(f"Cambio en columnas: {final_shape[1] - original_shape[1]:+d}")
    print("\nOperaciones realizadas:")
    for i, operation in enumerate(operations, 1):
        print(f"{i}. {operation}")
    print("=" * 50)
