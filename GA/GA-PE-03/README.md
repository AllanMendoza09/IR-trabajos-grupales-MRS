# GA-PE-03 · Especificación de requisitos de software del PFC

**Universidad Técnica Estatal de Quevedo · Ingeniería de Software · ISR-401 · 4.º nivel, paralelo B · SPA 2026–2027**

**Equipo MRS** — Mendoza Palma Allan Jeremy, Rochina Rochina Freddy David y Sánchez Centeno Roselyn Andreina.

## Proyecto y alcance

Estudiamos la atención en mostrador de los locales eléctricos de Quevedo para la plataforma de ventas con módulo de recomendación por inteligencia artificial (PVIA). Seleccionamos los requisitos que explican cómo el vendedor localiza un artículo, revisa equivalencias o complementos y registra una venta, una proforma o un pedido.

Partimos de los [27 requisitos únicos](../GA-PE-02/datos/requisitos_unicos.csv) de GA-PE-02. Conservamos su texto y sus [prioridades MoSCoW](../GA-PE-02/datos/moscow.csv). Contrastamos los [registros originales](../GA-PE-02/datos/requisitos_crudos.csv) con los [casos de uso](../FORM-TL-03/secciones/01_actores_limite.tex) y las [historias de usuario](../FORM-TL-03/secciones/04_historias.tex) de FORM-TL-03.

En [la base de requisitos](datos/requisitos_base.csv) registramos 27 RU. En la columna `seleccionado` marcamos 20 con `S` y siete con `N`. Justificamos cada decisión en `motivo`. Conservamos las categorías de origen. La selección reúne 11 FR, 5 NFR, 2 restricciones (R) y 2 reglas de dominio (D). De RU-15 tomamos la disponibilidad por unidad de despacho y de RU-16 la salida por venta. RU-15 y RU-25 combinan evidencia de usuarios con propuestas del equipo. Solo RU-26 procede íntegramente de una propuesta interna, BRAIN-12.

Redactamos los requisitos EARS en español. Mantenemos los identificadores RU de origen para revisar la selección antes de asignar los códigos RF y RNF.

## Organización de `GA/GA-PE-03/`

| Ruta | Contenido |
| --- | --- |
| `main.tex` | Integramos portada, índice, secciones, anexos y bibliografía. |
| `secciones/00_fundamento.tex` | Cargamos los siete subapartados 00a a 00g, cada uno con su título y etiqueta. |
| `secciones/` · 01 a 06 | Incluimos únicamente los títulos de los seis capítulos de la ERS. |
| `secciones/` · 07 a 11 | Incluimos únicamente los títulos de modelos, coherencia y conclusiones. |
| `anexos/` | Conservamos títulos y etiquetas en A, B y C. En D incluimos las fuentes de trabajo y la declaración de uso de IA. |
| `referencias.bib` | Reunimos las seis obras citadas en el informe. |
| `datos/requisitos_base.csv` | Conservamos la procedencia de cada RU y justificamos su inclusión o exclusión. |
| `datos/` · CSV complementarios | Definimos solo los encabezados de `requisitos_ers.csv`, `entidades.csv`, `relaciones.csv`, `coherencia.csv`, `inconsistencias.csv` y `matriz_trazabilidad.csv`. |
| `modelos/` | Reservamos las fuentes editables de draw.io para ER y DFD (`.drawio`) y de StarUML para UML (`.mdj`). |
| `figuras/` | Reservamos las exportaciones PNG o SVG. |
| `.gitignore` | Excluimos los archivos auxiliares de LaTeX. |

Conservamos un archivo `.gitkeep` vacío en `modelos/` y otro en `figuras/`. Para compilar esta versión solo necesitamos los archivos de texto de la ERS y la bibliografía. Guardamos los CSV en UTF-8 y separamos los campos con comas.

## Compilación

Usamos `pdflatex` con `main.tex` como archivo principal y `bibtex` para la bibliografía. Requerimos `IEEEtran.cls`, `IEEEtran.bst`, las fuentes Latin Modern y el soporte de español de Babel.

Cargamos `inputenc` (utf8), `fontenc` (T1), `babel` (spanish, es-tabla), `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `tabularx`, `graphicx`, `amsmath`, `tikz`, `placeins` e `hyperref` (hidelinks).

Desde `GA/GA-PE-03/` ejecutamos las cuatro pasadas en este orden.

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Obtenemos `main.pdf` en la misma carpeta. Como la carga de secciones y anexos es condicional, verificamos que el índice reúna las doce secciones principales, las siete subsecciones del fundamento y los cuatro anexos. Comprobamos también que las seis citas se resuelvan en la última pasada.

## Convenciones de identificadores

| Patrón | Significado | Aplicación |
| --- | --- | --- |
| RF-nn | Requisito funcional | Identificamos una respuesta observable de PVIA. |
| RNF-nn | Requisito no funcional | Identificamos una condición de calidad verificable. |
| EN-nn | Entidad | Distinguimos los objetos de información del modelo de datos. |
| P0 | Proceso de contexto | Representamos la plataforma y sus intercambios externos. |
| Pn | Proceso de nivel 1 | Descomponemos las funciones del proceso de contexto. |
| D-nn | Almacén de datos | Identificamos los datos que leen y actualizan los procesos. |
| CU-nn | Caso de uso | Conservamos la numeración de FORM-TL-03, como CU-03 para equivalencias y pedidos. |
| RU-nn | Requisito único | Conservamos los códigos RU-01 a RU-27 de GA-PE-02. |

Usamos dos dígitos en `nn` y un entero positivo en `Pn`.
