"""
Paquete de utilidades para el análisis de brecha digital en Caldas.
"""

from .data_utils import (
    get_project_root,
    get_data_path,
    clean_monetary_values,
    standardize_institution_names,
    split_multiple_zones,
    fill_missing_zones,
    generate_summary_stats,
    save_processed_data,
    print_processing_summary
)

__version__ = "1.0.0"
__author__ = "Jeimy Pinto, Edisson Zapata, Weimar Tamayo"
