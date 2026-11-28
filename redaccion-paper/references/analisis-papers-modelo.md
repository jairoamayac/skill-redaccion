# Análisis párrafo a párrafo de los documentos modelo

Este archivo es la base de la estructura de la skill. Describe **qué hace cada párrafo** de los
dos documentos de referencia, en qué orden y con qué tipo de frases. No reproduce el texto
original: resume la función retórica de cada párrafo y la secuencia de sus frases.

- **Modelo A** — Artículo de revista (ACS Omega, 2024, 16 págs.): caracterización de la
  cáscara de chontaduro (*Bactris gasipaes*), dos variedades × dos métodos de secado, y
  desarrollo/optimización (superficie de respuesta, CCD) de una emulsión rica en carotenoides,
  con estudio de estabilidad.
- **Modelo B** — Tesis de maestría por capítulos-artículo (Uniandes, 2025, 63 págs.):
  Introducción general + 3 capítulos (cada uno con Abstract, Introducción, M&M, R&D,
  Conclusiones) + Conclusiones generales + Recomendaciones.

Notación: **P#** = párrafo; **F#** = frase; "→" = la frase siguiente. Los números entre
paréntesis son la cantidad aproximada de frases.

## Cómo usar este análisis con cualquier tema

La temática de los modelos (chontaduro, carotenoides, emulsiones, almidón) **no se transfiere**.
Lo que se transfiere es la **función de cada párrafo y el orden de sus frases**. Los ejemplos
concretos solo muestran de dónde sale cada regla. Al redactar un paper de otra área (ingeniería
civil, ambiental, materiales, salud, software, ciencias sociales cuantitativas…), traducir cada
elemento con esta tabla:

| En el modelo | Equivalente genérico | Ejemplos en otras áreas |
|---|---|---|
| Fruto, especie, variedad | Objeto de estudio y sus grupos o tipos | Mezcla de concreto y dosificaciones; cepa bacteriana; cohorte de pacientes; algoritmo y configuraciones |
| Cáscara vs. pulpa; base seca vs. húmeda | Fracción, condición o base de cálculo que debe coincidir al comparar | Resistencia a 7 vs. 28 días; dosis por kg vs. por persona; tiempo en CPU vs. GPU |
| Subproducto que se descarta | Problema o recurso desaprovechado que motiva el estudio | Residuo de construcción; agua residual; datos sin explotar; proceso ineficiente |
| Producción en toneladas/año | Cifra de magnitud del problema con año y fuente | Casos por año; costo anual; volumen de residuos; usuarios afectados |
| Secado, cocción, escaldado | Pretratamiento o condición previa | Curado; preprocesamiento de datos; acondicionamiento de muestras |
| Extracción UAE / SFE / Randall | Técnicas, tratamientos o métodos comparados | Aditivos A/B/C; modelos de ML; protocolos clínicos |
| HPLC, colorimetría, DLS | Técnicas de medición con equipo y condiciones | Ensayo de compresión; DRX; encuesta validada; métrica de evaluación |
| Superficie de respuesta, factorial 2³ | Diseño experimental o estadístico | Diseño factorial de mezcla; ensayo aleatorizado; validación cruzada |
| Clasificación de Britton y Khachik (≥ 20 µg/g) | Umbral, norma o clasificación de referencia del área | Norma técnica (NSR-10, ASTM); límite regulatorio; benchmark |
| Ensayo con células THP-1 | Prueba de desempeño o seguridad del producto | Prueba de durabilidad; prueba piloto; evaluación con usuarios |
| Estabilidad durante 35 días | Desempeño en el tiempo o bajo estrés | Envejecimiento acelerado; robustez ante ruido; seguimiento a 6 meses |
| Escaldado como variable de confusión | Factor externo que compite con la explicación principal | Temperatura ambiente; sesgo de selección; fuga de datos |

Las tablas de párrafos (A.1–B.8) y los moldes B-1…B-18 se leen siempre en esta clave genérica.

---

## MODELO A — Artículo de revista (orden ACS: R&D antes de Métodos)

### A.0 Título
Una línea: *objeto (nombre científico): papel que cumple + para qué sirve*. Estructura en dos
partes separadas por dos puntos: el material → "fuente de X para desarrollar Y". Sin verbos
conjugados, sin adjetivos de valor.

