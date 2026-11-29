# FORM-SIM-01 — Simulación de priorización y negociación entre roles

**Asignatura:** Ingeniería de Requerimientos (ISR-401). **Equipo MRS:** Mendoza Palma Allan Jeremy, Rochina Rochina Freddy David y Sánchez Centeno Roselyn Andreina. **Curso:** cuarto nivel, paralelo B. **Período:** SPA 2026–2027. **Dominio:** unidad educativa: matrícula y calificaciones. **Cierre:** sábado 28 de noviembre de 2026, 23:59 (Ecuador).

Esta actividad formativa aplica especificación y priorización a veinte requisitos escolares (12 funcionales y ocho de calidad), con clasificación MoSCoW, cuestionario Kano a cinco personas adultas y votación ponderada a tres personas adultas diferentes. La entrega válida de FORM-SIM-01 es requisito previo de TA-IND-02.

## Archivos del proyecto

- `main.tex` y `main.pdf`: informe IEEEtran de una columna y PDF compilado.
- `referencias.bib`: seis fuentes con citas en estilo IEEE, procesadas con BibTeX.
- `secciones/00_fundamento.tex`: fundamento de los métodos y límites de aplicación.
- `secciones/01_requisitos.tex`: catálogo de veinte requisitos para matrícula y calificaciones.
- `secciones/02_moscow.tex`: priorización, justificación y esfuerzo por requisito.
- `secciones/03_kano.tex`: instrumento y clasificación de ocho características.
- `secciones/04_votacion.tex`: resultados y rangos de las tres votaciones.
- `secciones/05_comparacion.tex`: comparación MoSCoW, Kano y votación, con Spearman.
- `secciones/06_decision.tex`: propuesta fundamentada de alcance de la primera versión.
- `secciones/07_uso_ia.tex`: declaración diferenciada del apoyo de IA por integrante.
- `secciones/08_consentimiento.tex`: protocolo de consentimiento informado.
- `datos/requisitos.csv`: catálogo de referencia utilizado en los análisis.
- `datos/moscow.csv`: categorías, esfuerzos y justificaciones.
- `datos/caracteristicas_kano.csv`, `datos/instrumento_kano.csv`: características y preguntas del cuestionario.
- `datos/respuestas_kano.csv`, `datos/kano_respuestas.csv`, `datos/kano_clasificacion.csv`: pares de respuestas y clasificación Kano.
- `datos/votos.csv`: sesenta asignaciones de P06 a P08.
- `datos/decision.csv`: formato de registro de decisión consensuada; la propuesta del informe no sustituye su aprobación.
- `datos/calcular_resultados.py`: procesamiento reproducible con Python estándar.
- `datos/calculos/`: salidas de orden, comparación y resumen numérico.
- `tablas/`: tablas LaTeX de votación y comparación generadas por el script.
- `datos/ESQUEMA.md`: diccionario de datos y reglas de consistencia.
- `scripts/verificar_compilacion.sh`: comprobación de compilación y referencias.
- `.gitignore`: exclusión de archivos auxiliares, sin excluir `main.pdf`.
- `evidencias/MANIFIESTO.md`: registro de ocho consentimientos privados y sus huellas SHA-256.

## Reproducción de cálculos y compilación

Entorno: Python 3 con biblioteca estándar, TeX Live o MiKTeX con `IEEEtran.cls`, `IEEEtran.bst`, `inputenc`, `fontenc`, `babel`, `booktabs`, `longtable`, `array`, `graphicx`, `amsmath`, `tikz` e `hyperref`. El documento utiliza pdfLaTeX y BibTeX, no Biber.

Desde `GA/SIM-01/`:

