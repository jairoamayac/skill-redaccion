---
name: redaccion-paper
description: Redacta un artículo científico (paper) de CUALQUIER área a partir de los datos y la metodología que sube el usuario, con la estructura párrafo a párrafo de un artículo experimental (Abstract, Introducción en embudo, Materiales y Métodos, Resultados y Discusión, Conclusiones), usando SOLO los datos entregados, en voz activa y sin relleno típico de IA. Lo somete a un council de 3 revisores expertos (agentes Haiku), aplica las correcciones y luego desafía al autor en rondas sucesivas para completar datos, citas y declaraciones hasta cerrar el paper; termina con una producción final de detalles en APA 7 o IEEE. Usar cuando el usuario pida "redactar/escribir/armar un paper", "artículo científico", "manuscrito", "capítulo de tesis", "convertir mis datos/resultados en un artículo" o "paper en APA/IEEE", o suba tablas de resultados + metodología para publicar. Acepta PDF, DOCX, XLSX, CSV, PPTX e imágenes (se convierten a Markdown con markitdown).
---

# Redacción de papers científicos a partir de datos propios

Convierte **datos + metodología del usuario** en un artículo científico. La **temática es libre**
(ingeniería, ciencias, salud, ambiente, materiales, software…): lo que se replica de los
documentos modelo es la **estructura y la función de cada párrafo**, no su tema.

Dos flujos en secuencia:
- **Flujo 1 — Producción**: de las fuentes a una versión candidata revisada por el council.
- **Flujo 2 — Desafío y cierre**: rondas de preguntas al autor hasta que no falte nada; luego,
  producción final de detalles y entrega.

## Regla de oro: cero datos inventados

1. Todo número, condición, equipo, reactivo/material, proveedor, software, resultado
   estadístico y referencia **debe existir en las fuentes del usuario** (incluidas sus respuestas
   en el Flujo 2). Si no existe, no se escribe.
2. Lo que falte se pregunta. Mientras tanto se marca `[FALTA: …]`.
3. Nunca inventar citas. Sin fuente → `[CITA REQUERIDA]`.
4. Los cálculos derivados (veces de cambio, % de diferencia) se permiten solo si salen de los
   datos y se registran en `02_organizacion.md`.

## Carpeta de trabajo

Una por paper: `papers/<nombre-corto>/` en el directorio actual del usuario.

```
papers/<nombre-corto>/
├── 00_fuentes/              # originales del usuario + respuestas_ronda_N.md (Flujo 2)
├── 01_md/                   # fuentes convertidas a Markdown
├── 02_organizacion.md       # inventario de datos + mapa párrafo a párrafo
├── 03_borrador.md / 03b_borrador_pulido.md
├── 04_estilo.md             # reportes de los scripts
├── 05_council/              # revisor_1.md, revisor_2.md, revisor_3.md
├── 06_respuesta_council.md  # matriz de decisiones
├── 07_final/                # paper_v1.md … paper_final.md, .docx, informe_entrega.md
└── 08_desafio/              # pendientes.md, ronda_N.md, cambios_ronda_N.md
```

Al empezar, si el usuario no lo dijo, preguntar en UNA sola llamada a AskUserQuestion: **idioma**
(español/inglés), **formato de citas** (APA 7/IEEE) y **tipo de documento** (artículo IMRyD,
artículo estilo ACS con R&D antes de Métodos, o capítulo de tesis).

---

# FLUJO 1 — Producción

