#!/usr/bin/env python3
"""Verifica la consistencia interna del paper (sin mirar las fuentes).

Uso:
    python3 verificar_consistencia.py <paper.md> [--formato apa|ieee|auto]

Revisa:
  1. Marcadores pendientes: [FALTA: …], [CITA REQUERIDA], [@clave], TODO, "Tabla xx", "Figura X".
  2. Tablas, figuras y ecuaciones: todas citadas, citadas en orden y sin citas a elementos inexistentes.
  3. Abreviaturas: usadas sin definir o definidas más de una vez.
  4. Citas ↔ referencias: IEEE ([n]) o APA (Autor, año).
  5. Secciones obligatorias presentes.
Código de salida 1 si hay errores (E); las advertencias (A) no cambian el código.
"""
import argparse
import re
import sys
from pathlib import Path

SECCIONES = {
    "resumen/abstract": r"^#+\s*(\d+\.?\s*)?(resumen|abstract)\b",
    "introducción": r"^#+\s*(\d+\.?\s*)*(introducci[oó]n|introduction)\b",
    "métodos": r"^#+\s*(\d+\.?\s*)*(materiales y m[eé]todos|metodolog[ií]a|m[eé]todos|materials and methods|methods|experimental)",
    "resultados": r"^#+\s*(\d+\.?\s*)*(resultados|results)",
    "conclusiones": r"^#+\s*(\d+\.?\s*)*(conclusi[oó]n|conclusiones|conclusions?)\b",
    "referencias": r"^#+\s*(\d+\.?\s*)*(referencias|references|bibliograf[ií]a)\b",
}
ABREV_IGNORAR = {
    "DE", "SD", "ANOVA", "HSD", "USA", "EE", "UU", "UK", "II", "III", "IV", "VI", "VII", "VIII",
    "IX", "XI", "XII", "DOI", "URL", "ISO", "SI", "PDF", "API", "TABLA", "TABLE", "FIG", "NOTA",
    "OK", "ID", "CV", "LOD", "LOQ", "pH", "RPM", "UV", "IR", "MS", "DW", "FW", "IEEE", "APA",
    "FALTA", "CITA", "REQUERIDA", "TODO", "TBD",
    # unidades frecuentes
    "MPa", "GPa", "kPa", "Pa", "MHz", "GHz", "kHz", "Hz", "kV", "MW", "GW", "kW", "W", "MJ", "GB", "MB", "TB",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paper")
    ap.add_argument("--formato", choices=["apa", "ieee", "auto"], default="auto")
    a = ap.parse_args()
    text = Path(a.paper).read_text(encoding="utf-8")
    lines = text.splitlines()

    errores, avisos = [], []

    # Separar cuerpo y referencias
    m_ref = re.search(SECCIONES["referencias"], text, re.I | re.M)
    body = text[: m_ref.start()] if m_ref else text
    refs = text[m_ref.end():] if m_ref else ""

    # 1. Marcadores
    marcadores = [
        (r"\[FALTA:[^\]]*\]", "dato faltante"),
        (r"\[CITA REQUERIDA\]", "cita requerida"),
        (r"\[@[^\]]+\]", "cita sin convertir al formato final"),
        (r"\bTODO\b|\bTBD\b", "TODO"),
        (r"\b(Tabla|Table|Figura|Figure|Fig\.)\s+(xx|XX|X|x|\?)\b", "número de tabla/figura sin asignar"),
    ]
    for rx, nombre in marcadores:
        for i, ln in enumerate(lines, 1):
            for m in re.finditer(rx, ln):
                errores.append(f"E línea {i}: {nombre}: {m.group(0)}")

    # 2. Tablas, figuras, ecuaciones
    def elementos(patron_def, patron_cita, nombre):
        definidas = []
        for i, ln in enumerate(lines, 1):
            m = re.match(patron_def, ln.strip(), re.I)
            if m:
                definidas.append((int(m.group(1)), i))
        nums_def = [n for n, _ in definidas]
        citas = []
        for i, ln in enumerate(body.splitlines(), 1):
            if re.match(patron_def, ln.strip(), re.I):
                continue
            for m in re.finditer(patron_cita, ln, re.I):
                for n in re.findall(r"\d+", m.group(1)):
                    citas.append((int(n), i))
        nums_cit = []
        for n, _ in citas:
            if n not in nums_cit:
                nums_cit.append(n)
        for n in nums_def:
            if n not in nums_cit:
                errores.append(f"E {nombre} {n} definida pero nunca citada en el texto")
        for n in nums_cit:
            if nums_def and n not in nums_def:
                errores.append(f"E {nombre} {n} citada pero no existe")
        if nums_def and sorted(nums_def) != list(range(1, max(nums_def) + 1)):
            errores.append(f"E numeración de {nombre}s no consecutiva: {sorted(nums_def)}")
        if nums_cit and nums_cit != sorted(nums_cit):
            avisos.append(f"A {nombre}s citadas fuera de orden (primera mención): {nums_cit}")
        dup = {n for n in nums_def if nums_def.count(n) > 1}
        if dup:
            errores.append(f"E {nombre}(s) duplicada(s): {sorted(dup)}")

    elementos(r"^\**(?:Tabla|Table|TABLA)\s+(\d+)[.:]", r"\b(?:Tabla|Table|Tablas|Tables)\s+(\d+(?:\s*(?:,|y|and|–|-)\s*\d+)*)", "Tabla")
    elementos(r"^\**(?:Figura|Figure|Fig\.)\s+(\d+)[.:]", r"\b(?:Figura|Figure|Figuras|Figures|Fig\.)\s+(\d+(?:[a-z]?(?:\s*(?:,|y|and|–|-)\s*\d+)?)*)", "Figura")
    eqs_def = re.findall(r"\((\d+)\)\s*$", text, re.M)
    if eqs_def:
        nums = sorted({int(x) for x in eqs_def})
        citadas = {int(x) for x in re.findall(r"(?:[Ee]cuaci[oó]n|[Ee]q\.?|[Ee]quation|[Ee]c\.)\s*\(?(\d+)\)?", body)}
        for n in nums:
            if n not in citadas:
                avisos.append(f"A Ecuación ({n}) no se cita en el texto")

    # 3. Abreviaturas
    sin_tablas = "\n".join(l for l in body.splitlines() if not l.strip().startswith("|"))
    sin_tablas = re.sub(r"\[(FALTA:[^\]]*|CITA REQUERIDA)\]", " ", sin_tablas)
    definidas = {}
    for m in re.finditer(r"\(([A-Z][A-Za-z0-9\-]*[A-Z0-9][a-z]?)\)", sin_tablas):
        ab = m.group(1)
        definidas.setdefault(ab, []).append(m.start())
    usos = {}
    for m in re.finditer(r"(?<![\w(])([A-Z][A-Z0-9\-]{1,}[a-z]?)(?![\w)])", sin_tablas):
        ab = m.group(1)
        if ab in ABREV_IGNORAR or ab.upper() in ABREV_IGNORAR or ab.isdigit() or len(ab) < 2:
            continue
        usos.setdefault(ab, []).append(m.start())
    for ab, pos in usos.items():
        if ab not in definidas:
            if len(pos) >= 1 and not re.fullmatch(r"[IVXLC]+", ab):
                avisos.append(f"A abreviatura '{ab}' usada {len(pos)} vez/veces sin definir entre paréntesis")
        elif min(pos) < min(definidas[ab]):
            avisos.append(f"A abreviatura '{ab}' usada antes de definirse")
    for ab, pos in definidas.items():
        if len(pos) > 2:  # una en el resumen y otra en el cuerpo es aceptable
            avisos.append(f"A abreviatura '{ab}' definida {len(pos)} veces")

    # 4. Citas ↔ referencias
    fmt = a.formato
    if fmt == "auto":
        fmt = "ieee" if re.search(r"\[\d+(?:[–,-]\s*\d+)*\]", body) else "apa"
    if refs.strip():
        if fmt == "ieee":
            citadas = []
            for m in re.finditer(r"\[(\d+(?:\s*[–,-]\s*\d+)*)\]", body):
                for parte in re.split(r"\s*,\s*", m.group(1)):
                    if re.search(r"[–-]", parte):
                        x, y = [int(v) for v in re.split(r"\s*[–-]\s*", parte)]
                        rng = list(range(x, y + 1))
                    else:
                        rng = [int(parte)]
                    for n in rng:
                        if n not in citadas:
                            citadas.append(n)
            lista = [int(x) for x in re.findall(r"^\s*\[(\d+)\]", refs, re.M)]
            for n in citadas:
                if n not in lista:
                    errores.append(f"E cita [{n}] sin entrada en Referencias")
            for n in lista:
                if n not in citadas:
                    errores.append(f"E referencia [{n}] nunca citada")
            if citadas and citadas != sorted(citadas):
                errores.append(f"E IEEE: las citas no aparecen en orden numérico: {citadas[:15]}…")
        else:
            cit = set()
            for m in re.finditer(r"([A-ZÁÉÍÓÚÑ][\w'´\-]+)(?: et al\.)?(?:,| y | & | and )?(?:[^()]{0,40}?)?,? \(?(\d{4}[a-z]?)\)?", body):
                cit.add((m.group(1), m.group(2)))
            ref_entries = [l for l in refs.splitlines() if re.search(r"\(\d{4}[a-z]?\)", l)]
            for autor, anio in sorted(cit):
                if not any(autor in l and anio in l for l in ref_entries):
                    avisos.append(f"A cita '{autor}, {anio}' sin entrada clara en Referencias (revisar)")
            for l in ref_entries:
                m = re.match(r"\s*[-*]?\s*([A-ZÁÉÍÓÚÑ][\w'´\-]+)", l)
                y = re.search(r"\((\d{4}[a-z]?)\)", l)
                if m and y and not re.search(re.escape(m.group(1)) + r".{0,60}" + y.group(1), body, re.S):
                    avisos.append(f"A referencia '{m.group(1)} ({y.group(1)})' posiblemente no citada")
    else:
        avisos.append("A no se encontró la sección de Referencias")

    # 5. Secciones
    for nombre, rx in SECCIONES.items():
        if not re.search(rx, text, re.I | re.M):
            avisos.append(f"A sección no encontrada: {nombre}")

    print(f"# Consistencia — {Path(a.paper).name} (formato de citas: {fmt.upper()})\n")
    print(f"Errores: {len(errores)} | Advertencias: {len(avisos)}\n")
    for e in errores:
        print(f"- {e}")
    for w in avisos:
        print(f"- {w}")
    if not errores and not avisos:
        print("OK: sin hallazgos.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
