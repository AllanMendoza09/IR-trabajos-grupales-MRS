# GA-PE-02: Elicitación y análisis de requisitos del PFC

En esta práctica experimental del equipo MRS trabajamos sobre la plataforma de ventas con módulo de recomendación basado en inteligencia artificial para establecimientos de suministros eléctricos en Quevedo (PVIA). Organizamos el informe para documentar la elicitación y el análisis de requisitos, las partes interesadas, la priorización, los conflictos y el modelado del sistema.

**Asignatura:** Ingeniería de Requisitos (ISR-401), cuarto nivel, paralelo B.  
**Universidad:** Universidad Técnica Estatal de Quevedo (UTEQ).  
**Equipo MRS:** Mendoza Palma Allan Jeremy, Rochina Rochina Freddy David y Sánchez Centeno Roselyn Andreina.

## Avance del trabajo

En el primer commit establecimos la estructura del informe en LaTeX, las referencias bibliográficas iniciales y las carpetas de trabajo. Posteriormente incorporamos la fundamentación de las técnicas, la planificación de la elicitación, los instrumentos y los archivos de respuestas por rol.

En el segundo commit integramos la ejecución de las técnicas de elicitación, los resúmenes anonimizados de las tres entrevistas realizadas en el PFC el 19 de noviembre de 2026, los resultados de los cuestionarios del 4 de diciembre y el registro de la sesión interna BRAIN-01. Consolidamos 41 requisitos crudos (RC-001 a RC-041): 32 procedentes de entrevistas, 5 de cuestionarios y 4 de propuestas internas del brainstorming. Actualizamos el análisis de doce partes interesadas y su matriz poder/interés, desarrollamos los anexos A, B y C, incorporamos el programa de análisis reproducible, ampliamos el manifiesto de evidencias y actualizamos el documento principal y su PDF.

Los cuestionarios reúnen siete participantes: dos cajeros, un administrador y cuatro clientes, con 56 valoraciones Likert y 28 respuestas abiertas. El registro BRAIN-01 contiene 14 ideas agrupadas en seis categorías; la sesión fue reportada por el responsable como virtual, de 20:50 a 21:20 del 4 de diciembre de 2026. Los registros distinguen el banco previo de propuestas preparado con apoyo de IA de las necesidades expresadas por los usuarios. No se presentan las propuestas internas como requisitos aprobados por el cliente.

## Estructura de carpetas

La actividad se encuentra en `GA/GA-PE-02/`, desde la raíz del repositorio.

```text
GA/GA-PE-02/
├── main.tex
├── main.pdf
├── referencias.bib
├── README.md
├── .gitignore
├── secciones/
│   ├── 01_fundamento.tex
│   ├── 01a_normativo_stakeholders.tex
│   ├── 01b_tecnicas.tex
│   ├── 01c_analisis.tex
│   ├── 01d_metas_escenarios.tex
│   ├── 02_planificacion.tex
│   ├── 03_ejecucion.tex
│   ├── 03b_partes_interesadas.tex
│   ├── 03c_consolidacion.tex
│   ├── 04_analisis.tex
│   ├── 05_istar.tex
│   ├── 06_cu_historias.tex
│   └── 07_conclusiones.tex
├── anexos/
│   ├── A_actas.tex
│   ├── B_cuestionario.tex
│   ├── C_requisitos_crudos.tex
│   └── E_uso_ia.tex
├── datos/
│   ├── analisis_cuestionario.py
│   ├── brainstorming.csv
│   ├── codificacion_abiertas.csv
│   ├── cuestionario_abiertas_resumen.csv
│   ├── cuestionario_administrador.csv
│   ├── cuestionario_cajeros.csv
│   ├── cuestionario_clientes.csv
│   ├── cuestionario_resumen.csv
│   ├── requisitos_crudos.csv
│   ├── requisitos_unicos.csv
│   ├── kano.csv
│   └── moscow.csv
├── instrumentos/
│   ├── consentimiento_texto.tex
│   ├── guia_entrevista.tex
│   ├── cuestionario_administrador.tex
│   ├── cuestionario_cajeros.tex
│   └── cuestionario_clientes.tex
├── tablas/
│   └── tabla_cuestionario.tex
├── modelos/
├── figuras/
└── evidencias/
    ├── Brainstorming_BRAIN-01.md
    └── MANIFIESTO.md
```

Las carpetas inicialmente vacías se mantienen mediante archivos `.gitkeep`, omitidos del esquema para facilitar la lectura. Las referencias corresponden al Anexo D y se administran desde `referencias.bib`.