### A.1 Abstract (1 párrafo, ~13 frases, ~300 palabras)
| F | Función | Patrón |
|---|---|---|
| 1 | Presentar el material como subproducto | "El [material] es un subproducto de [proceso]." |
| 2 | Cómo se obtuvo la muestra | variedades + método de obtención |
| 3 | Resultado proximal cualitativo | "La variedad X presentó mayor A, B y C que Y." |
| 4 | Resultados bioactivos con números | 3 valores con ± DE y unidades, y en qué muestra |
| 5 | Técnica analítica + compuestos mayoritarios | "Se analizaron por HPLC-PDA-MS; los mayoritarios fueron…" |
| 6 | Efecto del tratamiento | qué aumentó y dónde |
| 7 | Segunda familia de compuestos | compuestos mayoritarios |
| 8 | Segunda parte del estudio (desarrollo) | qué se obtuvo, con qué método de optimización (RSM) |
| 9 | Condiciones óptimas | formulación y proceso con cifras |
| 10 | Propiedades del producto óptimo | 5 parámetros con unidades |
| 11 | Estabilidad | tiempo y condición |
| 12 | Implicación aplicada | "mostrando potencial como…" |
| 13 | Valor del enfoque | económico/ambiental, reutilización del subproducto |

Densidad: ~20 números en el abstract. Cada frase de resultado lleva su número.

### A.2 Introducción (9 párrafos, embudo + objetivo)
| P | Frases | Función | Contenido y secuencia |
|---|---|---|---|
| 1 | 1 | Marco amplio | Tendencia (economía circular / biorrefinería) → dar valor a subproductos. 1 cita. |
| 2 | 5 | Presentar la especie | Subproductos = fuente de bioactivos (2 citas) → especie y familia → dónde se consume → nombres locales por país → variedades (remite a Figura 1) → relevancia económica con cifra de producción y año. |
| 3 | 4 | Anatomía y problema del residuo | Peso del fruto y % de cada parte → cómo se consume → la cáscara se descarta → "Sin embargo", la harina de cáscara ya mostró potencial (con valores de otro estudio). |
| 4 | 7 | Estado del arte del compuesto 1 | "Hay muchos reportes sobre la pulpa; sin embargo, sobre la cáscara son escasos" (vacío) → estudio 1 (método + compuestos + valor) → estudio 2 (valor ± DE, comparación cáscara vs pulpa) → estudio 3 reciente (valor + método). Todos con números. |
| 5 | 3 | Estado del arte del compuesto 2 | Estudio con valor promedio → estudio con perfil por HPLC-MS y compuestos por variedad. |
| 6 | 5 | Problema tecnológico | Por qué importan (provitamina A) → cuáles lo son → otra propiedad (antioxidante) → "Sin embargo", pocos estudios en matrices hidrofílicas por ser liposolubles → solución: emulsificación → definición de emulsión. |
| 7 | 1 | Ventaja de la solución | Las emulsiones O/W mejoran estabilidad y bioaccesibilidad (2 citas). |
| 8 | 5 | Tecnología elegida + necesidad de optimizar | Tendencia a técnicas verdes → mecanismo del ultrasonido (cavitación) → bajo consumo energético → muchas variables ⇒ hace falta estrategia experimental → RSM y por qué (puntos axiales/centrales, gráficas 3D). |
| 9 | 2 | Objetivo | "Por lo tanto, este trabajo tuvo como objetivo [caracterizar X] en comparación con [Y] y estudiar [Z]. Con estos resultados, se eligió una muestra para formular [producto] mediante [técnica] usando [método de optimización]." |

Reglas observadas:
- Cada párrafo del estado del arte cita **valores numéricos** de otros autores, no solo nombres.
- El vacío aparece dos veces: P4 (falta información sobre la cáscara) y P6 (falta aplicación en matrices hidrofílicas).
- El objetivo repite el orden en que se presentan los resultados.

### A.3 Resultados y discusión (subsecciones con título en negrita "en línea")
Títulos en línea (run-in): **Título de la subsección.** seguido del texto en el mismo párrafo.

