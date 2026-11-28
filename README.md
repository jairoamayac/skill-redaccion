# skill-redaccion

Skill para Claude Code que convierte **tus datos y tu metodología** en un artículo científico
de **cualquier área**, con la estructura párrafo a párrafo de un paper experimental, sin inventar
datos, en voz activa y sin relleno de IA. Pasa por un council de 3 doctores expertos (agentes
Haiku), luego te desafía en rondas hasta que no falte nada, y se entrega en **APA 7** o **IEEE**.

La estructura sale de un análisis párrafo a párrafo de dos documentos modelo (un artículo de
revista y una tesis por capítulos-artículo). Lo que se replica es la función de cada párrafo,
no su tema.

## Flujo

```
Tus datos + metodología (PDF, DOCX, XLSX, CSV, PPTX…)
        │  markitdown → Markdown
        ▼
FLUJO 1 — PRODUCCIÓN
1. Organización     → inventario de datos + mapa párrafo a párrafo + huecos
2. Borrador         → solo con tus datos (Abstract, Introducción, M&M, R&D, Conclusiones)
3. Estilo           → voz activa, concisión, sin muletillas de IA + verificación de números
4. Council (Haiku)  → Experto del área · Metodólogo/estadístico · Editor científico
5. Correcciones     → matriz de cambios aceptados/rechazados
6. Versión candidata (v1) en APA 7 o IEEE
        ▼
FLUJO 2 — DESAFÍO Y CIERRE
7. Rondas de desafío → te pide lo que falta y cuestiona lo débil (datos, citas, estadística,
                       variables de confusión, aporte, declaraciones); desafía también tus
                       respuestas; repite hasta cumplir los criterios de cierre
8. Producción final  → lista de control de detalles, corrector de pruebas (Haiku),
                       .docx e informe de entrega
```

## Estructura

```
redaccion-paper/
├── SKILL.md                         # instrucciones del flujo
├── references/
│   ├── analisis-papers-modelo.md    # análisis párrafo a párrafo de los modelos + equivalencias para cualquier tema
│   ├── estructura-paper.md          # qué va en cada párrafo de cada sección
│   ├── estilo-redaccion.md          # voz activa, lista negra de muletillas de IA, cifras
│   ├── council-revisores.md         # prompts de los 3 revisores Haiku
│   ├── formato-apa.md               # APA 7
│   ├── formato-ieee.md              # IEEE
│   ├── flujo2-desafio.md            # banco de desafíos, rondas y criterios de cierre
│   └── produccion-final.md          # detalles finales, proofreader e informe
├── scripts/
│   ├── convertir_a_md.sh            # markitdown sobre una carpeta completa
│   ├── verificar_datos.py           # detecta números del borrador que no están en tus fuentes
│   ├── revisar_estilo.py            # pasiva, muletillas, frases largas, triadas, rayas
│   ├── verificar_consistencia.py    # marcadores, tablas/figuras, abreviaturas, citas ↔ referencias
│   └── exportar.py                  # Markdown → Word (pandoc o uv + pypandoc_binary)
└── assets/
    └── plantilla-paper.md
```

## Instalación

```bash
git clone https://github.com/jairoamayac/skill-redaccion.git
```

```bash
ln -s "$(pwd)/skill-redaccion/redaccion-paper" ~/.claude/skills/redaccion-paper
```

Requisitos: Python 3 y [`uv`](https://docs.astral.sh/uv/) (o `markitdown` y `pandoc` instalados).
`uvx` instala [markitdown](https://github.com/microsoft/markitdown) bajo demanda.

## Uso

En Claude Code, adjunta tus archivos y pide, por ejemplo:

> Redacta un paper con estos datos y esta metodología, en español y formato APA.

Claude creará `papers/<nombre>/` con cada etapa trazable (`00_fuentes` … `08_desafio`).

## Reglas clave

- Cero datos inventados: cada número se coteja contra tus fuentes (`verificar_datos.py`).
- Cero referencias inventadas: solo se citan las que entregues; si falta respaldo se marca
  `[CITA REQUERIDA]`.
- Lo que falte se pregunta o se marca `[FALTA: …]`.
