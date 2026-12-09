"""Genera TXT de Blackboard, PDF del estudiante y PDF de clave docente desde un examen.json.

Uso: python generar_examen.py ruta/al/examen.json

El JSON es la única fuente. Secciones en este orden, como en el formato institucional FCA:
I. Opción múltiple (MC), II. Verdadero o falso (TF), III. Relación de columnas (REL) y
IV. Respuesta breve y caso práctico (RB). En MC la opción correcta lleva "correcta": true.
Las opciones MC y las definiciones de relación se ordenan con la semilla del JSON
(salvo "orden_fijo": true). Sin semilla, se busca una que equilibre las letras correctas
y se guarda en el JSON.
"""

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, Image, KeepTogether,
                                NextPageTemplate, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle)

VERDE = colors.HexColor("#00723F")
VERDE_OSC = colors.HexColor("#024731")
OCRE = colors.HexColor("#DD971A")
TEXTO = colors.HexColor("#333333")
GRIS = colors.HexColor("#46574E")
LINEA = colors.HexColor("#BAC9C1")
CAJA = colors.HexColor("#EEF5F0")
W, H = letter
M = 46                      # margen lateral, como el formato de referencia
ANCHO = W - 2 * M
LETRAS = "abcd"
MAYUS = "ABCDEFGHIJ"
TIPOS = {"MC": "Opción Múltiple", "TF": "Verdadero/Falso", "REL": "Relación", "RB": "Respuesta Breve"}
SECCIONES = {
    "MC": ("I. Opción múltiple",
           "Encierra en un círculo o marca claramente el inciso (a, b, c o d) que responda correctamente a cada pregunta."),
    "TF": ("II. Verdadero o falso",
           "Lee cada afirmación y encierra o marca con una X la opción [ V ] si es Verdadera o [ F ] si es Falsa."),
    "REL": ("III. Relación de columnas",
            "Escribe sobre la línea de la izquierda la letra ({rango}) de la columna derecha que corresponda "
            "correctamente a cada concepto. Hay {extra} opciones adicionales que no se utilizan."),
    "RB": ("IV. Respuesta breve y caso práctico",
           "Responde de forma clara, concreta y con letra legible en las líneas asignadas."),
}
INSTRUCCIONES = ("Lee cuidadosamente cada reactivo antes de responder. Contesta con pluma de tinta negra o azul "
                 "y letra legible. En las secciones de opción múltiple, verdadero/falso y relación de columnas no "
                 "se aceptan tachaduras ni uso de corrector; cualquier doble marca anulará el reactivo. Queda "
                 "prohibido el uso de teléfono celular, apuntes o dispositivos electrónicos durante la aplicación "
                 "del examen, salvo autorización expresa del docente.")


def fuentes():
    win = Path("C:/Windows/Fonts")
    if (win / "segoeui.ttf").exists():
        pdfmetrics.registerFont(TTFont("Texto", str(win / "segoeui.ttf")))
        pdfmetrics.registerFont(TTFont("Texto-B", str(win / "segoeuib.ttf")))
        pdfmetrics.registerFontFamily("Texto", normal="Texto", bold="Texto-B")
        return "Texto", "Texto-B"
    return "Helvetica", "Helvetica-Bold"


N, B = fuentes()


def estilo(nombre, tam=10.7, fuente=None, color=TEXTO, **kw):
    return ParagraphStyle(nombre, fontName=fuente or N, fontSize=tam, leading=tam * 1.28, textColor=color, **kw)


ST = {
    "q": estilo("q"), "op": estilo("op", 10.2), "num": estilo("num", 10.5, B, VERDE_OSC),
    "nota": estilo("nota", 9.6, color=GRIS), "caja_t": estilo("ct", 9.5, B, VERDE_OSC),
    "caja": estilo("caja", 9.4), "barra": estilo("barra", 10.7, B, colors.white),
    "tab": estilo("tab", 9.4), "tabB": estilo("tabB", 9.4, B, VERDE_OSC), "tabH": estilo("tabH", 9.4, B, colors.white),
}


