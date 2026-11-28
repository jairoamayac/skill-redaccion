#!/usr/bin/env python3
"""Exporta el paper final de Markdown a Word (.docx).

Uso:
    python3 exportar.py <paper_final.md> [--formato docx|pdf] [--plantilla ref.docx]

Orden de intentos:
  1. `pandoc` en el PATH.
  2. `uv run --with pypandoc_binary` (descarga pandoc empaquetado en un entorno temporal).
Si ninguno funciona, avisa y el .md queda como entregable.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--formato", default="docx", choices=["docx", "pdf", "odt", "html"])
    ap.add_argument("--plantilla", help="Documento .docx de referencia con estilos (opcional)")
    a = ap.parse_args()

    src = Path(a.md).resolve()
    dst = src.with_suffix("." + a.formato)
    extra = ["--standalone"]
    if a.plantilla and a.formato == "docx":
        extra += ["--reference-doc", str(Path(a.plantilla).resolve())]

    if shutil.which("pandoc"):
        cmd = ["pandoc", str(src), "-o", str(dst)] + extra
    elif shutil.which("uv"):
        code = (
            "import pypandoc,sys;"
            f"pypandoc.convert_file({str(src)!r}, {a.formato!r}, outputfile={str(dst)!r}, extra_args={extra!r})"
        )
        cmd = ["uv", "run", "--quiet", "--no-project", "--with", "pypandoc_binary", "python", "-c", code]
    else:
        print("No se encontró pandoc ni uv. Entregable: " + str(src), file=sys.stderr)
        print("Instalar: brew install pandoc  (o)  curl -LsSf https://astral.sh/uv/install.sh | sh", file=sys.stderr)
        return 1

    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not dst.exists():
        print("Falló la exportación:\n" + r.stderr[-2000:], file=sys.stderr)
        return 1
    print(f"OK: {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
