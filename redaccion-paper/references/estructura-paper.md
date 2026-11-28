# Estructura del paper (plantilla operativa)

Derivada del análisis párrafo a párrafo de `analisis-papers-modelo.md` (Modelo A = artículo
ACS Omega; Modelo B = tesis por capítulos-artículo). Aquí está **qué escribir en cada párrafo**;
allá, la evidencia de dónde sale cada regla. Los códigos B-1…B-18 remiten a los moldes de
párrafo de ese archivo.

## Formatos de salida

| Formato | Cuándo | Diferencias |
|---|---|---|
| **Artículo IMRyD** (por defecto) | Envío a revista | Abstract → Intro → M&M → R&D → Conclusiones |
| **Artículo estilo ACS** | Revista que lo pida | R&D antes de M&M; títulos de subsección en línea (**Título.** texto) |
| **Capítulo de tesis** | Tesis por artículos | Igual que IMRyD con numeración X.1–X.5; añade Introducción general, Conclusiones generales y Recomendaciones |

## Orden de secciones y extensión

| Sección | Extensión | Párrafos | Fuente del patrón |
|---|---|---|---|
| Título | 15–25 palabras | — | A.0 |
| Abstract | 200–300 palabras | 1 | A.1, B.2 |
| Palabras clave | 4–6 | — | B.2 |
| Introducción | 600–1 100 palabras | 4–9 | A.2, B.3 |
| Materiales y métodos | según el número de análisis | 1–3 por subsección | A.5, B.4 |
| Resultados y discusión | la sección más larga | 2–6 por subsección | A.3, B.5 |
| Conclusiones | 150–350 palabras | 1–2 | A.4, B.6 |
| Recomendaciones (opcional) | 3–5 viñetas | — | B.8 |
| Declaraciones | — | — | A.6 |
| Referencias | — | — | — |

---

## Título
*[Objeto] ([nombre científico en cursiva]) [origen]: [papel o acción] para [aplicación]*, o
*[Acción: evaluación/caracterización/optimización] de [qué] en [objeto] y [segundo aspecto]*.
Sin verbos conjugados, sin "novedoso", sin preguntas.

## Abstract (1 párrafo)
Secuencia (A.1 y B.2):
1. **Contexto o material** (1 frase).
2. **Qué se hizo**: muestras/tratamientos y técnicas, con abreviaturas definidas (1–2).
3. **Diseño experimental** si existe: tipo, factores, respuestas (1).
4. **Resultados con números**, en el orden del paper (4–7 frases; cada una con su valor ± DE y unidad).
5. **Hallazgo diferencial o comparación** entre tratamientos (1–2).
6. **Implicación aplicada** sin exagerar (1).

Densidad: 10–20 números. Sin citas. Nada que no esté en el cuerpo.

## Introducción

### Artículo (6–9 párrafos)
| P | Función | Qué poner | Molde |
|---|---|---|---|
| 1 | Marco amplio | Tendencia que justifica el campo (política, demanda, problema social, ambiental o industrial del área), 1–3 citas. Corto. | A.2-P1 |
| 2 | Objeto de estudio | Qué es, familia o tipo, dónde se produce, nombres locales si aplica, cifra de producción con año. | A.2-P2, B.3-P1 |
| 3 | Composición o anatomía + problema del residuo | % de partes, cómo se usa, qué se descarta; "Sin embargo…" potencial reportado con cifras. | A.2-P3 |
| 4 | Estado del arte del compuesto/variable 1 | Abre con el vacío ("hay muchos reportes sobre X; sobre Y son escasos") → 2–4 estudios con **valor, unidad, base y método**. | A.2-P4, B.3-P3 |
| 5 | Estado del arte de la variable 2 (si hay) | Igual que P4. | A.2-P5 |
| 6 | Problema tecnológico | Por qué cuesta aprovecharlo (inestabilidad, solventes tóxicos, baja solubilidad). | A.2-P6, B.3 cap. 2-P3 |
| 7 | Tecnología o enfoque elegido | Mecanismo en 1–2 frases + ventaja + 1 ejemplo con resultado numérico. | A.2-P8, B.3 cap. 2-P4/P5 |
| 8 | Necesidad del diseño experimental | Por qué optimizar o comparar (muchas variables ⇒ RSM / diseño factorial). Solo si aplica. | A.2-P8 |
| 9 | Vacío + objetivo + aporte | "Por lo tanto, este trabajo tuvo como objetivo [verbo 1] … y [verbo 2] …" en el orden de los resultados → aporte concreto (línea base, alternativa verde, valorización). | A.2-P9, B.3-P4 |

### Capítulo de tesis
Igual, más corto (4–6 P). La Introducción general (B.1) amplía el embudo con política, región y
territorio, cierra con el objetivo general y una viñeta por capítulo.

Reglas:
- El estado del arte **cita valores**, no solo nombres de autores.
- El vacío se declara de forma explícita al menos una vez.
- Si el usuario no entregó referencias: `[CITA REQUERIDA]`; nunca inventar autores ni valores.

## Materiales y métodos

Numeración jerárquica (2.1, 2.1.1, 2.1.1.1). Orden:

1. **Muestra** (B.4): origen (lugar, región, país), tipo o lote, características relevantes, fecha si se
   tiene, pretratamiento en origen y **por qué** se usó esa muestra. Permisos, aval ético o licencias si aplican.
2. **Reactivos y materiales**: nombre (fórmula, pureza) → proveedor (ciudad, país); kits con
   referencia; ingredientes con marca.
3. **Pretratamiento**: almacenamiento (envase, T, luz) → secado/liofilización (equipo, marca,
   país, T, presión, tiempo) → molienda y tamizado (tamaño de partícula) → almacenamiento final.
   Códigos de muestra definidos aquí.