# ---------- orden y verificación ----------

def ordenar(examen, semilla):
    """Orden de opciones MC {índice: (opciones, índice correcto)} y de las definiciones de relación."""
    rng = random.Random(semilla)
    mc = {}
    for i, r in enumerate(examen["reactivos"]):
        if r["tipo"] == "MC":
            ops = list(r["opciones"])
            if not r.get("orden_fijo"):
                rng.shuffle(ops)
            mc[i] = (ops, next(k for k, o in enumerate(ops) if o.get("correcta")))
    defs = [r["definicion"] for r in examen["reactivos"] if r["tipo"] == "REL"]
    defs += examen.get("relacion_extra", [])
    rng.shuffle(defs)
    return mc, defs


def equilibrada(orden):
    claves_mc = [v[1] for _, v in sorted(orden[0].items())]
    if not claves_mc:
        return True
    cuenta, base = Counter(claves_mc), len(claves_mc) // 4
    racha = max_racha = 1
    for a, b in zip(claves_mc, claves_mc[1:]):
        racha = racha + 1 if a == b else 1
        max_racha = max(max_racha, racha)
    return all(base <= cuenta[i] <= base + 1 for i in range(4)) and max_racha <= 2


def verificar(examen):
    errores, previo = [], -1
    for n, r in enumerate(examen["reactivos"], 1):
        t = r.get("tipo")
        if t not in SECCIONES:
            errores.append(f"Reactivo {n}: tipo no admitido {t}")
            continue
        pos = list(SECCIONES).index(t)
        if pos < previo:
            errores.append(f"Reactivo {n}: las secciones deben ir en orden MC, TF, REL, RB")
        previo = pos
        if t == "MC" and (len(r["opciones"]) not in (3, 4) or sum(bool(o.get("correcta")) for o in r["opciones"]) != 1):
            errores.append(f"Reactivo {n}: MC requiere 3-4 opciones y exactamente una correcta")
        if t == "TF" and not isinstance(r.get("respuesta"), bool):
            errores.append(f"Reactivo {n}: TF requiere respuesta true/false")
        if t == "REL" and not (r.get("concepto") and r.get("definicion")):
            errores.append(f"Reactivo {n}: REL requiere concepto y definicion")
        if t == "RB" and not (r.get("respuesta_modelo") and r.get("nota")):
            errores.append(f"Reactivo {n}: RB requiere respuesta_modelo y nota (criterio)")
    if errores:
        sys.exit("\n".join(errores))


def claves(examen, orden):
    mc, defs = orden
    salida = []
    for i, r in enumerate(examen["reactivos"]):
        if r["tipo"] == "MC":
            salida.append(LETRAS[mc[i][1]] + ")")
        elif r["tipo"] == "TF":
            salida.append("V" if r["respuesta"] else "F")
        elif r["tipo"] == "REL":
            salida.append(MAYUS[defs.index(r["definicion"])])
        else:
            salida.append("Rúbrica")
    return salida


# ---------- TXT de Blackboard ----------

def limpiar(texto):
    return " ".join(texto.replace("\t", " ").split())


def escribir_txt(examen, orden, ruta):
    """MC y TF uno por línea; la relación de columnas como un MAT; la respuesta breve como ESS."""
    mc, _ = orden
    lineas, rel = [], []
    for i, r in enumerate(examen["reactivos"]):
        if r["tipo"] == "MC":
            campos = ["MC", limpiar(r["enunciado"])]
            for k, op in enumerate(mc[i][0]):
                campos += [limpiar(op["texto"]), "correct" if k == mc[i][1] else "incorrect"]
            lineas.append("\t".join(campos))
        elif r["tipo"] == "TF":
            lineas.append("\t".join(["TF", limpiar(r["enunciado"]), "true" if r["respuesta"] else "false"]))
        elif r["tipo"] == "REL":
            rel += [limpiar(r["concepto"]), limpiar(r["definicion"])]
        else:
            if rel:
                lineas.append("\t".join(["MAT", "Relaciona cada concepto con su definición."] + rel))
                rel = []
            lineas.append("\t".join(["ESS", limpiar(r["enunciado"]), limpiar(r["respuesta_modelo"])]))
    if rel:
        lineas.append("\t".join(["MAT", "Relaciona cada concepto con su definición."] + rel))
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")


