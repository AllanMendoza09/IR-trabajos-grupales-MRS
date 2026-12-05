# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

**Equipo MRS | Ingeniería de Requerimientos (ISR-401) | Cuarto nivel, paralelo B | UTEQ**

## Descripción del avance

En este avance incorporamos el fundamento teórico y el modelo de casos de uso de la Plataforma de Ventas con Módulo de Recomendación basado en Inteligencia Artificial (PVIA) para establecimientos eléctricos de Quevedo.

El modelo elaborado en StarUML comprende diez casos de uso, dos relaciones de inclusión, dos de extensión y dos de generalización entre actores. Se documentan los actores, los requisitos de origen, las condiciones de extensión y la justificación de las relaciones. Además, se seleccionan los casos CU-01, CU-04 y CU-03 para su especificación detallada.

## Archivos incorporados y actualizados

| Archivo | Contenido |
|---|---|
| `secciones/00_fundamento.tex` | Fundamento teórico sobre casos de uso y modelado UML. |
| `secciones/02_diagrama.tex` | Diagrama, catálogo de casos de uso y justificación de relaciones. |
| `secciones/03_especificaciones.tex` | Selección de casos de uso e integración de sus especificaciones. |
| `modelo/pfc_casos_uso.mdj` | Modelo UML editable en StarUML. |
| `figuras/cu_general.png` | Diagrama general de casos de uso. |
| `main.tex` | Integración de las secciones del informe. |
| `main.pdf` | Informe académico compilado. |
| `README.md` | Descripción del avance y procedimiento de compilación. |

## Herramientas y dependencias

- StarUML para la edición del modelo UML.
- TeX Live o MiKTeX con pdfLaTeX, BibTeX y la clase IEEEtran.
- Paquetes LaTeX: `inputenc`, `fontenc`, `babel` (español), `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `graphicx`, `amsmath`, `tikz` (PGF), `placeins` e `hyperref`.

## Compilación del informe

Desde la raíz del repositorio:

```bash
cd GA/FORM-TL-03
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El proceso genera `main.pdf` e integra las secciones disponibles, la figura UML y las referencias bibliográficas citadas. Los archivos auxiliares de compilación se excluyen mediante `.gitignore`.
