# Capacidades de Blackboard Ultra para preguntas

Consulta la documentación actual antes de usar una función que dependa de la versión o permisos institucionales. La carga realizada por el usuario confirma que el TXT MC/TF funcionó para su examen; no confirma todas las funciones descritas aquí.

| Ruta | Permite | Límite relevante para el skill |
|---|---|---|
| [TXT directo al examen](https://help.anthology.com/blackboard/instructor/en/assessments/questions/reuse-questions/upload-or-import-questions.html) | Una fila por pregunta; `MC`, `MA`, `TF`, `ESS`, `MAT`, `FIB` y otros tipos documentados. | Sin cabecera ni filas vacías; etiquetas en inglés; recomendado máximo 250 filas por lote; imágenes no admitidas en esta carga. El validador local actual sólo acepta MC/TF. |
| [Edición de MC en Ultra](https://help.anthology.com/Blackboard/Instructor/en/assessments/questions/question-types/multiple-choice-questions.html) | Varias opciones, selección única o múltiple, puntuación, retroalimentación general o por respuesta, título y etiquetas. | El TXT simple no codifica retroalimentación, etiquetas ni metadatos de Bloom. Prepararlos aparte y agregarlos en Ultra si se necesitan. |
| [Presentación](https://help.anthology.com/blackboard/instructor/en/assessments/assessment-settings/presentation-options.html) | Aleatorizar preguntas y opciones MC/MA; también páginas. | `TF` nativo no admite aleatorización de respuestas; si es esencial, crear MC con Verdadero/Falso. No hacer referencias a números de pregunta si se aleatoriza el orden. |
| [Bancos de preguntas](https://help.anthology.com/blackboard/instructor/en/assessments/questions/reuse-questions/question-banks.html) | Guardar, buscar, etiquetar, copiar y reutilizar preguntas; IA integrada para proponer bancos si está habilitada. | «Question bank» en Ultra es biblioteca; al copiar preguntas a un examen, las copias se editan por separado. La importación de bancos usa otra ruta, generalmente ZIP/QTI, no el TXT directo al examen. |
| [Pools de preguntas](https://help.anthology.com/blackboard/instructor/en/assessments/questions/reuse-questions/question-pools.html) | Elegir aleatoriamente N reactivos de un conjunto para cada intento. | Los reactivos de un mismo pool comparten puntaje; editar uno compartido puede afectar otros exámenes. |
| [QTI 2.1](https://help.anthology.com/blackboard/instructor/en/assessments/questions/reuse-questions/qti-packages.html) | Intercambiar ciertos tipos de pregunta mediante paquete ZIP. | No asumir que etiquetas, alineaciones o puntuaciones parciales se conservan; V/F puede volver como MC. Requiere implementación y prueba separadas antes de ofrecer exportación QTI desde el skill. |
| [Análisis de preguntas](https://help.anthology.com/blackboard/instructor/en/assessments/questions/question-analysis.html) | Ver distribución de opciones y porcentaje de aciertos tras los intentos. | Los datos orientan revisión docente; no demuestran por sí solos que un reactivo sea correcto o incorrecto. |

## Elección de entrega

- Para cargar rápidamente preguntas autocorregibles de selección única o V/F, producir TXT y matriz de revisión separada.
- Para etiquetas, retroalimentación específica, multimedia o configuración fina de puntaje, redactar también el contenido de esos campos para edición en Ultra; el TXT no los incorpora automáticamente.
- Para versiones aleatorias, diseñar un banco más amplio y pools equilibrados por objetivo y Bloom. La distribución global del banco no garantiza equivalencia entre versiones.
- Para evaluar diseño, argumentación o creación, recomendar pregunta abierta o tarea con rúbrica; su corrección requiere revisión humana.