# ---------- piezas del PDF ----------

class Marcador(Flowable):
    """Flowable vacío que registra la sección de lo que sigue (para las barras de continuación)."""
    def __init__(self, seccion, es_inicio):
        super().__init__()
        self.seccion, self.es_inicio = seccion, es_inicio
        self.width = self.height = 0

    def draw(self):
        pass


class Circulo(Flowable):
    def __init__(self):
        super().__init__()
        self.width, self.height = 30, 13

    def draw(self):
        self.canv.setStrokeColor(GRIS)
        self.canv.setLineWidth(0.6)
        self.canv.circle(25, 6.2, 3.3)


class Lineas(Flowable):
    def __init__(self, n, sep=22, sangria=23):
        super().__init__()
        self.n, self.sep, self.sangria = n, sep, sangria
        self.width, self.height = ANCHO, n * sep + 8

    def draw(self):
        c = self.canv
        c.setStrokeColor(LINEA)
        c.setLineWidth(0.6)
        for k in range(self.n):
            y = self.height - (k + 1) * self.sep
            c.line(self.sangria, y, ANCHO, y)


class Campos(Flowable):
    """Datos del encabezado del estudiante; imprime los valores que ya se conocen."""
    def __init__(self, m, total):
        super().__init__()
        self.m, self.total = m, total
        self.width, self.height = ANCHO, 116

    def draw(self):
        c, m = self.canv, self.m
        marca = "    ".join(f"[{'X' if t.lower() == m['tipo'].lower() else ' '}] {t}"
                            for t in ("Parcial", "Ordinario", "Extraordinario"))
        filas = [  # (etiqueta, x0, x1, valor); valor None = casillas de tipo
            [("Programa educativo (licenciatura)", 0, 306, m.get("programa", "")), ("Tipo de examen", 320, ANCHO, None)],
            [("Docente", 0, 245, m["docente"]), ("Periodo escolar", 257, 343, m["periodo"]),
             ("Turno", 355, 413, m.get("turno", "")), ("Grupo", 425, ANCHO, m["grupo"])],
            [("Nombre del alumno(a)", 0, 305, ""), ("Matrícula", 317, 403, ""), ("Fecha (día / mes / año)", 415, ANCHO, "")],
            [("Valor del examen", 0, 164, ""), ("Aciertos", 178, 332, ""), ("Calificación", 346, ANCHO, "")],
        ]
        for k, fila in enumerate(filas):
            y = self.height - 8 - k * 30
            for etiqueta, x0, x1, valor in fila:
                c.setFont(B, 8.4)
                c.setFillColor(VERDE_OSC)
                c.drawString(x0, y, etiqueta)
                c.setFillColor(TEXTO)
                if valor is None:
                    c.setFont(N, 9)
                    c.drawString(x0, y - 14, marca)
                    continue
                c.setStrokeColor(LINEA)
                c.setLineWidth(0.6)
                c.line(x0, y - 22, x1, y - 22)
                if valor:
                    c.setFont(N, 9.5)
                    c.drawString(x0 + 2, y - 18, valor)
        c.setFont(N, 9.1)
        y = self.height - 8 - 3 * 30 - 18
        c.drawRightString(164, y, "%")
        c.drawRightString(332, y, f"/ {self.total}")


def barra(texto):
    t = Table([[Paragraph(escape(texto), ST["barra"])]], colWidths=[ANCHO], rowHeights=[22])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), VERDE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9)]))
    return t


