# Estructura del paper (modelo experimental)

Patrón extraído de dos documentos de referencia: un artículo de revista tipo *ACS Omega*
(caracterización de un subproducto + optimización de un proceso por superficie de respuesta)
y una tesis de maestría por capítulos-artículo (cada capítulo = un paper completo). La temática
cambia; esta estructura no.

## Orden de secciones

| # | Sección | Extensión orientativa | Notas |
|---|---|---|---|
| — | Título | 15–25 palabras | Objeto de estudio + nombre científico en cursiva + qué se hizo + para qué |
| — | Autores y afiliaciones | — | Solo si el usuario los da |
| — | Abstract / Resumen | 200–300 palabras, 1 párrafo | Sin citas, sin abreviaturas sin definir |
| — | Palabras clave | 4–6 términos | Separadas por coma; no repetir palabras del título si se puede |
| 1 | Introducción | 4–7 párrafos | Embudo: general → específico → vacío → objetivo |
| 2 | Materiales y Métodos | Subsecciones numeradas | Reproducible; la estadística va al final |
| 3 | Resultados y Discusión | Una subsección por análisis | Combinada: dato → explicación → comparación → implicación |
| 4 | Conclusiones | 1–2 párrafos | Cuantitativas, sin información nueva |
| — | Recomendaciones / trabajo futuro | Opcional, 1 párrafo o viñetas | Solo si se derivan de los resultados |
| — | Agradecimientos / Financiación | Opcional | Solo con datos del usuario |
| — | Referencias | — | Solo las entregadas por el usuario |
| — | Material suplementario | Opcional | Tablas ANOVA, cromatogramas, etc. |

Variante revista ACS: Resultados y Discusión puede ir **antes** de Materiales y Métodos
(sección "Experimental" al final). Usar el orden IMRyD clásico salvo que el usuario pida otro.

---

## Título

Fórmula: **[Matriz/objeto] ([nombre científico]) [de origen] + [acción principal] + [propósito o aplicación]**.

Ejemplos de forma (no de contenido):
- "Cáscara de chontaduro (*Bactris gasipaes*): fuente de carotenoides provitamina A para desarrollar sistemas de liberación basados en emulsiones"
- "Evaluación comparativa de métodos de extracción para la recuperación de carotenoides de chontaduro (*Bactris gasipaes*) y su actividad antioxidante e inmunomoduladora"

Sin signos de exclamación, sin preguntas, sin "Un estudio sobre…", sin "novedoso".

## Abstract (un solo párrafo)

Secuencia de 6 movimientos, 1–3 frases cada uno:

1. **Contexto** (1–2 frases): por qué importa el objeto de estudio.
2. **Objetivo / qué se hizo**: "Este estudio evaluó y comparó…".
3. **Métodos clave**: técnicas, diseño experimental (p. ej. "diseño factorial completo 2³"),
   factores y variables respuesta, con abreviaturas definidas.
4. **Resultados principales con números**: condiciones óptimas y valores con media ± DE y unidad.
   Es la parte más larga. Incluir los 3–5 números más importantes.
5. **Comparación o hallazgo diferencial**: qué método/tratamiento fue mejor y en qué.
6. **Conclusión e implicación** (1 frase): aplicación potencial, sin exagerar.

Ejemplo de ritmo: "Las condiciones óptimas (35 % de amplitud, 10 min, 20 mL/g) produjeron un
rendimiento de 6.93 ± 0.20 % y 324.72 ± 13.92 µg/g en base seca."

## Introducción (embudo)

| Párrafo | Función | Contenido |
|---|---|---|
| 1 | Marco amplio | Tendencia general (bioeconomía, economía circular, demanda industrial) con 1–3 citas |
| 2 | Objeto de estudio | Qué es, dónde se produce, cifras de producción/composición, por qué es relevante |
| 3 | Estado del arte con números | Qué reportaron otros autores, **con sus valores** ("X et al. reportaron 33.69 ± 3.2 mg/100 g…") |
| 4 | Problema / limitación | Qué falla en lo actual (solvente tóxico, degradación térmica, baja estabilidad, poca información) |
| 5 | Alternativa / tecnología | La técnica usada y por qué resuelve el problema, con evidencia citada |
| 6 | Vacío + objetivo | "Sin embargo, existen pocos estudios sobre…". Cierre: "Este trabajo tuvo como objetivo…" / "En este estudio se comparó…" seguido del alcance concreto |

Reglas:
- El último párrafo siempre declara el objetivo y lo que se hizo, en el mismo orden que M&M.
- Si el usuario no entregó referencias, la introducción se reduce a lo que sus documentos
  sostienen y se marcan `[CITA REQUERIDA]` donde haga falta respaldo. Nunca inventar autores.

