---
name: redaccion-paper
description: Redacta un artículo científico (paper) a partir de los datos y la metodología que sube el usuario, con la estructura de un artículo experimental (Abstract, Introducción, Materiales y Métodos, Resultados y Discusión, Conclusiones), usando SOLO los datos entregados, en voz activa y sin relleno típico de IA; luego lo somete a un council de 3 revisores expertos (agentes Haiku), aplica las correcciones y entrega la versión final en formato APA 7 o IEEE. Usar cuando el usuario pida "redactar/escribir/armar un paper", "artículo científico", "convertir mis datos/resultados en un artículo", "manuscrito", "paper en APA/IEEE", o suba tablas de resultados + metodología para publicar. Acepta PDF, DOCX, XLSX, CSV, PPTX e imágenes (se convierten a Markdown con markitdown).
---

# Redacción de papers científicos a partir de datos propios

Esta skill convierte **datos + metodología del usuario** en un artículo científico con el
estilo de un paper experimental (modelo: artículos tipo *ACS Omega* y capítulos de tesis de
maestría en ingeniería química/alimentos). La temática cambia en cada paper; la estructura y
el estilo se mantienen.

## Regla de oro: cero datos inventados

1. Todo número, unidad, condición experimental, equipo, reactivo, proveedor, software,
   resultado estadístico y referencia bibliográfica del paper **debe existir en las fuentes
   del usuario**. Si no existe, no se escribe.
2. Si falta algo necesario (p. ej. número de réplicas, prueba estadística, proveedor), se
   **pregunta** al usuario. Si no lo tiene, se omite o se deja el marcador `[FALTA: …]`.
3. Nunca inventar citas. La introducción y la discusión solo citan referencias que el usuario
   entregó. Donde una afirmación necesite respaldo y no haya fuente, usar `[CITA REQUERIDA]`.
4. Los cálculos derivados (p. ej. "aumentó 1.7 veces") se permiten solo si salen directamente
   de los datos; registrar el cálculo en `02_organizacion.md`.

## Flujo de trabajo

Crear una carpeta de trabajo por paper: `papers/<nombre-corto>/` (en el directorio actual del
usuario) con esta estructura. Cada paso deja un archivo, para que todo sea trazable.

```
papers/<nombre-corto>/
├── 00_fuentes/            # copias de los archivos originales del usuario
├── 01_md/                 # fuentes convertidas a Markdown
├── 02_organizacion.md     # mapa de datos + esqueleto del paper
├── 03_borrador.md         # primer borrador completo
├── 04_estilo.md           # reporte de estilo + borrador pulido (03b)
├── 05_council/            # revisor_1.md, revisor_2.md, revisor_3.md
├── 06_respuesta_council.md# matriz de cambios aceptados/rechazados
└── 07_final/              # paper_final.md (+ .docx si hay pandoc)
```

Antes de empezar, si el usuario no lo dijo, preguntar en UNA sola pregunta (AskUserQuestion):
- **Idioma** del paper (español / inglés).
- **Formato de citas** final: APA 7 o IEEE.
- (Opcional) revista u objetivo (tesis, artículo, informe) si cambia la extensión.

### Paso 0 — Convertir todo a Markdown

```bash
bash <skill_dir>/scripts/convertir_a_md.sh papers/<nombre>/00_fuentes papers/<nombre>/01_md
```

El script usa [markitdown](https://github.com/microsoft/markitdown) (vía `markitdown`, o
`uvx` si no está instalado). Tras convertir:
- Revisar las tablas convertidas: markitdown rompe tablas de PDFs a dos columnas. Si una tabla
  sale ilegible, leer esa página del PDF con la herramienta Read (parámetro `pages`) y
  transcribirla a mano en `01_md/tablas_corregidas.md`.
- Para Excel/CSV, la conversión conserva todas las celdas: es la fuente más fiable de números.
- Las imágenes (gráficas) no traen datos: describir solo lo que se ve y pedir al usuario los
  valores si se necesitan en el texto.

### Paso 1 — Organizar los datos (`02_organizacion.md`)

Leer `references/estructura-paper.md` y producir:

1. **Inventario de datos**: tabla con `ID | dato | valor ± DE | unidad | fuente (archivo:línea) | sección destino`.
2. **Inventario metodológico**: muestras, pretratamiento, reactivos (proveedor, ciudad, país),
   equipos (modelo, marca), diseño experimental (factores y niveles), variables respuesta,
   réplicas, software y pruebas estadísticas.
3. **Referencias disponibles**: lista de las referencias que entregó el usuario (si entregó).
4. **Esqueleto** del paper: títulos de sección y subsección numerados, con los IDs de datos que
   irán en cada una, y las tablas/figuras planeadas.
5. **Huecos**: lista de información faltante. Si hay huecos críticos (objetivo del estudio,
   réplicas, prueba estadística, unidades), preguntar al usuario antes de redactar. Los huecos
   menores se marcan `[FALTA: …]` y se avisan al final.

Una subsección de Resultados por cada análisis de Métodos, en el mismo orden (espejo M&M ↔ R&D).

### Paso 2 — Redactar el borrador (`03_borrador.md`)

