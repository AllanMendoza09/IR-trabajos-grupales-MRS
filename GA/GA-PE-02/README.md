# GA-PE-02: Elicitación y análisis de requisitos del PFC

**Universidad Técnica Estatal de Quevedo · Ingeniería de Requisitos (ISR-401) · 4.º nivel, paralelo B · Equipo MRS.**

Integrantes: Mendoza Palma Allan Jeremy, Rochina Rochina Freddy David y Sánchez Centeno Roselyn Andreina.

En esta práctica experimental analizamos el PFC de la plataforma de ventas con módulo de recomendación basado en IA para establecimientos de suministros eléctricos en Quevedo (PVIA). Documentamos la elicitación, la consolidación, el análisis de partes interesadas, la clasificación, la priorización, los conflictos y el modelado de metas y comportamiento.

## Resultados y alcance

- Tres entrevistas del PFC del 19/11/2026 y siete cuestionarios del 04/12/2026 (dos cajeros, un administrador y cuatro clientes), con 56 valoraciones Likert y 28 respuestas abiertas.
- Brainstorming BRAIN-01: 14 propuestas organizadas en seis grupos; utilizamos sugerencias de IA como guía inicial, que revisamos, modificamos y validamos internamente durante la reunión del 04/12/2026.
- 41 requisitos crudos RC-001–RC-041; 27 requisitos únicos RU-01–RU-27: 16 FR, 6 NFR, 3 D (dominio), 2 R (restricciones).
- Doce partes interesadas y matriz poder/interés; propuesta MoSCoW con 16 Must, 7 Should, 2 Could y 2 Won't. Kano se presenta como hipótesis del equipo, no como encuesta aplicada.
- Modelos i* 2.0 SD y SR, diez casos de uso (tres especificaciones), cinco historias de usuario y un escenario de uso indebido. Conservamos los vínculos con los requisitos y diferenciamos las propuestas internas de los resultados de campo.

## Estructura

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
│   ├── verificar_consistencia.py
│   ├── brainstorming.csv
│   ├── codificacion_abiertas.csv
│   ├── cuestionario_abiertas_resumen.csv
│   ├── cuestionario_administrador.csv
│   ├── cuestionario_cajeros.csv
│   ├── cuestionario_clientes.csv
│   ├── cuestionario_resumen.csv
│   ├── requisitos_crudos.csv
│   ├── requisitos_unicos.csv
│   ├── moscow.csv
│   ├── kano.csv
│   └── trazabilidad.csv
├── instrumentos/
│   ├── consentimiento_texto.tex
│   ├── guia_entrevista.tex
│   ├── cuestionario_administrador.tex
│   ├── cuestionario_cajeros.tex
│   └── cuestionario_clientes.tex
├── tablas/
│   ├── tabla_cuestionario.tex
│   ├── cu_espec_1.tex
│   ├── cu_espec_2.tex
│   └── cu_espec_3.tex
├── figuras/
│   ├── cu_general.png
│   ├── istar_sd.png
│   ├── istar_sd.svg
│   ├── istar_sr.png
│   └── istar_sr.svg
├── modelos/
│   ├── casos_uso.mdj
│   ├── istar_sd.drawio
│   └── istar_sr.drawio
└── evidencias/
    ├── Brainstorming_BRAIN-01.md
    └── MANIFIESTO.md
```

Las secciones reúnen fundamentos, planificación, ejecución, consolidación, stakeholders, análisis, i*, casos de uso, historias y conclusiones. Los anexos A, B y C contienen los resúmenes de entrevistas, los instrumentos y resultados de cuestionario y los requisitos crudos; D corresponde a las referencias citadas y E a la declaración de uso de IA. Los modelos editables se abren con StarUML (`.mdj`) o draw.io (`.drawio`); la compilación utiliza las figuras PNG ya exportadas y no requiere esas aplicaciones.

## Reproducción de los análisis

Requerimos Python 3.10 o posterior. Ambos programas utilizan únicamente la biblioteca estándar (`csv`, `re`, `collections`, `pathlib`, `statistics`, `sys`). Desde la raíz del repositorio:

```bash
cd GA/GA-PE-02
python datos/analisis_cuestionario.py
python datos/verificar_consistencia.py
```

En Windows puede utilizarse `py -3` en lugar de `python`. El primer programa lee los tres CSV por rol y `codificacion_abiertas.csv`; genera `cuestionario_resumen.csv`, `cuestionario_abiertas_resumen.csv` y `tablas/tabla_cuestionario.tex`. Conserva los enunciados por rol, las frecuencias, porcentajes, media y moda, y las tres comparaciones de preguntas comunes. La codificación temática es una propuesta de análisis y no representa una validación externa. El segundo programa comprueba los identificadores y la consistencia de los catálogos RC/RU, las clasificaciones y la correspondencia con MoSCoW y Kano; un resultado satisfactorio no equivale a aprobación de los requisitos por los interesados.

## Compilación de LaTeX

Requerimos una distribución LaTeX (TeX Live o MiKTeX), `pdflatex`, BibTeX, `IEEEtran.cls` y `IEEEtran.bst`. Comprobamos la disponibilidad con `kpsewhich IEEEtran.cls` y `kpsewhich IEEEtran.bst`. Desde `GA/GA-PE-02/` ejecutamos:

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

El producto es `main.pdf`. Los paquetes de `main.tex` son `inputenc` (UTF-8), `fontenc` (T1), `babel` (spanish, es-tabla), `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `tabularx`, `graphicx`, `amsmath`, `tikz` y `hyperref`. Utilizamos las referencias citadas mediante el estilo IEEEtran. No incluimos `\nocite{*}`. Revisamos el archivo `main.log` para detectar referencias sin resolver, errores y advertencias de formato; comprobamos las tablas, figuras y anexos del PDF resultante.

## Evidencias y protección de datos

El manifiesto `evidencias/MANIFIESTO.md` identifica las evidencias, sus fechas, duraciones cuando corresponde y 19 huellas SHA-256 (siete archivos públicos, tres exportaciones privadas de formularios y nueve archivos de las entrevistas). Los archivos públicos se identifican mediante códigos y excluyen marcas temporales, datos de contacto, firmas y grabaciones. Conservamos los originales identificables en almacenamiento privado de acceso restringido. Una huella corresponde a los bytes del archivo identificado, no demuestra por sí sola la autenticidad de una actividad. Para los archivos públicos usamos los bytes versionados de Git; para archivos privados, los bytes originales sin normalizar. La huella del manifiesto no se registra dentro del propio manifiesto.

Las clasificaciones, las hipótesis Kano, los modelos y la negociación se documentan como propuestas de análisis y no como validación externa del software. El tratamiento de los datos sigue los principios de protección y minimización aplicables al contexto académico y al proyecto.
