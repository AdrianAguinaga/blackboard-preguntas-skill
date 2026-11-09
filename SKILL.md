---
name: blackboard-preguntas
description: Diseña, revisa y valida preguntas de examen para Blackboard Learn Ultra, incluidos TXT importables de opción múltiple y verdadero/falso. Úsala al crear o mejorar reactivos y bancos desde objetivos de aprendizaje o temarios.
---

# Preguntas para Blackboard Ultra

## Preparación

- Define materia, objetivos o temario, cantidad, nivel de dominio (introductorio, básico, medio, avanzado), tipos de pregunta y destino: TXT directo a examen, banco o diseño para edición en Ultra. Pregunta sólo lo que falte y cambie materialmente el resultado.
- Separa el **nivel de dominio** del **proceso cognitivo de Bloom**. Decide Bloom por la tarea mental necesaria para responder, no por un verbo aislado. Si no se indica una distribución, propón una coherente con los objetivos y el tiempo del examen; no impongas cuotas universales.
- Para diseñar o revisar reactivos, lee [diseño de reactivos](references/diseno-reactivos.md). Para elegir capacidades o formato de Blackboard, lee [Blackboard Ultra](references/blackboard-ultra.md).

## Producción y revisión

1. Crea una matriz breve por reactivo: ID, objetivo, tema, Bloom, fuente o fundamento, respuesta y justificación, error conceptual de cada distractor, y estado de revisión. Consérvala fuera del TXT que verán los estudiantes. Si falta una fuente necesaria para confirmar una clave, investígala o marca el reactivo como pendiente; no lo exportes como definitivo.
2. Redacta el enunciado para que el problema sea claro sin leer las opciones. En opción múltiple, usa una respuesta inequívoca y tres distractores plausibles y homogéneos; verifica explícitamente por qué cada distractor es incorrecto. En verdadero/falso, evita absolutos y proposiciones con dos afirmaciones independientes.
3. Revisa sesgos del conjunto: claves repartidas entre A-D sin secuencia obvia, opciones comparables en longitud y forma, términos de la respuesta repetidos en el enunciado, distractores absurdos, duplicados y dependencia entre preguntas. No sacrifiques exactitud para igualar longitudes.
4. Haz una segunda lectura desde la perspectiva de un estudiante competente: intenta defender cada opción, identifica supuestos no expresados y comprueba que la dificultad y Bloom correspondan al objetivo. Corrige o retira preguntas ambiguas.

## Entrega TXT

- Para el modo TXT, usa UTF-8, una pregunta por línea y tabulaciones reales, sin encabezado ni líneas vacías. `MC<TAB>pregunta<TAB>opción A<TAB>correct|incorrect...` hasta D; o `TF<TAB>enunciado<TAB>true|false`. Las etiquetas se escriben en inglés. No antepongas A-D al texto de las opciones.
- Desde la carpeta del skill, ejecuta `python scripts/validar_txt.py ruta/al/archivo.txt`. El resultado comprueba formato y señales cuantificables; no certifica calidad pedagógica.
- Después de importar, confirma conteo y claves en Ultra. Si hay resultados de estudiantes, usa análisis de preguntas para revisar distractores y posibles ambigüedades. Distingue «archivo válido», «importación comprobada» y «reactivo validado por desempeño».
