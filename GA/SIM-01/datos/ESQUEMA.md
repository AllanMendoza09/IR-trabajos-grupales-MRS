# Diccionario de datos — FORM-SIM-01

El conjunto de análisis contiene veinte requisitos del dominio matrícula y calificaciones. Los datos publicados conservan identificadores P01–P08 sin nombres ni documentos personales.

## Datos de origen

- `requisitos.csv`: columnas `id,tipo,nombre,texto,verificacion`; doce RF y ocho RNF.
- `moscow.csv`: columnas `id,categoria,esfuerzo,justificacion`; veinte filas con esfuerzo positivo, categoría Must, Should o Could, y justificación.
- `caracteristicas_kano.csv`: columnas `caracteristica_id,requisito_id,caracteristica`; ocho relaciones.
- `instrumento_kano.csv`: columnas `caracteristica_id,tipo_pregunta,pregunta,opciones`; dieciséis preguntas.
- `respuestas_kano.csv`: `participante_id,caracteristica_id,funcional,disfuncional`, con respuestas codificadas de 1 a 5. Existen 40 pares, ocho por participante P01 a P05.
- `kano_respuestas.csv`: `participante,caracteristica,funcional,disfuncional,categoria`; los mismos 40 pares, más la categoría Kano calculada.
- `kano_clasificacion.csv`: frecuencias A/O/M/I/R/Q y categoría predominante para cada una de las ocho características.
- `votos.csv`: `participante_id,requisito_id,puntos`, con veinte requisitos por votante P06 a P08 y 100 puntos enteros no negativos por persona.
- `decision.csv`: `requisito_id,decision,orden_final,justificacion`. La aprobación del alcance requiere la decisión documentada del equipo; la propuesta estadística está en `secciones/06_decision.tex`.

## Rectificación del código P03

Un formulario recibió el código P04 por error de selección. La correspondencia del primer bloque con P03 fue aclarada por el equipo mediante el consentimiento privado ENC-P03.jpg. Se cambió solamente el identificador de ese bloque de ocho respuestas; no se modificaron los valores funcionales o disfuncionales ni las categorías agregadas.

## Resultados calculados

`python3 datos/calcular_resultados.py` produce `datos/calculos/orden_votacion.csv`, `orden_moscow.csv`, `comparacion.csv` y `resumen.json`, además de las tablas en `tablas/`. El coeficiente de Spearman se calcula con la correlación de Pearson de rangos medios para considerar empates. Kano clasifica ocho características, no los veinte requisitos.
