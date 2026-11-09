# Diseño y auditoría de reactivos

## Fallos frecuentes de preguntas generadas con IA

| Fallo | Control antes de exportar |
|---|---|
| Clave falsa, ninguna respuesta correcta o más de una defendible | Resolver sin ver opciones, contrastar la clave con una fuente y refutar cada distractor bajo las condiciones del enunciado. |
| Distractores inverosímiles o de otra categoría | Asociar cada uno con un error conceptual específico; usar opciones del mismo tipo, escala y sintaxis. |
| Falta de contexto o referencia a figura ausente | Incluir los datos necesarios; comprobar que el reactivo se sostiene por sí solo. |
| Pistas: clave más larga, concordancia, términos repetidos, patrón de letras | Revisar enunciado y opciones juntos; distribuir claves y ajustar la redacción sin perder precisión. |
| Preguntas duplicadas o sólo parafraseadas | Comparar objetivo, operación mental y dato decisivo; conservar sólo variantes que midan algo distinto. |
| Bloom inflado por usar «analiza» o «evalúa» | Describir la operación real para responder; si basta recordar una definición, clasificar como recordar. |
| Hechos inventados o desactualizados | Anclar definiciones, cifras, versiones y casos en fuentes del curso o documentación vigente. |

La evidencia es contextual: en un estudio de preguntas generadas desde videos de ciencia de datos se observaron distractores implausibles y falta de contexto; otro estudio de nueve herramientas encontró claves incorrectas o múltiples, distractores débiles, pistas de redacción y opciones no paralelas. Son motivos para auditar, no tasas esperadas para este skill. [Arif et al., 2024](https://public.websites.umich.edu/~kevynct/pubs/L_S_2024_WorkInProgress_Question_Generation_CRFinal2.pdf); [estudio de herramientas GenAI, 2025](https://www.mdpi.com/2227-7102/15/2/144).

## Distractores que diagnostican

1. Define primero la respuesta y la razón que la hace correcta.
2. Anota tres errores que podría cometer un alumno de este curso: confundir conceptos vecinos, aplicar una regla fuera de su condición o interpretar mal un dato del escenario.
3. Convierte cada error en una opción breve y verosímil. Un distractor debe parecer elegible a quien tiene esa confusión y claramente incorrecto a quien domina el objetivo.
4. Verifica que todas las opciones respondan a la misma pregunta y que ninguna sea parcialmente correcta bajo una interpretación razonable. Evita opciones chistosas, imposibles, «todas las anteriores» y negativas difíciles de leer.
5. Si no hay tres distractores defendibles, cambia el enunciado o el tipo de pregunta; no inventes relleno para completar cuatro opciones.

Una pregunta sobre Spark puede pedir qué operación inicia el cálculo tras `filter` y `select`; ambas son distractores ligados a la confusión entre transformación y acción. La revisión pregunta *por qué* cada opción equivocada es atractiva. [Guía de Monash sobre MCQ](https://www.monash.edu/learning-teaching/teachhq/Assessment/assessment-tasks/ensure-clairty-and-quality).

## Bloom revisado: evidencia que debe producir el alumno

| Proceso | Evidencia | Ejemplo de Big Data |
|---|---|---|
| Recordar | Reconoce un término o hecho. | Identifica `count()` como acción de Spark. |
| Comprender | Explica o clasifica una idea. | Distingue evaluación diferida de ejecución inmediata. |
| Aplicar | Usa una regla en datos nuevos. | Calcula una distancia de Hamming. |
| Analizar | Distingue relaciones, supuestos o errores. | Detecta fuga de datos en una división de entrenamiento y prueba. |
| Evaluar | Juzga alternativas con criterios explícitos. | Elige el plan de validación mejor justificado bajo restricciones. |
| Crear | Produce una solución original y la justifica. | Diseña un flujo de procesamiento para un caso nuevo. |

Bloom y nivel de dominio son ejes distintos. MC puede evaluar recordar, comprender, aplicar y analizar con buenos casos; una selección de la «mejor» opción puede evidenciar parte de evaluar si los criterios están en el enunciado. Para **crear** una solución original, usa respuesta abierta, proyecto u otra evidencia de producción con rúbrica; escoger una opción no demuestra creación. [Taxonomía revisada de Vanderbilt](https://cft.vanderbilt.edu/wp-content/uploads/sites/59/BloomsTaxonomy-mary-forehand.pdf); [Cornell: objetivos y métodos](https://teaching.cornell.edu/teaching-resources/assessing-student-learning/learning-outcome-types-and-recommended-assessment); [Monash: alcance de MCQ](https://www.monash.edu/learning-teaching/teachhq/Assessment/assessment-tasks/ensure-clairty-and-quality).

## Revisión final

- Alineación: cada reactivo mide un objetivo enseñado y la fuente respalda la clave.
- Contenido: una clave correcta, distractores refutables, unidades y condiciones claras.
- Forma: enunciado autosuficiente, lenguaje adecuado, sin pistas ni duplicados.
- Conjunto: cobertura del temario, Bloom justificado y posiciones revisadas.
- Después de aplicar: revisar qué opciones eligieron los estudiantes. Un distractor inesperadamente popular requiere investigación, no corrección automática. [Análisis de preguntas de Blackboard](https://help.anthology.com/blackboard/instructor/en/assessments/questions/question-analysis.html).