**A.3.1 Caracterización fisicoquímica (3 P)**
| P | Función | Secuencia |
|---|---|---|
| 1 | Reporte proximal | Remite a Tabla 1 → aclara por qué se incluyó el control (liofilizado crudo vs. cocido) → aw: similar entre variedades, mayor en secado por aire → todas < umbral 0.5 (cita) = seguras → acidez → composición proximal → hallazgo diferencial (variedad roja: más proteína, lípidos, fibra) → contexto de literatura (lípidos en palmas, rango) → comparación de proteína con otras frutas → implicación de uso. |
| 2 | Color | L* y C*ab menores en una variedad → coherente con su color → efecto del secado + explicación probable (degradación térmica) → a* y b*. |
| 3 | Color (cont.) | Rango de h°ab → interpretación (primer cuadrante) → IC* con diferencias → ΔE* con valores por variedad. |

**A.3.2 Carotenoides y fenoles (5 P)**
| P | Función | Secuencia |
|---|---|---|
| 1 | Totales | Remite a Tabla 1 → diferencia entre variedades con razón "ca. 11 veces" → efecto térmico "1.7 veces" → estudio similar en pulpa → mecanismo (membrana celular, complejos proteína-carotenoide). |
| 2 | Variable dependiente | 1 frase: la provitamina A siguió el mismo patrón ⇒ depende de la composición. |
| 3 | Perfil | Remite a Tabla 2 y Figura 2 → n.º de compuestos → mayoritarios por muestra → efecto de la temperatura (~2 veces), mayor en licopeno. |
| 4 | Contraste con literatura | Concuerda con estudio previo → diferencias concretas (no detectados / adicionales) → otro estudio. |
| 5 | Cierre con criterio externo | Confirma el potencial según clasificación de Britton y Khachik (≥ 20 µg/g = muy alto). |

**A.3.3 Composición fenólica (1 P largo)**: propósito del análisis → TPC (variedad y secado) → efecto térmico → perfil por HPLC (Tabla 3) → mayoritarios → diferencias pequeñas → material suplementario → coincidencia con literatura → actividad biológica reportada para un compuesto.

**A.3.4 Desarrollo del sistema de liberación (2 P)**
| P | Función | Secuencia |
|---|---|---|
| 1 | Decisión justificada con los resultados previos | "Con base en los resultados anteriores, se seleccionó la variedad roja…" → por qué aceite de girasol (pierde carotenoides en refinación: dato con %) → justificación técnica. |
| 2 | Diseño | Qué es la RSM y su uso previo (cita) → variables independientes, cada una con su definición y función → variables respuesta con unidades. |

**A.3.5 Efecto sobre cada respuesta** (mismo molde repetido para contenido de carotenoides,
tamaño de gota y PDI; 4–6 P cada una)
| P | Función | Secuencia |
|---|---|---|
| 1 | Por qué esta respuesta + rango | "Esta variable se incluyó porque…" → rango observado (Tabla 4) → umbral de referencia o comparación con literatura. |
| 2 | Ajuste del modelo | ANOVA (Tabla S1) → significancia del modelo → términos significativos (lineales, interacciones, cuadráticos) → falta de ajuste no significativa, R², R² ajustado, R² predicho, CV, precisión adecuada → "lo que evidencia buen ajuste" → ecuación (n). |
| 3 | Lectura de la ecuación | Qué términos aumentan y cuáles disminuyen la respuesta. |
| 4–5 | Superficies de respuesta | "La Figura Xa–b muestra…" → tendencia → mecanismo con cita. Comportamiento no lineal (máximo a 480 W, caída a 600 W) → mecanismo de degradación. |
| 6 | Implicación | Por qué importa para el producto (p. ej. gota pequeña ⇒ mayor bioaccesibilidad). |

**A.3.6 Optimización y validación (1 P)**: condiciones óptimas y valores predichos → valores
experimentales de validación → sin diferencias significativas (p > 0.05) ⇒ el modelo se ajusta
→ propiedad funcional del óptimo → remite a figura del producto.

