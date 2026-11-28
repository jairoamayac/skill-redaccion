# Producción final de detalles

Se ejecuta una sola vez, después de cerrar el Flujo 2. El contenido ya no cambia: aquí solo se
pule la forma. Cualquier cambio de contenido que aparezca aquí vuelve al Flujo 2.

## 1. Lista de control de detalles

**Portada**
- [ ] Título final (15–25 palabras, nombre científico en cursiva, sin abreviaturas sin definir).
- [ ] Autores, afiliaciones numeradas, ORCID, autor de correspondencia con correo.
- [ ] Título corto (running head) si la revista lo pide.

**Abstract y palabras clave**
- [ ] Dentro del límite de palabras de la revista (por defecto 250–300).
- [ ] Cada número del abstract es idéntico al del cuerpo y las tablas.
- [ ] Abreviaturas definidas dentro del abstract.
- [ ] 4–6 palabras clave, sin repetir el título si se puede.

**Cuerpo**
- [ ] Numeración de secciones continua y coherente.
- [ ] Cada abreviatura se define una vez, en su primer uso, y después se usa siempre.
- [ ] Mismo separador decimal, mismos decimales que la fuente, espacio entre número y unidad.
- [ ] Nombres científicos en cursiva; genes, variables estadísticas (*p*, *R*², *n*) según la norma.
- [ ] Tablas y figuras numeradas en orden de primera cita; todas citadas; ninguna citada sin existir.
- [ ] Pies de figura y notas de tabla autocontenidos (abreviaturas, n, prueba, p).
- [ ] Ecuaciones numeradas y citadas; símbolos definidos.
- [ ] Ninguna frase de relleno ni muletilla de IA (`revisar_estilo.py` en 0 o justificado).
- [ ] Pasiva < 30 % de las frases.

**Referencias**
- [ ] Biyección: cada cita del texto está en la lista y cada entrada de la lista se cita.
- [ ] Formato APA 7 o IEEE aplicado a todas (ver `formato-apa.md` / `formato-ieee.md`).
- [ ] DOI en todas las que lo tengan (solo si el autor lo entregó).
- [ ] IEEE: numeración en orden de aparición. APA: orden alfabético y "et al." correcto.

**Declaraciones**
- [ ] Financiación, conflicto de intereses, agradecimientos, permisos, disponibilidad de datos, CRediT.
- [ ] Material suplementario listado y citado (Tabla S1, Figura S1).

## 2. Lectura de prueba final (1 agente Haiku)

Lanzar **un** agente con la herramienta Agent (`model: "haiku"`, `subagent_type:
"general-purpose"`) con este prompt, reemplazando las rutas:

```
Eres corrector de pruebas (proofreader) de una revista científica. Lee el manuscrito en
{RUTA_PAPER}. NO evalúes la ciencia ni sugieras cambios de contenido. Busca solo:
errores ortográficos y gramaticales, concordancia, puntuación, cursivas de nombres científicos,
espacios entre número y unidad, abreviaturas sin definir o definidas dos veces, numeración de
tablas/figuras/ecuaciones, citas sin referencia o referencias sin cita, formato {APA|IEEE}
inconsistente, marcadores olvidados (xx, X, TODO, [FALTA], [CITA REQUERIDA]).
Devuelve una tabla: | # | ubicación | texto actual (máx. 15 palabras) | corrección |.
Guárdala en {RUTA_SALIDA} y responde solo con el número de hallazgos.
```

Aplicar las correcciones de forma y volver a ejecutar los tres scripts de verificación.

## 3. Exportación

```bash
python3 <skill_dir>/scripts/exportar.py papers/<nombre>/07_final/paper_final.md
```

Si el autor entrega una plantilla `.docx` de la revista: `--plantilla plantilla.docx`.

## 4. Informe de entrega (`07_final/informe_entrega.md`)

Breve, para el autor:
1. Archivos entregados (rutas `.md` y `.docx`).
2. Formato aplicado (APA 7 / IEEE) e idioma.
3. Métricas: palabras por sección, n.º de tablas, figuras y referencias; % de pasiva; hallazgos de estilo.
4. Rondas del Flujo 2 realizadas y principales cambios.
5. Pendientes aceptados por el autor (si cerró con "cerrar ya").
6. Lo que la skill no verificó: exactitud de las referencias frente a los originales, figuras como imagen, requisitos específicos de la revista no entregados.