4. **Párrafo panorámico** (B.4) si varias técnicas comparten respuestas: definir cada variable
   respuesta con su unidad una sola vez.
5. **Una subsección por análisis**: método base citado ("según X, con algunas modificaciones")
   → cantidades → pasos con equipo (modelo, marca, país) y condiciones (T, t, rpm, λ) → curva de
   calibración (rango, R²; LOD y LOQ si existen) → unidad de expresión → réplicas.
6. **Diseño experimental**: tipo (factorial 2ᵏ, CCD, Box-Behnken) → n.º de corridas
   (factoriales, axiales, centrales) → factores con niveles codificados y reales → respuestas →
   aleatorización → función de deseabilidad → **validación** en el óptimo (n).
7. **Justificación de condiciones**: pruebas preliminares, límites del equipo, literatura.
8. **Ecuaciones**: numeradas (1), (2)… con cada símbolo definido debajo ("donde…").
9. **Análisis estadístico**: al final (artículo) o al final de cada bloque (B.4, estadística
   local). Software (versión, fabricante, país) → prueba (ANOVA, Tukey, Dunnett, t) → nivel
   de significancia → supuestos verificados (Shapiro–Wilk, Levene) → criterios del modelo (R²,
   R² aj., R² pred., falta de ajuste, CV, AICc) → n y forma de reporte (media ± DE).

## Resultados y discusión

Una subsección por análisis de M&M, **en el mismo orden**. Cada subsección usa los moldes:

| Tipo de resultado | Molde(s) | Secuencia |
|---|---|---|
| Parámetro único (composición, contenido total) | B-1, B-2 | Valor (tabla) → comparación con 1–3 autores (valor, base, origen) → implicación |
| Comparación amplia con literatura | B-3 | Mismo objeto de estudio → objetos afines → referencias conocidas del área → relevancia |
| Aporte por falta de datos previos | B-4 | Estudios previos en otro lugar → no hay datos aquí → línea base → criterio externo |
| Perfil cromatográfico / espectral | B-5, B-6 | Remitir figura/tabla → n.º compuestos y criterios → pico a pico → discrepancia entre métodos |
| Tratamientos comparados (tabla con letras) | A.3.1, B-11 | Diferencias con razón numérica ("1.7 veces") → mecanismo → literatura |
| Diseño experimental | B-7, B-8, B-9 | Rango y máximo → ajuste del modelo completo → un párrafo por factor (efecto, mecanismo, literatura a favor y en contra, futuro) |
| Superficies de respuesta | A.3.5 | "La Figura Xa–b muestra…" → tendencia → mecanismo → no linealidad |
| Optimización | A.3.6, B-10 | Óptimo predicho → validación (n) → diferencia frente a lo predicho y explicación |
| Sin diferencias significativas | B-12 | Declararlo → orden de valores → por qué la DE puede ocultar diferencias → otra unidad o enfoque |
| Bioensayo | B-13, B-14 | Umbral → dosis elegida → efecto por tratamiento y función del marcador |
| Valor calculado frente a otra sección | B-15 | Cálculo declarado (% o veces) → causa |
| Explicación alternativa | B-16 | "No puede atribuirse a X porque…; por tanto, probablemente Y" |
| Imágenes (SEM, microscopía) | B-17 | Panel por panel → interpretación → literatura → variables de confusión |
| Estabilidad en el tiempo | A.3.7 | Panorama (qué cambió y qué no) → un párrafo por variable que cambió → cierre con resumen |

Ciclo de cada párrafo de discusión: **dato → significancia → mecanismo → comparación numérica →
implicación**. Cada decisión metodológica que dependa de un resultado se justifica con ese
resultado ("Con base en lo anterior, se seleccionó…").

## Conclusiones
- 1–2 párrafos (B.6); en tesis, además, Conclusiones generales (B.7).
- Responde al objetivo en el mismo orden, **con cifras** (3–8 valores).
- Incluye la limitación principal y una recomendación práctica (A.4-P2).
- Sin citas, sin datos nuevos. No empieza con "En conclusión".
- Última frase: aporte concreto.

## Recomendaciones para trabajo futuro (opcional)
Viñetas (B.8): qué hacer → qué medir → qué limitación resuelve. Solo las que salgan de los resultados.

## Declaraciones y material suplementario (A.6)
Financiación (entidad, n.º de proyecto) · Conflicto de intereses · Agradecimientos · Permisos
(colecta, acceso a recursos genéticos, comité de ética) · Disponibilidad de datos ·
Contribución de autores (CRediT) · Material suplementario (lista de su contenido).
Todo con datos del usuario; si falta, se pregunta en el Flujo 2.

## Tablas
- Título **encima**. Encabezados con unidad entre paréntesis y base (bs/DW).
- Un único formato de dispersión en todo el paper: media ± DE (o DE entre paréntesis, declarado).
- Letras de significancia en superíndice y nota al pie con: abreviaturas, n, prueba, p, "nd".
- Códigos de muestra cortos, definidos en M&M y repetidos en la nota.

## Figuras
- Pie **debajo**, autocontenido (qué, cómo, condiciones, significado de paneles a–d).
- Cada figura se cita en el texto antes de aparecer; los paneles se citan "Figura 3a–d".
- No se leen valores "a ojo" de una imagen del usuario.

## Abreviaturas, unidades y números
- Definir en el primer uso en el abstract y otra vez en el cuerpo.
- Espacio entre número y unidad (25 °C, 10 min, 480 W).
- Base explícita: bs/bh (es), DW/FW (en). Si el valor se expresa como equivalente de un patrón, decirlo ("mg equivalentes de [patrón]/g").
- Mismos decimales que la fuente; mismo separador decimal en todo el documento.