**A.3.7 Estabilidad (≈10 P)**
| P | Función |
|---|---|
| 1 | Propósito (la emulsión es el vehículo) → resultado global (sin cremado ni separación) → qué variables no cambiaron y cuáles sí (p). |
| 2–3 | Variables estables (pH, conductividad, potencial zeta) + mecanismo de cada una. |
| 4–7 | Variables que cambiaron, una por párrafo: tamaño de gota (valores día 0→7→35 + explicación), turbidez (valores + mecanismo + coincidencia con un estudio), carotenoides (valor inicial→final, % de degradación, mecanismo), color (dirección del cambio + causa + implicación). |
| 8 | Morfología: técnica → forma y tamaño → interpretación. |
| 9 | Estrés: temperatura, nitrógeno y luz con % de retención y umbrales. |
| 10 | Índice de peróxidos: valores bajo/sobre umbral → mecanismo químico paso a paso. |
| 11 | Cierre de la sección: resultados "satisfactorios porque…" con resumen de retenciones (93 %, 79 %, 59 %) y ventaja frente a alternativas (cita). |

### A.4 Conclusiones (2 P)
| P | Función |
|---|---|
| 1 | Respuesta a la parte 1: qué produce el proceso y qué contiene; qué variedad destaca; cómo se transformó el subproducto en aditivo. |
| 2 | Respuesta a la parte 2: el proceso logró un producto estable (lista de parámetros sin cambios, 35 días, 30 °C) → por qué (emulsificantes como barrera) → **limitación** (la luz degrada) → **recomendaciones prácticas** (empaque, temperatura < 30 °C). |

Nota: las conclusiones de A tienen pocos números; las de B, muchos. La skill sigue a B
(conclusiones cuantitativas) e incorpora de A la limitación y la recomendación práctica.

### A.5 Materiales y métodos (al final; títulos en línea)
| Bloque | Contenido y orden |
|---|---|
| Material vegetal (2 P) | Origen (mercado, ciudad, región, país) → criterio de selección → variedades → lavado y desinfección (concentración, tiempo) → dos lotes (control / tratado) → congelación y liofilización con equipo, marca, país, presión → códigos de muestra. Lote 2: cocción (T, t) → secado (equipo, T, método citado) → molienda, tamizado (tamaño) → almacenamiento (envase, T). |
| Reactivos (2 P) | Agrupados por proveedor: reactivo → proveedor (ciudad, estado, país). Estándares. Ingredientes del producto con marca comercial. |
| Cada análisis (1–3 P) | Norma o método citado → una frase por parámetro con equipo (modelo, marca, ciudad, país) → réplicas. Ecuaciones numeradas para cálculos derivados. |
| Cromatografía | Extracción (cantidades, solvente, tiempos, centrifugación) → reconstitución → equipo y detector → columna (dimensiones) → fases móviles y gradiente → flujo, volumen de inyección → detección (λ) → parámetros MS → software. Identificación (criterios) → cuantificación (curva, rango, r², LOD, LOQ, CV). Fórmula de actividad (RAE). |
| Obtención del producto | Paso a paso con cantidades, equipos, T, rpm, tiempos. "Según el método de X, con algunas modificaciones". |
| Optimización | Objetivo de la optimización → diseño (CCD de 29 corridas: 16 factoriales, 8 axiales, 5 centrales) → niveles codificados (−α…+α) → X1…X4 → Y1…Y3 (en triplicado) → función de deseabilidad → validación. |
| Mediciones del producto | Una subsección por técnica con equipo y condiciones (dilución, índice de refracción, etc.). |
| Estabilidad | Método citado → ecuación de retención → condiciones de cada estrés (listas de T, tiempos, iluminación) → método oficial para peróxidos con reactivos y ecuación. |
| Análisis estadístico (último) | Software (versión, fabricante, ciudad, país) → ANOVA (p < 0.05) → criterios del modelo (R², falta de ajuste, CV) → diseño de la caracterización (unifactorial aleatorizado) → Tukey → segundo software. |

### A.6 Secciones finales
Material suplementario (lista de lo que contiene) → autores y afiliaciones → financiación
(entidad y n.º de proyecto) → conflicto de intereses → agradecimientos (incluye **permiso de
colecta / acceso a recursos genéticos** con número y fecha) → referencias numeradas.

---

## MODELO B — Tesis por capítulos-artículo

