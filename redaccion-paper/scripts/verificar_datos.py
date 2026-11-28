#!/usr/bin/env python3
"""Verifica que cada número del borrador exista en las fuentes del usuario.

Uso:
    python3 verificar_datos.py <borrador.md> <carpeta_fuentes_md> [--ignorar 2024,95]

Lista los números del borrador que NO aparecen en ninguna fuente. Cada número
marcado debe corregirse, justificarse como cálculo derivado (anotado en
02_organizacion.md) o eliminarse. Ignora numeración de secciones, de tablas/
figuras/ecuaciones y de citas IEEE.
"""
import argparse
import re
import sys
from pathlib import Path

NUM_RE = re.compile(r"(?<![\w.])[-−]?\d+(?:[.,]\d+)?(?![\w])")
# Contextos a ignorar: "Tabla 3", "Figura 2", "Fig. 1", "ecuación (2)", "[12]", "2.3.1."
IGNORE_CONTEXT = [
    re.compile(r"(?:Tabla|Table|TABLA|Figura|Figure|Fig\.|Ecuación|Equation|eq\.|Ec\.)\s*(\d+)", re.I),
    re.compile(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]"),
    re.compile(r"^\s*#{1,6}\s*([\d.]+)", re.M),
    re.compile(r"^\s*([\d.]+)\s+[A-ZÁÉÍÓÚ]", re.M),
]


def normalize(token: str) -> str:
    t = token.replace("−", "-").replace(",", ".").lstrip("-")
    if "." in t:
        t = t.rstrip("0").rstrip(".") or "0"
    return t


def numbers_in(text: str) -> set:
    return {normalize(m.group(0)) for m in NUM_RE.finditer(text)}


def strip_ignored(text: str) -> str:
    for rx in IGNORE_CONTEXT:
        text = rx.sub(lambda m: m.group(0).replace(m.group(1), " "), text)
    # Quitar marcadores de cita [@clave] y bloques de código
    text = re.sub(r"\[@[^\]]+\]", " ", text)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("borrador")
    ap.add_argument("fuentes", help="Carpeta con las fuentes en .md (01_md)")
    ap.add_argument("--ignorar", default="", help="Números a ignorar, separados por coma (p. ej. años de citas)")
    ap.add_argument("--min", type=float, default=None, help="Ignorar enteros menores que este valor (p. ej. 4)")
    args = ap.parse_args()

    draft = Path(args.borrador).read_text(encoding="utf-8")
    src_dir = Path(args.fuentes)
    sources = ""
    for p in sorted(src_dir.rglob("*")):
        if p.is_file() and p.suffix.lower() in {".md", ".txt", ".csv"}:
            sources += "\n" + p.read_text(encoding="utf-8", errors="ignore")
    if not sources:
        print(f"ERROR: no hay fuentes .md/.txt/.csv en {src_dir}", file=sys.stderr)
        return 2

    # Las fuentes convertidas pueden pegar números sin espacios; normalizar
    src_nums = numbers_in(sources)
    # Además permitir búsqueda por subcadena (tablas pegadas por markitdown)
    src_compact = sources.replace(",", ".").replace("−", "-")

    ignore = {normalize(x.strip()) for x in args.ignorar.split(",") if x.strip()}
    missing = {}
    for lineno, line in enumerate(draft.splitlines(), 1):
        clean = strip_ignored(line)
        for m in NUM_RE.finditer(clean):
            n = normalize(m.group(0))
            if n in ignore or n in src_nums:
                continue
            if args.min is not None and "." not in n and float(n) < args.min:
                continue
            raw = m.group(0).replace("−", "-").replace(",", ".").lstrip("-")
            if raw in src_compact:
                continue
            missing.setdefault(n, []).append(lineno)

    if not missing:
        print("OK: todos los números del borrador aparecen en las fuentes.")
        return 0

    print(f"ATENCIÓN: {len(missing)} número(s) del borrador no aparecen en las fuentes.")
    print("Corregir, justificar como cálculo derivado o eliminar:\n")
    lines = draft.splitlines()
    for n, where in sorted(missing.items(), key=lambda kv: kv[1][0]):
        ctx = lines[where[0] - 1].strip()
        i = ctx.find(n.split(".")[0])
        snippet = ctx[max(0, i - 50): i + 60] if i >= 0 else ctx[:110]
        print(f"- {n}  (líneas {', '.join(map(str, where))}): …{snippet}…")
    return 1


if __name__ == "__main__":
    sys.exit(main())
