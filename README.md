# Sistema Inteligente de Mantenimiento Predictivo para Flotas Aeronáuticas

### NLP + Inferencia Semántica + Análisis de Supervivencia (Kaplan-Meier)

Este repositorio contiene la implementación técnica del Trabajo Fin de Máster (UAM) orientado a la optimización del mantenimiento en helicópteros. El sistema transforma reportes de texto no estructurado en inteligencia operativa, combinando BERTopic para la extracción de tópicos y Lifelines para la modelización probabilística del riesgo de fallo.

---

## Arquitectura del Sistema

El pipeline se divide en cuatro etapas críticas que aseguran la integridad de la predicción:

1. Saneamiento y Normalización: Limpieza lingüística mediante spaCy y estandarización del código ATA 100.
2. Clasificación en Cascada: Orquestación jerárquica que utiliza Inferencia Semántica (BERTopic), metadatos históricos y un motor de reglas experto.
3. Modelado Temporal: Ingeniería de características para calcular el $TTNF$ (Time To Next Failure) y variables de inercia técnica.
4. Análisis de Fiabilidad: Generación de curvas de supervivencia de Kaplan-Meier para caracterizar la degradación por subsistema.

---

## Requisitos del Entorno

* Lenguaje: Python 3.11 (64-bit)
* Entorno Virtual Recomendado: venv311

### Dependencias Principales
* bertopic & sentence-transformers: Modelado de tópicos semánticos.
* spacy: Procesamiento de lenguaje natural (modelo es_core_news_md).
* lifelines: Estimación de curvas de supervivencia.
* scikit-learn: Modelado de regresión y validación cruzada.
* pandas & openpyxl: Manipulación de datos y gestión de archivos Excel.

---

## Instalación y Configuración

1. Clonar el repositorio:
   ```bash
   git clone <URL-del-repositorio>
   cd TFM_Maintenance

2. Crear y activar el entorno virtual:
py -3.11 -m venv venv311
venv311\Scripts\activate

3. Instalar dependencias:
pip install -r requirements.txt

Descargar el modelo de lenguaje de spaCy:
python -m spacy download es_core_news_md

Guía de Uso
1. Generación de datos de prueba
Dado que los datos originales son confidenciales, el sistema requiere la generación de un dataset sintético para validar el flujo de trabajo. Ejecute el siguiente script:
python generate_dummy_data.py

Este comando creará el archivo prueba_dummy.xlsx con la estructura de columnas requerida: MATRICULA, FECHA, TSN, FALLO_REPORTADO y SOLUCION.

Preparación de Diccionarios
Asegúrese de que los archivos siglas.csv y config_familias.xlsx se encuentran en la raíz del proyecto, ya que el pipeline los requiere para las fases de saneamiento y categorización técnica.

2. Ejecución del Pipeline Principal
Una vez generado el archivo de datos, inicie el proceso de análisis:
python pipeline.py

Nota: Si prefiere una ejecución interactiva paso a paso, puede utilizar el notebook clean_def_v2.ipynb.

3. Salidas generadas
Resultado_Final_TFM.png: Gráfica comparativa de curvas de supervivencia por familia ATA.

Dataset_Procesado_TFM.xlsx: Registro enriquecido con tópicos semánticos, familias técnicas y variables de tiempo entre fallos.

Nota sobre Confidencialidad
Por motivos de seguridad operacional y acuerdos de confidencialidad en el sector aeronáutico, los datos operativos originales analizados en la memoria del TFM no se incluyen en este repositorio público. Los resultados mostrados en la documentación corresponden a una muestra anonimizada y procesada de una flota real.

Estructura del Proyecto
Tienes toda la razón, esos archivos son el "corazón del conocimiento experto" de tu TFM. Sin ellos, el pipeline no sabría cómo traducir las siglas técnicas ni cómo agrupar los tópicos en familias operativas reales.

He actualizado la estructura del README.md para incluirlos y he añadido una sección de Diccionarios Expertos para explicar su función, lo cual le da mucha categoría al proyecto (demuestra que hay una lógica de ingeniería detrás y no solo código).

Aquí tienes el bloque actualizado:

Markdown
## Estructura del Proyecto

```text
TFM/
├── pipeline.py                # Script principal de orquestación
├── generate_dummy_data.py     # Generador de datos sintéticos
├── requirements.txt           # Lista de dependencias del entorno
├── siglas.csv                 # Diccionario de normalización de acrónimos técnicos
├── config_familias.xlsx       # Mapeo experto de tópicos a familias operativas
├── prueba_dummy.xlsx          # Datos de ejemplo (generados)
├── Resultado_Final_TFM.png    # Output visual: Curvas Kaplan-Meier
├── Dataset_Procesado_TFM.xlsx # Output datos: Registro estructurado
├── .gitignore                 # Exclusión de archivos temporales y venv
└── README.md                  # Documentación técnica

Autoría
Proyecto realizado por Jesica Bautista como parte del Trabajo Fin de Máster. El sistema propone un enfoque híbrido para la transición hacia un mantenimiento basado en la condición (CBM).