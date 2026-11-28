# Flujo 2 — Desafío iterativo con el autor hasta cerrar el paper

El Flujo 1 deja una **versión candidata** (`07_final/paper_v1.md`) con huecos marcados y
comentarios del council que solo el autor puede resolver. El Flujo 2 no termina hasta que el
paper esté completo y defendible. Claude actúa como **jurado de tesis exigente**: pide lo que
falta, cuestiona lo débil y no acepta respuestas vagas.

```
paper_vN ─► inventario de pendientes ─► ronda de desafío (preguntas) ─► respuestas del autor
   ▲                                                                         │
   └──── integrar + verificar + re-desafiar lo nuevo ◄───────────────────────┘
                 (repetir hasta cumplir los criterios de cierre)
                                   │
                                   ▼
                      Producción final de detalles (produccion-final.md)
```

## 1. Inventario de pendientes (`08_desafio/pendientes.md`)

Antes de cada ronda, reconstruir el inventario desde cero:

```bash
python3 <skill_dir>/scripts/verificar_consistencia.py papers/<nombre>/07_final/paper_vN.md
python3 <skill_dir>/scripts/verificar_datos.py papers/<nombre>/07_final/paper_vN.md papers/<nombre>/01_md
```

Clasificar cada pendiente en una de estas categorías y asignarle prioridad:

| Cat. | Tipo | Ejemplos | Prioridad |
|---|---|---|---|
| A | **Datos faltantes** | `[FALTA: n.º de réplicas]`, DE ausente, unidad o base ambigua, condición de un método | Bloqueante |
| B | **Citas requeridas** | `[CITA REQUERIDA]` en la introducción o la discusión | Bloqueante |
| C | **Preguntas del council** | Comentarios marcados "requiere usuario" en `06_respuesta_council.md` | Alta |
| D | **Desafíos científicos** | Afirmación más fuerte que la evidencia, mecanismo sin respaldo, variable de confusión, comparación con otra base | Alta |
| E | **Estadística y diseño** | Supuestos no verificados, n insuficiente, falta validación del óptimo, prueba inadecuada | Alta |
| F | **Aporte y vacío** | El vacío no está claro, no se dice qué es nuevo frente a la literatura | Media |
| G | **Datos de portada y declaraciones** | Autores, afiliaciones, ORCID, autor de correspondencia, financiación, permisos, conflictos, CRediT, disponibilidad de datos | Media |
| H | **Decisiones editoriales** | Revista objetivo, límite de palabras, idioma, APA/IEEE, título final, archivos de figuras | Media |

## 2. Banco de desafíos (qué preguntar según la sección)

Usar estos desafíos como lista de control. Solo se pregunta lo que **aplica** y **no está
resuelto** en las fuentes. Cada uno sale de un patrón real de los papers modelo
(ver `analisis-papers-modelo.md`).

**Introducción**
- ¿Cuál es exactamente el vacío? ¿Qué no se había hecho (en este material, sistema, población, región, condición o técnica)?
- ¿Tienes las referencias con **valores numéricos** para el estado del arte? (Los modelos citan valores, no solo autores.)
- ¿Hay una cifra de producción o de relevancia económica con año y fuente?
- ¿El objetivo que declaras coincide con lo que de verdad mediste?

**Materiales y métodos**
- Origen de la muestra o del sistema estudiado: lugar, fecha, características, quién la preparó o pretrató. ¿Requiere permiso, aval ético o licencia?
- Para cada equipo: modelo, marca, país. Para cada reactivo: pureza y proveedor.
- ¿Por qué esos rangos o niveles de los factores? (Los modelos lo justifican con "pruebas preliminares" o "límite del equipo".)
- ¿Cuántas réplicas (n) hubo en cada análisis? ¿Réplicas biológicas o técnicas?
- ¿Qué software (y versión) y qué prueba estadística usaste? ¿Verificaste normalidad y homocedasticidad?
- ¿Se validó experimentalmente el óptimo? ¿Con cuántas réplicas?
- Curvas de calibración: ¿rango, R², LOD, LOQ?

**Resultados y discusión**
- Este resultado ¿es significativo? ¿Con qué prueba y qué p?
- Este mecanismo ¿lo respalda una referencia que tengas, o es tu hipótesis? (Si es hipótesis, se redacta como tal.)
- ¿La comparación con la literatura usa la misma base de cálculo, el mismo tipo de muestra o condición y la misma unidad? Si no, ¿tienes los datos para convertirla?
- ¿Hay una **variable de confusión** que impida atribuir el efecto al tratamiento? (En el Modelo B, un pretratamiento previo a todo el estudio explicaba el efecto mejor que la técnica comparada.)
- ¿Por qué no hubo diferencias significativas? ¿DE alta, n bajo, rango estrecho del factor?
- ¿El valor validado difiere del predicho? ¿Cómo lo explicas?
- ¿Qué resultado tuyo **contradice** la literatura y por qué?
- ¿Qué decisión tomaste con base en un resultado (p. ej. elegir un tratamiento, muestra o configuración para la etapa siguiente) y con qué criterio?

