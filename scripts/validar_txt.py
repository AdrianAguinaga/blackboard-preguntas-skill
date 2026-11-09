"""Valida la estructura de preguntas MC/TF para la carga por TXT en Blackboard."""

import collections
import sys
from pathlib import Path


def validar(path: Path) -> int:
    raw = path.read_text(encoding="utf-8")
    errors = []
    if raw.startswith("\ufeff"):
        errors.append("Guardar UTF-8 sin BOM")
        raw = raw[1:]
    positions = collections.Counter()
    types = collections.Counter()
    stems = {}
    longest_correct = 0
    lines = raw.splitlines()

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
            if len(fields) != 10:
                errors.append(f"Línea {number}: MC requiere 10 campos; hay {len(fields)}")
                continue
            marks = fields[3::2]
            if marks.count("correct") != 1 or any(mark not in ("correct", "incorrect") for mark in marks):
                errors.append(f"Línea {number}: MC requiere exactamente un 'correct' y tres 'incorrect'")
                continue
            answers = fields[2::2]
            if len(set(answer.casefold().strip() for answer in answers)) != 4:
                errors.append(f"Línea {number}: opciones duplicadas")
            index = marks.index("correct")
            positions["ABCD"[index]] += 1
            if len(answers[index]) == max(map(len, answers)):
                longest_correct += 1
        elif kind == "TF":
            if len(fields) != 3 or fields[2] not in ("true", "false"):
                errors.append(f"Línea {number}: TF requiere 3 campos y respuesta 'true' o 'false'")
        else:
            errors.append(f"Línea {number}: tipo no admitido: {kind}")

    if not lines:
        errors.append("Archivo vacío")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Válido: {len(lines)} preguntas; MC={types['MC']}, TF={types['TF']}")
    print("Correctas por posición:", ", ".join(f"{k}={positions[k]}" for k in "ABCD"))
    print(f"Correcta entre las opciones más largas: {longest_correct}/{types['MC']}")
    if len(lines) > 250:
        print("Aviso: Anthology recomienda lotes de hasta 250 preguntas")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python validar_txt.py archivo.txt")
    try:
        sys.exit(validar(Path(sys.argv[1])))
    except (OSError, UnicodeError) as exc:
        sys.exit(f"No se pudo leer el archivo: {exc}")
