"""Valida la estructura de preguntas MC/TF/MAT/ESS para la carga por TXT en Blackboard."""

import argparse
import collections
import sys
from pathlib import Path


def validar(path: Path, *, trayecto: bool = False) -> int:
    raw = path.read_text(encoding="utf-8")
    errors = []
    if raw.startswith("\ufeff"):
        errors.append("Guardar UTF-8 sin BOM")
        raw = raw[1:]
    positions = collections.defaultdict(collections.Counter)
    types = collections.Counter()
    stems = {}
    longest_correct = 0
    lines = raw.splitlines()
    valid_mc_fields = (8,) if trayecto else (8, 10)
    required_options = "3" if trayecto else "3 o 4"

    for number, line in enumerate(lines, 1):
        fields = line.split("\t")
        if not line.strip() or any(not part.strip() for part in fields):
            errors.append(f"Línea {number}: campo vacío")
            continue
        kind = fields[0]
        types[kind] += 1
        if len(fields) > 1:
            stem = " ".join(fields[1].casefold().split())
            if stem in stems:
                errors.append(f"Línea {number}: enunciado duplicado de la línea {stems[stem]}")
            else:
                stems[stem] = number
        if kind == "MC":
            if len(fields) not in valid_mc_fields:
                errors.append(
                    f"Línea {number}: MC requiere {required_options} opciones "
                    f"con una etiqueta cada una; hay {len(fields)} campos"
                )
                continue
            marks = fields[3::2]
            if marks.count("correct") != 1 or any(mark not in ("correct", "incorrect") for mark in marks):
                errors.append(f"Línea {number}: MC requiere exactamente un 'correct' y el resto 'incorrect'")
                continue
            answers = fields[2::2]
            option_count = len(answers)
            if len({answer.casefold().strip() for answer in answers}) != option_count:
                errors.append(f"Línea {number}: opciones duplicadas")
            index = marks.index("correct")
            positions[option_count]["ABCD"[index]] += 1
            if len(answers[index]) == max(map(len, answers)):
                longest_correct += 1
        elif kind == "TF":
            if len(fields) != 3 or fields[2] not in ("true", "false"):
                errors.append(f"Línea {number}: TF requiere 3 campos y respuesta 'true' o 'false'")
        elif kind == "MAT":
            if len(fields) < 6 or len(fields) % 2:
                errors.append(f"Línea {number}: MAT requiere al menos dos pares concepto-definición")
        elif kind == "ESS":
            if len(fields) not in (2, 3):
                errors.append(f"Línea {number}: ESS requiere pregunta y, opcionalmente, respuesta modelo")
        else:
            errors.append(f"Línea {number}: tipo no admitido: {kind}")

    if not lines:
        errors.append("Archivo vacío")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Válido: {len(lines)} preguntas; MC={types['MC']}, TF={types['TF']}, MAT={types['MAT']}, ESS={types['ESS']}")
    for option_count, counts in sorted(positions.items()):
        distribution = ", ".join(f"{letter}={counts[letter]}" for letter in "ABCD"[:option_count])
        print(f"Correctas por posición ({option_count} opciones): {distribution}")
    print(f"Correcta entre las opciones más largas: {longest_correct}/{types['MC']}")
    if len(lines) > 250:
        print("Aviso: Anthology recomienda lotes de hasta 250 preguntas")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Archivo TXT con preguntas de Blackboard")
    parser.add_argument("--trayecto", action="store_true", help="Exige tres opciones en cada pregunta MC")
    args = parser.parse_args()
    try:
        sys.exit(validar(args.archivo, trayecto=args.trayecto))
    except (OSError, UnicodeError) as exc:
        sys.exit(f"No se pudo leer el archivo: {exc}")
