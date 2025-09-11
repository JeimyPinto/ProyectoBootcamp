# Análisis de Brecha Digital en Instituciones Educativas de Caldas

## 📋 Descripción del Proyecto

Este proyecto analiza la brecha digital entre instituciones educativas urbanas y rurales del Departamento de Caldas, Colombia, utilizando datos del **Programa Conexión Total**. El objetivo es identificar disparidades en conectividad, costos de servicios y matrícula estudiantil para informar políticas públicas de educación digital.

## 🎯 Objetivos

- **Objetivo Principal**: Analizar la brecha digital entre instituciones educativas urbanas y rurales en Caldas
- **Objetivos Específicos**:
  - Limpiar y procesar datos del Programa Conexión Total
  - Estandarizar información de instituciones educativas del departamento
  - Preparar datasets para análisis comparativo urbano-rural

## 📁 Estructura del Proyecto

```
ProyectoBootcamp/
├── 📂 src/                            # Código fuente organizado
│   ├── 📂 data_processing/            # Scripts de procesamiento de datos
│   │   ├── clean_conexion_total.py    # Limpieza datos Conexión Total
│   │   └── clean_instituciones.py     # Limpieza datos instituciones
│   └── 📂 utils/                      # Utilidades y funciones auxiliares
│       └── data_utils.py              # Funciones de utilidad para datos
├── 📂 data/                           # Datos del proyecto organizados
│   ├── 📂 raw/                        # Datos originales sin procesar
│   │   ├── instituciones_raw.csv      # Directorio institucional original
│   │   └── Programa_conexión_total_del_Departamento_de_Caldas_20250901.csv
│   └── 📂 processed/                  # Datos procesados y limpios
│       ├── conexion_total_limpio.csv  # Dataset principal limpio
│       └── instituciones_limpio.csv   # Dataset instituciones limpio
├── 📂 docs/                           # Documentación adicional
├── 📂 assets/                         # Recursos para la presentación
│   ├── 📂 css/                        # Estilos personalizados
│   ├── 📂 js/                         # JavaScript personalizado
│   └── 📂 images/                     # Imágenes y capturas
├── index.html                         # 🎯 Presentación interactiva (GitHub Pages)
├── requirements.txt                   # � Dependencias de Python
└── README.md                          # Documentación del proyecto
```

## 🎯 Presentación Interactiva

Este proyecto incluye una **presentación web interactiva** desarrollada con Reveal.js que muestra los resultados del análisis de forma visual y atractiva.