Seguir `references/estructura-paper.md` sección por sección, con este orden de escritura
(el más eficiente): Materiales y Métodos → Resultados y Discusión → Conclusiones →
Introducción → Abstract → Título y palabras clave.

- Todas las cifras con su unidad y su dispersión tal como vienen (media ± DE, n).
- Cada tabla/figura se cita en el texto antes de aparecer.
- Citas en el borrador con marcador neutro `[@clave]` para convertirlas al formato final en el
  Paso 6.

### Paso 3 — Revisión de estilo (`04_estilo.md`)

Leer `references/estilo-redaccion.md` y ejecutar:

```bash
python3 <skill_dir>/scripts/revisar_estilo.py papers/<nombre>/03_borrador.md --lang es   # o en
python3 <skill_dir>/scripts/verificar_datos.py papers/<nombre>/03_borrador.md papers/<nombre>/01_md
```

- `revisar_estilo.py` marca voz pasiva, muletillas de IA, frases > 35 palabras, adverbios en
  -mente/-ly, rayas (—) en exceso y triadas retóricas.
- `verificar_datos.py` lista cada número del borrador que **no aparece** en las fuentes.
  Todo número marcado se corrige, se justifica como cálculo derivado (anotado en
  `02_organizacion.md`) o se elimina.

Reescribir el borrador corrigiendo cada hallazgo; guardar el reporte y la versión pulida
(`03b_borrador_pulido.md`). No se trata de pasar el script a ciegas: leer el texto completo y
cortar toda frase que no aporte un dato, un método o una interpretación.

### Paso 4 — Council de 3 revisores expertos (agentes Haiku)

Leer `references/council-revisores.md`. Lanzar **los 3 agentes en paralelo, en un solo
mensaje**, con la herramienta Agent, `model: "haiku"` y `subagent_type: "general-purpose"`.
Cada agente es un doctor experto en el área del paper (adaptar la especialidad al tema) con
un ángulo distinto:

| Revisor | Rol | Enfoque |
|---|---|---|
| 1 | Experto del área (PhD) | Rigor científico, interpretación, discusión vs. literatura, novedad |
| 2 | Metodólogo / estadístico (PhD) | Diseño experimental, réplicas, pruebas, reproducibilidad, coherencia número-texto |
| 3 | Editor científico (PhD) | Estructura, claridad, voz activa, concisión, rastros de texto generado por IA, formato |

Cada agente recibe las rutas de `03b_borrador_pulido.md` y `01_md/` (para cotejar datos) y
devuelve su dictamen en el formato del archivo de referencia; guardarlo en
`05_council/revisor_N.md`. Los revisores no editan el paper.

### Paso 5 — Correcciones (`06_respuesta_council.md`)

1. Consolidar los comentarios en una matriz: `# | revisor | comentario | severidad | decisión (acepta/rechaza/requiere usuario) | cambio aplicado`.
2. Aplicar todos los cambios aceptados.
3. **Rechazar** toda sugerencia que implique agregar datos, experimentos o referencias que el
   usuario no entregó; convertirla en una pregunta para el usuario o en una limitación
   declarada en la discusión, solo si es honesta y relevante.
4. Volver a correr `revisar_estilo.py` y `verificar_datos.py` sobre la versión corregida.
5. Si dos o más revisores marcan problemas mayores de estructura, hacer una segunda ronda del
   council solo sobre las secciones cambiadas (máximo 2 rondas).

### Paso 6 — Entrega final en APA 7 o IEEE (`07_final/`)

Leer `references/formato-apa.md` o `references/formato-ieee.md` según la elección y:

1. Convertir los marcadores `[@clave]` al formato elegido (APA: autor-año; IEEE: [n] en orden
   de aparición) y construir la lista de referencias **solo con las referencias entregadas**.
2. Aplicar el formato de tablas, figuras, encabezados, números y unidades del estilo elegido.
3. Guardar `07_final/paper_final.md` y exportar a Word:
   ```bash
   python3 <skill_dir>/scripts/exportar.py papers/<nombre>/07_final/paper_final.md
   ```
   (usa `pandoc` si está instalado; si no, `uv run --with pypandoc_binary`; si nada funciona,
   entregar el .md).
4. Al usuario: resumen corto con ruta del archivo final, lista de `[FALTA: …]` y
   `[CITA REQUERIDA]` pendientes, y los comentarios del council que necesitan su decisión.

## Archivos de referencia

- `references/estructura-paper.md` — estructura sección por sección, con plantillas de párrafo y
  convenciones de tablas/figuras extraídas de los papers modelo. Leer en el Paso 1 y 2.
- `references/estilo-redaccion.md` — voz activa, tiempos verbales, lista negra de muletillas de
  IA (es/en), cifras y unidades. Leer en el Paso 3.
- `references/council-revisores.md` — prompts completos de los 3 revisores y formato de dictamen.
  Leer en el Paso 4.
- `references/formato-apa.md`, `references/formato-ieee.md` — reglas de citas, referencias,
  tablas y figuras. Leer en el Paso 6.
- `assets/plantilla-paper.md` — esqueleto vacío del paper.