### B.1 Introducción general (12 P: embudo largo + objetivo + mapa de capítulos)
| P | Función | Contenido |
|---|---|---|
| 1 | Política nacional | La bioeconomía como estrategia del país → cifras de aporte (11.8 % vs 16.8 %) → sectores priorizados. |
| 2 | Región | Relevancia de la Amazonía → transición desde recursos fósiles → ejemplos de empresas que ya lo aplican. |
| 3 | Especies | Palmas amazónicas ricas en bioactivos → ejemplos de metabolitos → interés industrial. |
| 4 | Compuesto | Propiedades biológicas de los carotenoides → provitamina A → evidencia reciente (3 ejemplos con mecanismo). |
| 5 | Territorio | El departamento: biodiversidad vs. limitaciones socioeconómicas (PIB 0.08 %). |
| 6 | Cultivo | Producción nacional y regional (t, %, ha) → peso en la economía local (ranking) → sustitución de cultivos ilícitos → usos tradicionales. |
| 7 | Problema | Riqueza nutricional → interés en extractos → solventes convencionales comprometen seguridad y calidad + sensibilidad a luz, O₂ y calor. |
| 8 | Alternativas técnicas | UAE (aplicaciones previas, mecanismo, solventes GRAS) → SFE (condiciones críticas, ventajas). |
| 9 | Segunda fracción | El residuo contiene almidón → usos (aditivo, películas biodegradables). |
| 10 | Marco integrador | Biorrefinería orientada a producto → relevancia para la región. |
| 11 | Objetivo general | "Así, el objetivo de esta investigación fue…" |
| 12 | Mapa de la obra | Viñetas: un objetivo específico por capítulo, con métodos. |

### B.2 Abstract de capítulo (1 P, 8–12 frases)
Capítulo 1 (caracterización): propósito (1) → humedad, lípidos, proteína, fibra con % (1) →
minerales con mg/kg (1) → carotenoides totales + clasificación (1) → compuesto mayoritario (1) →
implicación (1) → fenoles + comparación (1) → almidón + amilosa + implicación (1) → aplicación (1).

Capítulos 2 y 3: contexto (1) → qué se evaluó y comparó (1) → diseño experimental y respuestas
(1–2) → óptimo con valores (1) → comparación entre métodos con valores (2) → bioensayos (2) →
interpretación (1) → conclusión aplicada (1). **Palabras clave** (4) al final.

### B.3 Introducción de capítulo (4–6 P)
**Cap. 1 (4 P)**: P1 descripción de la especie (distribución, altitud, variedades por color,
usos, botánica, % de pulpa y cáscara) → P2 composición reportada (rangos de lípidos y
carbohidratos, ácidos grasos, aminoácidos, minerales con ± DE) → P3 carotenoides (definición,
interés industrial, perfil reportado con µg/g por compuesto) → P4 contexto regional + objetivo
("En este contexto, el objetivo de este estudio fue determinar…") + contribución esperada.

**Cap. 2 (6 P)**: P1 relevancia del compuesto y demanda → métodos "verdes" → P2 la especie como
fuente → P3 problema de la extracción convencional (solventes, calor, degradación) → P4 UAE
(ventajas + ejemplo con resultado) → P5 SFE (ventajas + ejemplo con cifra "1.4 veces") →
P6 "En este estudio se compararon…" + aporte.

**Cap. 3 (4 P)**: P1 el residuo como problema/oportunidad (bioeconomía circular) → P2 el
biopolímero y sus propiedades técnico-funcionales → P3 variabilidad según origen y proceso ⇒ vacío
→ P4 "En este contexto, el presente estudio busca…" + aporte.

### B.4 Materiales y métodos (numeración jerárquica hasta 4 niveles)
Patrones:
- **Muestra**: origen, variedad predominante, madurez, quién y cómo la pretrató (escaldado
  95 °C, 15 min por agricultores) y **por qué** (representa la práctica regional).
- **Reactivos**: nombre (fórmula, pureza) y proveedor; kits con número de referencia.
- **Pretratamiento**: almacenamiento (envase, T, luz) → liofilización (T, presión, equipo) →
  molienda y tamizado (rango de partícula) → almacenamiento.
- **Cada método**: "siguiendo [método/autor], con algunas modificaciones" → cantidades →
  pasos en orden con equipo (modelo, marca, país) → detección → curva de calibración (rango, R²)
  → unidades de expresión → "por triplicado".
- **Párrafo panorámico** antes de varias técnicas: define una sola vez las variables respuesta
  comunes con unidades (EY %, CCE, CEB).