### 🌐 Ver Online
👉 **[Presentación en GitHub Pages](https://jeimypinto.github.io/ProyectoBootcamp/)**

### ✨ Características de la Presentación
- **🎨 Diseño responsivo** y profesional
- **📊 Métricas interactivas** con efectos visuales
- **🖼️ Imágenes ampliables** del dashboard
- **⌨️ Navegación avanzada** con atajos de teclado
- **📱 Compatible con móviles** y tablets

### 🎮 Controles
- `→` `↓` `Espacio`: Siguiente slide
- `←` `↑`: Slide anterior  
- `ESC`: Vista general
- `F`: Pantalla completa
- `H`: Ayuda de teclado

## 🛠️ Scripts y Funcionalidades

### 1. `index.py` - Limpieza del Programa Conexión Total

**Propósito**: Procesa y limpia los datos del Programa Conexión Total del Departamento de Caldas.

**Pasos de limpieza implementados**:
1. **Eliminación de columnas irrelevantes** - Remueve variables administrativas innecesarias
2. **Estandarización de valores numéricos** - Limpia formato de montos y valores monetarios
3. **Conversión de tipos de datos** - Convierte strings a valores numéricos (float)
4. **Corrección de errores puntuales** - Corrige nombres de instituciones mal digitados
5. **Estandarización de nombres** - Normaliza nombres de instituciones educativas

**Columnas procesadas**:
- `COSTO DE INSTALACIÓN (SIN IVA)`
- `COSTO DE INSTALACIÓN (CON IVA)`
- `COSTO DE SERVICIO (SIN IVA)`
- `COSTO DE SERVICIO (CON IVA)`
- `VALOR TOTAL`
- `MATRICULA`
- `ANCHO DE BANDA /MB`

### 2. `src/data_processing/clean_instituciones.py` - Procesamiento de Directorio de Instituciones

**Propósito**: Limpia y normaliza el directorio oficial de instituciones educativas de Caldas.

**Pasos de limpieza implementados**:
1. **Carga de datos** - Importa archivo desde `data/raw/`
2. **Eliminación de columnas administrativas** - Remueve datos de contacto innecesarios
3. **Separación de zonas múltiples** - Procesa registros con clasificación "URBANA-RURAL"
4. **Imputación de valores faltantes** - Completa valores vacíos en columna ZONA
5. **Estandarización de nombres** - Normaliza nombres de instituciones
6. **Renombrado de columnas** - Mejora claridad de variables

## 🛠️ Instalación y Configuración

### Requisitos
- Python 3.8+
- Dependencias listadas en `requirements.txt`

### Pasos de instalación
```bash
# 1. Clonar el repositorio
git clone https://github.com/jeimypinto/ProyectoBootcamp.git
cd ProyectoBootcamp

# 2. Instalar dependencias
pip install -r requirements.txt
```

## 📊 Fuentes de Datos

1. **Programa Conexión Total**: Datos de conectividad y costos de servicios de internet en instituciones educativas
   - Fuente: Secretaría de Educación de Caldas
   - Fecha: Septiembre 2025

2. **Directorio de Instituciones Educativas**: Catálogo oficial de colegios del departamento
   - Fuente: https://educacion.caldas.gov.co/atencion-al-ciudadano/directorio-de-instituciones-educativas
   - Incluye: Ubicación, zona (urbana/rural), información de contacto

## 🔧 Requisitos Técnicos

### Dependencias de Python:
```bash
pip install pandas numpy openpyxl
```

### Librerías utilizadas:
- `pandas`: Manipulación y análisis de datos
- `numpy`: Operaciones numéricas
- `os`: Manejo de rutas de archivos
- `openpyxl`: Lectura de archivos Excel

## 🚀 Uso

### Ejecutar limpieza del Programa Conexión Total:
```bash
python src/data_processing/clean_conexion_total.py
```

### Ejecutar limpieza de instituciones educativas:
```bash
python src/data_processing/clean_instituciones.py
```

### Ver presentación localmente:
1. Abrir `index.html` en un navegador web
2. O visitar: https://jeimypinto.github.io/ProyectoBootcamp/

## 📈 Resultados

### Archivos generados:
- `data/processed/conexion_total_limpio.csv` - Dataset principal procesado
- `data/processed/instituciones_limpio.csv` - Directorio institucional normalizado

### Funcionalidades disponibles:
- **Funciones de utilidad reutilizables** en `src/utils/data_utils.py`
- **Scripts modulares** para procesamiento específico de datos
- **Estructura organizada** para facilitar mantenimiento y expansión

## 📋 Metodología de Limpieza

### Proceso para Programa Conexión Total (`index.py`):
1. Carga del archivo CSV principal
2. Eliminación de 13 columnas administrativas irrelevantes
3. Limpieza de formatos monetarios (eliminación de $, comas)
4. Conversión a tipos numéricos apropiados
5. Corrección manual de errores de digitación
6. Estandarización de nombres de instituciones

### Proceso para Directorio de Instituciones (`limpieza_instituciones.py`):
1. Carga desde CSV estructurado
2. Eliminación de columnas de contacto (RECTOR, CORR. ELECT.)
3. Imputación de valores faltantes en ZONA usando moda
4. Separación de valores múltiples (ej: "URBANA-RURAL" → filas separadas)
5. Normalización de nombres de instituciones
6. Generación de dataset expandido para análisis

## 👥 Autor

**Jeimy Pinto**
- Email: contactojeimypinto@gmail.com
- GitHub: [@JeimyPinto](https://github.com/JeimyPinto)

## 📄 Licencia

Este proyecto está desarrollado con fines académicos y de investigación educativa.

---
*Proyecto desarrollado como parte del análisis de brecha digital en educación rural vs urbana en Colombia.*