def tabla_simple(filas, anchos, extra=()):
    t = Table(filas, colWidths=anchos)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)] + list(extra)))
    return t


def encabezado_primera(titulo, derecha, subtitulo, logo):
    img = Image(str(logo), width=58, height=58) if logo and logo.exists() else Spacer(58, 58)
    texto = [Paragraph("UNIVERSIDAD AUTÓNOMA DE BAJA CALIFORNIA", estilo("u", 11.7, B, VERDE)),
             Paragraph("Facultad de Contaduría y Administración", estilo("f", 11.2))]
    cab = tabla_simple([[img, texto]], [67, ANCHO - 67],
                       [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, 0), 1.2, OCRE),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 4)])
    tit = tabla_simple([[Paragraph(escape(titulo), estilo("t", 23, B, VERDE_OSC)),
                         Paragraph(escape(derecha), estilo("d", 9.5, B, VERDE, alignment=2))]],
                       [ANCHO * 0.6, ANCHO * 0.4], [("VALIGN", (0, 0), (-1, -1), "BOTTOM")])
    return [cab, Spacer(1, 12), tit, Spacer(1, 2), Paragraph(escape(subtitulo), estilo("s", 13, B, VERDE))]


# ---------- documento en dos pasadas ----------

class Documento(BaseDocTemplate):
    """Primera pasada: cuenta páginas y registra la sección con que empieza cada una.
    Segunda pasada: dibuja «Página X de N» y las barras «(continuación)» con el mismo acomodo."""

    def __init__(self, ruta, m, pie_izq, titulo_resto=None, **kw):
        super().__init__(str(ruta), pagesize=letter, leftMargin=M, rightMargin=M, **kw)
        self.m, self.pie_izq, self.titulo_resto = m, pie_izq, titulo_resto
        self.registro, self.paginas, self.pasada = {}, 0, 1
        alto_resto = 136 if titulo_resto else 106
        self.addPageTemplates([
            PageTemplate("primera", [Frame(M, 52, ANCHO, H - 52 - 30, 0, 0, 0, 0)], onPage=self.dibujar),
            PageTemplate("resto", [Frame(M, 52, ANCHO, H - 52 - alto_resto, 0, 0, 0, 0)], onPage=self.dibujar),
        ])

    def afterFlowable(self, f):
        if self.pasada == 1 and isinstance(f, Marcador) and self.page not in self.registro:
            self.registro[self.page] = (f.seccion, f.es_inicio)

    def dibujar(self, c, doc):
        c.saveState()
        pag = doc.page
        if pag > 1:
            c.setFont(B, 8.5)
            c.setFillColor(VERDE)
            c.drawString(M, H - 50, "UABC  |  FACULTAD DE CONTADURÍA Y ADMINISTRACIÓN")
            if not self.titulo_resto:
                c.setFont(N, 8.5)
                c.setFillColor(GRIS)
                c.drawRightString(W - M, H - 50, f"{self.m['materia']} ({self.m['clave']})")
            c.setStrokeColor(OCRE)
            c.setLineWidth(1.2)
            c.line(M, H - 58, W - M, H - 58)
            if self.titulo_resto:
                self.titulo_resto(c)
            elif self.pasada == 2:
                seccion, inicio = self.registro.get(pag, (None, True))
                if seccion and not inicio:
                    c.setFillColor(VERDE)
                    c.rect(M, H - 96, ANCHO, 22, stroke=0, fill=1)
                    c.setFillColor(colors.white)
                    c.setFont(B, 10.7)
                    c.drawString(M + 9, H - 88.5, f"{seccion} (continuación)")
        c.setStrokeColor(LINEA)
        c.setLineWidth(0.6)
        c.line(M, 45, W - M, 45)
        c.setFont(N, 8.4)
        c.setFillColor(GRIS)
        c.drawString(M, 32, self.pie_izq)
        c.drawRightString(W - M, 32, f"Página {pag}" + (f" de {self.paginas}" if self.paginas else ""))
        c.restoreState()


