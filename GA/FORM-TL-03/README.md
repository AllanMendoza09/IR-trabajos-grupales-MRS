# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

Equipo MRS — Ingeniería de Requerimientos (ISR-401), cuarto nivel, paralelo B, Universidad Técnica Estatal de Quevedo.

## Descripción y objetivo

En este directorio organizamos los archivos del taller de casos de uso del Proyecto Fin de Curso (PFC): plataforma de ventas con módulo de recomendación basado en inteligencia artificial para establecimientos eléctricos de Quevedo. Utilizaremos StarUML para el modelado y LaTeX para la documentación académica. Esta versión establece únicamente la estructura inicial y la base reproducible del informe.

## Estructura inicial

```text
FORM-TL-03/
├── main.tex
├── main.pdf
├── referencias.bib
├── README.md
├── .gitignore
├── secciones/.gitkeep
├── modelo/.gitkeep
├── figuras/.gitkeep
├── tablas/.gitkeep
└── evidencias/MANIFIESTO.md
```

El archivo `main.tex` incorpora mediante `\IfFileExists` las siguientes secciones cuando estén disponibles:

- `secciones/00_fundamento.tex`
- `secciones/01_actores_limite.tex`
- `secciones/02_diagrama.tex`
- `secciones/03_especificaciones.tex`
- `secciones/04_historias.tex`
- `secciones/05_uso_ia.tex`

La fuente editable de StarUML se incorporará posteriormente en `modelo/pfc_casos_uso.mdj` y sus figuras exportadas en `figuras/`. La carpeta `tablas/` queda disponible para materiales tabulares. Los archivos `.gitkeep` conservan las carpetas vacías en Git. El manifiesto de evidencias no contiene registros iniciales.

## Dependencias

TeX Live o MiKTeX con pdfLaTeX, BibTeX, IEEEtran, inputenc, fontenc, babel-spanish, lmodern, microtype, booktabs, longtable, array, graphicx, amsmath, TikZ (PGF) e hyperref. Para editar el futuro modelo UML se utilizará StarUML.

## Compilación

Desde la raíz del repositorio, ingresar al directorio de la actividad y ejecutar en el orden indicado:

```bash
cd FORM-TL-03
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El resultado es `main.pdf`. La bibliografía inicial permite comprobar la integración de BibTeX antes de incorporar las citas de las secciones. Los archivos auxiliares de compilación se excluyen mediante `.gitignore`; se conservan el PDF, las fuentes y las futuras figuras y modelos.

## Evidencias

No publicamos datos personales de participantes ni consentimientos firmados. Las evidencias privadas que se obtengan se conservarán en la carpeta institucional con acceso restringido al docente. El manifiesto registra únicamente metadatos comprobados.
