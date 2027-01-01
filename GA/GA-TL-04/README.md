# GA-TL-04 · Taller de atributos y estructura del ERS según IEEE 29148

**UTEQ · Ingeniería de Requerimientos (ISR-401) · 4.º nivel, paralelo B · Equipo MRS**

En este taller formativo estudiamos la especificación de requisitos de software (ERS) de SIGUABA, el sistema de inventarios del caso ficticio Agroinsumos La Guaba. Organizamos el informe en seis secciones y reservamos entre una y dos páginas para el documento completo, incluidas las referencias.

## Organización del informe

Trabajamos en `GA/GA-TL-04/`. Usamos `main.tex` como punto de entrada y mantenemos los seis archivos de `secciones/` en el orden de lectura del informe. Cada archivo de sección contiene su título y su etiqueta. Conservamos ambos al incorporar los aportes individuales.

| Archivo relativo a `GA/GA-TL-04/` | Contenido | Responsable |
|---|---|---|
| `main.tex` | Encabezado, carga de las secciones y bibliografía | Allan Mendoza |
| `README.md` | Organización y compilación | Allan Mendoza |
| `referencias.bib` | Normas ISO/IEC/IEEE 29148:2018 e ISO/IEC 25010:2023 | Allan Mendoza |
| `.gitignore` | Exclusión de archivos auxiliares de LaTeX | Allan Mendoza |
| `secciones/01_secciones_ers.tex` | Secciones presentes y ausentes en el caso | Roselyn Sánchez |
| `secciones/02_requisitos_ocho_atributos.tex` | Al menos tres requisitos con ocho atributos cada uno | Freddy Rochina |
| `secciones/03_rnf_iso25010.tex` | Al menos dos requisitos no funcionales implícitos con característica, métrica y criterio de verificación | Allan Mendoza |
| `secciones/04_requisitos_ears.tex` | Al menos dos requisitos en sintaxis EARS con el nombre de su patrón | Roselyn Sánchez |
| `secciones/05_por_confirmar_conflictos.tex` | Preguntas sobre datos faltantes y propuestas de resolución de discrepancias | Allan Mendoza |
| `secciones/06_declaracion_ia.tex` | Herramienta, versión, finalidad y método de verificación | Allan Mendoza |

## Identificación y origen

Numeramos los requisitos funcionales como `RF-nn` y los no funcionales como `RNF-nn`. Usamos dos dígitos por serie, desde `01`. Cuando expresamos un requisito en EARS, conservamos su identificador para relacionar las dos redacciones.

Indicamos el origen entre paréntesis o en el campo de trazabilidad. Citamos la regla, el pedido, la persona o el apartado del caso que sustenta cada requisito. Escribimos los datos desconocidos entre corchetes y formulamos la pregunta correspondiente. Si dos fuentes discrepan, identificamos ambas y distinguimos la solución propuesta de un acuerdo confirmado.

## Compilación

Utilizamos pdfLaTeX (`pdflatex`) y BibTeX (`bibtex`), con la clase `IEEEtran.cls` a 10 pt y una columna y el estilo bibliográfico `IEEEtran.bst`. Guardamos las fuentes en UTF-8.

Cargamos los paquetes en este orden.

| Paquete | Opciones |
|---|---|
| `inputenc` | `utf8` |
| `fontenc` | `T1` |
| `babel` | `spanish,es-tabla` |
| `lmodern` | — |
| `microtype` | — |
| `booktabs` | — |
| `longtable` | — |
| `array` | — |
| `tabularx` | — |
| `graphicx` | — |
| `hyperref` | `hidelinks` |

Desde `GA/GA-TL-04/` ejecutamos los siguientes comandos.

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Obtenemos `main.pdf` en la misma carpeta. La primera ejecución registra las citas del encabezado. BibTeX genera la bibliografía y las dos pasadas finales resuelven las referencias. Reservamos `main.pdf` para la entrega del informe integrado.

Como `\IfFileExists` permite compilar aunque falte un archivo, comprobamos que el PDF muestre las seis secciones en orden. Al integrar los aportes, revisamos la extensión, las citas, las etiquetas y el ajuste de las tablas.