- **Diseño factorial**: factores con niveles [25 % (−), 35 % (+)] → equipo → condiciones fijas
  (ciclo de pulso, T, protección de la luz) → réplicas → posprocesamiento.
- **Estadística local**: cada bloque de métodos tiene su subsección de análisis estadístico
  (software y versión, prueba, nivel de confianza, verificación de supuestos con Shapiro–Wilk y
  Levene, criterio para retener términos (R² ajustado, AICc), nota de diseño saturado).
- **Optimización y validación**: función de deseabilidad → réplica en las condiciones
  predichas → comparación con el modelo.
- **Justificación de condiciones**: "Las pruebas preliminares mostraron que…" / límite del equipo.
- **Bioensayos**: línea celular (código ATCC), medio, densidad, diferenciación, rango de dosis,
  tiempos, ecuación de viabilidad con símbolos definidos, panel de citoquinas, prueba de
  Dunnett y escala de asteriscos.

### B.5 Resultados y discusión de capítulo — moldes de párrafo observados
**Molde B-1 "valor → comparación → implicación"** (proximal, minerales, TPC, almidón)
F1 parámetro y valor (remite a tabla) → F2–F3 comparación con 1–3 autores (valores, origen
de la muestra; "concuerda", "es ~25 % mayor", "es menor") → F4 implicación nutricional o de
proceso. Ejemplo de función: la humedad alta implica perecibilidad y dilución de compuestos.

**Molde B-2 "resultado único en 1 frase"**: un valor con DE y n en una sola frase, seguido de
párrafos de comparación (usado para carotenoides totales y fenoles).

**Molde B-3 "comparación en escalera"**: misma especie (varios estudios) → otras especies de la
misma familia → otras frutas de referencia → conclusión de relevancia.

**Molde B-4 "vacío regional"**: los estudios previos se centran en otra región → no hay datos
para esta → estos resultados son línea base → clasificación externa (Britton y Khachik).

**Molde B-5 "identificación pico a pico"**: remite a figura/tabla → n.º de compuestos y
criterios → explicación de la familia por orden de elución → cada pico con su criterio y una
cita de respaldo.

**Molde B-6 "discrepancia metodológica"**: dos métodos dan valores distintos → por qué uno
sobreestima → paso que causa pérdidas en el otro → por qué igual es necesario.

**Molde B-7 "diseño experimental"**: remite a tabla → rango de cada respuesta con ± DE →
dónde está el máximo → qué fue significativo y qué no.
Siguiente párrafo: mecanismo. Siguiente: literatura con **conversión de unidades** para
comparar ("relación sólido-solvente 0.0032 g/mL, equivalente a 312.5 mL/g").

**Molde B-8 "ANOVA y modelo"**: tabla ANOVA + Pareto → R² por respuesta → decisión de retener
términos → diseño saturado sin falta de ajuste → % de contribución del error → respuesta mal
modelada (R² pred = 0 %) y su coherencia con la ausencia de diferencias.

**Molde B-9 "efecto de cada factor"** (un párrafo por factor): significativo o no →
mecanismo → estudio que lo confirma → estudio que lo contradice y por qué (rango estrecho) →
propuesta de trabajo futuro.

**Molde B-10 "optimización"**: tabla de deseabilidad → valores individuales y global →
condiciones elegidas → validación (n = 3) con valores → diferencia frente a lo predicho y su
explicación.

