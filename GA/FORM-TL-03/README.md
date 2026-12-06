# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

Equipo MRS — Ingeniería de Requerimientos (ISR-401), cuarto nivel, paralelo B, Universidad Técnica Estatal de Quevedo.

## Propósito y alcance

Documentamos el comportamiento funcional de la Plataforma de Ventas con módulo de recomendación basado en IA (PVIA) para establecimientos eléctricos de Quevedo. El taller comprende el límite del sistema, los actores, diez casos de uso, dos relaciones `include`, dos relaciones `extend`, dos generalizaciones, tres especificaciones y dos historias de usuario.

## Estructura

```text
GA/FORM-TL-03/
├── .gitignore
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── secciones/
│   ├── 00_fundamento.tex
│   ├── 01_actores_limite.tex
│   ├── 02_diagrama.tex
│   ├── 03_especificaciones.tex
│   ├── 04_historias.tex
│   └── 05_uso_ia.tex
├── tablas/
│   ├── plantilla_cu.tex
│   ├── cu_espec_1.tex
│   ├── cu_espec_2.tex
│   └── cu_espec_3.tex
├── modelo/pfc_casos_uso.mdj
├── figuras/cu_general.png
└── evidencias/MANIFIESTO.md
```

Los directorios de secciones, tablas, modelo y figuras conservan sus archivos `.gitkeep` originales.

## Modelo y especificaciones

El modelo editable de StarUML se encuentra en `modelo/pfc_casos_uso.mdj` y su representación gráfica en `figuras/cu_general.png`. Las relaciones y los puntos de activación se explican en `secciones/02_diagrama.tex` y en las especificaciones. Los archivos individuales corresponden a CU-01 (Buscar producto), CU-04 (Registrar venta en mostrador) y CU-03 (Consultar equivalencias técnicas y opción de pedido), en ese orden. `secciones/04_historias.tex` contiene HU-04 y HU-03, sus criterios de aceptación, la valoración INVEST y la matriz de trazabilidad. El fundamento se encuentra en `secciones/00_fundamento.tex` y el registro del apoyo de IA en `secciones/05_uso_ia.tex`.

## Dependencias

- StarUML (edición del modelo `.mdj`).
- TeX Live o MiKTeX con pdfLaTeX, BibTeX, formato LaTeX2e de 2020-10-01 o posterior y clase IEEEtran.
- Paquetes: inputenc, fontenc, babel (español, `es-tabla`), lmodern, microtype, booktabs, longtable, array, graphicx, amsmath, tikz (PGF), placeins e hyperref.

## Compilación

Desde la raíz del repositorio:

```bash
cd GA/FORM-TL-03
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El informe resultante es `main.pdf`. La bibliografía contiene las obras citadas. Los auxiliares de compilación se excluyen mediante `.gitignore`.

## Evidencias

El modelo se apoya en el alcance y las evidencias de TA-PFC-E1 y en el registro de evidencias de GA-PE-02. `evidencias/MANIFIESTO.md` documenta la procedencia y la integridad de los artefactos. No publicamos datos personales de participantes ni documentos de consentimiento en este directorio.