## Materiales y Métodos

Subsecciones numeradas (2.1, 2.1.1, 2.1.1.1 si hace falta). Orden típico:

1. **Muestras y reactivos**: origen de la muestra (lugar, fecha si se tiene), reactivos con
   pureza y proveedor "(Sigma-Aldrich, St. Louis, MO, EE. UU.)".
2. **Pretratamiento de la muestra**: lavado, secado (temperatura, tiempo, equipo), molienda,
   tamizado, almacenamiento.
3. **Una subsección por análisis/técnica**: principio en 1 frase, condiciones exactas
   (temperatura, tiempo, relación, longitud de onda, columna, gradiente), equipo con modelo y
   marca, cita del método base "según el método de X, con modificaciones", ecuación numerada si
   hay cálculo, unidades de expresión del resultado.
4. **Diseño experimental**: tipo de diseño, factores con niveles codificados
   "[25 % (−), 35 % (+)]", variables respuesta definidas con su unidad, número de corridas,
   puntos centrales, aleatorización.
5. **Análisis estadístico** (siempre al final): software con versión y fabricante, pruebas
   (ANOVA, Tukey, t de Student…), nivel de significancia (p < 0.05), número de réplicas
   (n = 3), forma de expresar los datos (media ± DE).

Ecuaciones: numeradas a la derecha (1), (2)…, con cada símbolo definido debajo ("donde Ca es…").

## Resultados y Discusión (combinada)

Una subsección por cada análisis de M&M, **en el mismo orden**. Cada subsección sigue el ciclo:

1. **Remitir y reportar**: "La Tabla 3 resume…" / "Los rendimientos variaron entre 5.64 ± 0.02 % y 6.46 ± 0.11 %…". Rango, máximo y condición donde ocurre.
2. **Significancia**: qué diferencias fueron significativas y cuáles no (p < 0.05, prueba).
3. **Explicación mecanística**: por qué ocurre ("El aumento… puede atribuirse a una mejor
   transferencia de masa…"). Una o dos frases, con cautela proporcional a la evidencia.
4. **Comparación con la literatura**: valores concretos de otros autores y la razón de la
   diferencia ("Estos valores superan los de X et al. porque los carotenoides se concentran en
   la cáscara y no en la pulpa"). Solo con referencias entregadas.
5. **Implicación**: qué significa para la aplicación (1 frase).

Diseños de superficie de respuesta / factoriales: reportar modelo (ecuación codificada),
R², R² ajustado, R² predicho, falta de ajuste, factores significativos y % de contribución,
gráficos de superficie/Pareto, condiciones óptimas y **validación experimental** vs. valor
predicho.

## Conclusiones

- Un párrafo (dos como máximo) que responde al objetivo en el mismo orden.
- Cuantitativas: repetir los valores clave (óptimos, máximos, diferencias).
- Ningún dato nuevo, ninguna cita.
- Última frase: aplicación o aporte concreto (valorización, uso en alimentos, escalado).
- No empezar con "En conclusión,".

## Tablas

- Título **encima**: "Tabla 1. Caracterización fisicoquímica de harinas de cáscara de … obtenidas por diferentes métodos de secado".
- Encabezados con unidad entre paréntesis: "proteína (%)", "carotenoides totales (µg/g, bs)".
- Valores: media ± DE (o DE entre paréntesis, declarado en la nota) con letras de significancia
  en superíndice: 6.14 ± 0.32ᵇᶜ.
- **Nota al pie** obligatoria: abreviaturas de tratamientos, "Los datos son la media de tres
  mediciones ± DE. Letras distintas en una misma fila/columna indican diferencias
  significativas (p < 0.05) según la prueba de Tukey", "nd = no detectado".
- Códigos de muestra cortos y explicados (p. ej. YVFD = variedad amarilla, liofilizada).

## Figuras

- Pie de figura **debajo**: "Figura 2. Análisis HPLC-DAD de carotenoides en … (columna C30). Los números de los picos corresponden a la Tabla 2."
- Toda figura se cita en el texto antes de aparecer.
- Si el usuario entrega imágenes, solo se describen; no se inventan valores leídos "a ojo".

## Abreviaturas y unidades

- Definir cada abreviatura en su primer uso en el Abstract y de nuevo en el cuerpo.
- Espacio entre número y unidad (25 °C, 10 min, 480 W), excepto % en inglés (6.9%) — en español
  según la norma elegida (APA en español: 6.9 %).
- Base seca: "bs" (es) / "DW" (en). Equivalentes: "µg equivalentes de β-caroteno/g".
- Separador decimal: punto en inglés; en español seguir lo que use el usuario y ser consistente.