### Paso 0 — Convertir a Markdown
```bash
bash <skill_dir>/scripts/convertir_a_md.sh papers/<nombre>/00_fuentes papers/<nombre>/01_md
```
Usa [markitdown](https://github.com/microsoft/markitdown) (o `uvx` si no está instalado).
markitdown desordena las tablas de PDFs a dos columnas: si una tabla sale ilegible, leer esa
página con Read (`pages`) y transcribirla en `01_md/tablas_corregidas.md`. Excel/CSV son la
fuente más fiable de números. De las imágenes no se leen valores.

### Paso 1 — Organizar (`02_organizacion.md`)
Leer `references/estructura-paper.md` y `references/analisis-papers-modelo.md` (incluida su tabla
"Cómo usar este análisis con cualquier tema", para traducir cada molde al área del usuario).
Producir:
1. **Inventario de datos**: `ID | dato | valor ± DE | unidad/base | n | fuente (archivo:línea) | sección`.
2. **Inventario metodológico**: muestra/sistema, pretratamiento, materiales y proveedores,
   equipos (modelo, marca, país), diseño experimental (factores y niveles), respuestas,
   réplicas, software y pruebas estadísticas.
3. **Referencias disponibles** (si el usuario las entregó).
4. **Mapa párrafo a párrafo**: para cada sección, la lista de párrafos con su función (tomada de
   `estructura-paper.md`), el molde que usa (A.x / B-n) y los IDs de datos que contiene.
   Espejo Métodos ↔ Resultados: mismas subsecciones, mismo orden.
5. **Huecos**: información faltante. Si falta algo que impide escribir (objetivo, réplicas,
   prueba estadística, unidades), preguntar antes de redactar; lo demás se marca `[FALTA: …]`
   y se resuelve en el Flujo 2.

### Paso 2 — Redactar (`03_borrador.md`)
Seguir el mapa párrafo a párrafo. Orden de escritura: Métodos → Resultados y discusión →
Conclusiones → Introducción → Abstract → Título y palabras clave.
- Cada párrafo de discusión cumple el ciclo: **dato → significancia → mecanismo → comparación
  numérica → implicación** (sin inventar la comparación si no hay referencia).
- Cifras con unidad, base y dispersión tal como vienen. Cada tabla/figura citada antes de aparecer.
- Citas con marcador `[@clave]` hasta el Paso 6.

### Paso 3 — Estilo (`04_estilo.md`)
Leer `references/estilo-redaccion.md` y ejecutar:
```bash
python3 <skill_dir>/scripts/revisar_estilo.py papers/<nombre>/03_borrador.md --lang es   # o en
python3 <skill_dir>/scripts/verificar_datos.py papers/<nombre>/03_borrador.md papers/<nombre>/01_md
```
Corregir cada hallazgo leyendo el texto completo (no a ciegas). Todo número sin fuente se
corrige, se justifica como cálculo derivado o se elimina. Guardar `03b_borrador_pulido.md`.

### Paso 4 — Council de 3 revisores (Haiku)
Leer `references/council-revisores.md`. Lanzar **los 3 agentes en paralelo en un solo mensaje**
con Agent (`model: "haiku"`, `subagent_type: "general-purpose"`): **experto del área**,
**metodólogo-estadístico** y **editor científico**, cada uno doctor en el área del paper. Reciben
las rutas del borrador y de `01_md/`, y guardan su dictamen en `05_council/revisor_N.md`.

### Paso 5 — Correcciones (`06_respuesta_council.md`)
Matriz `# | revisor | comentario | severidad | decisión (acepta/rechaza/requiere usuario) | cambio`.
Aplicar lo aceptado. Rechazar lo que pida datos o referencias inexistentes y pasarlo a
"requiere usuario" (se pregunta en el Flujo 2). Volver a correr los scripts.

### Paso 6 — Versión candidata (`07_final/paper_v1.md`)
Leer `references/formato-apa.md` o `references/formato-ieee.md`; convertir `[@clave]`, armar la
lista de referencias (solo las entregadas) y aplicar el formato de tablas, figuras y encabezados.
Ejecutar `scripts/verificar_consistencia.py`. Mostrar al usuario un resumen corto de la v1 y
pasar de inmediato al Flujo 2.

---

# FLUJO 2 — Desafío y cierre

Leer `references/flujo2-desafio.md` y seguirlo. En resumen:

### Paso 7 — Rondas de desafío (`08_desafio/`)
1. Reconstruir el inventario de pendientes (scripts + `[FALTA]` + `[CITA REQUERIDA]` + preguntas
   del council + banco de desafíos por sección) y priorizarlo.
2. Preguntar al autor **8–10 cosas por ronda**, primero lo bloqueante. Cada pregunta indica
   dónde, por qué importa (qué objetaría un revisor), qué se necesita y qué opciones hay.
   Decisiones cerradas → AskUserQuestion; datos abiertos → lista numerada en el chat.
3. Guardar las respuestas en `00_fuentes/respuestas_ronda_N.md` (y convertirlas a `01_md/`).
4. **Desafiar las respuestas**: contradicciones con los datos, vaguedades, afirmaciones sin
   respaldo y huecos nuevos vuelven a la ronda siguiente. "No lo tengo" → eliminar, declarar
   como limitación o mover a trabajo futuro; nunca rellenar.
5. Integrar → `paper_v(N+1).md`, registrar cambios, correr los 3 scripts y, si cambió mucho, un
   revisor Haiku sobre las secciones modificadas.
6. Repetir hasta cumplir **todos** los criterios de cierre de `flujo2-desafio.md`, o hasta que el
   autor diga "cerrar ya" (los pendientes quedan listados en el informe).

### Paso 8 — Producción final de detalles
Leer `references/produccion-final.md`: lista de control (portada, abstract, cuerpo, referencias,
declaraciones), lectura de prueba con 1 agente Haiku, exportación a Word con
`scripts/exportar.py` e `informe_entrega.md`. Entregar al usuario las rutas finales y el resumen
del informe.

---

## Archivos de referencia

| Archivo | Cuándo leerlo |
|---|---|
| `references/analisis-papers-modelo.md` | Paso 1: análisis párrafo a párrafo de los modelos, moldes B-1…B-18 y tabla de equivalencias para cualquier tema |
| `references/estructura-paper.md` | Pasos 1–2: qué va en cada párrafo de cada sección |
| `references/estilo-redaccion.md` | Paso 3: voz activa, muletillas de IA, cifras |
| `references/council-revisores.md` | Paso 4: prompts de los 3 revisores |
| `references/formato-apa.md` / `formato-ieee.md` | Pasos 6 y 8 |
| `references/flujo2-desafio.md` | Paso 7: banco de desafíos, rondas, criterios de cierre |
| `references/produccion-final.md` | Paso 8: detalles finales, proofreader, informe |
| `assets/plantilla-paper.md` | Esqueleto vacío |

## Scripts

| Script | Qué hace |
|---|---|
| `convertir_a_md.sh` | markitdown sobre toda una carpeta |
| `verificar_datos.py` | Números del paper que no están en las fuentes |
| `revisar_estilo.py` | Pasiva, muletillas de IA, frases largas, triadas, conectores en serie |
| `verificar_consistencia.py` | Marcadores pendientes, tablas/figuras/ecuaciones, abreviaturas, citas ↔ referencias, secciones |
| `exportar.py` | Markdown → .docx (pandoc o `uv` + pypandoc_binary) |