**Conclusiones y aporte**
- ¿Cuál es la limitación principal? ¿Qué recomendación práctica se deriva? (condiciones de uso, almacenamiento, escalado, implementación)
- ¿Qué harías en el siguiente estudio para resolver esa limitación?
- En una frase: ¿qué sabe el lector después de leer el paper que no sabía antes?

**Portada y declaraciones**
- Autores en orden, afiliaciones completas, ORCID, autor de correspondencia y correo.
- Financiación (entidad y n.º de proyecto), agradecimientos, permisos, conflicto de intereses, disponibilidad de datos, contribución de cada autor.

## 3. Cómo conducir cada ronda

1. **Máximo 8–10 preguntas por ronda**, primero las bloqueantes (A, B), luego C–E, luego F–H.
2. Cada pregunta se formula con:
   - **dónde**: sección y frase afectada (cita corta);
   - **por qué importa**: qué objetaría un revisor;
   - **qué necesito**: dato, referencia, archivo o decisión;
   - **opciones** cuando las haya, por ejemplo: aportar el dato / redactarlo como limitación / eliminar la afirmación.
3. Usar `AskUserQuestion` para las decisiones con opciones cerradas (hasta 4 preguntas por
   llamada). Las que piden datos abiertos van en una lista numerada en el chat, para que el autor
   responda "1: …, 2: …".
4. Guardar la ronda en `08_desafio/ronda_N.md` (preguntas) y las respuestas en
   `00_fuentes/respuestas_ronda_N.md` (así cuentan como fuente para `verificar_datos.py`), y
   convertirlas también a `01_md/`.

## 4. Desafiar también las respuestas

No aceptar una respuesta solo porque llegó. Revisar cada una:
- **Contradice los datos** (otro valor en la tabla, otra n): señalar la contradicción y pedir cuál es la correcta.
- **Es vaga** ("se hizo según la norma"): pedir la norma exacta, el equipo o la condición.
- **No tiene respaldo** ("es sabido que…"): pedir la referencia o redactarla como hipótesis.
- **Abre un hueco nuevo** (un método nuevo trae equipo, réplicas y estadística): añadirlo al inventario.
- **"No lo tengo"**: ofrecer las salidas honestas: eliminar la afirmación, declararla como
  limitación o moverla a trabajo futuro. Nunca rellenar con un valor plausible.

## 5. Integrar cada ronda

1. Actualizar `02_organizacion.md` (inventario de datos) con los datos nuevos y su fuente
   (`respuestas_ronda_N.md:línea`).
2. Editar el paper → `paper_v(N+1).md`. Registrar los cambios en `08_desafio/cambios_ronda_N.md`
   (qué se cambió, por qué y a qué pregunta responde).
3. Volver a ejecutar `revisar_estilo.py`, `verificar_datos.py` y `verificar_consistencia.py`.
4. Si la ronda cambió la discusión o los métodos de forma sustancial, lanzar **un solo revisor
   Haiku** (el del rol más afectado, con el prompt de `council-revisores.md`) solo sobre las
   secciones cambiadas.
5. Reconstruir el inventario y abrir la ronda siguiente.

## 6. Criterios de cierre (todos deben cumplirse)

- [ ] 0 `[FALTA: …]` y 0 `[CITA REQUERIDA]` (o el autor aceptó por escrito eliminar esas afirmaciones).
- [ ] 0 números sin fuente en `verificar_datos.py` (o cada uno justificado como cálculo derivado en `02_organizacion.md`).
- [ ] 0 errores en `verificar_consistencia.py`.
- [ ] Todos los comentarios mayores del council: aplicados o rechazados con justificación.
- [ ] Portada y declaraciones completas (o el autor decidió omitirlas).
- [ ] Cada tabla y figura tiene datos o archivo, título/pie y cita en el texto.
- [ ] El autor confirma de forma explícita que el contenido está completo.

El autor puede pedir **"cerrar ya"** en cualquier momento. En ese caso, pasar a la producción
final y entregar la lista de lo que quedó pendiente en el informe de entrega. No ocultarlo.

Al cumplir los criterios (o recibir "cerrar ya"), leer `produccion-final.md`.