def construir(doc, historia):
    doc.build(historia())
    doc.paginas, doc.pasada = doc.page, 2
    doc.build(historia())


# ---------- PDF del estudiante ----------

def historia_estudiante(examen, orden, logo):
    m, (mc, defs) = examen["meta"], orden
    reactivos = examen["reactivos"]
    s = encabezado_primera("Examen", f"{len(reactivos)} reactivos · 1 punto por reactivo",
                           f"{m['materia']} ({m['clave']})", logo)
    s += [NextPageTemplate("resto"), Spacer(1, 10), Campos(m, len(reactivos)), Spacer(1, 8)]
    caja = Table([[[Paragraph("Instrucciones generales", ST["caja_t"]), Spacer(1, 3),
                    Paragraph(escape(m.get("instrucciones", INSTRUCCIONES)), ST["caja"])]]], colWidths=[ANCHO])
    caja.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CAJA), ("LEFTPADDING", (0, 0), (-1, -1), 10),
                              ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 6),
                              ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    s += [caja, Spacer(1, 12)]

    n_rel = sum(r["tipo"] == "REL" for r in reactivos)
    for tipo, (nombre, nota) in SECCIONES.items():
        items = [(n, r) for n, r in enumerate(reactivos, 1) if r["tipo"] == tipo]
        if not items:
            continue
        nota = nota.format(rango=f"A–{MAYUS[len(defs) - 1]}", extra=len(defs) - n_rel)
        cabecera = [Marcador(nombre, True), barra(nombre), Spacer(1, 6), Paragraph(nota, ST["nota"]), Spacer(1, 4)]
        if tipo == "REL":
            s += [KeepTogether(cabecera + [Spacer(1, 4), relacion(items, defs)]), Spacer(1, 10)]
            continue
        bloques = [reactivo(n, r, mc.get(n - 1)) for n, r in items]
        if items[-1][0] == len(reactivos):
            bloques[-1] = bloques[-1] + [Spacer(1, 14), firmas()]   # las firmas no quedan solas
        s.append(KeepTogether(cabecera + bloques[0]))
        s += [KeepTogether([Marcador(nombre, False)] + b) for b in bloques[1:]]
        s.append(Spacer(1, 12))
    return s


def firmas():
    t = Table([["", "", ""], ["Firma del alumno(a)", "", "Vo. Bo. / Revisión del docente"]],
              colWidths=[ANCHO * 0.44, ANCHO * 0.1, ANCHO * 0.44], rowHeights=[34, 16])
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (0, 0), 0.6, GRIS), ("LINEBELOW", (2, 0), (2, 0), 0.6, GRIS),
                           ("FONT", (0, 1), (-1, 1), N, 8.8), ("TEXTCOLOR", (0, 1), (-1, 1), TEXTO),
                           ("ALIGN", (0, 1), (-1, 1), "CENTER")]))
    return t


def reactivo(n, r, mc):
    num = Paragraph(f"{n}.", ST["num"])
    if r["tipo"] == "TF":
        vf = Paragraph("[ V ]&nbsp;&nbsp;&nbsp;&nbsp;[ F ]", estilo("vf", 10.2, B, VERDE_OSC, alignment=2))
        return [tabla_simple([[num, Paragraph(escape(r["enunciado"]), ST["q"]), vf]], [23, ANCHO - 23 - 78, 78],
                             [("LINEBELOW", (0, 0), (-1, -1), 0.5, LINEA), ("TOPPADDING", (0, 0), (-1, -1), 7),
                              ("BOTTOMPADDING", (0, 0), (-1, -1), 8)])]
    bloque = [Spacer(1, 8), tabla_simple([[num, Paragraph(escape(r["enunciado"]), ST["q"])]], [23, ANCHO - 23])]
    if r["tipo"] == "MC":
        ops = [[Circulo(), Paragraph(f"{LETRAS[k]})", ST["op"]), Paragraph(escape(o["texto"]), ST["op"])]
               for k, o in enumerate(mc[0])]
        bloque += [Spacer(1, 3), tabla_simple(ops, [34, 15, ANCHO - 49])]
    else:
        bloque.append(Lineas(r.get("lineas", 4)))
    return bloque