**Molde B-11 "comparación de métodos"**: el mayor con p → los que no difieren entre sí →
explicación (selectividad) → segunda respuesta sin diferencias pero con tendencia → tercera
respuesta → frase de síntesis ("aunque A da más extracto, B y C logran concentraciones
comparables") → literatura con condiciones (densidad del CO₂) → aporte.

**Molde B-12 "sin diferencias pero con orden"**: no hay diferencias significativas → aun así,
el orden de los valores → por qué la DE alta puede ocultar diferencias → cambio de unidad que sí
revela diferencias → literatura → síntesis ("no hay correlación directa entre X e Y").

**Molde B-13 "dosis y umbral"**: viabilidad por concentración y tiempo → umbral (80 %) → dosis
elegidas para el ensayo siguiente y por qué.

**Molde B-14 "efecto biológico por tratamiento"**: un tratamiento por frase → qué marcador cambió
→ función del marcador → interpretación (pro- o antiinflamatorio).

**Molde B-15 "cálculo derivado declarado"**: valor actual vs. valor de otro capítulo → % de
aumento o reducción calculado → causa probable.

**Molde B-16 "descartar una explicación obvia"**: el efecto no puede atribuirse a X porque
estudios previos muestran lo contrario → por tanto, la causa probable es Y.

**Molde B-17 "imagen por imagen"**: figura → panel A, B, C, D con forma, superficie, tamaño y
agregación → interpretación de cada uno → literatura → **variable de confusión** (el escaldado
previo) que impide atribuir el efecto solo al tratamiento estudiado.

**Molde B-18 "curva por muestra"**: un párrafo por muestra con sus parámetros (T inicial, T pico,
viscosidades, setback) → comparación con razón numérica ("13 veces menor") → literatura que
contrasta → explicación → matiz final.

### B.6 Conclusiones de capítulo (1–2 P)
Cuantitativas, en el orden de los resultados: cada hallazgo con su valor → implicación de una
línea. Se mencionan limitaciones (el pretratamiento afectó el almidón) y cómo un "defecto" puede
ser una ventaja para otra aplicación. Última frase: aporte a la valorización.

### B.7 Conclusiones generales (5 P)
P1 reformula el objetivo general → P2 síntesis del capítulo 1 con cifras → P3 del capítulo 2 →
P4 del capítulo 3 → P5 impacto global (modelo de biorrefinería, cadena de valor, región).

### B.8 Recomendaciones para trabajo futuro (viñetas, una por limitación)
Cada viñeta: qué hacer → qué medir → por qué (qué limitación del estudio actual resuelve).

---

## Síntesis: reglas comunes que la skill aplica

1. **Embudo en la introducción**: contexto → material → estado del arte **con cifras** → problema →
   tecnología → vacío → objetivo. El objetivo siempre está en el último párrafo y sigue el orden de
   los resultados.
2. **Espejo Métodos ↔ Resultados**: mismas subsecciones, mismo orden.
3. **Cada subsección de R&D abre remitiendo a una tabla o figura** y reporta rango, máximo y
   condición antes de interpretar.
4. **Ciclo del párrafo de discusión**: dato → significancia → mecanismo (con cita) → comparación
   numérica con literatura → implicación.
5. **Comparar siempre con números y aclarar la base** (seca o húmeda, cáscara o pulpa,
   conversión de unidades). Las diferencias con la literatura se explican (variedad, madurez,
   parte del fruto, método).
6. **Las decisiones se justifican con datos propios** ("Con base en los resultados anteriores, se
   seleccionó…").
7. **El modelo estadístico se reporta completo** (significancia, términos, R², R² aj., R² pred.,
   falta de ajuste, CV) **y se valida experimentalmente**.
8. **Limitaciones y variables de confusión dentro de la discusión**, no escondidas.
9. **Conclusiones**: respuesta al objetivo, con cifras, sin citas, con limitación y recomendación
   práctica.
10. **Densidad de datos**: los párrafos de resultados llevan entre 2 y 8 valores numéricos; los de
    introducción, entre 0 y 4; las conclusiones, entre 3 y 8.

## Lo que NO se copia de los modelos

Los modelos son buenos en estructura, no en todo el estilo. La skill corrige:
- **Pasiva dominante** ("was determined", "were observed") → voz activa (ver `estilo-redaccion.md`).
- **Vocabulario que hoy suena a IA**: "Interestingly", "pivotal", "robust", "underscore",
  "remarkable", "notable", "valuable insights" → reemplazar por el dato.
- **Marcadores olvidados**: "Table xx", "Figure X", subsecciones vacías → `verificar_consistencia.py`.
- **Errores tipográficos y de concordancia** ("Eighth compounds", "results suggesting").
- **Comparaciones vagas** ("roughly greater") → razón numérica explícita.
- **Formato de dispersión mezclado** (± DE en unas tablas y DE entre paréntesis en otras) → uno solo.
- **Frase de cierre repetida idéntica** en tres párrafos ("evidencing that the model presented a
  good fit") → variar o integrar.
- **Afirmaciones sin cita o con evidencia indirecta** (beneficio para la salud de un mineral) →
  citar o eliminar.
