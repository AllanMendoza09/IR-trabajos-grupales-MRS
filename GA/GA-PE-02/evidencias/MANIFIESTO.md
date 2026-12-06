# Manifiesto de evidencias

| Archivo | Fecha | Duración | SHA-256 | Observación |
| --- | --- | --- | --- | --- |
| `datos/cuestionario_cajeros.csv` | 04/12/2026 | No registrada | `21c587e3c51b00f062624d1bdc072ca1a6e830452a29f098c3cae30867a977be` | Copia pública por rol con códigos; excluye marcas temporales y consentimiento. |
| Exportación privada del formulario: cajeros | 04/12/2026 | No registrada | `131c6c4e509dd518ddb468333c50503fe7077db3307d02daaa579db7c3a54380` | Exportación original de Google Forms; conserva marcas temporales y aceptación de consentimiento; acceso privado. |
| `datos/cuestionario_administrador.csv` | 04/12/2026 | No registrada | `a7654d475e9841edb5cc3ec483fed2b544c71d3d54dbd2287a2fd1b7492c5485` | Copia pública por rol con códigos; excluye marcas temporales y consentimiento. |
| Exportación privada del formulario: administrador | 04/12/2026 | No registrada | `a19fcd6c712ac83a4512c22897076da6d627c788456e426753386b50350be106` | Exportación original de Google Forms; conserva marcas temporales y aceptación de consentimiento; acceso privado. |
| `datos/cuestionario_clientes.csv` | 04/12/2026 | No registrada | `9cafd5129fd106f5f9a747edf29d6337c3e1655e92508e95e2984b0b1cdb11ff` | Copia pública por rol con códigos; excluye marcas temporales y consentimiento. |
| Exportación privada del formulario: clientes | 04/12/2026 | No registrada | `51695fd45290892ec7f4ce086e2f975f44789f8c267686a72fce0c5d6c819348` | Exportación original de Google Forms; conserva marcas temporales y aceptación de consentimiento; acceso privado. |
| ACTA-ELI-CAJ-01_transcripcion.pdf (privado) | 19/11/2026 | 16 min | `6d7dee2fd877136ea70905f8388b3c40b8075c5b07662c976a6affe7cf1bb7af` | Transcripción en PDF; custodia privada. |
| ACTA-ELI-CAJ-01_audio.m4a (privado) | 19/11/2026 | 16 min | `463834b979b2cfa489609a1791f768510cb99c322998aa3a9904506a28c1b5bd` | Grabación en M4A; custodia privada; no publicar. |
| ACTA-ELI-CAJ-01_consentimiento.pdf (privado) | 19/11/2026 | No aplica | `ea2d19c7798990e4494a98696b67e4eb3fb4a0174e84776e9c1415eb42962a5b` | Consentimiento firmado en PDF; custodia privada; no publicar. |
| ACTA-ELI-CAJ-02_transcripcion.pdf (privado) | 19/11/2026 | 13 min | `01b86480681dd548980243a9ba3dc4d949a20e34b227a9582909461625994b7e` | Transcripción en PDF; custodia privada. |
| ACTA-ELI-CAJ-02_audio.m4a (privado) | 19/11/2026 | 13 min | `0a51d8d58550a61df7686d0b3277594098db288e73c9474da0c66c56ed074946` | Grabación en M4A; custodia privada; no publicar. |
| ACTA-ELI-CAJ-02_consentimiento.pdf (privado) | 19/11/2026 | No aplica | `0ea109657fc6d41f01b4b266034cfcc65c221c478631e4f0e054d2f1a299b9c6` | Consentimiento firmado en PDF; custodia privada; no publicar. |
| ACTA-ELI-ADM-01_transcripcion.pdf (privado) | 19/11/2026 | 33 min | `bc950fa11ff7ff0984506b8caa36b3dc02c1fa48a1d535b3b8cc87385d150988` | Transcripción en PDF; custodia privada. El análisis excluye el contenido anterior al consentimiento. |
| ACTA-ELI-ADM-01_audio.m4a (privado) | 19/11/2026 | 33 min | `78da2670506a6b8b4567012ae80e76e1181ba57d5e6d9a4c843af67a4b80ce42` | Grabación en M4A; custodia privada; no publicar. El análisis excluye el fragmento anterior al consentimiento. |
| ACTA-ELI-ADM-01_consentimiento.pdf (privado) | 19/11/2026 | No aplica | `c2885509bc950e85a70de20c572da973714fd7f909d6bb9158fe1fe6a636000a` | Consentimiento firmado en PDF; custodia privada; no publicar. |
| `datos/brainstorming.csv` | 04/12/2026 | 30 min | `6a7be66bae5e51ab55e5fa168bd7c51ce33dafa51f14a3391bfa473235fa90b1` | 14 propuestas del equipo elaboradas con guía de IA, revisadas, modificadas y validadas internamente en BRAIN-01. |
| `evidencias/Brainstorming_BRAIN-01.md` | 04/12/2026 | 30 min | `58e335ca0f7bf609e92b4a150c0aaa1070ebfd11c5b06a1bc8fc016f9a6e053a` | Registro de la reunión interna y las seis agrupaciones; no es una transcripción cronológica. |
| `anexos/A_actas.tex` | 19/11/2026 | 16, 13 y 33 min | `55bb153ac7c85372589ad36b44ccc5882648f4edef4daa823dd784bef0512b12` | Resúmenes anonimizados de las entrevistas; no sustituyen los originales privados. |
| `datos/requisitos_crudos.csv` | 19/11/2026 y 04/12/2026 | No aplica | `6242f5792aa1147017e0267f1b53ae1cc0268432cb40408b0b83dae8821ded7d` | 41 registros de elicitación; catálogo derivado con fuentes, técnicas y fechas. |

Calculamos las huellas públicas sobre los bytes versionados o sobre la versión LF que integramos. Las nueve huellas de audios, consentimientos y transcripciones corresponden al archivo de resultados de PowerShell generado por el equipo sobre los originales de la carpeta privada. La huella del consentimiento CAJ-01 coincide también con la copia PDF previamente comprobada; las demás identifican los archivos según nuestro registro local. Conservamos fuera del repositorio los originales y las exportaciones identificables. Las huellas permiten comprobar la identidad de los bytes y no acreditan por sí mismas la autenticidad del contenido. No incluimos la huella de este manifiesto dentro de sí mismo.

Para comprobar un archivo público desde la raíz del repositorio: `git show HEAD:GA/GA-PE-02/<ruta> | sha256sum` (Git Bash). Para un original privado en PowerShell: `Get-FileHash -LiteralPath "ruta-del-archivo" -Algorithm SHA256`. No normalizamos ni editamos los originales privados para calcular su huella.