def relacion(items, defs):
    izq = [[Paragraph("Conceptos", ST["tabB"]), "", ""]]
    izq += [[Paragraph("_____", estilo("l", 10, color=GRIS)), Paragraph(f"{n}.", ST["num"]),
             Paragraph(escape(r["concepto"]), ST["op"])] for n, r in items]
    der = [[Paragraph("Definiciones", ST["tabB"]), ""]]
    der += [[Paragraph(f"{MAYUS[k]})", ST["num"]), Paragraph(escape(d), ST["op"])] for k, d in enumerate(defs)]
    linea = [("LINEBELOW", (0, 0), (-1, 0), 0.6, LINEA), ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
             ("TOPPADDING", (0, 1), (-1, 1), 6), ("SPAN", (0, 0), (-1, 0))]
    t_izq = tabla_simple(izq, [34, 22, 160], linea + [("BOTTOMPADDING", (0, 1), (-1, -1), 11)])
    t_der = tabla_simple(der, [22, ANCHO - 250], linea + [("BOTTOMPADDING", (0, 1), (-1, -1), 6)])
    return tabla_simple([[t_izq, t_der]], [228, ANCHO - 228])


# ---------- PDF de la clave ----------

def tabla_clave(filas, anchos):
    t = Table(filas, colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), VERDE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]
                          + [("BACKGROUND", (0, k), (-1, k), CAJA) for k in range(2, len(filas), 2)]))
    return t


def historia_clave(examen, orden, logo):
    m, reactivos, mc = examen["meta"], examen["reactivos"], orden[0]
    s = encabezado_primera("Clave de respuestas", "USO EXCLUSIVO DOCENTE", "Matriz de especificaciones", logo)
    sub = tabla_simple([[Paragraph(f"{escape(m['materia'])} ({escape(m['clave'])})", estilo("a", 10.5)),
                         Paragraph(f"{m['tipo']} · Grupo {m['grupo']} · {len(reactivos)} reactivos",
                                   estilo("b", 9.6, color=GRIS, alignment=2))]], [ANCHO * 0.6, ANCHO * 0.4])
    s += [NextPageTemplate("resto"), Spacer(1, 2), sub, Spacer(1, 8)]

    filas = [[Paragraph(t, ST["tabH"]) for t in
              ("N.º", "Unidad / Meta", "Bloom", "Tipo", "Clave", "Justificación / Criterio de evaluación")]]
    for i, (r, c) in enumerate(zip(reactivos, claves(examen, orden))):
        just = mc[i][0][mc[i][1]]["nota"] if r["tipo"] == "MC" else r["nota"]
        filas.append([Paragraph(str(i + 1), ST["tabB"]), Paragraph(escape(r["tema"]), ST["tab"]),
                      Paragraph(r["bloom"], ST["tab"]), Paragraph(TIPOS[r["tipo"]], ST["tab"]),
                      Paragraph(c, ST["tabB"]), Paragraph(escape(just), ST["tab"])])
    s.append(tabla_clave(filas, [30, 66, 66, 84, 50, ANCHO - 296]))

    cab = ["Unidad", "Evidencia esperada", "OM", "V/F", "Rel.", "RB", "Puntos"]
    filas = [[Paragraph(x, ST["tabH"]) for x in cab]]
    for u, info in examen["unidades"].items():
        de_u = [r for r in reactivos if str(r["unidad"]) == u]
        cuenta = Counter(r["tipo"] for r in de_u)
        filas.append([Paragraph(f"U{u}. {escape(info['nombre'])}", ST["tab"]), Paragraph(escape(info["evidencia"]), ST["tab"])]
                     + [Paragraph(str(cuenta[k]), ST["tab"]) for k in SECCIONES] + [Paragraph(str(len(de_u)), ST["tabB"])])
    total = Counter(r["tipo"] for r in reactivos)
    filas.append([Paragraph("Total", ST["tabB"]), ""] + [Paragraph(str(total[k]), ST["tabB"]) for k in SECCIONES]
                 + [Paragraph(str(len(reactivos)), ST["tabB"])])
    s.append(KeepTogether([Spacer(1, 16), Paragraph("Distribución por unidad", estilo("h", 11.5, B, VERDE_OSC)),
                           Spacer(1, 6), tabla_clave(filas, [124, ANCHO - 124 - 4 * 34 - 44, 34, 34, 34, 34, 44]),
                           Spacer(1, 8), Paragraph(
                               f"Semilla de orden: {m['semilla']}. Tiempo previsto: {m['duracion_min']} minutos. "
                               f"Fuente del temario: {escape(m['fuente_temario'])}", estilo("pie", 8.6, color=GRIS))]))
    return s


