# GA-PE-02: Elicitación y análisis de requisitos del PFC

En esta práctica experimental del equipo MRS trabajamos sobre la plataforma de ventas con módulo de recomendación basado en inteligencia artificial para establecimientos de suministros eléctricos en Quevedo (PVIA). Organizamos el informe para documentar la elicitación y el análisis de requisitos, las partes interesadas, la priorización, los conflictos y el modelado del sistema.

En este primer commit establecemos la estructura del informe en LaTeX, las referencias bibliográficas iniciales y las carpetas de trabajo. Conservamos las secciones y los anexos únicamente con sus encabezados y etiquetas, sin incorporar todavía resultados de campo ni modelos.

## Estructura de carpetas

```text
GA-PE-02/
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
├── modelos/
├── figuras/
├── instrumentos/
└── evidencias/
    └── MANIFIESTO.md
```

Mantenemos las carpetas inicialmente vacías mediante archivos `.gitkeep`. Las referencias corresponden al Anexo D y se administran desde `referencias.bib`. El archivo `main.pdf` se obtiene mediante la compilación y no está excluido por `.gitignore`.

## Compilación

Utilizamos `pdflatex` como compilador, BibTeX para la bibliografía y la clase `IEEEtran` en una sola columna. El archivo principal es `main.tex`. Desde la raíz del repositorio ejecutamos:

```bash
cd GA-PE-02
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El resultado es `main.pdf`. En la estructura inicial mostramos las entradas bibliográficas mediante `\nocite{*}`; al incorporar las citas del informe, retiraremos esa instrucción para conservar únicamente las referencias utilizadas.

## Dependencias de LaTeX

Requerimos la clase `IEEEtran` y su estilo bibliográfico `IEEEtran.bst`. Cargamos exactamente los siguientes paquetes en `main.tex`:

- `inputenc` (UTF-8)
- `fontenc` (T1)
- `babel` (`spanish,es-tabla`)
- `lmodern`
- `microtype`
- `booktabs`
- `longtable`
- `array`
- `graphicx`
- `amsmath`
- `tikz`
- `hyperref`

## Modelado y datos

Utilizaremos StarUML para los casos de uso y draw.io para los modelos i* 2.0. Guardaremos los archivos editables en `modelos/` y las figuras exportadas en `figuras/`. Organizaremos los registros de requisitos en `datos/` y los instrumentos de elicitación en `instrumentos/`.

## Protección de datos personales

No publicamos datos personales de los participantes, consentimientos firmados, grabaciones ni transcripciones literales en el repositorio. Conservamos el material identificable en la carpeta institucional privada asociada a la cuenta `@uteq.edu.ec`, con acceso restringido y custodia cifrada conforme al consentimiento. Identificaremos a los participantes únicamente mediante códigos. Registraremos las evidencias reales en `evidencias/MANIFIESTO.md`, sin divulgar información identificable.