## Reproducción del análisis de los cuestionarios

Se requiere Python 3. El programa utiliza únicamente la biblioteca estándar, por lo que no es necesario instalar paquetes adicionales.

Desde la raíz del repositorio:

```bash
cd GA/GA-PE-02
python datos/analisis_cuestionario.py
```

En Windows, si el comando `python` no está disponible, se puede utilizar `py -3 datos/analisis_cuestionario.py` desde la carpeta de la actividad.

El programa procesa los tres CSV por rol, cuyos encabezados utilizan los identificadores Q-CJ01 a Q-CJ12, Q-AD01 a Q-AD12 y Q-CL01 a Q-CL12, y la codificación de respuestas abiertas. Genera los siguientes archivos:

- `datos/cuestionario_resumen.csv`: frecuencias, porcentajes, media y moda de las 24 afirmaciones por rol y tres comparaciones conjuntas de enunciados comunes.
- `datos/cuestionario_abiertas_resumen.csv`: frecuencias de las categorías propuestas para las respuestas abiertas.
- `tablas/tabla_cuestionario.tex`: tabla incorporada al Anexo B.

El análisis no modifica las respuestas originales. Las comparaciones conjuntas son descriptivas y se presentan junto al desglose por rol, sin atribuir representatividad estadística a la muestra. La codificación temática de las respuestas abiertas se mantiene como propuesta pendiente de validación del equipo.

## Compilación del informe

Utilizamos `pdflatex`, BibTeX y la clase `IEEEtran` en una sola columna. Después de reproducir los resultados de los cuestionarios, desde `GA/GA-PE-02/` ejecutamos:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El resultado es `main.pdf`, que se conserva en el repositorio. El archivo principal carga las secciones y anexos de la actividad, incluida la consolidación de requisitos crudos. En la versión actual se mantiene `\nocite{*}` para mostrar las referencias incorporadas en `referencias.bib`.

## Dependencias de LaTeX

Se requiere una distribución de LaTeX que incluya la clase `IEEEtran`, el estilo bibliográfico `IEEEtran.bst` y los paquetes utilizados en `main.tex`:

- `inputenc` (UTF-8), `fontenc` (T1), `babel` (`spanish,es-tabla`).
- `lmodern`, `microtype`.
- `booktabs`, `longtable`, `array`, `tabularx`.
- `graphicx`, `amsmath`, `tikz`, `hyperref`.

## Trazabilidad, modelado y siguientes actividades

El archivo `datos/requisitos_crudos.csv` conserva el identificador, enunciado, fuente, técnica y fecha de cada registro. El Anexo C reproduce esos mismos campos, mientras que la sección de consolidación explica su distribución y procedencia. La sección de partes interesadas conserva la relación con las evidencias y presenta la clasificación de poder e interés como propuesta de análisis.

La depuración del catálogo, la clasificación de requisitos únicos, la priorización, la negociación de conflictos, los modelos i* 2.0, los casos de uso, las historias de usuario y las conclusiones se completarán en las siguientes etapas. Los archivos `requisitos_unicos.csv`, `kano.csv` y `moscow.csv` mantienen la estructura inicial para esos resultados. Utilizaremos StarUML para los casos de uso y draw.io para los modelos i* 2.0; sus archivos editables se guardarán en `modelos/` y las figuras exportadas en `figuras/`.

## Protección de datos personales y evidencias

No publicamos nombres ni datos de contacto de los participantes, consentimientos firmados, grabaciones ni transcripciones originales. Las respuestas públicas se identifican mediante códigos de rol y excluyen las marcas temporales y el campo de aceptación del consentimiento. Los originales identificables se mantienen fuera del repositorio, bajo acceso restringido en la carpeta institucional del equipo.

El archivo `evidencias/MANIFIESTO.md` registra la procedencia, fecha, duración cuando corresponde y huella SHA-256 de las evidencias. Las huellas de los archivos públicos deben comprobarse sobre los bytes de Git, sin confundirlos con las copias locales convertidas de LF a CRLF. Para las evidencias privadas se utilizan los bytes originales, sin normalización. Las huellas pendientes se calculan únicamente cuando se dispone del archivo correspondiente; no se generan valores ficticios.

Queda pendiente la revisión del equipo de la codificación de respuestas abiertas y de las clasificaciones de partes interesadas, así como la ratificación independiente de las atribuciones y los acuerdos del brainstorming por los demás integrantes. Los hashes de las evidencias privadas que todavía no se han comprobado deben completarse sobre sus archivos originales.
