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
2. Anota dos o tres errores que podría cometer un alumno de este curso, uno por cada distractor previsto. Considera confusiones entre conceptos vecinos, reglas aplicadas fuera de su condición e interpretaciones incorrectas de un dato del escenario.
3. Convierte cada error en una opción breve y verosímil. Un distractor debe parecer elegible a quien tiene esa confusión y claramente incorrecto a quien domina el objetivo.
4. Verifica que todas las opciones respondan a la misma pregunta y que ninguna sea parcialmente correcta bajo una interpretación razonable. Evita opciones chistosas, imposibles, «todas las anteriores» y negativas difíciles de leer.
5. Usa tres opciones si hay dos distractores sólidos. Añade una cuarta cuando represente otro error plausible y el formato lo permita. En exámenes de trayecto usa tres opciones totales. Si faltan distractores sólidos para el formato, reformula la pregunta o cambia el tipo de reactivo.

Una pregunta sobre Spark puede pedir qué operación inicia el cálculo tras `filter` y `select`; ambas son distractores ligados a la confusión entre transformación y acción. La revisión pregunta *por qué* cada opción equivocada es atractiva. [Guía de Monash sobre MCQ](https://www.monash.edu/learning-teaching/teachhq/Assessment/assessment-tasks/ensure-clairty-and-quality).

Un distractor cercano puede variar un elemento decisivo, como incluir el monto límite en una condición que exige superarlo. Revisa que el contraste corresponda a un error plausible, que todas las opciones contesten la misma pregunta y que el par cercano o la repetición de términos no señalen la clave. [Guía del NBME sobre pistas y convergencia](https://www.nbme.org/wp-content/uploads/2022/10/NBME_Item-Writing_Guide_Spanish-2d8.pdf#page=22).

## Especificaciones y evidencia

- Define qué interpretación se quiere sostener con el resultado, qué actuación observable daría evidencia y cómo se puntuará. Asigna a cada objetivo un formato, puntaje y tiempo compatibles con esa evidencia. Para formas paralelas, coteja estas especificaciones en cada versión. [Estándares AERA/APA/NCME, cap. 4](https://www.testingstandards.net/uploads/7/6/6/4/76643089/spanish_standards_pdf.pdf#page=97) · [Diseño centrado en evidencias](https://cresst.org/wp-content/uploads/R632.pdf).
- Usa Bloom revisada para documentar proceso y tipo de conocimiento (factual, conceptual, procedimental o metacognitivo). Usa Webb DOK cuando la profundidad de razonamiento cambie el diseño. Distingue complejidad, exigencia del curso, dificultad prevista y porcentaje de aciertos posterior. [Krathwohl](https://www.chemnet.edu.au/sites/default/files/files/Blooms_taxonomy_2002_Krathwohl.pdf) · [Webb y Christopherson](https://www.webbalign.org/difficulty-and-complexity).
- En un caso abierto, especifica el producto o la justificación que se espera. Para cada criterio de la rúbrica, describe la evidencia completa y parcial y el puntaje. Acepta soluciones equivalentes que cumplan las condiciones. Si se evalúa la conexión y transferencia de ideas, puedes usar SOLO como referencia para describir la calidad de la respuesta. [Ofqual sobre SOLO](https://www.gov.uk/government/publications/understanding-qualification-design/understanding-qualification-design).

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

## Estilo de redacción

Adaptación de la guía editorial (`docs/editorial-guide.md`) y del perfil de voz (`docs/author-voice-profile.md`) de LatexEditor. Usa un registro académico claro y natural, adecuado al vocabulario del curso. El objetivo de aprendizaje y la interpretación inequívoca del reactivo tienen prioridad al decidir qué conservar.

1. **Ordena el enunciado.** En un caso, presenta la situación, luego los datos o condiciones que inciden en la decisión y, al final, una pregunta directa. Si el objetivo sólo requiere una pregunta directa, úsala desde el inicio. En V/F, formula una sola proposición verificable y explicita la condición que determina su valor de verdad cuando sea necesaria.
2. **Afina la oración y el vocabulario.** Prefiere sujetos concretos y verbos precisos. Retira fórmulas como «cabe señalar» y conserva conectores que expresen una relación necesaria. Ajusta la longitud a la complejidad del caso. Usa punto, comas o paréntesis según corresponda y reserva la raya larga para material que deba reproducirse de forma literal. Mantén los términos técnicos del curso y desarrolla una sigla poco familiar cuando su significado quede fuera de lo evaluado.
3. **Protege la decisión que debe tomar el estudiante.** Al editar, conserva datos, unidades, condiciones, negaciones y calificadores que cambien el sentido. Comprueba que la revisión preserve la operación mental y la dificultad prevista. En MC, mantén la misma estructura gramatical y el mismo grado de detalle en todas las opciones, sin repetir en la clave una expresión del enunciado que la delate. En V/F, evita que un absoluto revele la respuesta. Registra una corrección de fondo en la matriz y vuelve a resolver el reactivo.
4. **Sitúa los detalles en la fuente.** Usa las cifras y condiciones del material de curso cuando el caso afirme hechos. Para un caso hipotético, explicita los supuestos necesarios. Si la respuesta depende de un dato de una tabla o figura, entrega el material con el reactivo o incorpora el dato al enunciado para la carga por TXT.

**Ejemplo MC.** «Cabe señalar que un equipo ya entrenó dos modelos y debe elegir uno antes de la evaluación final. ¿Qué conjunto de datos debe usar para compararlos?» se reduce a «Un equipo entrenó dos modelos y debe elegir uno antes de la evaluación final. ¿Con qué conjunto de datos debe compararlos?». Se conservan las opciones «El de entrenamiento», «El de validación», «El de prueba» y «Los tres combinados». La clave es validación. La pregunta sigue pidiendo distinguir la función de los conjuntos a partir de la etapa del proceso.

**Ejemplo V/F.** «La distancia de Hamming entre `1010` y `1000` es 2». La respuesta es falsa porque las cadenas difieren en una posición. El dato que decide la respuesta está en el enunciado.

## Revisión final

- Alineación: cada reactivo mide un objetivo enseñado y la fuente respalda la clave.
- Contenido: una clave correcta, distractores refutables, unidades y condiciones claras.
- Forma: enunciado autosuficiente, registro adecuado al grupo, términos precisos y ausencia de pistas y duplicados.
- Conjunto: cobertura del temario, Bloom justificado y posiciones revisadas.
- Versión fija: permuta con una herramienta y una semilla registrada, conserva órdenes numéricos o lógicos cuando ayuden a leer, y comprueba conteos por posición, rachas y si la clave destaca por longitud. Distingue máximos únicos de empates. Usa estas señales para orientar la revisión, con margen para las repeticiones naturales. Produce el examen y la clave docente a partir del mismo orden.
- Después de aplicar: revisar qué opciones eligieron los estudiantes. Un distractor inesperadamente popular requiere investigación, no corrección automática. [Análisis de preguntas de Blackboard](https://help.anthology.com/blackboard/instructor/en/assessments/questions/question-analysis.html).