def titulo_clave_resto(m, total):
    def dibujar(c):
        c.setFont(B, 23)
        c.setFillColor(VERDE_OSC)
        c.drawString(M, H - 90, "Clave de respuestas")
        c.setFont(B, 9.5)
        c.setFillColor(VERDE)
        c.drawRightString(W - M, H - 90, "USO EXCLUSIVO DOCENTE")
        c.setFont(B, 13)
        c.drawString(M, H - 108, "Matriz de especificaciones")
        c.setFont(N, 10.5)
        c.setFillColor(TEXTO)
        c.drawString(M, H - 124, f"{m['materia']} ({m['clave']})")
        c.setFont(N, 9.6)
        c.setFillColor(GRIS)
        c.drawRightString(W - M, H - 124, f"{m['tipo']} · Grupo {m['grupo']} · {total} reactivos")
    return dibujar


# ---------- principal ----------

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("examen", type=Path)
    args = parser.parse_args()
    ruta = args.examen.resolve()
    examen = json.loads(ruta.read_text(encoding="utf-8"))
    verificar(examen)

    m = examen["meta"]
    if m.get("semilla") is None:
        m["semilla"] = next(k for k in range(1, 100000) if equilibrada(ordenar(examen, k)))
        ruta.write_text(json.dumps(examen, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    orden = ordenar(examen, m["semilla"])

    nombre = f"{m['grupo']}_{m['tipo']}"
    logo = (ruta.parent / m["logo"]).resolve() if m.get("logo") else None
    titulo = f"{m['materia']} · {m['tipo']} · Grupo {m['grupo']}"
    escribir_txt(examen, orden, ruta.parent / f"Blackboard_{nombre}.txt")
    construir(Documento(ruta.parent / f"Examen_{nombre}.pdf", m, "UABC · Facultad de Contaduría y Administración",
                        topMargin=30, bottomMargin=52, title=titulo, author=m["docente"]),
              lambda: historia_estudiante(examen, orden, logo))
    construir(Documento(ruta.parent / f"Clave_{nombre}.pdf", m, "Uso exclusivo docente · Clave de respuestas",
                        titulo_resto=titulo_clave_resto(m, len(examen["reactivos"])),
                        topMargin=30, bottomMargin=52, title="Clave · " + titulo, author=m["docente"]),
              lambda: historia_clave(examen, orden, logo))
    print(f"Semilla {m['semilla']}. Claves: {' '.join(claves(examen, orden))}")
    print(f"Generados en {ruta.parent}: Blackboard_{nombre}.txt, Examen_{nombre}.pdf, Clave_{nombre}.pdf")


if __name__ == "__main__":
    main()
