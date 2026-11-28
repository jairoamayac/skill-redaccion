#!/usr/bin/env bash
# Convierte todos los archivos de una carpeta a Markdown con markitdown.
# Uso: convertir_a_md.sh <carpeta_origen> <carpeta_destino>
# Soporta PDF, DOCX, PPTX, XLSX/XLS, CSV, HTML, imágenes, etc.
set -euo pipefail

SRC="${1:?Uso: convertir_a_md.sh <carpeta_origen> <carpeta_destino>}"
DST="${2:?Uso: convertir_a_md.sh <carpeta_origen> <carpeta_destino>}"
mkdir -p "$DST"

# Elegir el ejecutable de markitdown disponible
if command -v markitdown >/dev/null 2>&1; then
  MD=(markitdown)
elif command -v uvx >/dev/null 2>&1; then
  # markitdown requiere Python >= 3.10; uvx se encarga del entorno
  MD=(uvx --python 3.12 --from "markitdown[all]" markitdown)
else
  echo "ERROR: no se encontró 'markitdown' ni 'uvx'." >&2
  echo "Instala uno de los dos:" >&2
  echo "  pip install 'markitdown[all]'   (Python >= 3.10)" >&2
  echo "  curl -LsSf https://astral.sh/uv/install.sh | sh" >&2
  exit 1
fi

ok=0; fail=0
while IFS= read -r -d '' f; do
  base="$(basename "$f")"
  case "$base" in
    .*) continue ;;
    *.md|*.txt)
      cp "$f" "$DST/${base%.*}.md"; ok=$((ok+1)); continue ;;
  esac
  out="$DST/${base%.*}.md"
  if "${MD[@]}" "$f" > "$out" 2>/dev/null && [ -s "$out" ]; then
    echo "OK    $base -> $(basename "$out") ($(wc -w < "$out" | tr -d ' ') palabras)"
    ok=$((ok+1))
  else
    echo "FALLO $base (revisar manualmente o leer con la herramienta Read)" >&2
    rm -f "$out"; fail=$((fail+1))
  fi
done < <(find "$SRC" -maxdepth 1 -type f -print0)

echo "Convertidos: $ok | Fallidos: $fail | Destino: $DST"
echo "AVISO: revisa las tablas de PDFs a dos columnas; markitdown puede desordenarlas."
