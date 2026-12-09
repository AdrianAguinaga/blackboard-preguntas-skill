---
name: blackboard-preguntas
description: Diseña, revisa y valida preguntas de examen para Blackboard Learn Ultra, incluidos TXT importables de opción múltiple y verdadero/falso. Úsala al crear o mejorar reactivos y bancos desde objetivos de aprendizaje o temarios.
---

# Preguntas para Blackboard Ultra

## Preparación

- Define materia, objetivos o temario, cantidad, nivel de dominio (introductorio, básico, medio, avanzado), tipos de pregunta y destino: TXT directo a examen, banco o diseño para edición en Ultra. Pregunta sólo lo que falte y cambie materialmente el resultado.
- En opción múltiple admite tres o cuatro opciones totales. Para un examen de trayecto, usa exactamente tres.
- Separa el **nivel de dominio** del **proceso cognitivo de Bloom**. Decide Bloom por la tarea mental necesaria para responder, no por un verbo aislado. Si no se indica una distribución, propón una coherente con los objetivos y el tiempo del examen; no impongas cuotas universales.
- Antes de redactar un examen completo, prepara una tabla de especificaciones con los objetivos, la evidencia observable, el formato, la cobertura y la puntuación. Usa el temario acordado para establecer qué conocimientos y procesos evaluar.
- Para diseñar o revisar reactivos, lee [diseño de reactivos](references/diseno-reactivos.md), incluida su sección de redacción. Para elegir capacidades o formato de Blackboard, lee [Blackboard Ultra](references/blackboard-ultra.md).

## Producción y revisión

1. Crea una matriz breve por reactivo con ID, objetivo, tema, proceso de Bloom, tipo de conocimiento, fuente, clave razonada, error de cada distractor y estado de revisión. Consérvala en la guía docente. Si falta sustento para la clave, confirma la fuente o deja el reactivo pendiente.
2. Redacta el enunciado para que el problema sea claro sin leer las opciones. En opción múltiple, usa una respuesta inequívoca y dos o tres distractores plausibles y homogéneos. Verifica por qué cada distractor es incorrecto. En verdadero/falso, evita absolutos y proposiciones con dos afirmaciones independientes. En casos abiertos, define qué debe entregar el estudiante y prepara una rúbrica con criterios observables y crédito parcial.
3. Aplica la [revisión editorial](references/diseno-reactivos.md#estilo-de-redacción) al enunciado y a sus opciones. Si editas un reactivo existente, coteja los datos y condiciones con la versión anterior y vuelve a comprobar la clave, los distractores y el objetivo evaluado.
4. Revisa la distribución de claves por número de opciones, de A a C con tres y de A a D con cuatro. Busca secuencias obvias, pistas por longitud, forma o términos repetidos, distractores absurdos, duplicados y dependencia entre preguntas. Prioriza la exactitud al ajustar longitudes.
5. Haz una segunda lectura desde la perspectiva de un estudiante competente: intenta defender cada opción, identifica supuestos no expresados y comprueba que la dificultad y Bloom correspondan al objetivo. Corrige o retira preguntas ambiguas.
6. Para exportar una versión fija, permuta las opciones cuyo orden sea libre con una semilla registrada. Mueve cada opción junto con su etiqueta de corrección y deriva la clave docente del mismo orden que el examen. Conserva el orden cuando sea parte de la interpretación.

## Examen completo desde una sola fuente (formato mixto FCA)

- Es el formato por defecto para todo examen impreso o de Blackboard del docente, salvo que pida otro. Requiere `reportlab`; usa Segoe UI si está instalada.
- El formato institucional mixto tiene cuatro secciones en este orden: I. Opción múltiple (`MC`), II. Verdadero o falso (`TF`), III. Relación de columnas (`REL`) y IV. Respuesta breve y caso práctico (`RB`). Composición de referencia para 30 reactivos de un punto: 12 MC de cuatro opciones, 8 V/F (mitad verdaderas), 5 conceptos de relación con dos definiciones de más y 5 respuestas breves.
- Redacta todo en un `examen.json` (plantilla: un examen previo del proyecto). `meta`: universidad, unidad académica, materia, clave, grupo, periodo, tipo, docente, duración, logo relativo, fuente del temario e instrucciones; `programa` y `turno` vacíos se dejan para que el alumno los llene. `unidades`: nombre y evidencia. Cada reactivo lleva `tipo`, `unidad`, `tema` («U1 · M1.1»), `bloom`, `conocimiento` y `nota` (justificación o criterio que aparece en la clave). MC: `opciones` con `texto`, `nota` y `"correcta": true` en una sola; `"orden_fijo": true` si el orden es numérico. TF: `respuesta`. REL: `concepto` y `definicion`, más `relacion_extra` a nivel raíz. RB: `respuesta_modelo`, criterio con crédito parcial en `nota` y `lineas`.
- Ejecuta `python scripts/generar_examen.py ruta/examen.json`. Genera junto al JSON `Examen_<grupo>_<tipo>.pdf` (encabezado FCA con campos, barras de sección con «continuación», firmas), `Clave_<grupo>_<tipo>.pdf` (matriz de especificaciones y distribución por unidad) y `Blackboard_<grupo>_<tipo>.txt` (MC, TF, un MAT con todos los pares y un ESS por respuesta breve). Sin `meta.semilla`, elige una que equilibre las letras y la guarda.
- Para varios grupos con preguntas distintas, usa una carpeta y un JSON por grupo, la misma distribución por unidad y sección, y sólo temas visibles para ese grupo.
- Revisa los PDF renderizados: ninguna página debe quedar con sólo las firmas o un reactivo suelto; ajusta `lineas` si hace falta.

## Entrega TXT

- En Ultra, el MAT cuenta como una sola pregunta: asígnale tantos puntos como pares tenga. Los ESS se califican a mano con el criterio de la clave.
- Para el modo TXT, usa UTF-8, una pregunta por línea y tabulaciones reales, sin encabezado ni líneas vacías. En `MC<TAB>pregunta<TAB>opción<TAB>correct|incorrect`, repite el par opción y etiqueta tres o cuatro veces. En verdadero/falso usa `TF<TAB>enunciado<TAB>true|false`. Escribe las etiquetas en inglés y empieza cada opción directamente con su texto. Entrega los casos abiertos y sus rúbricas por separado para calificación docente.
- Desde la carpeta de la skill, ejecuta `python scripts/validar_txt.py ruta/al/archivo.txt`. Para un examen de trayecto añade `--trayecto`. El resultado comprueba formato y señales cuantificables. La revisión docente determina la calidad pedagógica.
- Después de importar, confirma conteo y claves en Ultra. Si hay resultados de estudiantes, usa análisis de preguntas para revisar distractores y posibles ambigüedades. Distingue «archivo válido», «importación comprobada» y «reactivo validado por desempeño».