```bash
python3 datos/calcular_resultados.py
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

El script lee `datos/requisitos.csv`, `datos/moscow.csv`, `datos/kano_clasificacion.csv` y `datos/votos.csv`, comprueba las 60 asignaciones, las categorías y esfuerzos, y genera los CSV/JSON de `datos/calculos/` y las tablas de `tablas/`. Los resultados se pueden contrastar ejecutándolo otra vez en una copia limpia con el mismo conjunto de datos. La compilación también puede verificarse mediante `bash scripts/verificar_compilacion.sh`.

## Resultados de los métodos

### MoSCoW

Nueve Must, siete Should y cuatro Could. El esfuerzo total estimado es de 92 puntos relativos: 44 Must (47,83 %), 32 Should y 16 Could. El límite de esfuerzo Must, establecido en 60 %, se cumple. Ningún requisito fue clasificado como Won't.

### Kano

Se analizaron 40 pares de respuestas de cinco participantes P01 a P05, sobre ocho características. Las categorías predominantes son K01 y K08 indiferentes; K02, K03, K04 y K05 unidimensionales; K06 y K07 atractivas. Se mantuvieron en el conteo una respuesta contradictoria Q de K07 y una inversa R de K08. La persona correspondiente al primer bloque antes rotulado P04 fue identificada como P03 a partir de la aclaración del equipo y el consentimiento ENC-P03.jpg. Solo se corrigió el código; no se cambiaron los valores ni las categorías.

### Votación y comparación

P06, P07 y P08 asignaron veinte puntuaciones enteras no negativas por persona, con cien puntos cada uno, para un total de 300. Los rangos se obtienen en orden descendente mediante rangos medios para empates. La correlación de Spearman entre MoSCoW y votación es **0,6605**, sobre 20 requisitos. Kano clasifica ocho características y no produce automáticamente un orden de los veinte requisitos.

### Propuesta de primera versión

La propuesta de corte incorpora nueve requisitos Must, con 44 puntos de esfuerzo. Los siete Should y cuatro Could se aplazan en la propuesta. No hay descartes definitivos por categoría Won't. La propuesta estadística no constituye un acuerdo formal de alcance ni una aceptación institucional hasta su ratificación expresa por el equipo.

## Responsabilidades distribuidas

| Integrante | Aporte documentado |
|---|---|
| Rochina Rochina Freddy David | Elaboración y revisión de veinte requisitos escolares; MoSCoW con estimaciones y justificaciones de una línea. |
| Sánchez Centeno Roselyn Andreina | Instrumento Kano, procesamiento de respuestas P01–P05, clasificación y protocolo de consentimiento. |
| Mendoza Palma Allan Jeremy | Estructura del informe, votaciones P06–P08, cálculo, comparación, propuesta de alcance, documentación, manifiesto e integración. |

La declaración diferenciada de apoyo con inteligencia artificial está en `secciones/07_uso_ia.tex`.

## Política de evidencias y protección de datos

Los ocho archivos JPG de consentimientos se conservan en la carpeta institucional privada y **no** se publican en GitHub. `ENC-P01.jpg` a `ENC-P05.jpg` corresponden a Kano; `VOT-P06.jpg` a `VOT-P08.jpg` corresponden a votación. El manifiesto incluye los códigos, los nombres de las copias privadas y los SHA-256 comunicados por el equipo. La duración no aplica a imágenes. No se inventaron fechas ni roles específicos ausentes de los archivos comprobados.

Las huellas se calcularon sobre copias JPG con información identificativa cubierta. Cambiar cualquier byte de una copia requiere recalcular su huella. Las respuestas seudonimizadas no equivalen a una muestra probabilística: sus resultados no se generalizan a toda la comunidad educativa.

## Clonación y comprobación

```bash
git clone https://github.com/AllanMendoza09/IR-trabajos-grupales-MRS.git
cd IR-trabajos-grupales-MRS/GA/SIM-01
python3 datos/calcular_resultados.py
bash scripts/verificar_compilacion.sh
```

El historial Git conserva los aportes de los integrantes. La carpeta pública contiene los artefactos reproducibles del análisis; los respaldos firmados permanecen bajo custodia privada.
