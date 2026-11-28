# Estilo de redacción: voz activa, precisión y cero relleno

Objetivo: que el texto suene a investigador que conoce sus datos, no a un generador de texto.
Cada frase debe aportar un dato, un método, una interpretación o una comparación. Si no aporta
ninguna, se borra.

## 1. Voz activa

El sujeto de la frase es quien actúa: el tratamiento, la variable, el método, el estudio o los
autores.

| Evitar (pasiva) | Preferir (activa) |
|---|---|
| Se observó un aumento del contenido de carotenoides por efecto del tratamiento térmico. | El tratamiento térmico aumentó 1.7 veces el contenido de carotenoides. |
| Fue evaluado el efecto de la amplitud por medio de un diseño factorial. | Un diseño factorial 2³ evaluó el efecto de la amplitud, el tiempo y la relación S:BM. |
| Los rendimientos fueron influenciados principalmente por la relación S:BM. | La relación S:BM controló el rendimiento (> 90 % de la variación). |
| The samples were dried at 60 °C. | We dried the samples at 60 °C. / Hot-air drying (60 °C, 24 h) reduced water activity to 0.43. |

Guía por sección:
- **Métodos**: primera persona plural ("Secamos…", "We dried…") o sujeto = equipo/técnica
  ("Un procesador ultrasónico de sonda (VCX-750) aplicó…"). En español se admite la pasiva
  refleja ("Se secaron las muestras…") cuando el agente es irrelevante, pero **sin abusar**:
  máximo ~1 de cada 3 frases.
- **Resultados**: sujeto = variable o tratamiento ("La variedad roja presentó…", "El ultrasonido redujo…").
- **Discusión**: sujeto = el hallazgo o el mecanismo ("Esta diferencia se explica por…" → "La mayor
  concentración de carotenoides en la cáscara explica esta diferencia").

## 2. Tiempos verbales

- Pasado: lo que se hizo y se obtuvo en ESTE estudio ("evaluamos", "presentó", "redujo").
- Presente: conocimiento establecido y lo que muestran tablas/figuras ("Los carotenoides son
  precursores de la vitamina A", "La Tabla 2 muestra…").
- Pasado para resultados de otros autores ("X et al. reportaron…").

## 3. Lista negra: muletillas típicas de IA

Eliminar o reemplazar por el dato concreto. El script `revisar_estilo.py` busca estas listas.

**Español**: cabe destacar, cabe mencionar, es importante mencionar/señalar/resaltar, vale la pena,
en este sentido, en este contexto (al inicio de párrafo, más de una vez), en el panorama actual,
hoy en día, en la actualidad, juega un papel crucial/fundamental/clave, desempeña un papel,
de suma importancia, sin lugar a dudas, sin duda alguna, no solo… sino también, a su vez (de
relleno), por otro lado (en serie), asimismo (en serie), además (más de 2 por página), en
definitiva, en resumen, en conclusión, en última instancia, ofrece una visión, arroja luz,
pone de manifiesto, subraya, robusto, holístico, sinergia, paradigma, innovador, novedoso,
revolucionario, prometedor (más de una vez), integral, exhaustivo, multifacético, crucial,
fundamental (más de una vez), notable, significativo (sin p-valor), potenciar, aprovechar al
máximo, abordar (como muletilla), un amplio abanico, una amplia gama.

**Inglés**: delve, delves into, underscore(s), highlight(s) the importance, pivotal, crucial,
vital role, plays a key role, landscape, realm, tapestry, intricate, nuanced, multifaceted,
robust (no estadístico), comprehensive, holistic, seamless, leverage, harness, unlock, foster,
paving the way, shed light on, a testament to, notably, noteworthy, it is worth noting,
it is important to note, interestingly, furthermore/moreover (en serie), in conclusion,
in summary, overall (al inicio), not only… but also, in today's world, ever-evolving,
game-changer, novel (más de una vez), promising (más de una vez), remarkable, significant
(sin estadística).

## 4. Patrones estructurales de IA a evitar

- **Triadas automáticas**: "eficiente, sostenible y económico". Dejar solo los adjetivos que los
  datos demuestran.
- **Rayas (—) para incisos**: máximo una por página; usar comas o paréntesis.
- **Frases-resumen al final de cada párrafo** ("Esto demuestra la importancia de…"). Borrar.
- **Abrir párrafos con conectores** (Además, Por otro lado, Asimismo) en serie.
- **Adjetivos de valoración** sin número detrás: "un aumento notable" → "un aumento de 2 veces".
- **Hedging en cascada**: "podría sugerir potencialmente" → "sugiere".
- **Simetría excesiva**: todos los párrafos de igual largo y con la misma plantilla. Variar.
- **Listas con viñetas** dentro de Resultados/Discusión: el paper va en prosa (las viñetas solo
  en Recomendaciones si se desea).

## 5. Concisión

- Frases de 15–30 palabras; ninguna > 35 sin motivo.
- Una idea por frase; un tema por párrafo (4–8 frases).
- Eliminar: "con el fin de" → "para"; "llevar a cabo" → "realizar"/verbo directo; "realizar una
  evaluación de" → "evaluar"; "en función de" → "según"; "debido al hecho de que" → "porque";
  "a lo largo de" → "durante"; "carried out" → verbo directo; "in order to" → "to";
  "due to the fact that" → "because".
- No repetir en el texto todos los números de una tabla: reportar rango, máximo, mínimo y lo
  significativo; la tabla tiene el resto.

## 6. Números y estadística

- Media ± DE con la misma cantidad de decimales que la fuente; no redondear distinto en
  texto y tabla.
- Siempre unidad y base (bs/DW, bh/FW).
- "Significativo" solo con prueba y p-valor declarados.
- Rangos con guion corto o "entre X y Y": 4.65–4.90 mg/g.
- Veces de cambio calculadas de los datos ("1.7 veces"), anotadas en la organización.
- No usar "aproximadamente" si el dato es exacto; usar "ca." solo si la fuente lo da aproximado.

## 7. Cautela proporcional

- Lo medido se afirma: "La variedad roja presentó mayor contenido de lípidos (14.21 ± 0.13 %)".
- Lo inferido se matiza una vez: "probablemente por…", "lo que sugiere…".
- Lo no medido no se afirma. Si se menciona, se plantea como hipótesis o trabajo futuro.
