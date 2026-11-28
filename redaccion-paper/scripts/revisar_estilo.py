#!/usr/bin/env python3
"""Revisión de estilo: voz pasiva, muletillas de IA, frases largas y otros rastros.

Uso:
    python3 revisar_estilo.py <borrador.md> [--lang es|en] [--max-palabras 35]

Imprime un reporte en Markdown (redirigir a 04_estilo.md). No modifica el archivo.
Es una ayuda: la decisión final se toma leyendo el texto.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

MULETILLAS = {
    "es": [
        "cabe destacar", "cabe mencionar", "cabe señalar", "es importante mencionar",
        "es importante señalar", "es importante resaltar", "es importante destacar",
        "vale la pena", "en el panorama actual", "hoy en día", "en la actualidad",
        "juega un papel", "desempeña un papel", "papel crucial", "papel fundamental",
        "papel clave", "de suma importancia", "sin lugar a dudas", "sin duda alguna",
        "no solo", "en definitiva", "en resumen", "en conclusión", "en última instancia",
        "ofrece una visión", "arroja luz", "pone de manifiesto", "subraya", "robusto",
        "holístico", "sinergia", "paradigma", "innovador", "novedoso", "revolucionario",
        "multifacético", "exhaustivo", "un amplio abanico", "una amplia gama",
        "aprovechar al máximo", "potenciar", "crucial", "llevar a cabo", "llevó a cabo",
        "llevaron a cabo", "con el fin de", "debido al hecho de que", "en función de",
    ],
    "en": [
        "delve", "underscore", "highlights the importance", "pivotal", "crucial",
        "vital role", "plays a key role", "plays a crucial role", "landscape", "realm",
        "tapestry", "intricate", "nuanced", "multifaceted", "comprehensive", "holistic",
        "seamless", "leverage", "harness", "unlock", "foster", "paving the way",
        "pave the way", "shed light", "a testament to", "notably", "noteworthy",
        "it is worth noting", "it is important to note", "interestingly",
        "in conclusion", "in summary", "not only", "in today's", "ever-evolving",
        "game-changer", "remarkable", "carried out", "in order to", "due to the fact that",
    ],
}

CONECTORES = {
    "es": ["además", "asimismo", "por otro lado", "por otra parte", "en este sentido",
           "en este contexto", "de igual manera", "a su vez", "sin embargo"],
    "en": ["furthermore", "moreover", "additionally", "in addition", "on the other hand",
           "in this context", "however", "overall"],
}

REPETIBLES = {  # palabras que se toleran 1 vez pero no en serie
    "es": ["prometedor", "prometedora", "fundamental", "notable", "significativo", "significativa"],
    "en": ["novel", "promising", "significant", "significantly", "robust"],
}

PASIVA = {
    "es": re.compile(
        r"\b(fue|fueron|es|son|será|serán|ha sido|han sido|había sido|habían sido|siendo|sido)\s+"
        r"(\w+\s+)?(\w+(?:ado|ada|ados|adas|ido|ida|idos|idas|ito|ita|itos|itas|uesto|uesta|uestos|uestas|cho|cha|chos|chas))\b",
        re.I),
    "en": re.compile(
        r"\b(was|were|is|are|been|being|be)\s+(\w+ly\s+)?(\w+ed|\w+en|made|done|found|shown|known|seen|taken|given|used)\b",
        re.I),
}
PASIVA_REFLEJA_ES = re.compile(r"\b[Ss]e\s+(\w+(?:ó|aron|ieron|eron))\b")
ADVERBIO = {"es": re.compile(r"\b\w{4,}mente\b", re.I), "en": re.compile(r"\b\w{4,}ly\b", re.I)}
TRIADA = re.compile(r"\b(\w+),\s+(\w+)\s+(y|e|and)\s+(\w+)\b")


def split_sentences(text: str):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    parts = []
    for para in text.split("\n"):
        p = para.strip()
        if not p or p.startswith(("|", "#", "!", ">", "-", "*")) and not p.startswith("**"):
            continue
        # no partir en decimales ni abreviaturas comunes
        p = re.sub(r"\b(et al|ca|Fig|eq|vs|e\.g|i\.e|aprox)\.", lambda m: m.group(0).replace(".", "§"), p)
        for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿(])", p):
            s = s.replace("§", ".").strip()
            if s:
                parts.append(s)
    return parts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("archivo")
    ap.add_argument("--lang", choices=["es", "en"], default="es")
    ap.add_argument("--max-palabras", type=int, default=35)
    a = ap.parse_args()

    text = Path(a.archivo).read_text(encoding="utf-8")
    low = text.lower()
    sents = split_sentences(text)
    lang = a.lang
    out = [f"# Reporte de estilo — {Path(a.archivo).name}\n",
           f"Frases analizadas: {len(sents)} | Palabras: {len(text.split())}\n"]
    problemas = 0

    # 1. Muletillas
    hits = []
    for w in MULETILLAS[lang]:
        c = len(re.findall(r"\b" + re.escape(w), low))
        if c:
            hits.append((w, c))
    out.append("## 1. Muletillas / vocabulario típico de IA")
    if hits:
        for w, c in sorted(hits, key=lambda x: -x[1]):
            out.append(f"- **{w}** ×{c}")
        problemas += sum(c for _, c in hits)
    else:
        out.append("- Sin hallazgos.")

    # 2. Repetibles
    rep = [(w, len(re.findall(r"\b" + w + r"\b", low))) for w in REPETIBLES[lang]]
    rep = [(w, c) for w, c in rep if c > 1]
    out.append("\n## 2. Valoraciones repetidas (máx. 1 vez cada una)")
    out += [f"- **{w}** ×{c}" for w, c in rep] or ["- Sin hallazgos."]
    problemas += len(rep)

    # 3. Voz pasiva
    out.append("\n## 3. Voz pasiva (proponer versión activa)")
    pas = []
    for s in sents:
        if PASIVA[lang].search(s) or (lang == "es" and PASIVA_REFLEJA_ES.search(s)):
            pas.append(s)
    ratio = (len(pas) / len(sents) * 100) if sents else 0
    out.append(f"Frases con pasiva: {len(pas)} de {len(sents)} ({ratio:.0f} %). Meta: < 30 %.")
    for s in pas[:40]:
        out.append(f"- {s[:220]}")
    if ratio >= 30:
        problemas += len(pas)

    # 4. Frases largas
    largas = [s for s in sents if len(s.split()) > a.max_palabras]
    out.append(f"\n## 4. Frases de más de {a.max_palabras} palabras")
    out += [f"- ({len(s.split())} palabras) {s[:220]}…" for s in largas] or ["- Sin hallazgos."]
    problemas += len(largas)

    # 5. Conectores al inicio de frase
    inicio = Counter()
    for s in sents:
        sl = s.lower()
        for c in CONECTORES[lang]:
            if sl.startswith(c):
                inicio[c] += 1
    out.append("\n## 5. Conectores al inicio de frase (evitar series)")
    out += [f"- **{c}** ×{n}" for c, n in inicio.most_common() if n > 1] or ["- Sin series."]
    problemas += sum(n for n in inicio.values() if n > 2)

    # 6. Rayas, adverbios, triadas
    rayas = text.count("—")
    adv = ADVERBIO[lang].findall(text)
    if lang == "en":
        adv = [x for x in adv if x.lower() not in {"only", "family", "supply", "apply", "reply", "fly", "italy"}]
    triadas = [m.group(0) for m in TRIADA.finditer(text)
               if not any(ch.isdigit() for ch in m.group(0))]
    out.append("\n## 6. Otros rastros")
    out.append(f"- Rayas (—): {rayas} (meta: ≤ 1 por página)")
    out.append(f"- Adverbios en -mente/-ly: {len(adv)} → {', '.join(sorted(set(a_.lower() for a_ in adv))[:25])}")
    out.append(f"- Posibles triadas retóricas: {len(triadas)}")
    out += [f"  - {t}" for t in triadas[:15]]
    if rayas > 3:
        problemas += rayas - 3

    # 7. Marcadores pendientes
    falta = re.findall(r"\[FALTA:[^\]]*\]", text)
    cita = text.count("[CITA REQUERIDA]")
    out.append("\n## 7. Marcadores pendientes")
    out.append(f"- [FALTA: …]: {len(falta)}")
    out += [f"  - {f}" for f in falta]
    out.append(f"- [CITA REQUERIDA]: {cita}")

    out.append(f"\n**Total de hallazgos a revisar: {problemas}**")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
