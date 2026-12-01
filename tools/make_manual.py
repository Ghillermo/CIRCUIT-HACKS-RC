"""The user manual of the mod, from one source: the feature list (README), the short text manual (docs/MANUAL.md) and the illustrated manual
(docs/manual/index.html, colour diagrams of the panel as inline SVG, in the spirit of the original user guide).

    python tools/make_manual.py            (writes docs/MANUAL.md, docs/manual/index.html, the English docs/MANUAL.en.md, docs/manual/en.html
                                            and the feature list blocks of README.md: Spanish, and English when its markers are there)
The English text is in tools/manual_en.py (same section ids and figures).
(2026-11-15, the user: «merge both manuals. Now, all the features belong in Manual per views, with their pictures … An hyper linked glossary lists
features with the old sections»): the features are now shown inside the guide by views (make_guide.write calls feature_html / feature_md, the
chapter of each one in tools/feature_views.py); index.html / en.html, MANUAL*.md and CARACTERISTICAS.md / FEATURES.md are the glossary
(make_guide.glossary_html / glossary_md), keeping the old anchors (a1-atajos) and the section ids (morph).  This file stays the features' only source.
Every section: (id, group, title, summary bullets, figures, detail in a small markdown: ###, | tables |, - lists, 1. lists, **bold**, `code`).
"""
from __future__ import annotations
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "RC6"

# ---------------------------------------------------------------------------------------------------- colours
C = dict(red="#ff0000", orange="#ff4e13", amber="#ffaf2f", yellow="#ffff19", green="#00ff00", pine="#3db24f", teal="#00ffb5", sky="#44ddff", blue="#1a47ff", purple="#9865ff", magenta="#c63ac6",
         white="#ffffff", peach="#ff8682", cream="#fff1c4", grey="#9aa0a6", pink="#ff4c7b", lime="#b6f23d")     # the LED colour table, bytes B, G, R (Synth 1 magenta 0x32, Synth 2 0x20, MIDI 1 blue 0x09, MIDI 2 pink 0x3B, Drum 1 orange 0x45)
DIM = 0.35

GROUPS = [("A", "Accesos directos y usabilidad"), ("B", "Controles expuestos"), ("C", "Nuevos modos de control"), ("D", "DSP"), ("E", "Miscelánea")]


def P(**kw): return kw


S = []      # the sections


def sec(sid, group, title, summary, detail, figs=()):
    S.append(dict(id=sid, group=group, title=title, summary=summary, detail=detail.strip("\n"), figs=list(figs)))


# ---------------------------------------------------------------------------------------------------- figures
def fig(caption, pads=None, knobs=None, buttons=None, view="", badges=None):
    """pads: {n (1..32): (colour name, label, dim?)}; knobs: {k (1..8): label}; buttons: {name: colour}; badges: {"Mixer" / "pad8" / "K1": number}."""
    return dict(caption=caption, pads=pads or {}, knobs=knobs or {}, buttons=buttons or {}, view=view, badges=badges or {})


THIN = ["Scales", "Oct ▼", "Oct ▲", "1-16 / 17-32", "Clear", "Duplicate", "Save", "Projects", "Shift"]      # the thin buttons under the knobs
TRACKS = ["Preset", "Synth 1", "Synth 2", "MIDI 1", "MIDI 2", "Drum 1", "Drum 2", "Drum 3", "Drum 4", "Patterns"]   # pad-wide, above the grid
LEFT = ["Note", "Velocity", "Gate", "Pattern\nSettings"]                                                       # under Preset, beside the pad rows
RIGHT = ["Mixer", "FX", "Record", "Play"]                                                                      # under Patterns


def svg(f):
    """The panel as it is laid out: staggered knobs (K1 K3 K5 K7 below, K2 K4 K6 K8 above, in between), the thin buttons, the row Preset / tracks / Patterns,
    then the 4 x 8 pads between the columns Note / Velocity / Gate / Pattern Settings and Mixer / FX / Record / Play.  f["badges"]: {control: number}."""
    PW, PG = 54, 62                                   # pad width, pitch
    X0 = 22                                           # column 0 (Preset / Note ...)
    colx = lambda c: X0 + c * PG                      # c = 0 .. 9
    W, H = colx(10) + 14, 490
    badges = f.get("badges", {})
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(f["caption"])}">',
           f'<rect x="0" y="0" width="{W}" height="{H}" rx="18" fill="#17181b"/>']
    def badge(key, cx, cy):
        if key in badges:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#ff6a13" stroke="#fff" stroke-width="1.5"/>')
            out.append(f'<text x="{cx}" y="{cy + 4}" font-size="11" font-weight="bold" fill="#fff" text-anchor="middle">{badges[key]}</text>')
    # knobs: bottom row K1 K3 K5 K7, top row K2 K4 K6 K8 in between
    kx0, ksp = colx(2), 96
    for k in range(1, 9):
        i = (k - 1) // 2
        x = kx0 + i * ksp + (ksp // 2 if k % 2 == 0 else 0)
        y = 46 if k % 2 == 0 else 96
        lab = f["knobs"].get(k)
        ring = f.get("kcol", {}).get(k) or (C["teal"] if lab else "#3a3d42")
        out.append(f'<circle cx="{x}" cy="{y}" r="21" fill="#26282c" stroke="{ring}" stroke-width="{4 if lab else 2}"/>')
        out.append(f'<text x="{x}" y="{y + 4}" font-size="11" fill="#cfd3d8" text-anchor="middle">K{k}</text>')
        if lab:
            ly = y - 26 if k % 2 == 0 else y + 34
            out.append(f'<text x="{x}" y="{ly}" font-size="10" fill="{"#cfd3d8" if f.get("kcol") else C["teal"]}" text-anchor="middle">{html.escape(lab)}</text>')
        badge(f"K{k}", x + 18, y - 18)
    if f["view"]:
        out.append(f'<text x="{colx(9)}" y="44" font-size="15" font-weight="bold" fill="#ffffff" text-anchor="middle">{html.escape(f["view"])}</text>')
    def btn(x, y, name, w, h):
        key = name.replace("\n", " ")
        col = f["buttons"].get(key)
        fill = C.get(col, col) if col else "#2b2d31"
        tc = "#111" if col else "#aeb4ba"
        if col and col.startswith("#") and (30 * int(col[1:3], 16) + 59 * int(col[3:5], 16) + 11 * int(col[5:7], 16)) // 100 < 110: tc = "#e8eaed"
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="#111"/>')
        lines = name.split("\n")
        for i, ln in enumerate(lines):
            out.append(f'<text x="{x + w / 2}" y="{y + h / 2 + 3.5 + 11 * i - 5.5 * (len(lines) - 1)}" font-size="9.5" fill="{tc}" text-anchor="middle">{html.escape(ln)}</text>')
        badge(key, x + w - 3, y + 3)
    # the thin buttons
    tsp = 66; tw = 60
    span = (len(THIN) - 1) * tsp + tw
    tx0 = colx(1) + (8 * PG - (PG - PW) - span) // 2
    for i, b in enumerate(THIN): btn(tx0 + i * tsp, 140, b, tw, 18)
    # the row of track buttons
    for c, b in enumerate(TRACKS): btn(colx(c), 172, b, PW, 28)
    # the pads and the two columns
    py0 = 216
    for r in range(4):
        btn(colx(0), py0 + r * PG + 8, LEFT[r], PW, 38)
        btn(colx(9), py0 + r * PG + 8, RIGHT[r], PW, 38)
    for n in range(1, 33):
        r, c = (n - 1) // 8, (n - 1) % 8
        x, y = colx(c + 1), py0 + r * PG
        spec = f["pads"].get(n)
        if spec:
            col = C.get(spec[0], spec[0]); dim = len(spec) > 2 and spec[2]
            out.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PW}" rx="7" fill="{col}" fill-opacity="{DIM if dim else 0.95}" stroke="#000" stroke-width="1"/>')
            lines = spec[1].split("\n") if spec[1] else []
            for i, ln in enumerate(lines[:3]):
                out.append(f'<text x="{x + PW / 2}" y="{y + 26 + 12 * i - 6 * (len(lines[:3]) - 1)}" font-size="9.5" fill="{spec[3] if len(spec) > 3 else '#111'}" text-anchor="middle" font-weight="bold">{html.escape(ln)}</text>')
        else:
            out.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PW}" rx="7" fill="#2b2d31" stroke="#111"/>')
        out.append(f'<text x="{x + 4}" y="{y + 50}" font-size="8" fill="#7d838a">{n}</text>')
        badge(f"pad{n}", x + PW - 4, y + 4)
    out.append("</svg>")
    return "\n".join(out)


def cat_fig():
    """(2026-11-13, the user: the Nova category colour chart «to the manuals too») the Preset view of Synth 1 with one patch of each Components
    category (pads 1-15: None, Arp ... Voc; pad 16 an empty slot), the colours read from the SD app (tools/wiki_colours.py): beta only"""
    import wiki_colours as WC
    cats, rgb, trk = WC.app_colours()
    def ink(h): return "#111" if (30 * int(h[1:3], 16) + 59 * int(h[3:5], 16) + 11 * int(h[5:7], 16)) // 100 >= 120 else "#ffffff"
    pads = {1: (trk[0], cats[0][0], False, "#ffffff")}
    for c in range(1, 15): pads[c + 1] = (rgb[c], cats[c][0], False, ink(rgb[c]))
    pads[16] = ("white", "", True)
    return fig("Desde RC6: la vista Preset de Synth 1 con un patch de cada categoría de Components; pad 1 = Ninguna (el color de la pista), pad 16 = hueco vacío (blanco tenue).",
               pads=pads, buttons={"Synth 1": "white", "Preset": "white"}, view="Preset de Synth 1")


# ---------------------------------------------------------------------------------------------------- content
# ===== A. Accesos directos y usabilidad
sec("atajos", "A", "Mapa de atajos",
    ["Todos los atajos del mod en un dibujo del aparato: botones dobles, Shift + botón, Clear + knob y los pads especiales de cada vista."],
    """
| N.º | Atajo | Función |
|---|---|---|
| 1 | **Mixer**, **Mixer** | Master FX (A2); **desde RC6:** mantenido ½ s, solo hasta que lo sueltas |
| 2 | **Synth 1 / 2** con su vista en pantalla, otra vez | Vista de la fuente del sinte y su step-drummer (A6) |
| 3 | **Shift + Preset** con un drum | Vista cromática / de escala (A7) |
| 4 | **Clear + knob** | Valor por defecto del knob, también en Master FX; en drums, a la izquierda borra la automatización (A4) |
| 5 | **Octave ▲ / ▼** en la vista FX | Envíos de delay / reverb; **Shift + knob** = sus parámetros (A3, B2) |
| 6 | **Duplicate** / **Shift + Octave ▲ / ▼** (desde RC4; antes, **1-16 / 17-32**) en la vista FX | Reset de envíos y Master FX / resonancia del filtro master (A3) |
| 7 | **Shift + FX**, luego **Octave ▼**, con los drums | Sidechain entre drums (D7) |
| 8 | **MIDI 1 / 2**, **Preset** | Pad 27 motor, 25 editor de CC, 26 patch flip, 30 step-drummer (C1) |
| 9 | Master FX: **pad 8** | Apagar todo lo fijado (A5) |
| 10 | Master FX: **pad 7** / **pad 32** / **pad 6** | Tocar / grabar el sample (C5), Glitch (C6) |
| 11 | Preset de drums / de sinte: **Clear + pad dos veces** / **Duplicate + pad + pad** | Sustituir por la captura / intercambiar o copiar entre packs samples y patches (A9, A8) |
| 12 | Vista de packs: **Clear**, el pack, **Clear** | Borrar un pack (A8) |
| 13 | **Save** | Guarda también las capturas usadas como samples (A8) |
| 14 | **Scales + Preset + Note** al encender | Modo de recuperación del bootloader (E2) |
| 15 | Mixer: **Shift + knob** | Nivel de la pista a 100 (derecha) / 0 (izquierda) (A11) |
| 16 | Master FX: **Shift + pad 7** | Sample en bucle enganchado hasta volver a pulsar el 7 (C5). **Desde RC6:** sigue sonando al cargar otro proyecto o pack; Play empieza el proyecto nuevo cuando el bucle da la vuelta, y el bucle sigue sonando |
| 17 | Preset de MIDI 1 / 2: **Clear + pad de página (1-5)** | Los valores de esa página de knobs a los iniciales (C1, **desde RC2**) |
| 18 | Advanced Setup: **Duplicate** | MIDI Thru: Thru → Out 2 → Merge → Filter (B7, **desde RC2**) |
| 19 | **Synth 1 + Synth 2** a la vez | Teclado partido: arriba Synth 1, abajo Synth 2 (A12, **desde RC2**); **desde RC2.02**: cualquier par de Synth 1, Synth 2, MIDI 1 y MIDI 2, arriba la pista que mantuviste primero |
| 20 | Pattern Settings: **pad 25**, un paso, **fila 4** | Random-mutate del paso: octava / escala al azar (C8, **desde RC2**; **desde RC6:** filas 3-4 rediseñadas, con un factor en Octave) |
| 21 | Preset de MIDI 1 / 2: **pads 9-24**, **Clear + pad** dos veces, **Duplicate + A + B**, **Octave ▼ / ▲** | Patches del sinte propio: cargar, guardar, intercambiar, página (A14, **desde RC2**) |
| 22 | MIDI 1 / 2: **Clear + el botón de la pista** | El motor de la pista a sus valores iniciales (A14, **desde RC2**) |
| 23 | Preset de Synth 1 / 2: **Clear + pad** dos veces | Guarda el patch del sinte en ese hueco del pack (A15, **desde RC2**) |
| 24 | Vista de la fuente del sinte: **pad 32** | Editor de los destinos de los macro knobs (A16, **desde RC2**) |
| 25 | Projects: **Duplicate + pad A**, **Duplicate + pad B** | Copia el proyecto A al hueco B, también en otro pack (A17, **desde RC2**) |
| 26 | Preset de MIDI 1 / 2: **Duplicate + hueco A**, otro pack, **Duplicate + hueco B** | Copia un patch del sinte propio a otro pack (**desde RC2**) |
| 27 | Sidechain (**Shift + FX**): **K1-K4**, **K7 / K8** | Sidechain de la pista elegida; ataque / release del compresor master (**desde RC2**) |
| 28 | Setup: **Record** | Grabar en el sinte lo que le manda la pista MIDI: amarillo = sí (**desde RC2**) |
| 29 | **Pattern Settings** dos veces, **fila 4** | Frecuencia del paso: suena cada n vueltas del patrón (**desde RC2**) |
| 30 | Pattern Settings: **pad 25** | Dinámicas (fila 3) y random-mutate (fila 4); **Clear + pad 25** los borra del patrón (**desde RC2**; **desde RC6:** además los micropasos del paso) |
| 31 | Pattern Settings: **pads 26 / 27 / 28** | Nudge, orden fractal, orden deconstruido (**desde RC2**; **desde RC4.05**: Nudge = el contenido del tramo un paso atrás, Shift + pad 26 adelante, sin mover el primer y el último paso; **desde RC4**: Shift + pads 1-16 con el arpegiador encendido = sus modificadores) |
| 32 | Patterns: **Shift + Octave ▲ / ▼** | Modo cadena de patrones activado / desactivado (**desde RC2**) |
| 33 | Mixer: **Shift + pads 9-16** | Repeticiones de la escena actual (**desde RC2**) |
| 34 | Setup: **pad 29 / pad 30**, luego un pad de canal | Canal de escucha / salida de los Program Change del proyecto (B7, **desde RC2**) |
| 35 | **Shift + Clear** | Metrónomo / cuenta atrás en cuatro estados; con la cuenta atrás, Record + Play = un compás antes de grabar (**desde RC2**) |
| 36 | Pattern Settings: **Shift + pad 25**, **Shift + pads 27-32** | Arpegiador del patrón encendido / apagado y su orden; acordes de la secuencia y notas mantenidas juntas, una por paso (**desde RC2**) |
| 37 | **Shift + Scales** | Editor de la escala propia: hasta 7 notas y un periodo; una iteración por fila (**desde RC2**; **desde RC4**: también Scales dos veces; Velocity dos veces = velocity fija (en los drums, desde RC6: la vista de automatización); Shift + Synth / MIDI = pulsarlos dos veces; MIDI 1 / 2 otra vez con su vista Note en pantalla = su Preset; una página de knobs de MIDI 1 / 2 mantenida ½ s = solo mientras se mantiene) |
| 38 | Step-drummer: **pad 32**; página velocity: **pads 17-24** | Toggle pitch-vel (transponer en la escala / velocity) y destino propio de la página 2 (**desde RC2**) |
| 39 | **Shift + Play** | Cuantizar el patrón que suena en la pista elegida (**desde RC2**) |
| 40 | MIDI 1 / 2 en modo muestra: **Note dos veces**; **paso mantenido + sample** | Selector de los 64 samples del pack (Octave ▼ / ▲) y sample flip por paso, también en vivo con Record (**desde RC2**) |
| 41 | Preset de MIDI 1 / 2: **pad 6**; **K1-K8**, **Shift + K4 / K5 / K6 / K8**, **Clear + pad 6** | Matriz de modulación del sinte propio: cada knob una fuente, su posición = destino y cantidad (C16, **desde RC2.02**) |
| 42 | Setup: **K4**, **K5-K8**, **Shift** | Modo General MIDI de los drums: encendido / apagado y la nota GM de Drum 1-4 (35-81; se oye y se ve su número; Shift confirma) (**desde RC4**) |
| 43 | Editor de la escala propia: **Shift + pad 8** / **Shift + pad 24** | Disposición isomórfica **Jankó** del teclado de las pistas de notas: la fila de encima medio tono más grave (pad 8) o la anterior, cada fila medio tono más aguda (pad 24); Octave = medio tono, mantenido = una octava (**desde RC4**). **Desde RC6:** solo pad 8; la pareja de arriba repite la de abajo y, con una tecla mantenida en la Note ampliada, Octave mueve solo la otra pareja |
| 44 | Note ampliada: **Shift + pad 8** | **Pantalla de acordes**: tipo, inversión y modificadores; las fundamentales tocan el acorde; un cambio de tipo o de modificador cambia al momento el acorde que suena (y el arpegio); Shift + fundamental = latch del acorde entero (**desde RC4**) |
| 45 | Advanced Setup: **pad 23** | Fusión USB: lo que entra por el DIN In sale también por USB (**desde RC4**) |
| 45 | Advanced Setup: **pad 22** | Guardado diferido: guardar el proyecto mientras suena espera a que pares; de fábrica, apagado (**desde RC4.05**) |
| 46 | Vista Note: **Shift + tecla** | Latch: la nota sigue sonando hasta la siguiente pulsación de esa nota; con el arpegiador, latch del arpegio; con Shift, las notas fijadas en verde azulado; Shift + paso = las notas fijadas se escriben en ese paso (**desde RC4**; **desde RC6:** los pasos ya no se ven amarillos con Shift; el paso en que se escribe, verde azulado mientras se mantiene) |
| 48 | Preset de MIDI 1 / 2: **pad 32** | Modo de voz del sinte propio: retrigger, legato, **glide**, **uni retrig / uni legato / uni glide / uni always-glide**, poly (**desde RC4**) |
| 47 | Setup: **Note** | Teclado externo al arpegiador: las notas que llegan por MIDI se arpegian como los pads (apagado de fábrica) (**desde RC4**) |
| 49 | Advanced Setup: **K1** | Curva de velocity de los pads: −8 … +8, el centro = el original; más sensible a la derecha, más dura a la izquierda (**desde RC4**). **Desde RC6:** la curva desaparece; K1 / K2 de la vista Setup = velocity → amplitud / filtro para los patches sin velocity (Synth 1 / 2 y el sinte propio) |
| 51 | MIDI 1 / 2 con el step-drummer: **Note** | Note → Note ampliada → step-drummer (**desde RC4**) |
| 52 | Modo cue: elegir un patch de sinte / **Shift + sample** de drum | La escucha previa solo en el cue (derecha); un golpe en vivo vuelve a la mezcla (**desde RC4**) |
| 53 | Modo cue + metrónomo (**Shift + Clear**) | El clic del metrónomo y de la cuenta atrás solo en el cue (derecha); la mezcla sin clic (**desde RC4**) |
| 50 | Página FM: **pad 8** mantenido | 16 sonidos de partida (piano, pluck, cuerdas, vientos, percusión…) en los pads 9-24 (**desde RC4**) |
| 54 | Preset de MIDI 1 / 2: **Duplicate + hueco vacío** | Guarda ahí el patch del sinte propio al momento (**desde RC6**) |
| 55 | Preset de MIDI 1 / 2: **pads 1 / 4** | Pad 1 = knobs secuenciables (Shift + pad 1 = no secuenciables), pad 4 = Filtro / VCA (**desde RC6**) |
| 56 | Advanced Setup: **K3** | Ganancia de las entradas externas: 0 … +24 dB, el número en los pads (**desde RC6**) |
| 57 | Note ampliada con Jankó: teclas en las **filas 2 y 4** + **Octave** | Solo se mueven las filas 1 y 3 (medio tono; mantenido, una octava) (**desde RC6**) |
| 58 | Knobs bipolares | Izquierda en un tono más claro del mismo color, centro tenue; K5 FM pasado el máximo en violeta (**desde RC6**) |
| 59 | OSC 1 con un oscilador: **K5 / K6 / K8** | K5 = nivel del sub-oscilador, K6 = nivel del ruido, Shift = envolvente → ellos; K8 = LFO → sub, Shift + K8 = LFO → ruido (**desde RC6**) |
| 60 | Preset de MIDI 1 / 2: **pad 26** | Vista de flip: fila 3 = patch flip (PGM seq, pad 17) o step flip (pad 18); fila 2 = el destino del step flip (**desde RC6**) |
| 61 | Patterns / Mixer: **Shift + Duplicate** | Mutate de patrones: cada pista elegida toca una lista de patrones de su cadena en otro orden; mantenido en Patterns = sus ajustes; Clear + Duplicate lo termina (**desde RC6**) |
| 62 | Setup: **Preset** | Retener knob: un knob girándose sigue con su vista, pista, página y Shift hasta 1 s quieto; su luz se queda como estaba (**desde RC6**) |
| 63 | Una vista de pista: **Clear + Duplicate** | Deshace el último cambio destructivo del patrón de la pista; otra vez = el patrón de la tarjeta (**desde RC6**) |
| 64 | **Clear + Patterns / Mixer / FX / Projects**, dos veces | Recarga de la tarjeta los patrones / el Mixer / los efectos / el proyecto; la primera vez pregunta (el botón parpadea) (**desde RC6**) |
| 65 | Una vista de pista: **Clear + Note**, dos veces | Vacía el patrón que editas (notas, automatización, ajustes); Clear + Duplicate lo devuelve (**desde RC6**) |
| 66 | **Shift + Play**, y **Play otra vez** con Shift | A la fusa; otra vez, a la semicorchea desde el patrón de antes (**desde RC6**) |
| 67 | Advanced Setup: **pad 24** | Lo que entra por USB sale también por MIDI Out / Thru (**desde RC6**) |
| 68 | Vista Preset de drums | Colores de los samples desde una etiqueta en su nombre (`~K` bombo…); también en los pasos con flip (**desde RC6**) |
| 69 | Vista Preset de drums: **Octave ▼ / ▲** | 4 páginas de 32: hasta 128 samples por pack (**solo Beta 7.60**) |
""", [fig("Mapa de atajos: los números remiten a la tabla.", pads={7: ("yellow", "Sample"), 8: ("white", "Apagar"), 27: ("magenta", "Motor"), 31: ("teal", "Gesto"), 32: ("red", "Grabar")},
          knobs={k_: "Clear+" for k_ in range(1, 9)},
          buttons={"Mixer": "white", "Synth 1": "white", "Preset": "white", "Clear": "red", "Oct ▲": "peach", "Oct ▼": "cream", "Duplicate": "white", "1-16 / 17-32": "green",
                   "FX": "white", "MIDI 1": "orange", "Drum 1": "white", "Save": "white", "Projects": "white", "Scales": "yellow", "Note": "yellow", "Shift": "grey"},
          badges={"Mixer": 1, "Synth 1": 2, "Preset": 3, "Clear": 4, "Oct ▲": 5, "Duplicate": 6, "FX": 7, "MIDI 1": 8, "pad8": 9, "pad7": 10, "Drum 1": 11, "Projects": 12, "Save": 13, "Scales": 14, "Shift": 15},
          view="Atajos")])

sec("master-fx-acceso", "A", "Master FX en el botón Mixer",
    ["Desde el Mixer, **Mixer otra vez** abre Master FX; cualquier otro botón de vista sale."],
    """
Master FX es una vista de actuación con efectos sobre la salida master, un song pointer y una fila de efectos asignables (secciones C4, C5, C6, C7 y D1).

1. Pulsa **Mixer**.
2. Pulsa **Mixer** otra vez: se abre Master FX.
3. Cualquier otro botón de vista vuelve a la vista normal.
""", [fig("Master FX: pads 1-6 efectos, 7 sample, 8 apagar todo, 9-24 song pointer, fila inferior asignable, 31 gesto mecánico, 32 grabar.",
          pads={1: ("orange", "Gater"), 2: ("green", "AF LP"), 3: ("blue", "AF HP"), 4: ("pink", "Digitise"), 5: ("magenta", "Phaser"), 6: ("peach", "Glitch"),
                7: ("yellow", "Sample"), 8: ("white", "Apagar"), **{n: ("grey", "paso\n" + str(n - 8), True) for n in range(9, 25)}, 25: ("white", "FX off", True),
                **{n: ("cream", "hueco", True) for n in range(26, 31)}, 31: ("teal", "Gesto"), 32: ("red", "Grabar")},
          knobs={1: "P1", 2: "P2", 3: "P3", 4: "P4"}, buttons={"Mixer": "white"}, view="Master FX")])

sec("vista-fx", "A", "Teclas de la vista FX",
    ["**Octave ▲ / ▼** = envíos de delay / reverb; **Shift + knob** = parámetros de reverb y delay.",
     "**Duplicate** = reset (envíos a 0, filtro master al centro, Master FX apagado); **Shift + Octave ▲ / ▼** = resonancia del filtro master ±16 (desde RC4; antes, **1-16 / 17-32**); **Shift + pad 25** = filtro master apagado / encendido (desde RC4)."],
    """
| Control | Función |
|---|---|
| **Octave ▲** | Los knobs controlan los **envíos de delay** (color del pad 1) |
| **Octave ▼** | Los knobs controlan los **envíos de reverb** (color del pad 17) |
| **Shift + knob** | **Parámetros del efecto**. Reverb: tipo, decay, damping. Delay: time, sync, feedback, width, ratio, slew. Se guardan con el proyecto |
| **Duplicate** | Reset: envíos a 0, filtro master al centro (sin tocar la resonancia), Master FX apagado |
| **Shift + Octave ▲ / ▼** | **Desde RC4.** Resonancia del filtro master +16 / −16; se para en 127 / 0 (con Shift, Octave en amarillo). **Desde RC6:** el brillo de los Octave enseña el valor, como las octavas del original |
| **Shift + pad 25** | **Desde RC4.** Filtro master apagado (suena al centro aunque se mueva el knob) / encendido (en la posición actual del knob). Apagado: LED del knob del filtro en rojo; con Shift, pad 25 amarillo / rojo |
| **1-16 / 17-32** | Desde RC4 hace lo de siempre (antes subía la resonancia del filtro master, con el LED verde) |

- La fila inferior (pads 25-32) es la misma que la de Master FX: huecos asignables, el gesto mecánico (31) y grabar (32).
- Si en Setup el retorno de reverb / delay va a la tira 3 / 4, los envíos de esas tiras tienen tope a la mitad y van a media velocidad.
""", [fig("Vista FX: Octave elige delay / reverb; la fila inferior es la de Master FX.", pads={**{n: ("peach", "", True) for n in range(1, 17)}, **{n: ("cream", "", True) for n in range(17, 25)},
                                                                                                     31: ("teal", "Gesto"), 32: ("red", "Grabar")},
          knobs={k: "envío" for k in range(1, 9)}, buttons={"FX": "white", "Oct ▲": "peach", "Oct ▼": "cream", "Duplicate": "white", "1-16 / 17-32": "green"}, view="FX")])

sec("clear-knob", "A", "Clear + knob = valor por defecto",
    ["Mantén **Clear** y gira un knob a la derecha: vuelve a su valor por defecto. El LED se pone **lavanda** (el azul del original). En drums, a la izquierda borra la automatización de los knobs de stock (LED rojo), como en el original. También en el motor de las pistas MIDI y en **Master FX**."],
    """
| Dónde | Clear + knob a la derecha | Clear + knob a la izquierda |
|---|---|---|
| Drums (knobs de stock y nuevos) | Valor por defecto; LED **lavanda** (el azul del original) | Knobs de stock: borra su automatización; LED **rojo** (como el original) |
| Motor de las pistas MIDI y oscilador | Valor por defecto; LED **lavanda** | **Desde RC2:** borra la automatización del knob (los carriles con y sin Shift); LED **rojo** |
| **Master FX** (desde RC0.3) | El knob del efecto elegido vuelve a su valor por defecto | Nada (Master FX no tiene automatización) |

- En drums y en el motor MIDI restablece **las dos capas** del knob: la normal y la de Shift.
- **Master FX:** mientras Clear está pulsado, los knobs del efecto elegido que están en su valor por defecto se ven **lavanda** (sin rojo: no hay automatización; en RC0.9, azul / rojo). Vale para los efectos de los pads 1-6, el Glitch (velocidad normal, sin repetición, sin retraso ni caos) y el sample (sin transposición, one-shot, inicio 0, final al máximo).
- RC0.3: el azul de los drums es el del original (antes salía un rojo anaranjado tenue).
""")

sec("pad8", "A", "Apagar efectos fijados (pad 8 de Master FX)",
    ["**Pad 8** apaga todo lo fijado con Shift (efectos y song pointer) y hace bypass de los FX; tocar un efecto fijado lo suelta."],
    """
- **Shift + pad de efecto** deja el efecto fijado. Tocarlo otra vez (sin Shift) lo suelta.
- **Pad 8** (blanco) suelta todos los efectos fijados, también los de la fila inferior, apaga el song pointer y para el sample.
""")

sec("fuente-sinte", "A", "Vista de la fuente del sinte",
    ["Con Synth 1 / 2 en pantalla, **pulsa su botón otra vez**: pads 25-29 eligen la fuente (ruido, entradas, invertidas), pad 30 = step-drummer."],
    """
1. Con la vista de Synth 1 o Synth 2 en pantalla, pulsa su botón otra vez.
2. Elige la fuente:

| Pad | Fuente |
|---|---|
| 25 | Ruido (lo normal) |
| 26 | Entrada 1 |
| 27 | Entrada 2 |
| 28 | Entrada 1 con la fase invertida |
| 29 | Entrada 2 con la fase invertida |
| 30 | Step-drummer del sinte (C2) |

3. Cualquier botón cierra la vista.

- El parche debe tener nivel de ruido (CC 56) para que la fuente se oiga.
- Si en Setup el retorno de reverb / delay va a la tira 3 / 4, esa es la señal que recibe el sinte.
- **Desde RC6:** sin fuente externa en Synth 1 / 2: los pads 25-29 están apagados y no hacen nada (el ruido del patch suena como siempre); el pad 30 (step-drummer) y el pad 32 (destinos de los macros) siguen.
- La fuente se guarda con el proyecto.
""", [fig("Vista de la fuente del sinte (Synth 1 / 2 pulsado dos veces).", pads={25: ("magenta", "Ruido"), 26: ("magenta", "In 1", True), 27: ("magenta", "In 2", True), 28: ("magenta", "In 1\ninv", True),
                                                                                  29: ("magenta", "In 2\ninv", True), 30: ("purple", "Step\ndrum", True)}, buttons={"Synth 1": "white"}, view="Fuente del sinte")])

sec("cromatica", "A", "Vista cromática y de escala de los drums",
    ["**Shift + Preset** con un drum: los pads tocan el sample en la escala; K1 = sesgo de tono, Shift + K1 = cents; vista Note: pads 25-28 = drums 4-1."],
    """
- **Shift + Preset** con un drum seleccionado: los pads tocan el sample transpuesto según la escala y la tónica de la vista Scales (tres filas).
- **K1** = sesgo de tono en semitonos; **Shift + K1** = afinación fina en cents.
- Grabando, cada tono se graba solo en su paso.
- Vista **Note** de los drums: los pads 25-28 repiten los cuadros de los drums 4 … 1.
- **Desde RC2:** en la vista Preset de un drum, **Preset otra vez** enciende / apaga la vista cromática (como Shift + Preset).
""")

sec("pack", "A", "Gestión del pack desde el aparato",
    ["**Save** también guarda en la tarjeta los samples sustituidos por capturas.",
     "**Duplicate + pad A + pad B** (Preset de drums) intercambia dos samples; entre packs **copia** samples y patches de sinte; **Clear**, el pack, **Clear** (vista de packs) borra un pack."],
    """
No está en las versiones más seguras (RC0.3S, RC0.2S, RC0.1S, RC0S). Novedades: RC0.1, Duplicate se ilumina y funciona en las vistas Preset de drums y de sinte, copiar samples y patches entre packs y borrar packs con pulsaciones; RC0.2, el LED de Clear durante el borrado; RC0.3, las copias van al sitio del sample sustituido cuando caben, la memoria de importación nunca pisa un sample que suena y el borrado se ve mejor (Clear blanco fijo, los packs vuelven a su color); RC0.4, copias a huecos vacíos y Clear blanco fijo desde que se abre la vista de packs.

### Guardar las capturas en el pack
Al guardar el proyecto, cada sample de drum sustituido por una captura (A9) se escribe en el pack como `PCM/NN_PCM.wav`, si cabe en la memoria de samples.

### Intercambiar dos samples
Vista Preset de drums: mantén **Duplicate** (se ilumina en esta vista), toca el pad **A** (parpadea en azul) y luego el pad **B**. Los dos ficheros y la tabla de samples se intercambian: suena al instante.

### Copiar samples entre packs
1. En el pack del sample: vista Preset de drums, **Duplicate + pad A**. Queda copiado (parpadea en azul con Duplicate mantenido), aunque sueltes Duplicate.
2. Carga el otro pack. Con Duplicate mantenido, el pad con el número de A parpadea en amarillo.
3. **Duplicate + pad B**: el sample A se copia sobre B en este pack y suena al instante. **El pack de A no cambia.**
4. Duplicate + A otra vez (en su pack) cancela.
5. Dentro del mismo pack, Duplicate + A + B sigue **intercambiando** los dos samples.
6. **Dónde va la copia** (desde RC0.3): si el sample cabe en el sitio de B, va ahí y no gasta memoria. Si no, va a la memoria libre de importación (≈ 44 s), que vuelve a empezar cuando ningún sample la usa (por ejemplo, al cargar otra vez el pack). Si no queda sitio, no cambia nada: la copia nunca pisa un sample que suena.
7. **B vacío** (desde RC0.4): se puede copiar a un pad sin sample; su fichero se crea en el pack.

### Copiar patches de sinte entre packs
1. Vista Preset de Synth 1 o 2, en el pack del patch: **Duplicate + pad A** (Duplicate se ilumina en esta vista). Queda copiado (azul con Duplicate mantenido).
2. Carga el otro pack: con Duplicate mantenido, el pad de A (en su página) parpadea en amarillo.
3. **Duplicate + pad B**: el patch A se copia sobre B en este pack y B vuelve a elegirse, así que suena al instante. El pack de A no cambia. En el mismo pack los dos patches se **intercambian**; Duplicate + A otra vez cancela.
4. Los 128 patches del pack son comunes a los dos sintes. No funciona en la vista de la fuente ni en la del step-drummer (desde RC0.3, tampoco con Duplicate pulsado antes de abrirlas).
5. **Hueco vacío** (desde RC0.4): B puede ser un pad apagado. Si está más allá del último patch de su banco, los huecos vacíos de en medio siguen vacíos, como al guardar un patch en el original.

### Borrar un pack
1. Vista de packs (**Shift + Projects**): toca **Clear** (sin Shift). Durante ~5 s parpadean los packs que se pueden borrar (nunca el cargado).
2. Toca el pack: solo ese parpadea; no se carga.
3. Toca **Clear** otra vez antes de 5 s: el pack se borra. El hueco se puede reutilizar tras reiniciar.
4. Así desde RC0.1; en RC0 (Clear mantenido + pack) no funcionaba en el aparato. Clear se ve **blanco fijo** desde que se abre la vista de packs (desde RC0.4; antes tenue) y mientras el borrado espera confirmación; al terminar o cancelar, los packs vuelven a su color (desde RC0.3; en RC0.2 Clear parpadeaba y los packs podían quedarse apagados; en RC0.1 Clear no se encendía).
""", [fig("Vista Preset de drums: Duplicate + A + B intercambia los samples.", pads={3: ("blue", "A"), 12: ("yellow", "B")}, buttons={"Duplicate": "white", "Preset": "white"}, view="Preset de drums"),
      fig("Vista Preset de Synth 1: Duplicate + A copia el patch (azul); en otro pack, el de A parpadea en amarillo y Duplicate + B lo copia ahí.",
          pads={5: ("yellow", "A"), 14: ("magenta", "B", True)}, buttons={"Duplicate": "white", "Preset": "white", "Synth 1": "magenta"}, view="Preset de sinte")])

sec("sustituir", "A", "Sustituir un drum por la captura",
    ["Vista Preset de drums: **Clear + pad dos veces** = ese sample pasa a ser la captura (hasta guardar o recargar)."],
    """
- **Clear + pad**: pregunta (el pad parpadea). **Clear + el mismo pad** otra vez: confirmado; el sample suena con la captura de Master FX (C5).
- Cualquier pad sin Clear cancela la pregunta; Clear + otro pad la mueve a ese pad.
- Es volátil hasta que guardes el proyecto: entonces se escribe en el pack (A8). En las versiones más seguras dura hasta que se vuelve a cargar el pack.
- Hasta RC0.2 era **Shift + pad**; desde RC0.3 Shift + pad vuelve a ser la selección silenciosa del original (elegir un sample sin que suene).
""")

sec("editor-cc", "A", "Editor de CC de los macros MIDI",
    ["Vista Preset de MIDI 1 / 2, **pad 25**: mueve un knob y cambia su CC / NRPN desde el aparato; pad 26 = guardar."],
    """
1. Vista Preset de MIDI 1 / 2, **pad 25** (se enciende).
2. **Mueve un knob**: queda elegido y su número de CC se dibuja con los 32 pads.
3. **Octave ▼ / ▲**: siguiente / anterior campo.
4. **Gira el knob** para cambiar el valor.
5. **Guardar:** el pad **26** (Save), o avanza con Octave ▼ hasta el paso de guardar (el pad 26 y el botón Save parpadean) y pulsa Octave ▼ otra vez.
6. **Descartar:** cualquier botón de vista, el pad 25 o un pad de plantilla.

| El número del primer campo | Tipo | Campos |
|---|---|---|
| Cualquier otro | CC | número, inicio, fin |
| 99, 98 o 6 | NRPN de 7 bits | número, MSB, LSB, inicio, fin |
| 38 | NRPN de 14 bits | número, MSB, LSB, inicio (MSB, LSB), fin (MSB, LSB) |
""")

sec("mixer-shift", "A", "Mixer: Shift + knob = nivel a 100 / 0",
    ["Vista Mixer: **Shift + girar un knob a la derecha** pone el nivel de esa pista a **100**; **a la izquierda**, a **0**."],
    """
- En la página de niveles del Mixer (la normal, Octave ▲). En la de panorama (Octave ▼), Shift + knob mueve el panorama como siempre (**desde RC2**: enciende / apaga el modo cue, ver la guía por vistas).
- El salto es como un giro del knob: sale por MIDI y, grabando, queda en la automatización.
- En el original, Shift + knob hacía lo mismo que el knob solo: no se pierde ninguna función. Clear + knob (borrar la automatización) y Master FX (Mixer dos veces) no cambian.
- Desde RC0.3 (también en RC0.3S).
""", [fig("Mixer: Shift + knob a la derecha = nivel 100, a la izquierda = 0.", knobs={k: "100 / 0" for k in range(1, 9)}, buttons={"Mixer": "white", "Shift": "grey"},
          view="Mixer")])

sec("mixer-cue", "A", "Modo cue, mutes al compás y cuantizar (desde RC2)",
    ["**Desde RC2.** Mixer, página de panorama: **Shift + knob** = modo cue (la salida derecha escucha las pistas que elijas). **Shift + pads 1-8** del Mixer = silenciar / activar al compás siguiente. **Shift + Play** = cuantizar el patrón de la pista elegida."],
    """
- **Modo cue:** en la página de panorama (Octave ▼), Shift + knob a la derecha lo enciende y a la izquierda lo apaga (Octave ▼ rosa). Con el modo, los knobs de panorama son el envío de cada pista al cue: la salida izquierda lleva la mezcla en mono y la derecha solo las pistas en cue. Se guarda en el aparato; los paneos vuelven al apagarlo.
- **Solo y solo flip (desde RC6):** pad 16 del Mixer mantenido + pads 1-8 = solo de esas pistas (pad 16 blanco); un toque al pad 16 vuelve a los mutes de antes. Sin solo, un toque al pad 16 = flip (naranja): mientras mantienes pistas suenan solo ellas y al soltarlas el Mixer vuelve a como estaba.
- **Mutes al compás:** Shift + pad de pista (fila 1 del Mixer) = esa pista se silencia o se activa al empezar el compás siguiente; el pad parpadea mientras espera, otra vez lo cancela; parado, al momento.
- **Cuantizar:** Shift + Play mueve las notas y golpes grabados fuera de la rejilla al paso más cercano (micropasos 1-2 → su paso, 3-5 → el siguiente), en el patrón que suena de la pista elegida. Sustituye al Shift + Play del original.
- Detalle en la guía por vistas (Mixer y botones de todas las vistas).
""")

sec("lfo-sync", "A", "LFO a tempo (desde RC4)",
    ["**Desde RC4.** Los knobs de velocidad de LFO son bipolares: derecha = LFO libre, izquierda = a tempo con el ciclo en el primer tiempo del compás."],
    """
- **Dónde:** K7 de la página VCA-VCF del motor de MIDI 1 / 2, Shift + K4 de la matriz de modulación (en cada forma, la mitad izquierda de su tramo), Shift + K7 de los drums, K1 del Auto-Filter y del Phaser (Master FX).
- **Al centro** el LED tenue; más brillante hacia los dos lados.
- **A la izquierda**, del centro hacia fuera: 1/16T, 1/16, 1/8T, 1/8, 1/4T, 1/4, 1/2T, 1/2, 1 compás T, 1 compás, 2T, 2, 4T, 4, 8T y 8 compases (4 clics cada una). El ciclo se recoloca en cada tick del secuenciador para empezar en el primer tiempo del compás; parado, sigue al tempo.
- **A la derecha**, el LFO libre de siempre (más rápido cuanto más a la derecha).
- Lo guardado antes con otra velocidad puede sonar distinto.
""")

sec("teclado-partido", "A", "Teclado partido Synth 1 + Synth 2",
    ["**Desde RC2.** Mantén **Synth 1** y pulsa **Synth 2** (o al revés): las dos filas de arriba tocan el sinte que mantuviste primero y las dos de abajo el otro; **desde RC2.02**, cualquier par de Synth 1, Synth 2, MIDI 1 y MIDI 2."],
    """
- Cada mitad es el teclado de su sinte: su escala, su octava y su velocity (las mismas teclas que la mitad de abajo de su vista Note), con sus colores.
- Los knobs y Octave son los del primer sinte que pulsaste.
- **Salir:** cualquier botón de pista o de vista (Note, Preset, Mixer, FX, un Synth solo…). Las notas pulsadas se sueltan. Play, Record, Octave y Shift no la cierran.
- Synth 1 o Synth 2 solos siguen como siempre (dos veces = la vista de la fuente, A6).
- **Desde RC2.02: cualquier par de pistas de notas** (Synth 1, Synth 2, MIDI 1, MIDI 2): mantén un botón y pulsa otro; las filas de arriba tocan la que mantuviste primero (en RC2, arriba siempre Synth 1). Los botones de drum no lo abren.
- **Desde RC4 — los knobs de otra pista:** con el teclado partido abierto, **mantén un botón de pista** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4): mientras lo mantienes, los 8 knobs (y sus luces) son los de esa pista; al soltarlo vuelven a la primera. Un toque corto (sin girar un knob) lo cierra como siempre.
""", [fig("Teclado partido: filas 1-2 = Synth 1, filas 3-4 = Synth 2.", pads={**{n: ("magenta", "", n not in (1, 8, 9, 16)) for n in range(1, 17)}, **{n: ("pine", "", n not in (17, 24, 25, 32)) for n in range(17, 33)}},
          buttons={"Synth 1": "white", "Synth 2": "white"}, view="Synth 1 + Synth 2")])

sec("colores-patch", "A", "Colores de los patches de sinte",
    ["**De RC2 a RC4.08** cada patch de la vista Preset de Synth 1 / 2 se veía según su modo de voz. **Desde RC4.10** los colores son los del original: esas lecturas de la tarjeta a veces cargaban el patch inicial. **Desde RC6:** cada patch en el color de su **categoría de Components**."],
    """
- **Desde RC4.10:** los patches en el color de la pista y el elegido en blanco, como en el original.
- **Desde RC6:** el color de la categoría del patch (Arp verde azulado, Bass azul acero, Bell azul claro, Classic ámbar, Drum naranja, Keyboard lima claro, Lead amarillo, Movement violeta, Pad azul, Poly verde, SFX rojo, String melocotón, User arena, Voc lavanda); None = el color de la pista; **hueco vacío = blanco tenue**; el elegido en blanco. La tarjeta se lee al entrar en la vista, al cambiar de página o de pack y tras guardar o copiar, nunca al tocar un patch. Al guardar (Clear + pad), **K1** elige la categoría.
- De RC2 a RC4.08: mono = azul oscuro; mono con glide (Mono AG) = lavanda; poly = el color de la pista.
- En Advanced Setup los pads 22 / 23 ya no se encienden (allí nunca hacían nada).
""", [fig("Vista Preset de Synth 1 de RC2 a RC4.08: mono azul oscuro, glide lavanda, poly el color de la pista.", pads={**{n: ("magenta", "", True) for n in range(1, 33)}, 2: ("blue", "mono", True), 5: ("blue", "mono", True),
                                                                                                          3: ("purple", "glide"), 6: ("purple", "glide"), 1: ("white", "")},
          buttons={"Synth 1": "white", "Preset": "white"}, view="Preset de Synth 1"),
      cat_fig()])

sec("morph", "C", "Morph de patches (desde RC6)",
    ["**Desde RC6.** En la vista Preset de Synth 1 / 2 o de MIDI 1 / 2 (sinte propio, con su FM de 8 operadores): **mantén de dos a cuatro patches** 0,4 s y un knob pasa de uno a otro, con LFO, envolvente y un morph lento."],
    """
- **K1** = la posición en la cadena (hasta 4 patches, en el orden de los pads; en color: rojo, amarillo, verde, azul); **K2** LFO cuadrado; **K3** velocidad de los LFO; **K4** LFO de pasos al azar; **K5 / K6** morph lento: destino (en color) y duración (al momento … 32 compases); **K7 / K8** envolvente (cantidad / tiempo; K8 suaviza también los LFO).
- **Morph lento:** K5 quieto medio segundo = el sonido va de K1 a K5 en el tiempo de K6; al llegar, K1 = K5.
- **Pads 1 / 8** = la envolvente (al momento, sostenida mientras se mantienen; K8 = la caída); **pad 32** = salir; **Clear + knob** = 0; **Clear + el botón de la pista** = todos a 0.
- **Preset** = los patches con los de la cadena en blanco: un toque carga uno y sale; mantener 0,4 s = cadena nueva.
- Synth 1 / 2: la vista del morph es su vista alternativa (Synth o Preset dos veces). MIDI 1 / 2: Preset cambia entre el morph y los huecos. El botón de la pista vuelve a la vista del morph.
- Un morph a la vez: mantener patches 0,4 s en otra pista abre su morph y para el anterior.
- Los parámetros continuos se mezclan; los de tipo toman el del patch más cercano. No se guarda nada.
""")

sec("patches-midi", "A", "Patches del sinte propio (MIDI 1 / 2)",
    ["**Desde RC2.** En la vista Preset de MIDI 1 / 2 las filas 2 y 3 son 16 huecos de patch del motor de la pista: tocar = cargar (suena la tónica), **Clear + pad** dos veces = guardar, **Duplicate + A + B** = intercambiar; **Octave ▼ / ▲** = las páginas (**desde RC4**: 8 páginas, 128 huecos por pack; antes, 4 páginas, 64 huecos)."],
    """
- Un patch guarda el motor de la pista entero: el motor elegido (línea, oscilador, VA-drum, granular, secuenciador de efectos), dos osciladores, el orden de la cadena, todos los valores de todas las páginas y el ajuste del step-drummer (activado y destino). Los pasos del step-drummer y del secuenciador de efectos son del patrón: van con el proyecto.
- Los 64 huecos (**desde RC4**: 128, 8 páginas) son del pack y los comparten MIDI 1 y MIDI 2: un patch guardado desde una pista se puede cargar en la otra.
- **Cargar:** toca un hueco. Mientras mantienes el pad suena la tónica de la escala en esa pista con el patch recién cargado.
- **Guardar:** **Clear + pad** = el hueco parpadea en blanco (pregunta); **Clear + el mismo pad otra vez** antes de ~5 s = guardado, sustituyendo lo que hubiera. Clear + otro pad mueve la pregunta.
- **Intercambiar:** mantén **Duplicate**, toca el hueco A (parpadea) y después el B: cambian de sitio. Sobre un hueco vacío, el patch se mueve. No hay gesto para vaciar un hueco: se sobrescribe o se mueve.
- **Valores iniciales:** **Clear + el botón de la pista** (MIDI 1 o MIDI 2, con una vista de esa pista en pantalla y el editor de CC cerrado) devuelve todos los valores del motor a los iniciales; el motor elegido se queda.
- Colores: melocotón tenue = hueco con patch; melocotón brillante = el último cargado o guardado; **violeta = vacío** (tocarlo no hace nada).
- **En el PC:** `tools/patchtool.py` (en el PC, con la tarjeta en un lector) trata cada patch como un fichero `.ctm`: `list` enseña los 64 huecos con su índice, nombre y motor; `copy` sube un fichero a un hueco, lo baja o lo copia entre huecos y packs; `show` lee el motor y todos los parámetros y `set` los cambia (`set bajo.ctm filt=90 engine=granular`); `new` crea un patch con los valores iniciales; `name` le da nombre y `clear` vacía un hueco. El aparato no tiene pantalla: el nombre es para la herramienta; Duplicate + A + B lo mueve con el patch, guardar encima lo borra.
- **Patches de ejemplo:** [81 ficheros `.ctm`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches) (la lista con sus destinos, en `LEEME.md`): 33 sonidos clásicos (bajos ladder, acid, Reese, sub, wobble; solos sync, supersaw, hoover; pads de cuerdas, PWM, barrido; metales, plucks, órgano, campana; bombo, caja, charles y efectos del VA-drum) y los 48 instrumentos del FM de 8 operadores; cada uno con los destinos de la página 4 y de Shift + pad 4 elegidos para su sonido. Se suben con la app de la tarjeta (**Parches custom → Subir .ctm**). Los del FM y el sub / ruido de un oscilador necesitan la beta; lo que una versión no conoce se ignora.
- En BETA2 / BETA3 los gestos eran otros: Duplicate + pad guardaba, Clear + pad vaciaba y los vacíos estaban apagados.
- **Octave ▼** = página siguiente, **Octave ▲** = la anterior (encendidos cuando hay página en ese sentido). Al volver de Master FX o de la vista Preset de un sinte se empieza en la página 1.
- Dónde se guardan: en el hueco libre que hay detrás de cada uno de los 64 primeros patches de sinte del pack (`Patches/`). Si ese patch de sinte no existe todavía, se crea con el Initial Patch (y los anteriores del banco que falten).
- No están a la vista con el editor de CC o el step-drummer abiertos (usan esos pads y Octave).
- En la versión más segura (RC2S) no escribe en la SD: el LED de Save se pone rojo.
""", [fig("Vista Preset de MIDI 1: filas 2-3 = patches del sinte propio.", pads={**{n: ("peach", "", True) for n in (9, 10, 11, 14, 17)}, 12: ("peach", "último"),
                                                                              27: ("magenta", "Motor")},
          buttons={"MIDI 1": "white", "Preset": "white", "Duplicate": "white", "Clear": "white", "Oct ▼": "white", "Oct ▲": "white"}, view="Preset de MIDI 1")])

sec("guardar-patch", "A", "Guardar el patch del sinte en el pack",
    ["**Desde RC2.** En la vista Preset de Synth 1 / 2: **Clear + pad** pregunta (parpadea en blanco) y **Clear + el mismo pad otra vez** guarda en ese hueco el patch tal como suena."],
    """
- El aparato original no puede guardar patches (solo Components). Se guarda el patch en uso con todos sus cambios: los knobs, lo recibido por MIDI y los destinos de macro (A16).
- **Clear + pad** = pregunta, no escribe nada. **Clear + el mismo pad** antes de ~5 s = guardado: sustituye el patch que hubiera y el hueco queda elegido. Clear + otro pad mueve la pregunta; un toque sin Clear o el tiempo la anulan.
- Vale cualquiera de las 4 páginas (128 huecos). Un hueco más allá del final del banco también: los huecos intermedios quedan vacíos.
- El patch guardado conserva el nombre del que estaba cargado. Los patches de sinte se gestionan con Components; `tools/patchtool.py slist / sname` los lista y les cambia el nombre en la tarjeta.
- El patch del sinte propio que comparta ese hueco (A14) no se toca.
- Duplicate + A + B sigue copiando / intercambiando patches (A8).
- **Desde RC6:** mientras pregunta, **K1** elige la categoría que se guarda (los demás knobs apagados); el hueco parpadea en su color.
- En la versión más segura (RC2S) no escribe en la SD: el LED de Save se pone rojo.
""", [fig("Vista Preset de Synth 1: Clear + pad pregunta (parpadea), Clear + el mismo pad guarda.", pads={**{n: ("magenta", "", True) for n in range(1, 33)}, 6: ("white", "¿guardar?")},
          buttons={"Synth 1": "white", "Preset": "white", "Clear": "white"}, view="Preset de Synth 1")])

sec("destinos-macro", "A", "Destinos de los macro knobs",
    ["**Desde RC2.** En la vista de la fuente del sinte (A6) el **pad 32** abre el editor: un knob elige su macro, **Octave ▼ / ▲** pasa de campo y los pads dibujan el número."],
    """
Cada uno de los 8 macro knobs de un patch tiene 4 ranuras, y cada ranura un destino, un tramo del recorrido del knob (inicio y fin) y una profundidad. En el original solo se editan con Components.

1. Vista de la fuente: con Synth 1 / 2 en pantalla, pulsa su botón otra vez. **Pad 32** (verde azulado) = editor encendido; los knobs ya no mueven los macros.
2. **Gira un knob** = eliges su macro (su LED en blanco). El primer giro no cambia nada.
3. El knob cambia el campo actual; **Octave ▼** = campo siguiente, **Octave ▲** = el anterior:

| Campo | Valor | Color del número |
|---|---|---|
| Ranura | 1-4 | amarillo |
| Inicio | 0-127 | verde |
| Fin | 0-127 | ámbar |
| Destino | su número de CC o de NRPN | blanco = CC; azul claro, magenta, violeta = NRPN de los bancos 0, 1, 2 |
| Profundidad | 0-63 | verde azulado = positiva, rojo = negativa |

4. **Cualquier pad** suelta el macro (vuelven los pads de la fuente); el pad 32 apaga el editor; cualquier botón de vista lo cierra.

- **Destino:** el knob recorre primero los 31 parámetros que tienen CC, por número de CC (5, 20, 21 … 91, 93), y después los 39 que solo tienen NRPN (envolventes 2 y 3, LFO, chorus, profundidades de la matriz de modulación). Los números son los de la *Programmer’s Reference Guide* de Novation: p. ej. 74 = corte del filtro, 71 = resonancia.
- Los cambios se oyen al momento y van en el patch del proyecto. Para dejarlos en el pack, guarda el patch (A15).
""", [fig("Vista de la fuente con el editor de macros: pad 32 encendido, el knob elegido en blanco.", pads={25: ("white", "Ruido"), 32: ("teal", "Macros")},
          knobs={4: "macro 4"}, buttons={"Synth 1": "white", "Oct ▼": "white", "Oct ▲": "white"}, view="Fuente del sinte")])

sec("copiar-proyectos", "A", "Copiar proyectos a otro hueco o a otro pack",
    ["**Desde RC2.** En la vista Projects: **Duplicate + pad A** elige el proyecto (parpadea en amarillo) y **Duplicate + pad B** lo copia a ese hueco, del mismo pack o de otro."],
    """
- **Duplicate + pad A** (un hueco con proyecto) = la fuente. Duplicate + A otra vez la olvida.
- **Duplicate + pad B** = copia. Si B está vacío se escribe al momento y queda en amarillo; si tiene un proyecto parpadea en blanco y hay que repetir **Duplicate + B** antes de ~5 s para sustituirlo. El hueco del proyecto cargado nunca se escribe.
- **A otro pack:** elige la fuente, carga el otro pack, entra en Projects y Duplicate + pad B. La fuente sirve para varias copias; se pierde al apagar o al abrir Master FX.
- Se copia el proyecto guardado en la tarjeta (guarda antes si has hecho cambios). Mientras copia (unos instantes) el aparato no responde.
- Un proyecto guarda números de patch y de sample, no los sonidos: en otro pack sonará con los patches y samples de ese pack.
- En la versión más segura (RC2S) no escribe en la SD: el LED de Save se pone rojo.
""", [fig("Vista Projects: Duplicate + A = fuente (amarillo, parpadea), Duplicate + B = copia.", pads={1: ("blue", ""), 2: ("blue", ""), 5: ("yellow", "A"), 7: ("yellow", "B"), 4: ("white", "cargado")},
          buttons={"Projects": "white", "Duplicate": "white"}, view="Projects")])

# ===== B. Controles expuestos
sec("patches-entre-packs", "A", "Patches del sinte propio a otro pack",
    ["**Desde RC2.** En la vista Preset de MIDI 1 / 2: **Duplicate + hueco A**, carga otro pack y **Duplicate + hueco B** copia el patch (motor, parámetros y nombre)."],
    """
- **Duplicate + hueco A** con el pack de origen cargado: el patch queda recordado.
- Carga el otro pack y vuelve a la vista Preset de MIDI 1 / 2: **Duplicate se enciende en amarillo** (hay un patch esperando).
- **Duplicate + hueco B** lo escribe ahí. Sirve para varios huecos.
- Dentro del mismo pack, Duplicate + A + B sigue intercambiando los dos patches.
- No copia si A está vacío o si el pack de destino no tiene ese banco de patches.
- En la versión más segura (RC2S) no escribe en la SD: el LED de Save se pone rojo.
""")

sec("luces-disparo", "A", "Shift = destello de cada nota (desde RC6)",
    ["Con Shift mantenido, el botón de cada pista destella en blanco con cada nota que toca."],
    """
- **Desde RC6.** Con **Shift** mantenido, en cualquier vista, los ocho **botones de pista** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) destellan en **blanco** durante 100 ms con cada nota que toca su pista, venga del secuenciador, de los pads, del arpegiador o de MIDI (con Shift el original los deja apagados).
- Una nota ligada a la siguiente es una sola nota: un destello.
""")

sec("proyecto-init", "A", "Shift + Preset = el sonido del proyecto (desde RC6)",
    ["Shift + Preset devuelve el sonido de la pista al guardado en el proyecto."],
    """
- **Desde RC6.** En las vistas de Synth 1 / 2, **Shift + Preset** = el patch entero del sinte vuelve a como está guardado en el proyecto (o como se cargó: lo que se ha girado después se pierde).
- En las de MIDI 1 / 2 con el sinte propio encendido: el sinte propio vuelve al guardado con el proyecto; un proyecto sin él, a sus valores por defecto (como Clear + MIDI 1 / 2).
- Con Shift, Preset se ilumina en amarillo donde funciona (con el original, Shift + Preset no hacía nada).
""")

sec("knobs-drums", "B", "Knobs de los drums según el panel",
    ["Cada knob hace lo que dice su etiqueta, con una segunda capa en Shift: ring mod, envolventes, filtros (DJ, BP, notch, comb (ya no desde RC6), tilt), LFO, start point, bitcrush y distorsión."],
    """
| Knob | Solo | Con Shift |
|---|---|---|
| K1 Oscillator | Pitch (semitonos exactos; **desde RC2**: el de stock, continuo, con la vista cromática encima) | Cantidad de la envolvente de tono |
| K2 Osc mod | Frecuencia del ring mod | Cantidad del ring mod |
| K3 Amp envelope | Izquierda: decay; pasado el máximo, **ataque** (centro neutro) | Izquierda: **inicio** del sample; derecha: **corte** (centro = entero) |
| K4 Filter envelope | Envolvente → corte | Forma de la envolvente |
| K5 Filter frequency | Filtro / EQ (por defecto, el EQ tilt de stock) | **Modo de filtro**: EQ tilt de stock (por defecto), paso banda, notch, comb (ya no desde RC6: ahí suena el EQ tilt), DJ |
| K6 Resonance | Resonancia | — |
| K7 Modulation | Cantidad del LFO (derecha trémolo; izquierda vibrato; desde RC4: izquierda = scan del inicio) | Velocidad del LFO |
| K8 FX | Distorsión; a la izquierda de 0, **bitcrush** | **Tipo de distorsión**: stock, suave, dura, plegada |

- **Shift + K5, el color del LED = el modo de filtro:** verde = EQ tilt de stock, amarillo = paso banda, magenta = notch, verde azulado = comb, blanco = DJ. **Desde RC6:** el comb ya no está; Shift + K5 se lo salta.
- El brillo del LED enseña el valor; Clear + knob restablece las dos capas.
- Todo se guarda con el proyecto y tiene NRPN (E4).
""", [fig("Knobs de un drum.", knobs={1: "Pitch", 2: "Ring", 3: "Decay", 4: "Env→F", 5: "Filtro", 6: "Reso", 7: "LFO", 8: "Dist"}, buttons={"Drum 1": "white"}, view="Drum")])

sec("rev-delay", "B", "Parámetros de reverb y delay",
    ["Vista FX, **Shift + knob**: reverb (tipo, decay, damping) y delay (time, sync, feedback, width, ratio, slew); se guardan con el proyecto."],
    """
- En la vista FX, con Octave ▲ (delay) u Octave ▼ (reverb), **Shift + knob** ajusta el efecto global.
- Reverb: K1 tipo, K2 decay, K3 damping. Delay: K1 time, K2 sync, K3 feedback, K4 width, K5 ratio, K6 slew.
- El LED enseña el valor con el brillo.
""")

sec("sidechain-comp", "B", "Sidechain y compresor master con los knobs",
    ["**Desde RC2.** En la vista Sidechain (**Shift + FX**): **K1-K4** = ataque, hold, decay y profundidad del sidechain de la pista elegida; **K7 / K8** = ataque y release del compresor master."],
    """
- **K1-K4** actúan sobre la pista del último preset de sidechain que tocaste (Synth 1 si no has tocado ninguno); sus LEDs llevan el color de esa pista. Un pad de preset sigue escribiendo sus cuatro valores.
- **K7** = ataque y **K8** = release del compresor master (el que se activa en Advanced Setup), en blanco con su valor. El umbral y la ratio son fijos.
- El ataque y el release del compresor se guardan con el proyecto (ver «Master FX desde RC2»).
- **Desde RC2:** en las páginas de drums (Octave ▼), **K1-K4** = ataque, hold, decay y profundidad del sidechain del drum del último preset tocado, en el color del drum; se guardan con el proyecto y un preset los vuelve a los suyos.
""")

sec("grabar-interno", "B", "Grabar los ruteos internos de MIDI",
    ["**Desde RC2.** En la vista Setup, **Record** decide si lo que una pista MIDI manda a un sinte interno por el canal compartido se graba también en ese sinte: **amarillo = sí**, apagado = no (por defecto)."],
    """
- Cuando MIDI 1 / 2 comparte canal con Synth 1 / 2, lo que tocas o giras en la pista MIDI suena en el sinte sin cable. Por defecto eso **no** se graba en el patrón del sinte, solo en el de la pista MIDI.
- Con **Record en amarillo** (vista Setup, no Advanced Setup) se graba también en el sinte, como si llegara por MIDI externo: sirve para grabar en tiempo real cambios de escala u octava hechos desde la pista MIDI.
- Se desactiva al apagar el aparato. Con el toggle activado también se graban las escuchas del step-drummer de Synth 1 / 2.
- **Desde RC4 — banco de acordes:** con Record en amarillo, **nada se graba en una pista de notas silenciada en el Mixer** (su pad de pista apagado). Los pasos que tocas en ella suenan y salen por su canal, y se graban solo en el sinte que comparte el canal: la pista silenciada queda como un banco de acordes sin que se escriba nada en él.
""")

sec("midi-io", "B", "MIDI para todo lo nuevo",
    ["Los valores nuevos salen y entran por MIDI: CC / NRPN del motor de las pistas MIDI, NRPN de los drums (MSB 5-8) y de Master FX (MSB 9, canal 16)."],
    """
- Motor de las pistas MIDI: CC de stock donde la función coincide y NRPN 4:código para el resto, por el canal de la pista.
- Drums: NRPN MSB 5-8 = Drum 1-4, LSB 1-14, por el canal de drums.
- Master FX: NRPN MSB 9, LSB = 4 × conjunto + knob, canal 16.
- Respetan los filtros CC Tx / Rx del Setup. Tablas completas en E4.
""")

sec("automatizacion", "B", "Automatización del motor MIDI",
    ["Con Record + Play, los 8 valores de la página 4 del motor MIDI se graban en los carriles de macros del patrón."],
    """
- Página 4 del motor, **knobs secuenciables** (pad 4 de la fila de páginas): TUNE, Release, Env → nivel, Env → filtro, Filtro, Resonancia, Velocidad del LFO, Cantidad de efecto.
- Grabando, mover esos knobs graba su movimiento; al reproducir, el patrón los mueve.
- Con el step-drummer activado, el carril de TUNE lo usa la fila de pitch.
- **Desde RC4 — soltar la automatización:** vista Velocity, Shift + pad de paso (Synth 1 / 2 y MIDI 1 / 2) = en ese paso no suena ningún carril y lo que la automatización había movido vuelve a los valores del proyecto (*desde RC4.02*; antes, a la posición de su knob): Synth 1 / 2, los macros del patch guardado en el proyecto; MIDI 1 / 2, el sinte propio guardado con el proyecto o, sin él, sus valores por defecto; se guarda con el patrón.
- **Desde RC6 — ver y oír la automatización de un paso:** en esa vista, con Shift, solo los pasos con automatización se ven en amarillo (los demás conservan su color; los marcados, en rojo); Shift + un paso amarillo pone sus valores en los knobs y en el sonido hasta soltar Shift (no lo marca).
- **Desde RC6 — knobs en amarillo y borrar la automatización de un paso:** con Shift + un paso amarillo, los knobs que mueve se encienden en amarillo (brillo = su valor); Clear + paso en la vista Velocity (con o sin Shift) borra la automatización de los knobs de ese paso y deja sus notas.
- **Desde RC4 — destinos:** Shift + knob de la página 4 = el destino de ese carril (los 33 parámetros, orden y colores de la matriz, 4 clics cada uno); Clear mantenido antes de Shift = el de fábrica; mientras se elige, los pads 9-24 enseñan dónde está el destino (como la matriz); se guardan con los patches del sinte propio.
- **Desde RC4 — knobs no secuenciables:** **Shift + pad 4** abre una página de 8 knobs con destino asignable (Shift + knob, igual que los secuenciables; pad 4 rosa mientras está abierta) que **no se graban**; de fábrica Ataque, Decay, Sustain, SHAPE, LFO → filtro, Env → tono, MIX OSC 1 / 2, Gain del VCA; los destinos se guardan con los patches propios.
- **Desde RC6 — destinos con Duplicate:** **Duplicate + un knob de otra página** del motor manda su parámetro al primer hueco libre de los knobs secuenciables, después al de los no secuenciables (con los 16 ocupados, nada); **Duplicate + un knob** de esas páginas deja su hueco libre. Shift + knob ya no elige el destino.
- **Desde RC6 — carriles extra:** cada parámetro del motor que no está en los knobs secuenciables tiene su propio carril de automatización (hasta 25 por patrón, dos valores por paso: al principio y a la mitad). Se graban con Record + Play; valen Clear + knob, la foto de Record + paso, Nudge y los pasos que sueltan la automatización. Van en el fichero del proyecto, detrás de sus 160 780 bytes: los conservan el guardado en otro hueco, la copia de proyectos, Duplicate / Clear de patrones, la app de la tarjeta, cualquier copia de la carpeta y Components al volver a enviar el mismo proyecto (no una copia de seguridad de Components).
- **Desde RC4 — foto en un paso:** Record mantenido + pad de paso (vista de pista) = los parámetros que no están en su valor inicial, escritos en los carriles de ese paso; los que no tienen carril toman uno cuyo parámetro está en el inicial (borrado antes); Record queda como estaba.
- **Desde RC6 — sweep entre dos pasos:** en esa vista, con Shift, **mantén un paso amarillo y pulsa otro paso amarillo** (en cualquier orden): cada carril con valor en los dos queda en línea recta entre ellos, en los pasos de en medio. Los extremos no cambian; un carril con valor en uno solo no se toca.
- **Desde RC6 — la foto también en Synth 1 / 2 y los drums:** Record mantenido + pad de paso en la vista de pista de Synth 1 / 2 = sus macros que no están donde los guarda el patch cargado, cada uno en su carril; en la de un drum = pitch, decay, distorsión y EQ que no están en su valor por defecto (los knobs nuevos del mod no tienen carril). Mixer y FX no se tocan.
""")

sec("setup", "B", "Setup y MIDI del aparato",
    ["Canal 16 Rx / Tx (pad 16), canales compartidos, **loopback interno** sin cable y **retornos de reverb / delay por las tiras 3 / 4** (pads 22 / 23, en crema / melocotón como la reverb y el delay de la vista FX).",
     "**Desde RC2:** MIDI Thru con cuatro modos (Duplicate en Advanced Setup): Thru, Out 2, **Merge** (DIN In + el MIDI del aparato) y **Filter** (DIN In sin los canales en escucha).",
     "**Desde RC2:** canales de **Program Change** propios: pad 29 / 30 enseñan y eligen el canal de escucha / salida (16 por defecto); lo recibido se reenvía por el de salida.",
     "**Desde RC2:** **metrónomo con cuenta atrás**: Shift + Clear recorre sin metrónomo, metrónomo, solo cuenta atrás y las dos; la cuenta atrás es un compás antes de grabar.",
     "**Desde RC4:** **modo General MIDI de los drums**: en Setup, K4 lo enciende; K5-K8 = la nota GM de Drum 1-4 (35-81), que sale por el canal de drums en lugar de 60 / 62 / 64 / 65."],
    """
| Dónde | Función |
|---|---|
| Setup, pad 16 | Canal 16 (proyecto y FX): recepción y envío |
| Setup, pad 22 | El retorno de reverb pasa por la tira 3 del mixer |
| Setup, pad 23 | El retorno de delay pasa por la tira 4 |
| Setup, canales | MIDI 1 / 2 pueden usar un canal que ya tenga otra pista |
| Advanced Setup, Duplicate | MIDI Thru: Thru → Out 2 → **Merge** → **Filter** (**desde RC2**) |
| Advanced Setup, pad 23 | **Fusión USB**: el DIN In también a la salida USB, sin el reloj del DIN In con Clock Tx (**desde RC4**) |
| Advanced Setup, pad 22 | **Guardado diferido**: guardar el proyecto mientras suena espera a que pares; de fábrica, apagado, como el original (**desde RC4.05**) |
| Setup, Note | **Teclado externo al arpegiador** (verde encendido / rojo tenue apagado, de fábrica) (**desde RC4**) |
| Advanced Setup, K1 | **Curva de velocity** de los pads (−8 … +8; el centro = el original; el número en los pads y Velocity encendido al girarlo) (**desde RC4**) |
| Setup, pad 29 / 30 | Canal de escucha / salida de los Program Change del proyecto (**desde RC2**) |
| Cualquier vista, Shift + Clear | Metrónomo: sin / con / solo cuenta atrás / cuenta atrás y metrónomo (**desde RC2**) |
| Setup, K4 / K5-K8 | Modo General MIDI de los drums y la nota GM de Drum 1-4 (**desde RC4**) |

- **Loopback interno:** si una pista MIDI comparte canal con un sinte o los drums, lo que envía les llega por dentro.
- Los pads 22 / 23 se iluminan en crema (reverb) y melocotón (delay), los colores de la vista FX; tenues = apagados.

### Metrónomo y cuenta atrás (desde RC2)
**Shift + Clear**, en cualquier vista, recorre cuatro estados (el original solo encendía y apagaba el metrónomo):

| Estado | LED de Clear con Shift pulsado |
|---|---|
| Sin metrónomo | rojo |
| Metrónomo | verde |
| Solo cuenta atrás | magenta |
| Cuenta atrás y metrónomo | verde azulado |

- Con la cuenta atrás, **Record armado y Play desde parado**: suena un compás de cuenta atrás (4 clics, el sonido del metrónomo de stock, al tempo del proyecto) con Record parpadeando en rojo; después arranca la grabación. **Play** durante la cuenta la cancela.
- Sin Record armado, Play arranca al momento, como siempre.
- El metrónomo es el ajuste de stock; la cuenta atrás se guarda con el proyecto.
- **Volumen del clic:** el de stock, pulsando **Tempo/Swing** y girando **K5**. A 0 (**desde RC6**), Clear destella en naranja en cada clic.
- Como esclavo de un reloj MIDI, la cuenta atrás va al tempo del reloj (**desde RC4.07**), sin alinearse con su compás.

### MIDI Thru: Merge y Filter (desde RC2)
El original solo deja elegir el jack Thru como **Thru** (copia del DIN In por hardware, Duplicate rojo tenue) o **Out 2** (segunda salida MIDI, verde). Duplicate en la vista Advanced Setup ahora pasa por cuatro modos:

| Modo | LED de Duplicate | Sale por el jack Thru |
|---|---|---|
| Thru | rojo tenue | El DIN In, por hardware |
| Out 2 | verde | El MIDI del aparato |
| **Merge** | amarillo | El DIN In y el MIDI del aparato |
| **Filter** | azul | El DIN In salvo los mensajes de los canales en los que escucha el aparato |

- El SysEx del DIN In no se copia en Merge / Filter. En Merge, si el aparato sigue el reloj del DIN In y tiene Clock Tx, el jack Thru lleva dos relojes: desactiva Clock Tx.
- Se guarda en los ajustes. Con el firmware original, Merge / Filter vuelven a Out 2.

### Canales de Program Change (desde RC2)
En la vista Setup (no en Advanced Setup):

1. **Pad 29 (PGM Rx)**: los pads 1-16 enseñan el **canal de escucha** (blanco = el elegido, blanco tenue = el resto). Ese primer toque no cambia PGM Rx.
2. Toca un pad de canal para elegirlo.
3. **Pad 29 otra vez** = PGM Rx encendido / apagado, como siempre.
4. **Pad 30 (PGM Tx)**: lo mismo con el **canal de salida**.
5. Un botón de pista u otro pad: los pads 1-16 vuelven a los canales de las pistas.

- Por defecto los dos son el **16**, como el original. Se guardan en los ajustes; con el firmware original vuelven a 16.
- **Recibir** (PGM Rx): un Program Change en el canal de escucha elige el proyecto. Si el canal de escucha no es el 16, el 16 ya no elige proyectos. Si coincide con el de Synth 1, Synth 2 o los drums, va a esa pista.
- **Reenviar**: con PGM Tx, lo recibido en el canal de escucha sale otra vez por el canal de salida.
- **Enviar** (PGM Tx): el proyecto elegido en el panel manda su Program Change por el canal de salida. Los CC del proyecto siguen en el 16.
- En Setup, Synth 1 / 2 eligen su pista también si entraste en Setup desde su vista (antes llegaban como Preset).
- El patch flip (B8) sigue saliendo por el canal de su pista MIDI, nunca por el canal de salida general.

### Modo General MIDI de los drums (desde RC4)
Para tocar un módulo o un plugin de batería General MIDI con los drums del aparato. En la vista Setup (no en Advanced Setup):

| Knob | Qué hace |
|---|---|
| **K4** | Modo GM: a la derecha encendido (verde), a la izquierda apagado (tenue; cierra el número y los drums salen como en stock). Se guarda al momento |
| **K5-K8** (sobre las pistas de drums) | Con el modo encendido, la nota GM de Drum 1-4: 35-81, dos clics por nota; de fábrica 36 / 38 / 42 / 46 (bombo, caja, charles cerrado, charles abierto) |

- Encendido, cada golpe de Drum 1-4 (del secuenciador o de los pads) sale por MIDI con su nota GM en lugar de 60 / 62 / 64 / 65, por el **canal de drums** del Setup (10 de fábrica). El sonido interno no cambia.
- **Se oye y se ve:** cada nota nueva suena una vez por el canal de drums, y su número se dibuja en los 32 pads en el color del drum. **Shift** o salir de Setup lo confirma (se guarda en los ajustes) y vuelven los pads de Setup; mientras se ve el número, los pads de Setup no hacen nada.
- Luces: K4 verde / tenue; K5-K8 en el color de cada drum, más brillantes cuanto más alta la nota (apagadas con el modo apagado).
- Una nota que ya sonaba se apaga con la nota con la que empezó, aunque cambies la nota GM o apagues el modo mientras tanto.
- Se guarda en los ajustes del aparato (bytes que nadie usa); con el firmware original no hace nada.
""", [fig("Setup: pad 22 = retorno de reverb por la tira 3 (crema), pad 23 = retorno de delay por la tira 4 (melocotón).",
          pads={16: ("white", "Ch 16", True), 22: ("cream", "Rev\n→ 3"), 23: ("peach", "Dly\n→ 4", True)}, view="Setup")])

sec("patch-flip", "B", "Patch flip en MIDI 1 / 2",
    ["Pad 26 de la vista Preset de MIDI: cada nota se envía como Program Change (excluyente con el motor de la pista)."],
    """
- Vista Preset de MIDI 1 / 2, **pad 26**: las notas de la pista mandan Program Change.
- Se apaga al encender el motor de la pista (pad 27), y viceversa.
""")

# ===== C. Nuevos modos de control
sec("motor-midi", "C", "Motor de las pistas MIDI (pad 27)",
    ["**Desde RC2.08:** un teclado externo por el canal de MIDI 1 / 2 (USB o DIN) toca su sinte propio; sus notas no se reenvían a la salida MIDI.", "El pad 27 de la vista Preset de MIDI 1 / 2 elige el motor: apagado, **línea**, **oscilador**, **VA-drum**, **granular**, **muestra** (desde RC2), **secuenciador de efectos** y, **desde RC4**, **FM**. **Desde RC4** un toque los abre como una fila en los pads 17-24 (toca uno para elegirlo; antes, cada toque pasaba al siguiente) y Shift + pad 27 pasa al siguiente.",
     "Los pads 1-5 eligen la página de knobs; 28 = dos osciladores, 29 = orden de la cadena, 30 = step-drummer, 31 = velocity (VA-drum). **Desde RC2:** Clear + un pad de página = los valores de esa página a los iniciales; las filas 2-3 guardan patches (A14)."],
    """
Cada pista MIDI tiene un «sinte» propio: la **entrada de audio** de la pista (línea 1 para MIDI 1, línea 2 para MIDI 2) o un **motor interno** pasa por VCA, efecto y filtro, con envolvente y LFO, antes de la tira 3 / 4 del mixer. Lo disparan las notas de la pista. La pista sigue mandando su MIDI.

**Desde RC4:** un toque al pad 27 abre los motores en los pads 17-23 (en sus colores, el actual brillante); tocar uno lo elige; el pad 27 otra vez vuelve a la lista de patches. Shift + pad 27 pasa al siguiente.

### Estados del pad 27

| Color | Motor |
|---|---|
| apagado | los knobs son los macros MIDI normales |
| ámbar | **entrada de línea** por el VCA-VCF |
| verde | **oscilador** (D3) |
| naranja | **VA-drum** (D4) |
| magenta | **granular** (D5) |
| verde azulado | **muestra**: un sample del pack de un golpe, a la altura de la nota (C15, desde RC2) |
| azul | **secuenciador de efectos** (C3) |

### Pads de la vista Preset

| Pad | Función |
|---|---|
| 1-5 | Página de knobs: 1 VCA-VCF, 2 OSC 1 (granular en ese motor), 3 OSC 2, 4 knobs secuenciables (**desde RC4**: Shift + pad 4 = no secuenciables), 5 modulación |
| 25 | Editor de CC (A10) |
| 26 | Patch flip (B8) |
| 27 | Motor |
| 1-5 | Página de knobs. **Clear + el pad** (desde RC2): los valores de esa página (con y sin Shift) vuelven a los iniciales; el motor no cambia |
| 28 | Uno / dos osciladores (solo con los osciladores o VA-drum; apagado en los demás motores) |
| 29 | Orden de la cadena: VCA → FX → filtro / filtro → VCA → FX (**desde RC2**: Shift + 29 = gate retrigger; apagado = legato; **desde RC4**: pasa por los ocho modos de voz del pad 32) |
| 30 | Step-drummer (C2) |
| 31 | Solo en VA-drum: la velocity escala las envolventes de pitch y filtro |
| 32 | **Desde RC4:** modo de voz, desplegable en los pads 17-24: retrigger, legato, glide (legato deslizando; K1 = su tiempo con el desplegable abierto), uni retrig, uni legato, uni glide y uni always-glide (unísono; K2 = desafinación), poly (4 voces en el oscilador (uno o dos), el VA-drum (envolventes por golpe) y el modo muestra; en FM 6 entre MIDI 1 y MIDI 2; poly es el modo de un proyecto que nunca eligió otro); se guarda con el patch |

### Página 1 — VCA-VCF

| Knob | Solo | Con Shift |
|---|---|---|
| K1 | Ataque | Sustain |
| K2 | Release | Decay |
| K3 | Envolvente → nivel | LFO → nivel |
| K4 | Envolvente → filtro | LFO → filtro |
| K5 | Filtro | Tipo de filtro (DJ, LP 12, HP 12, BP, notch, LP 24, HP 24) |
| K6 | Resonancia | Gain del VCA (hasta +18 dB con saturación) |
| K7 | Velocidad del LFO | — |
| K8 | Cantidad de efecto | Tipo de efecto (suave, dura, plegado, wavefold, ring, comb, chorus) |

Los knobs de tipo: color = tipo, brillo = posición dentro del tipo.

### Página 2 — OSC 1 (con el oscilador / VA-drum)

| Knob | Solo | Con Shift |
|---|---|---|
| K1 | TUNE | FINE |
| K2 | SHAPE | MIX OSC 1 ↔ OSC 2 |
| K3 | Envolvente → tono | BITSYNC |
| K4 | Envolvente → forma | — |
| K5 | LFO → tono | — |
| K6 | LFO → forma | — |
| K7 | WAVE (morph seno → triángulo → sierra → cuadrada) | — |
| K8 | LFO → morph | Envolvente → morph |

**Desde RC6** (oscilador, VA-drum y wavetable): K1 TUNE / Shift env → tono, K2 FINE / Shift LFO → tono, K3 WAVE (en la wavetable, la posición) / Shift env → morph, K4 SHAPE (warp) / Shift env → forma, **K5 LFO → FM / Shift env → FM**, **K6 LFO → ring / Shift env → ring**, K7 LFO → morph / Shift LFO → forma, **K8 LFO → mix / Shift env → mix**. Página 3: K1 ratio, K2 detune, K3 WAVE 2, K4 SHAPE 2, **K5 FM con centro** (derecha OSC 2 → OSC 1, izquierda OSC 1 → OSC 2, los extremos 50 / 50), K6 RING, **K7 sync clásico + bitwise**, K8 MIX.

Página 3 (OSC 2): K1 TUNE 2 / FINE 2, K2 SHAPE 2 / FM, Shift + K3 RING, K7 WAVE 2 (**desde RC2**: los ocho sin Shift, K1 TUNE 2, K2 SHAPE 2, K3 MIX, K4 FM, K5 FINE 2, K6 BITSYNC, K7 WAVE 2, K8 RING; **desde RC6**, salvo con el granular: K1 ratio de OSC 2 (¼, ½, 1, 2 … 31), K2 detune ±50 cents, K3 SHAPE 2, K4 MIX, K5 FM, K6-K8 igual). Página 4 (knobs secuenciables): los 8 valores secuenciables (B6). Página 5: ADSR arriba, LFO abajo (**desde RC2**: Shift + K8 = forma del LFO, seis formas; **desde RC2.02**: siete, con el sample & hold suavizado, y el triángulo cuando el proyecto no guarda ninguna).

- **Desde RC4:** el sinte propio de MIDI 1 / 2 entero (motor, valores, matriz, destinos de los knobs, FM) se guarda **con el proyecto** y vuelve al cargarlo (en los bytes libres de los patrones 1-5 de MIDI 1 / 2; un proyecto de antes no lo lleva y el sonido se queda).
- Los valores del motor se guardan en el aparato (no con el proyecto); los del OSC 2, los knobs con Shift del granular y del oscilador y los pads 28 / 29 también desde Beta 1.28 (antes volvían a los iniciales al encender).
""", [fig("Vista Preset de MIDI 1 con el oscilador (pad 27 verde): fila de páginas y pads del motor; el pad 28 solo se ve con oscilador o VA-drum.",
          pads={1: ("amber", "VCA\nVCF"), 2: ("green", "OSC1", True), 3: ("teal", "OSC2", True), 4: ("yellow", "Sec.", True), 5: ("magenta", "Mod.", True),
                25: ("magenta", "CC", True), 26: ("magenta", "Flip", True), 27: ("green", "Motor"), 28: ("green", "2 osc", True), 29: ("amber", "Orden", True),
                30: ("purple", "Step\ndrum", True), 31: ("teal", "Vel", True)},
          knobs={1: "Ataque", 2: "Release", 3: "Env→A", 4: "Env→F", 5: "Filtro", 6: "Reso", 7: "LFO", 8: "FX"}, buttons={"MIDI 1": "blue", "Preset": "white"}, view="Preset de MIDI 1")])

sec("step-drummer", "C", "Step-drummer",
    ["Secuenciación por **pares de pasos** sobre el patrón: pads 1-16 pasos, 17-24 destino / macro, los 8 knobs = los 8 pares (pitch u velocity).",
     "MIDI: vista Preset, pad 30. Sintes: vista de la fuente, pad 30. Grabando, los pasos tocados se graban en tiempo real."],
    """
### Entrar y salir

| Pista | Cómo se abre |
|---|---|
| MIDI 1 / 2 | Vista Preset con el motor encendido, **pad 30** |
| Synth 1 / 2 | Vista de la fuente (botón del sinte dos veces), **pad 30** |

- Pad 30 brillante = vista abierta; tenue = cerrada. En MIDI, **Shift + pad 30** desactiva el step-drummer. **Desde RC2:** en MIDI, tenue = desactivado, brillante = activado.

### Controles

| Control | Función |
|---|---|
| Pads 1-16 | Los 16 pasos de la mitad mostrada; brillante = hay nota, blanco = el que suena. Tocar = escuchar; **Shift + tocar** = poner / quitar la nota |
| Pads 17-24 | Destino de la fila de pitch (MIDI) / macro 1-8 (sintes) |
| K1-K8 | Los 8 pares de pasos (el que suena, blanco) |
| Octave ▲ / ▼ | Página pitch / velocity |
| 1-16 / 17-32 | La otra mitad del patrón |

- **Pitch en MIDI:** el valor del par desplaza el destino: tono de los dos osciladores, tono del OSC 2, WAVE, FM, MIX, env → filtro, SHAPE, decay (64 = sin cambio: suma o resta al valor de la página del motor; **desde RC2**: el LED del knob tenue en el centro y más brillante cuanto más se aleja).
- **Pitch en los sintes:** el valor es la posición del macro, escrita como automatización.
- Cada paso conserva la altura de su primera nota; una nota nueva toma la del par o la anterior.
- **Grabación en tiempo real:** con Record activo, tocar un paso también lo graba en el paso que suena, con su micropaso.

### Página 2 y toggle pitch-vel (desde RC2)

- **Página velocity, pads 17-24** = destino propio de la página 2 (el mismo pad otra vez = ninguno). Con destino, los knobs escriben el valor del par (MIDI: desde 64, en el carril de REL, que con el step-drummer activado no se reproduce ni se graba; sintes: la automatización de ese macro, desde 0). Sin destino ni toggle, la página 2 no hace nada.
- **Pad 32** = toggle **pitch-vel** (verde): además de sus destinos, la página pitch transpone cada nota de la pista un grado de la escala del proyecto (la de stock o la propia) cada 8 pasos del knob (MIDI −8 … +8 desde el centro, sintes 0 … +16 desde 0) y la página velocity cambia también la velocity, como antes. Con el toggle, los destinos de tono de la página pitch no mueven el sinte propio. Se guarda con el proyecto.
- En los sintes un par vacío empieza en 0.
""", [fig("Vista del step-drummer (MIDI 1).", pads={**{n: (("sky" if (n - 1) // 2 % 2 == 0 else "orange"), "", n not in (1, 2, 5, 9, 13)) for n in range(1, 17)}, 7: ("white", "▶"),
                                                     **{n: ("green", ["Tono", "OSC2", "WAVE", "FM", "MIX", "Env F", "SHAPE", "DEC"][n - 17], n != 17) for n in range(17, 25)}},
          knobs={k: f"par {k}" for k in range(1, 9)}, buttons={"Oct ▲": "yellow", "Oct ▼": "grey", "1-16 / 17-32": "grey"}, view="Step-drummer")])

sec("fx-seq", "C", "Secuenciador de efectos",
    ["Estado **azul** del pad 27: el step-drummer de la pista elige, en cada par de pasos, **un hueco de la fila inferior de Master FX** (0 = nada); suena en los pasos con nota.",
     "El knob avanza despacio (**un hueco cada ~48 pasos de giro**) y se ilumina con el **color del efecto** elegido. **Un hueco sin efecto asignado** toca, **desde RC4**, el efecto de arriba de su columna (pad 26 = pad 1 de Master FX … pad 30 = pad 5), con sus knobs; antes no hacía nada: asigna los efectos a la fila inferior de Master FX (ver «Fila inferior asignable»). **Desde RC2:** al final del recorrido está el valor **random** (LED blanco): en cada paso con nota suena uno de la lista al azar (los huecos con efecto asignado y el gesto mecánico del pad 31)."],
    """
1. En MIDI 1 / 2, pasa el **pad 27** a **azul**. Se activa el step-drummer de la pista.
2. Abre la vista con el **pad 30**. Pon notas en los pasos con **Shift + pad**.
3. Cada **knob** (un par de pasos) elige un hueco de la fila inferior de Master FX:

| Valor | Hueco |
|---|---|
| 0 | nada |
| 1 | pad 26 |
| 2 | pad 27 |
| 3 | pad 28 |
| 4 | pad 29 |
| 5 | pad 30 |
| 6 | pad 31 (el gesto mecánico; en RC0.9, el Glitch) |
| 7 | **al azar** (**desde RC2**): uno de los huecos con efecto en cada paso |
| 8 | **mute** (**desde RC6**): el master entero en silencio mientras dura el paso (fundido de 2 ms); LED rojo |

4. Con el secuenciador en marcha, en cada paso con nota se enciende lo que tenga ese hueco: un efecto (con su copia de parámetros) o el Glitch. El LED del knob toma el color de ese efecto; apagado = nada.

- Asigna antes los efectos a la fila inferior en Master FX (C7).
- La pista no suena en el DSP; sus notas siguen saliendo por MIDI.
- Al salir del estado azul, el step-drummer de la pista se apaga.
""", [fig("Secuenciador de efectos: cada knob = el hueco de la fila inferior de Master FX para su par de pasos.",
          pads={1: ("yellow", ""), 3: ("yellow", ""), 4: ("yellow", ""), 9: ("red", ""), 11: ("red", ""), 27: ("blue", "FX seq"), 30: ("purple", "Step\ndrum")},
          knobs={1: "Gater", 2: "nada", 3: "Phaser", 4: "Glitch", 5: "nada", 6: "Digitise", 7: "nada", 8: "Glitch"}, buttons={"MIDI 1": "orange", "Play": "green"}, view="Secuenciador FX")])

sec("song-pointer", "C", "Song pointer (Master FX)",
    ["Pads 9-24 = pasos 1-16: un paso mantenido = retrigger; dos pasos = frase momentánea.",
     "**Modo frase** (una frase fijada): Shift + paso = inicio (fin 16); un toque = el fin; Shift + otro paso = nuevo inicio; Shift + el inicio o el pad 9 blanco = salir."],
    """
- **Un paso mantenido:** retrigger, el paso se repite mientras lo mantienes.
- **Dos pasos mantenidos:** el patrón hace bucle entre ellos mientras los mantienes.
- **Modo frase** (una frase fijada): Shift + un paso entra en el modo con ese paso como inicio y el 16 como fin; el pad 9 se ve blanco. En el modo, tocar un paso cambia el fin, así que la frase hace bucle entre los dos (sin retrigger); Shift + otro paso cambia el inicio; Shift + el inicio o el pad 9 blanco sale.
- El cabezal se ve en blanco mientras el secuenciador corre. Al cargar un proyecto empieza apagado.
""", [fig("Song pointer: frase entre los pasos 3 y 10.", pads={**{n: ("grey", str(n - 8), True) for n in range(9, 25)}, 11: ("yellow", "inicio"), 18: ("yellow", "fin"), 9: ("white", "salir")},
          view="Song pointer")])

sec("sample", "C", "Sample capturado",
    ["**Pad 32** (rojo) graba la salida; **pad 7** (amarillo) la toca: K1 pitch, K2 modo (one-shot / gate / loop por color), K3 start, K4 end.",
     "El sample se asigna a la fila inferior (pad 7 + pad de abajo) y puede sustituir a un drum (A9)."],
    """
### Grabar (pad 32, Master FX y vista FX)
- **Mantener:** graba mientras se mantiene (hasta 3,46 s).
- **Pulsación corta:** graba hasta la siguiente pulsación.
- **Efectos de Master FX (desde RC0.5):** el sample que suena pasa por los efectos de Master FX; la captura graba la salida sin ellos (en RC0-RC0.4 era al revés: la captura llevaba los efectos y el sample sonaba sin ellos).
- **Filtro master (desde RC2.01):** la captura y el sample que suena van antes del filtro master: el filtro actúa sobre el sample al sonar y la captura graba la mezcla sin el filtro (hasta RC2, al revés: la captura llevaba el filtro y el sample sonaba sin él).
- **Grabar con el sample sonando (desde RC4.16):** mientras el pad 32 graba, nada arranca el sample (pad 7, bucle enganchado, un hueco de Master FX o el secuenciador de efectos); antes podía sonar la toma a medio escribir. **Desde RC6:** **overdub**: grabar ya no para el sample del pad 7, que sigue sonando como esté (pitch, reverso, zona de bucle, gate) con la longitud de la toma anterior; la toma nueva = lo que suena + el sample a 0,7. Un solo búfer: un bucle que suena encima de lo que se graba repite sus ecos, cada vuelta a 0,7.
- **Shift + pad 32:** armado: con el transporte en marcha graba el compás siguiente; parado, empieza al pulsar **Play**, desde el primer pulso, y graba ese compás (desde RC0.4; antes empezaba un compás tarde).

### Tocar (pad 7)
- Pulsa el **pad 7**: suena y sus knobs pasan a K1-K4: **K1** pitch (±24 semitonos), **K2** modo (amarillo one-shot, verde gate, azul loop), **K3** start, **K4** end (end < start = al revés).
- **Shift + pad 7:** bucle **enganchado**, en cualquier modo, hasta que vuelvas a pulsar el 7 (o el pad 8); igual con Shift + un hueco del sample (desde RC0.4; en RC0-RC0.3 sonaba solo mientras se mantenía).
- **Desde RC6 — el bucle sigue al cambiar de proyecto o de pack:** con el bucle enganchado sonando, cargar otro proyecto u otro pack no lo para. Play parpadea en verde y el proyecto nuevo empieza cuando el bucle da la vuelta, a tiempo con él; el bucle sigue sonando con sus knobs y el sample capturado no se borra. Play otra vez = empezar ya.
- El modo **loop** (K2 azul) es otra cosa: suena solo mientras mantienes el pad y para al soltarlo.

### Asignar
Mantén el pad 7 y toca un pad de la fila inferior: ese hueco toca el sample con una copia de sus knobs.
""", [fig("Sample capturado.", pads={7: ("yellow", "Tocar"), 32: ("red", "Grabar"), 27: ("yellow", "sample", True)}, knobs={1: "Pitch", 2: "Modo", 3: "Start", 4: "End"}, view="Master FX")])

sec("glitch-pad", "C", "Glitch (pad 6) y su asignación",
    ["**Mantén el pad 6** de Master FX: la salida se rompe y se retrasa como una cinta. K1 velocidad, K2 repetición, K3 retraso, K4 caos (mitad de abajo) o sobrecarga (mitad de arriba).",
     "**Pad 6 mantenido + un pad de la fila inferior** = ese hueco también es un Glitch, con su copia de K1-K4."],
    """
- **Mantener el pad 6:** la salida master se sustituye por una cabeza de cinta que lee el audio reciente (D6). Al soltar vuelve el audio normal.
- Al pulsarlo en Master FX, K1-K4 son sus parámetros:

| Knob | Función |
|---|---|
| K1 | Velocidad: arriba del todo = normal; al bajar frena como una cinta; en el centro, parada; por debajo, hacia atrás |
| K2 | Tamaño de la repetición; al máximo, sin repetición (retraso continuo) |
| K3 | Retraso, hasta unos 2,6 s |
| K4 | Mitad de abajo: **caos** (saltos atrás, cortes y cambios de sentido al azar). Mitad de arriba: **sobrecarga** — bloques que llegan tarde (se repiten 32 muestras y luego se recupera: chasquidos con el tono normal); desde ~3/4 del recorrido además frena: todo más grave y lento, como el DSP sobrecargado (desde RC0.2) |

- **Asignar:** mantén el pad 6 y toca un pad de la fila inferior (sin Shift): ese hueco guarda un Glitch con la copia actual de K1-K4 y se ilumina en turquesa. Tocar ese hueco lo hace sonar con sus valores.
- **Dos huecos con Glitch a la vez:** suena el último que pulsas; al soltarlo vuelve el otro con sus valores. Ninguno copia los valores del otro (en RC0, pulsar uno mientras sonaba otro le copiaba los knobs).
- El pad 6 se ilumina mientras el Glitch suena.
""", [fig("Glitch: pad 6; asignado también al pad 28.", pads={6: ("peach", "Glitch"), 28: ("peach", "Glitch", True)}, knobs={1: "Veloc.", 2: "Repet.", 3: "Retraso", 4: "Caos"}, view="Master FX")])

sec("fila-inferior", "C", "Fila inferior asignable (Master FX / FX)",
    ["Mantén un efecto de arriba (o el pad 7, o el pad 31) y toca un pad de abajo: ese hueco guarda el efecto con una copia de sus parámetros. Se guarda con el proyecto."],
    """
- **Pads 26-30**: huecos asignables (el 31 es el gesto mecánico). Un hueco sin asignar es el efecto de actuación de la vista FX de stock.
- **Asignar:** mantén el efecto de arriba (pads 1-6), el pad 7 (sample) o el pad 31 (gesto mecánico) y toca el hueco.
- **Tocar el hueco:** carga su copia de parámetros y activa el efecto mientras se mantiene. **Shift + hueco** lo fija.
- Las asignaciones van con el proyecto y vuelven al encender; al cambiar de sesión se mantienen las de la RAM.
- El secuenciador de efectos (C3) dispara estos huecos.
""")

sec("random-mutate", "C", "Random-mutate por paso",
    ["**Desde RC2.** En la vista de probabilidad, en modo 2 (**pad 25** de Pattern Settings), la fila 4 da a cada paso una probabilidad de que sus notas salten de octava o cambien a otra nota de la escala al sonar."],
    """
1. En Synth 1 / 2 o MIDI 1 / 2, abre Pattern Settings y toca el **pad 25**: la vista de probabilidad en modo 2.
2. Mantén un paso con notas y toca un pad de la **fila 4** (melocotón):

| Pad | Octava | Escala |
|---|---|---|
| 25 | — (apagado) | — |
| 26 | 6 % | — |
| 27 | — | 6 % |
| 28 | 6 % | 6 % |
| 29 | — | 12 % |
| 30 | 12 % | — |
| 31 | — | 25 % |
| 32 | 25 % | 50 % |

- **Escala:** la nota cambia a otra nota de la escala del proyecto, dentro de la misma octava. **Octava:** sube o baja una octava (al azar). Cada nota de un acorde se sortea por separado, cada vez que el paso suena.
- **Sin Record** la nota cambiada suena esa vez y el paso no cambia. **Con Record** la nota cambiada se escribe en el paso (la secuencia va derivando).
- Las notas ligadas (tie) no se cambian.
- El valor se guarda en el paso, con el patrón y el proyecto. Los drums tienen el suyo (ver «Frecuencia y dinámicas por paso»).
- **Desde RC6 — filas 3-4 rediseñadas (también en los drums):** pad 17 apagado; pads 18-20 otra nota de la escala (probabilidad ×1, ×2, ×4); pads 21 / 22 octava arriba, probabilidad baja / alta (×1, ×2); pads 23 / 24 octava arriba o abajo, baja / alta (×1, ×2); pad 25 sin dinámicas; pad 26 dynamics lo (ghost: velocity −32 a 0); pad 27 dynamics hi + longitud (accent staccato: velocity 0 a +64 y la nota más corta en proporción, hasta la mitad); pad 28 longitud (el gate de la mitad al doble); pad 32 micropasos sí / no (−2 a +2, dentro del paso). **Octave ▼ / ▲ en esa vista = factor de la pista** (×0, ×1, ×2, ×4 u ×8, de fábrica ×1; se guarda con el proyecto), que multiplica todas las probabilidades: a ×1, nota y octava 6 % por cada ×1 del pad; dinámicas y micropasos 25 %. En un drum: el sample en lugar de la nota (±1 dentro de su fila, ±8 a otra fila), pad 25 sin dinámicas, pad 26 dynamics lo (velocity −32 a 0 y un roller al azar: en el micropaso 4, o en los 3 y 6), pad 27 dynamics hi (velocity 0 a +64, sin roller), pad 28 apagado, y el pad 32 vale para todo el drum y adelanta o atrasa el paso entero.
""", [fig("Vista de probabilidad: fila 3 = probabilidad del paso (original), fila 4 = random-mutate.",
          pads={1: ("red", "paso"), **{16 + k: ("blue" if k < 5 else "green", "") for k in range(1, 9)},
                25: ("peach", "off"), 26: ("peach", "oct\n6", True), 27: ("peach", "esc\n6", True), 28: ("peach", "oct 6\nesc 6", True), 29: ("peach", "esc\n12", True),
                30: ("peach", "oct\n12", True), 31: ("peach", "esc\n25", True), 32: ("peach", "oct 25\nesc 50", True)},
          buttons={"Pattern\nSettings": "white", "Shift": "grey"}, view="Probabilidad")])

# ===== D. DSP
sec("frecuencia-dinamicas", "C", "Frecuencia y dinámicas por paso",
    ["**Desde RC2.** En la vista de probabilidad de las pistas de notas: **fila 4 = cada cuántas vueltas del patrón suena el paso** (1-8). Con el **pad 25 de Pattern Settings**: fila 3 = **dinámicas** aleatorias (velocity, posición y duración), fila 4 = random-mutate."],
    """
- **Modo 1** (pulsa **Pattern Settings** dos veces): fila 3 = la probabilidad de siempre; **fila 4 = frecuencia**, en amarillo: con n el paso suena en la última de cada n vueltas del patrón. Cada patrón cuenta sus vueltas desde Play.
- **Modo 2** (**pad 25** de la vista Pattern Settings): fila 3 = dinámicas, fila 4 = random-mutate.
- **Clear + pad 25** (desde RC2): borra las dinámicas y el random-mutate de todos los pasos del patrón; la frecuencia se queda.

| Pad (fila 3) | Micropasos (posición y duración) | Velocity | |
|---|---|---|---|
| 1 | — | — | sin cambios |
| 2 | −2 a +2 | — | drunk |
| 3 | −2 a +2 | 0 a +32 | drunk y acentos |
| 4 | — | 0 a +32 | acentos |
| 5 | −1 a +3 | 0 a +32 | arrastre y acentos |
| 6 | −1 a +3 | — | arrastre |
| 7 | — | −32 a +32 | dinámica equilibrada |
| 8 | — | −32 a +64 | dinámica de acentos |

- Todo se guarda con el paso. Con **Record** y el modo 2 en pantalla, lo que suena (la nota mutada, la dinámica) se escribe en el patrón de esa pista (desde RC4.05; antes, también en las demás pistas de notas).

### En los drums (desde RC2)

- La misma vista para un drum (Pattern Settings dos veces = modo 1; pad 25 de su Pattern Settings = modo 2): fila 4 del modo 1 = frecuencia; modo 2: fila 3 = dinámicas (solo retrasan el golpe dentro de su paso), pads 25-28 = **random-mutate del sample**: nada, 25 % de ±1 (el de al lado en su fila de 8), 25 % de ±8 (otra fila), 12 % de cada uno.
- Van en bytes del patrón que el stock no usa: viajan al duplicar y con Nudge; la primera vez se limpian en los 32 patrones de drum del proyecto.
""")

sec("cadenas", "C", "Cadenas de patrones y escenas",
    ["**Desde RC2.** Cada patrón puede llevar una regla «suena n veces, luego salta a B; la vez siguiente, a C». **Shift + Octave ▲ / ▼** en la vista Patterns activa / desactiva el **modo cadena** de todo el proyecto; cada escena recuerda el modo con que se guardó."],
    """
- **Modo cadena:** en la vista Patterns, **Shift + Octave ▲** lo activa (Octave ▲ en verde) y **Shift + Octave ▼** lo desactiva. Con Shift pulsado, el Octave que hace algo se ve en amarillo. El modo sigue activo al salir de la vista.
- **Editar una regla** (con el modo activo): pulsa un patrón = **A** (amarillo; se selecciona como siempre). **A otra vez** = una repetición más (hasta 8; los LEDs de los knobs las cuentan). **Otro patrón de la pista** = **B** (verde) y el siguiente = **C** (rojo). Ejemplos: n = 3 → A A A B A A A C; sin C → A A A B; n = 1 → A B A C.
- B y C suenan una vez y la pista vuelve a A (salvo que tengan su propia regla).
- **Clear + patrón** en el modo: quita la regla; si no tiene regla, borra el patrón como siempre. Fuera del modo, Clear borra el patrón, su regla y su orden de reproducción.
- **Con el modo desactivado** las reglas siguen guardadas pero no se aplican: los patrones suenan como en el aparato original.
- **Escenas** (vista Mixer): una escena guardada con el modo cadena activo lo recuerda y se ve en **melocotón**; al cargarla vuelve el modo, y al cargar una escena normal se desactiva. Así se mezclan escenas con cadenas y escenas normales. Las pistas que están siguiendo una regla **parpadean** en el Mixer.
- Una escena termina cuando termina su cadena más larga (al volver de C, o de B si no hay C).
- **Repeticiones de escena:** en el Mixer, **Shift + pads 9-16** fijan 1-8 repeticiones de la escena actual (con Shift la fila se ve en amarillo y la elegida en verde). **Desde RC4:** sonando, con Shift, la repetición que suena se ve en blanco (pad 9 = la primera vez; en la última, el pad verde parpadea blanco / verde). Durante las repeticiones los mutes son los que hayas dejado y las cadenas siguen por donde iban.
- Las reglas se guardan con el patrón (viajan al duplicarlo); el modo y lo de las escenas, con el proyecto.
- **Desde RC6 — cadenas de grupos de patrones:** en lugar de las reglas por patrón, cada pista toca A × i → B × j → C × k (tramos de patrones seguidos, repeticiones 1-16). En el modo cadena: Shift + pad de inicio + pad de final = el siguiente grupo (amarillo, verde, rojo en el inicio); un pad de inicio = K1 fija sus repeticiones (9-16: los ocho LEDs y los n − 8 primeros en azul); Clear + amarillo = borra la cadena; Duplicate + inicio y otra pista = la copia. Cada escena guarda la cadena de cada pista (sin cadena = la de stock). En el fichero del proyecto, detrás de los carriles extra.
- **Desde RC6 — volver al patrón guardado:** en cualquier vista de una pista (Preset, Note, Velocity, Gate, Micro Step, Pattern Settings, probabilidad, la cromática de los drums), **Clear + Duplicate** pregunta (Duplicate parpadea en blanco unos 5 s) y **Clear + Duplicate otra vez** devuelve el patrón que se ve a como está guardado en la tarjeta: pasos, automatización y ajustes del patrón (en MIDI 1 / 2, también sus carriles extra). Save en rojo = no se ha hecho (proyecto nuevo sin guardar, guardado pendiente, sin fichero). En las demás vistas, Clear + Duplicate sigue terminando el pattern mutate.
""")

sec("mutate-patrones", "C", "Mutate de patrones (desde RC6)",
    ["**Desde RC6.** Portado del Pattern Mutate de [Rhythm Plus de mefisme](https://github.com/mefisme/rhythm-plus) (licencia MIT). En la vista Patterns o en el Mixer, **Shift + un toque a Duplicate** da a cada pista elegida una lista corta de patrones de su cadena, en otro orden, que suena en bucle en lugar de la cadena. Los patrones no cambian."],
    """
- **La lista** sale de la semilla, la pista, los ajustes y la cadena de la pista: un ajuste nuevo se oye al momento y volver a su valor devuelve la misma lista; cambiar la cadena sonando rehace la lista con la misma semilla. **Otro toque = otra semilla.**
- **Ajustes:** **Shift + Duplicate mantenido** en la vista Patterns abre la página (melocotón; el valor elegido brillante, los demás tenues): columna 1 **Length** 1-4 y columna 2 Length 5-8; columna 3 **tipo de longitud** (como la cadena / exacta / al azar entre 1 y Length); columnas 4 y 5 **Amount** en ocho pasos (cuántos huecos de la cadena cambian: columna 4 de arriba abajo todo, 7/8, 6/8, 5/8; columna 5 la mitad, 3/8, 2/8, 1/8); columna 6 **Repeats** (sí / no: dos vecinos nunca iguales); columna 7 **Keep slot 1** (no / sí: el primero, el de la cadena). Los **botones de pista** brillantes = las elegidas; con listas sonando, encender una le da su lista y apagarla la devuelve a su cadena. **Duplicate** (u otro botón de vista) cierra la página.
- **Terminar:** **Clear + Duplicate**, en cualquier vista, termina todas las listas; un pad de patrón termina la lista de su pista (y hace lo de siempre). En las vistas de pista, Shift + Duplicate sigue siendo lo del original.
- **La vista Patterns** apaga, en la columna de cada pista que muta, los patrones que no están en su lista; el que suena conserva su color. Con Shift, Duplicate en amarillo (Patterns y Mixer).
- **Con las cadenas de patrones:** una pista que muta toca su lista; las demás siguen sus reglas. Para una pista que muta, **la cadena termina con el último patrón de su lista** (no con el último de la cadena): con escenas encadenadas, la escena cambia cuando las listas terminan.
- **Guardado:** con el proyecto, y **en cada escena** (qué pistas mutan, la semilla y los ajustes): al volver a una escena, sonando o parado desde el Mixer, vuelve la misma lista; una escena guardada sin listas las termina.
""")

sec("nudge-ordenes", "C", "Nudge y órdenes de reproducción",
    ["**Desde RC2.** En la vista Pattern Settings: **pad 26 = Nudge** (mueve el contenido de los pasos elegidos), **pad 27 = orden fractal**, **pad 28 = orden deconstruido**. En todas las pistas, drums incluidos."],
    """
- **Nudge (pad 26, azul), desde RC4.05:** el contenido del tramo elegido (del primer al último paso) se mueve un paso atrás; **Shift + pad 26**, un paso adelante. Lo que sale por un extremo del tramo entra por el otro y **el primer y el último paso no se mueven**. Mueve los pasos completos con su automatización, y en los drums sus valores propios. La vista lo enseña al momento. En las RC movía también el primer y el último paso, y la vista no enseñaba el contenido movido hasta el siguiente Play.
- **Fractal (pad 27):** 1 · 1 2 · 1 2 3 · 1 2 3 4 … hasta el último paso, y vuelve a empezar.
- **Deconstruido (pad 28):** las diagonales de la rejilla: 1 6 11 16 · 2 7 12 13 · 3 8 9 14 · 4 5 10 15 (y lo mismo con 17-32). Los pasos de fuera del patrón se saltan: con 8 pasos, 1 6 2 7 3 8 4 5.
- Los pads 27 / 28 y los cuatro de dirección (29-32) se excluyen entre sí y comparten colores.
- El patrón «termina» (para las cadenas, las escenas y la frecuencia) al acabar el recorrido entero.
- El orden se guarda con el patrón. Borrar el patrón con Clear lo quita.
""")

sec("arpegiador", "C", "Arpegiador (desde RC2)",
    ["**Desde RC2.** En la vista Pattern Settings de una pista de notas: **Shift + pad 25** = arpegiador del patrón encendido / apagado, **Shift + pads 27-32** = su orden (fractal, deconstruido, arriba, abajo, ping-pong, aleatorio), independiente de la dirección del patrón."],
    """
- Con Shift, el pad 25 y los pads 27-32 se ven en amarillo y lo elegido en verde; sin Shift, el pad 25 se ve verde mientras el arpegiador está encendido.
- **Secuencia:** cuando en un paso empiezan dos notas o más, suenan una por paso (al sync rate del patrón) en el orden elegido, sobre las notas ordenadas por altura, mientras dura la nota más larga del acorde. Cada nota dura un paso y lleva su velocity. El random-mutate y las dinámicas del paso no se aplican a esas notas.
- **Entrada:** la primera nota suena como siempre; al mantener otra a la vez empieza el arpegio de las notas mantenidas, una por paso (parado, al tempo del proyecto y al sync rate de la pista; **desde RC2.10**: antes, parado, iba siempre a unos 120 BPM), hasta soltarlas todas. **Con Record se graba el acorde**: el arpegio lo toca después la secuencia.
- **Desde RC4 — paso mantenido y teclado externo:** con el transporte parado, mantener un paso con varias notas las arpegia (antes sonaban a la vez); con el **botón Note de la vista Setup** encendido (apagado de fábrica), las notas que llegan por MIDI al canal de la pista también. **Shift + tecla** en la vista Note = latch: la nota sigue hasta la siguiente pulsación de esa nota, y con el arpegiador sigue arpegiándose.
- **Desde RC4 — orden pulsado:** las notas van en el orden en que se pulsaron, no por altura (los órdenes recorren ese orden); una nota soltada deja su hueco vacío (se salta) y la siguiente ocupa el primer hueco libre. **Random-mutate:** el nivel del paso del acorde se aplica a cada nota del arpegio; en vivo, el del paso en que está la pista.
- **Desde RC2.04:** una nota o un acorde mantenido más de 16 pasos al grabar sigue, ligado, 16 pasos después (el stock lo cortaba en el paso 16).
- Se guarda con el proyecto, por pista y patrón.
- **Shift + pads 17-24** = resolución propia del arpegio (1/4 … 1/32T, en el orden del sync rate; el mismo pad otra vez = la de la pista). Cada nota del acorde dura su propio gate.
- **Drums** (desde RC2): los mismos gestos en el Pattern Settings de un drum; en su vista Preset, mantener varios samples = el arpegio de los samples (el drum salta de uno a otro), a la rejilla del drum en marcha y al tempo parado; con Record se graba (micropaso y sample flip).
- **Gate por pulsación** (vista Micro Step = Gate dos veces, pad 32, por pista): al introducir notas a mano, el tiempo que mantienes el pad es el gate. **Pad 31** = longitud fija (con los dos apagados abre el selector; elegir una longitud la enciende). Un toggle encendido se apaga al pulsarlo otra vez; pulsar el otro cambia de uno a otro.
""")

sec("rollers", "C", "Rollers de micropasos de los drums (desde RC2)",
    ["**Desde RC2.** Filas 1-3 de la vista Note de los drums: mantener un roller hace sonar su drum en cada paso en ese micropaso (dos columnas por drum, micropasos 1-3 y 4-6), en directo; con el transporte parado, al tempo del proyecto."],
    """
- Cada columna es el drum de su cuadro de abajo (con la copia en espejo: columnas 1-4 = drums 4-1, 5-8 = drums 1-4); tenues en el color del drum, encendidos al mantenerlos.
- Varios a la vez se combinan; con la velocity del paso (100 en un paso vacío); con Record se graban en el patrón.
""")

sec("escala-propia", "C", "Escala propia (desde RC2)",
    ["**Desde RC2.** **Shift + Scales** = editor de una escala propia para las pistas de notas: hasta 7 notas sobre la tónica y un **periodo** cualquiera (hasta 24 semitonos) que es la tónica de la siguiente iteración; cada fila de pads es una iteración (dos con 4 notas o menos). Se guarda con el proyecto."],
    """
- Teclado del editor: dos octavas en piano desde la tónica (filas 4 / 3 la primera octava, blancas / negras; filas 2 / 1 la segunda). La tecla más alta pulsada es el periodo (azul), las demás las notas (verdes).
- Vale para tocar, iluminar las notas de la secuencia, cuantizar y el random-mutate. Una escala de stock la apaga; el editor la enciende otra vez.
- **Desde RC4 — Jankó:** en el editor, **Shift + pad 8** enciende la disposición isomórfica Jankó: cada columna sube un tono; las filas van por parejas como en el teclado cromático de stock: la de abajo empieza en la tónica y la de encima es medio tono más grave (C D E F♯… / B C♯ D♯ F…); en la Note ampliada la pareja de arriba es una octava más aguda. **Shift + pad 24** = la disposición anterior (cada fila medio tono más aguda que la de abajo). Cada tipo de acorde tiene la misma forma en cualquier tono; los pads de la tónica, en el color de la tónica. Las 12 notas están en la escala (se iluminan todas, el random-mutate elige cualquiera de su octava). Octave: un toque = medio tono, mantenido = una octava; Shift + Octave sigue transponiendo el patrón. Se guarda con el proyecto. **Desde RC6:** una sola disposición (Shift + pad 8): en la Note ampliada la pareja de arriba repite la de abajo; con una tecla mantenida, Octave mueve solo la pareja a la que no pertenece la tecla; el pad 24 no hace nada.
""")

sec("acordes", "C", "Pantalla de acordes (desde RC4)",
    ["**Desde RC4.** En la **Note ampliada** de Synth 1 / 2 y MIDI 1 / 2, **Shift + pad 8** abre la pantalla de acordes: fila 1 el tipo, fila 2 la inversión y los modificadores, filas 3-4 las fundamentales; cada fundamental toca su acorde mientras se mantiene."],
    """
- **Fila 1:** mayor, menor, 7, m7, maj7, sus4, dim, aum; **Shift + pads 1-7**: sus2, 6, m6, add9, 9, 7sus4, quinta (con Shift amarillos, el elegido blanco; Shift + pad 8 = encendido / apagado).
- **Fila 2:** pads 9-12 la inversión (fundamental, 1.ª, 2.ª, 3.ª; azul), pad 13 voicing abierto, pad 14 la fundamental una octava abajo, pad 15 diatónico (las terceras de la escala del proyecto, también la propia y Jankó), pad 16 latch.
- **Filas 3-4:** las fundamentales, las mismas notas que el teclado de la vista Note (escala, tónica, Octave, Jankó); hasta 6 notas, con la velocity del pad.
- Suena y se graba con Record como notas normales del patrón (se reproduce igual sin la pantalla); el arpegiador arpegia el acorde. El tipo y los modificadores no se guardan.
""")

sec("pareja-estereo", "C", "Parejas estéreo de drums (desde RC4)",
    ["**Desde RC4.** **Mantén Drum 1 y pulsa Drum 2** (o Drum 3 + Drum 4): Drum 1 / 3 suena a la izquierda y Drum 2 / 4 a la derecha con el sample siguiente, los dos con los controles y el patrón de Drum 1 / 3; los knobs de Drum 2 / 4 = apertura estéreo (K2), desafinación (K1) y desviaciones. Se guarda con el proyecto."],
    """
- El mismo gesto deshace la pareja; no con Shift, Clear o Duplicate pulsados, ni en Setup.
- El patrón de Drum 2 / 4 no suena mientras dura la pareja; sus pads y sus notas MIDI lo tocan solo, a la derecha. Elegir otro sample en Drum 2 / 4 fija la distancia entre los dos.
- La tabla de knobs está en la guía por vistas («Vista de pista de un drum»).
""")

sec("carril-extra", "C", "Carril extra de los drums (desde RC6)",
    ["**Desde RC6.** Cada drum tiene **un carril de automatización más**, guardado en los bits libres de cada paso de su patrón (viaja con Duplicate, Nudge y Shift + Play). De fábrica lleva el **pitch cromático** (los pads de la vista cromática graban ahí; el carril de pitch queda para K1); **Record mantenido + un knob** le asigna otro parámetro y **Record mantenido + un pad cromático** lo devuelve al pitch cromático."],
    """
- Knobs asignables: K2, K4, K6, K7 y Shift + K1, K2, K4, K7 (los knobs nuevos del mod sin carril propio). Mientras mantienes Record, el knob asignado se ve blanco (el pitch cromático: Preset parpadea).
- Grabando, girar el knob asignado escribe el paso que suena (un valor por paso); Clear + ese knob a la izquierda borra el carril; Record mantenido + paso (la foto) incluye su valor.
- La asignación se guarda con el proyecto; los valores, con el patrón.
- **Bloqueos de estado:** Record mantenido + 1-16/17-32 en las vistas de un drum cambia entre el carril y los bloqueos de estado (el carril se borra en los 8 patrones). Cada paso guarda un estado con los 14 valores de los knobs nuevos del drum (16 niveles cada uno) o queda dentro de una rampa entre dos estados (micropaso a micropaso). Grabando, los estados que quedan en línea recta se vuelven rampa. Hasta 80 estados por proyecto.
- **Vista de automatización:** la vista Velocity del drum con Shift, o fijada pulsando Velocity otra vez (en los drums, la velocity fija queda en Shift + Velocity): pasos con automatización (pitch, decay, distorsión, EQ, carril extra, estado) en amarillo, rampas en amarillo tenue, marcados en rojo; Shift + paso amarillo = sus valores en los knobs y el sonido hasta soltar Shift (los knobs que mueve, en amarillo); Shift + otro paso = marca (ahí vuelven los valores del proyecto); Clear + paso = borra su automatización y deja el golpe; en bloqueos de estado, mantener un paso lo escucha y tocar otro = una rampa.
- **Desde RC4.02 — grabar con los pads cromáticos:** con Record + Play, cada pad graba un golpe con su tono en su paso (su micropaso y velocity); Shift + Play mueve el tono con su golpe.
""")

sec("modo-muestra", "C", "Modo muestra de las pistas MIDI (desde RC2)",
    ["**Desde RC2.** Un estado nuevo del pad 27 (verde azulado, tras el granular): la pista MIDI toca **un sample del pack de un golpe**, a la altura de la nota (**C3 = nota 60 = como se grabó**), por el filtro, el efecto y el LFO del motor; el VCA se queda abierto y el sample suena entero.",
     "La **vista Note ampliada** (Note dos veces) es el selector: filas 3-4 = 16 samples × 4 páginas (Octave ▼ / ▲: los 64 del pack), filas 1-2 = los pasos; **paso mantenido + sample** = sample flip de ese paso, también en vivo con Record."],
    """
- **Elegir el sample:** en la vista Note ampliada, filas 3-4 = 16 samples del pack; **Octave ▼** = página siguiente, **▲** = anterior (4 páginas, los 64 samples; el botón se enciende si hay más páginas en ese sentido). Tocar un sample = el de la pista (verde azulado) y suena (nota 60). Es el mismo valor que la fuente del granular (Shift + K8 en su página): cambiar uno cambia el otro; la captura se elige desde allí.
- **Sample flip:** filas 1-2 = los 16 pasos de la mitad mostrada (**1-16 / 17-32** = la otra mitad). **Mantén un paso y toca un sample** = ese paso toca ese sample (melocotón; el paso mantenido verde, su sample amarillo); desde RC2.04 también **mantén un sample y toca pasos**; **Clear + paso** = sin flip (verde azulado tenue, el fondo de las filas 1-2). El paso que suena, blanco. Un flip en un paso sin nota no hace nada. **Desde RC4:** un flip en un paso sin nota añade allí la última nota tocada en la pista (60 si ninguna), y los pasos se ven melocotón = nota con flip, verde azulado = nota sin flip, violeta = flip sin nota; borrar la nota de un paso en la vista Note (Clear + paso, o el paso mantenido + su tecla) deja el flip.
- **En vivo:** con **Record + Play**, tocar un sample graba una nota 60 en el paso que suena y su flip.
- **La altura** la dan las notas de la pista (la vista Note normal, el step-drummer, el MIDI de entrada): C3 = como se grabó, una octava arriba = el doble de rápido. Una voz por pista, como un drum: cada nota vuelve a empezar el sample; el note-off no lo corta, suena hasta el final.
- **El VCA abierto:** en este modo la envolvente no cierra el VCA (ganancia, velocity y LFO → nivel siguen); los demás motores, como antes.
- **Estéreo** (desde RC4): el **K7 de la página OSC 1** (WAVE) = la anchura: el sample elegido a la izquierda y el segundo a la derecha (de entrada el siguiente del pack; **Shift + el sample elegido** en el selector = elegir el segundo, se guarda la distancia); la nota dura lo que el más largo; la parte estéreo pasa por el filtro del motor y sigue el VCA, el nivel, el panorama, el mute y el sidechain de la pista. **Shift + sample** = elegirlo sin que suene.
- **Se guarda:** el sample de la pista con los valores del motor (ajustes del aparato); los flips en el patrón: viajan con el patrón y el proyecto. Van en el carril de la automatización de **nivel** de la pista (Mixer): un flip sustituye la automatización de nivel de su paso (la de los demás pasos sigue sonando) y grabar el nivel encima borra los flips de esos pasos.
- Sin el modo muestra, la vista Note ampliada es la de siempre.
""", [fig("Vista Note ampliada de MIDI 1 en modo muestra: pasos arriba, samples abajo.",
          pads={**{n: ("teal", "", True) for n in range(1, 17)}, 4: ("peach", "flip"), 10: ("peach", "flip"), 1: ("white", "suena"),
                **{n: ("grey", "", True) for n in range(17, 33)}, 22: ("teal", "sample")},
          buttons={"MIDI 1": "white", "Note": "white", "Oct ▼": "white", "1-16 / 17-32": "white"}, view="Note")])

sec("matriz-mod", "C", "Matriz de modulación del sinte propio (desde RC2.02)",
    ["**Desde RC2.02.** Con el motor de MIDI 1 / 2 encendido, el **pad 6** de su vista Preset es una página de knobs nueva: **K1-K8 = ocho fuentes** (velocity, nota, azar por nota, LFO 2, envolvente 2, golpe de un drum, posición del patrón, azar por pasos).",
     "La **posición** de cada knob es el **destino** (todos los parámetros de las páginas de knobs, 33, un tramo cada uno, en el color de su página) y, dentro del tramo, la **cantidad**. Knobs lentos: dos clics por paso, 16 pasos por destino."],
    """
- **Fuentes:** K1 velocity, K2 nota (C3 = 0), K3 un valor al azar en cada nota, K4 LFO 2, K5 envolvente 2 (ataque / caída desde cada nota), K6 una caída desde cada golpe de un drum, K7 la posición en el patrón (del primer al último paso), K8 un valor al azar cada N pasos.
- **Con Shift:** K4 = forma (triángulo, sierra, cuadrada, sample & hold, sample & hold suavizado) × velocidad (0,05-20 Hz); K5 = ataque (0 / corto / medio / largo) × caída (20 ms-4 s); K6 = drum 1-4 × caída; K8 = N (1, 2, 4, 8, 16). Su LED en el color de la zona.
- **LEDs:** el knob en el color de la página del destino y el brillo de la cantidad. Mientras giras (y 1,5 s después) los pads enseñan el destino: su página (pads 1-5) y su knob en esa página (pads 9-16 = K1-K8, 17-24 = Shift + K1-K8).
- **Cantidad entera** = la fuente recorre todo el rango del parámetro; se suma al valor guardado al enviarlo (el valor guardado no cambia). Varias fuentes en un destino se suman.
- **Clear + knob** = fuente apagada; **Clear + Shift + knob** = su parámetro al valor inicial; **Clear + pad 6** = todo apagado.
- **Se guarda con los patches del sinte propio** (A14); no con el proyecto ni al apagar el aparato. Sin CC / NRPN. Unas 100-250 actualizaciones por segundo, repartidas entre lo que se mueve en la pista.
""")

sec("saltos", "C", "Secuenciador de saltos de MIDI 1 / 2 (desde RC6)",
    ["Las notas de una pista MIDI hacen saltar el patrón de otra pista al paso que indican."],
    """
- **Desde RC6.** Vista Preset de MIDI 1 / 2: el **pad 26** abre la vista de flip; en la fila 3, **pad 17 = patch flip (PGM seq)** y **pad 18 = step flip** (uno u otro; tocar el encendido lo apaga); con step flip, la **fila 2** son las ocho pistas y un toque elige el destino (sin elegir, el último usado). Con la vista cerrada, en step flip el pad 26 parpadea en el color del destino.
- Mientras apunta, la pista no suena: cada nota, del secuenciador, de los pads o del arpegiador, hace saltar la otra pista en ese mismo paso. Apuntar apaga el motor y encender un motor deja de apuntar.
- Varias notas en un paso: el salto va a uno de sus pasos al azar, todos con la misma probabilidad.
- Vista Note: pads 17-32 = pasos 1-16, Octave ▲ = 17-32; Note ampliada: los 32 pads = pasos 1-32. La escala no cambia nada.
- Con el transporte parado, un pad hace sonar ese paso de la otra pista, sin saltar.
- Se guarda con el proyecto.
""")

sec("fm4", "C", "FM de 4 operadores (desde RC4)",
    ["**Desde RC4.** Una variante del oscilador del sinte propio de MIDI 1 / 2: **pad 24** de la fila de motores (un toque al pad 27), violeta; sus knobs en el **pad 7**.",
     "**K1-K4** = ratio de los operadores 1-4 (con **desafinación fina** en los clics de cada ratio), **K5-K8** = su nivel; **Shift + K1-K4** = a la derecha su ataque, a la izquierda el operador **percusivo** con su propio decay; **Shift + K5** = el **algoritmo** (16; también **manteniendo el pad 7**: los pads 9-24 son los algoritmos, pulsar uno lo elige y suena), **Shift + K6** feedback, **Shift + K7** ruido, **Shift + K8** release (más largo con más velocity)."],
    """
- **Envolventes A/R con sustain fijo:** los operadores sostenidos se quedan arriba mientras se pulsa la nota; los percusivos (según el algoritmo o su Shift + knob a la izquierda) caen aunque se mantenga. El volumen lo dan los operadores (el VCA del motor abierto).
- **16 algoritmos:** 8 clásicos (pila, ramas, dos pilas, órgano…), 4 percusivos (bombo y caja con caída de pitch, metal / hi-hat inarmónico, tom / zap), 2 campanas (ratios inarmónicos) y 2 cuerdas (portadores desafinados). El LED de Shift + K5 en el color de la familia. **Clear + pad 7** = una voz tocable del algoritmo elegido (piano eléctrico, bajo, metales, órgano, bombo, caja, hi-hat, campana…).
- **Brillo:** SHAPE, Env → forma y LFO → forma de la página OSC 1 (y con ellos la ADSR, el LFO, la matriz y los carriles) cambian cuánto modulan los moduladores; la velocity y la altura de la nota también (según el algoritmo, como en un DX7).
- **Sonido:** feedback como el del DX7 (una sierra limpia), operadores casi senoidales, envolventes sin escalones, sin aliasing en notas y ratios altos, las fases a cero en cada golpe de los percusivos y las campanas, legato con el retrigger apagado.
- **Polifonía (desde RC4):** con el modo de voz poly (pad 32 de la vista Preset de la pista), hasta 6 notas, cada una con sus cuatro operadores, sus envolventes y su ruido; una nota soltada suena entera con su release. Cada voz baja según cuántas suenan (una o dos notas, igual; cuatro, a 0,71; seis, a 0,58): los acordes no recortan. **6 voces FM entre las dos pistas**: una pista sola tiene 6; con MIDI 1 y MIDI 2 en FM poly, 3 cada una (**desde RC6:** 6 cada una, 12 en total, calculadas en el otro núcleo del DSP, que no quitan tiempo al resto; si ese núcleo no llega, el límite apaga una voz FM; el FM suena 1,3 ms más tarde que el resto). Si el DSP se va a quedar sin tiempo (muchas voces con releases largos), se apaga la voz soltándose más baja (o la nota mantenida más antigua) antes de que se oiga un traqueteo, y cada 2 s se prueba con una más; Synth 1 y Synth 2 no pierden voces por ello.
- **Sonidos de partida (desde RC4):** con el FM encendido, **mantén el pad 8**: los pads 9-24 son 16 instrumentos (piano, piano eléctrico, órgano, pluck, arpa, marimba, bajo, campana, cuerdas, pad, flauta, clarinete, metales, bombo, caja, hi-hat) en el color de su familia; pulsar uno carga todo el FM de ese sonido y suena la tónica. Un toque al pad 8 abre la página FM; el pad 7 mantenido sigue siendo los algoritmos.
- **Ruido** blanco con la envolvente de un operador, en cualquier algoritmo. La nota, TUNE / FINE, la envolvente de pitch y el vibrato del oscilador, el filtro, el efecto y la matriz siguen valiendo.
- **Clear + knob** = su valor en la voz del algoritmo; **Clear + MIDI 1 / 2** = todo a los valores iniciales. Se guarda con los patches del sinte propio (A14). Sin CC / NRPN. **Desde RC6:** sustituido por el FM de 8 operadores (C, siguiente).
""")

sec("fm8", "C", "FM de 8 operadores (desde RC6)",
    ["**Desde RC6.** Sustituye al FM de 4 operadores en el **pad 24** de la fila de motores: **hasta 8 operadores**, cada uno con una **envolvente como la del DX7** (4 rates, 4 niveles), y **56 algoritmos** (los 16 del FM de 4 operadores, los 32 del DX7 y 8 de 8 operadores). Los patches del FM de 4 operadores se cargan convertidos, con el mismo sonido.",
     "Página FM = **pad 7** (con la fila de motores cerrada): **pads 9-16** = el operador 1-8 (los que usa el algoritmo encendidos: portadores verdes, moduladores azul claro), **pad 3** = la envolvente de pitch (violeta). **K1** ratio (0,5 … 31 o fijo en Hz), **K2** fino, **K3** nivel, **K4** velocity, **K5-K8** rates R1-R4; con Shift **K1** algoritmo, **K2** feedback, **K3** rate scaling, **K4** level scaling, **K5-K8** niveles L1-L4."],
    """
- **Solo los operadores del algoritmo** gastan tiempo del DSP: con 4, unas 10 voces; con 6 (los del DX7), unas 6-7; con 8, unas 5. Polifonía, unísono y glide como antes.
- **Envolvente de pitch** (pad 3): R1-R4 / L1-L4 (L = 50 sin desplazamiento), transposición, ruido y el operador que lo lleva.
- **Se guarda** con los patches del sinte propio (en una ranura extra del mismo banco de la tarjeta, después de sus 8 patches: el banco crece hasta 8 KB) y con el proyecto (en los ajustes de los patrones de Synth 1 / 2). Intercambiar o copiar patches entre packs lleva el FM.
- **Components:** «Send patches» y «Send pack» ya no borran los patches propios ni el FM: el aparato los devuelve a cada banco (no en el pack interno). Leer el pack y mandar un patch no los tocan.
- **Desde RC6: mapa del algoritmo.** Un toque al **pad 7** en la página FM lo fija (mantenido ½ s: mientras lo mantienes): en los pads 9-32 cada fila es una cadena que se lee de izquierda (moduladora) a derecha (portadora), un hueco = no interactúan; el color dice la relación armónica del ratio (verde entero, verde azulado x,5, naranja inarmónico, rojo fijo; violeta el feedback), el brillo el nivel. Un toque elige el operador (todas sus copias laten), **Shift + operador** lo calla mientras se ve el mapa, **mantener uno y tocar otro** enlaza o desenlaza los dos: un **algoritmo propio** guardado con el patch y el proyecto.
- **Shift + pad 7 mantenido** (antes, el pad 7 mantenido; desde la Alpha 7.09, el **pad 8 mantenido**, y Shift + pad 7 ya no hace nada) = los 56 algoritmos en los pads 9-32, en tres páginas con Octave ▼ / ▲; **pad 8 mantenido** = 24 instrumentos (**desde RC6:** sin instrumentos; el pad 8 abre la página FM; los sonidos están como Parches demo de la app) (teclados naranja, bajos azul, leads y metales rojo, pads y cuerdas verde, punteados amarillo, percusión blanco, campanas y efectos violeta); **desde RC6:** Octave ▼ / ▲ con el pad 8 mantenido = una segunda página de 24 (pianos, cuerdas, vientos en verde azulado, sonidos largos) y releases más largos en la primera. En la página FM los pads 17-24 son la fila de motores y el pad 28 (dos osciladores) no hace nada.
- **Desde RC6:** al cargar un instrumento de la lista del pad 8, la página 4 (knobs secuenciables) y Shift + pad 4 (no secuenciables) pasan a los destinos de su familia (teclados, bajos, leads, pads, punteados, percusión, campanas, vientos): por ejemplo, en los teclados Filtro, Resonancia, Env > filtro, Efecto, LFO > tono, Velocidad LFO, Tono y Ganancia. Los valores no cambian; Clear mantenido + Shift + knob sigue devolviendo el de fábrica.
- Sin CC / NRPN. **Voces del DX7:** la app (`hr_app.html`, vista Hacks, **Parches custom** → **Importar DX7…**) convierte un `.syx` de 32 voces o de una en parches custom con este FM.
""")

sec("wavetable", "C", "Wavetable (desde RC6)",
    ["**Desde RC6.** El **pad 21** de la fila de motores (arena) = el oscilador leyendo una **wavetable**: los dos osciladores, el FM / ring / sync entre ellos, el filtro, el VCA, la polifonía y los modos de voz siguen igual.",
     "**Una tabla por patch, de hasta 9 cuadros**, para los dos osciladores; cada uno con su **posición**: **K3** de la página OSC 1 / OSC 2 (WAVE; en la Beta 5.24-5.26, K7), K7 = LFO → posición, Shift + K3 = envolvente → posición. **SHAPE** (K4) y envolvente / LFO → shape (Shift + K4 / Shift + K7) = **warp**, una doblez de la fase."],
    """
- **Tablas Nova:** con la wavetable sonando, **pad 7 mantenido** = las 16 wavetables del sinte de stock (las ondas 14-29: sine table, analogue pulse, analogue sync, digital vocal…) en los pads 9-24, en arena (brillante la que está cargada); un toque llena la tabla con sus 9 cuadros; **Shift** + una tabla cambia solo el cuadro que señala la posición (K3; por el mismo cuadro de esa tabla). También con la fila de motores abierta. La primera vez la tabla viene llena con la 7.ª (digital saw-square).
- **Samples:** **pad 8 mantenido** = los samples del pack en los pads 9-32 (Octave ▼ / ▲ = página); un toque pone **un ciclo** de ese sample **en el cuadro que señala la posición** (K3 de OSC 1): el aparato busca su periodo, lo corta y hace sus versiones de banda limitada (tarda un momento).
- **Escucha:** cada toque en una de las dos listas suena la tónica hasta soltar el pad. Con la wavetable, el pad 27 se ve en arena.
- **Clear + pad 7:** el cuadro que señala la posición vuelve al de su tabla (la tabla Nova que tenía o la de partida).
- **Warp sin aliasing:** con SHAPE lejos del centro, la versión de banda limitada se elige por la parte más rápida de la onda deformada (en los extremos suena algo más apagado).
- **Patches de wavetable en arena** en la lista de patches propios.
- **Sin aliasing en los agudos:** cada cuadro tiene 18 versiones de banda limitada (como las del stock); la de cada nota sale de su altura.
- **Se guarda** con los patches del sinte propio (el relleno del registro) y con el proyecto. Al cambiar de tabla, los cuadros nuevos se copian uno a uno (un momento de mezcla mientras tanto).
""")

sec("master-fx-beta", "C", "Master FX desde RC2: gesto mecánico, Glitch, Digitise y guardado por sesión",
    ["**Desde RC2.** El pad 6 de Master FX es el **Glitch** y el pad 31 un **gesto mecánico** (parada de cinta, scratch…); Digitise gana **K3 = envío momentáneo al delay** y **K4 = envolvente**; los knobs y los huecos de Master FX **se guardan con cada proyecto**."],
    """
- **Pad 6 = Glitch** (sustituye al Vinyl): mantenido, fijado, asignable a los huecos y al secuenciador de efectos como los demás efectos; sus K1-K4 son los del Glitch.
- **Pad 31 = gesto mecánico:** al pulsar, el audio se frena hasta parar; al soltar, arranca. **K1** = movimientos por gesto (1-8), **K2** = tipo, mezclado de forma continua y en colores (parada de cinta → baby scratch → tear → back spin → rattle), **K3** = tiempo de parada, **K4** = tiempo de arranque.
- **Digitise:** K1 muestreo, K2 bits, **K3 = envío al delay mientras mantienes el pad 4** (todas las pistas; al soltar vuelven sus envíos), **K4 = envolvente de la cantidad** (a la derecha: de entero a limpio; a la izquierda: crece).
- **Por sesión:** los 20 knobs de la fila superior, la asignación de los huecos de la fila inferior y el ataque / release del compresor master se guardan al guardar el proyecto y vuelven al cargarlo. Un proyecto que no los tiene (antiguo o nuevo) deja el aparato como esté. Los efectos fijados no se guardan.
""")

sec("efectos-master-fx", "D", "Efectos de Master FX",
    ["Gater, Auto-Filter LP / HP, Digitise, Phaser y Glitch sobre la salida master, con 4 parámetros cada uno."],
    """
| Pad | Efecto | K1-K4 |
|---|---|---|
| 1 | Gater | división, profundidad, ancho, suavizado |
| 2 / 3 | Auto-Filter paso bajo / alto | velocidad, profundidad, resonancia, frecuencia central |
| 4 | Digitise | reducción de muestreo, reducción de bits, envío al delay (K3), envolvente de la cantidad (K4; desde RC4.02: arreglada, en RC4 no arrancaba) |
| 5 | Phaser | velocidad, profundidad, realimentación, mezcla |
| 6 | Glitch (en RC0.9, el Vinyl) | velocidad, repetición, retraso, caos / sobrecarga |

- Mantener = activo; Shift = fijado. El brillo de los LED de los knobs enseña el valor.
""")

sec("vca-vcf", "D", "VCA-VCF de las pistas MIDI",
    ["Filtros DJ / LP / HP 12 y 24 dB / paso banda / notch, efectos (saturación, plegado, wavefold, ring, comb, chorus), VCA con ADSR y LFO."],
    """
- Cadena por voz: VCA → efecto → filtro, o filtro → VCA → efecto (pad 29).
- Filtro de estado variable con seguimiento de la nota; LP / HP de 24 dB = dos etapas.
- VCA con ADSR, velocity, ganancia hasta +18 dB con saturación suave.
- LFO de siete formas (triángulo por defecto; página 5, Shift + K8) hacia nivel, filtro, tono, forma y morph.
- Los valores por defecto dejan pasar la entrada limpia.
""")

sec("osciladores", "D", "Osciladores y parafonía",
    ["Morph continuo seno → triángulo → sierra → cuadrada, wavefold / pendiente / ancho, segundo oscilador con FM, ring, sync suave y modos bit a bit; dos notas parafónicas."],
    """
- **OSC 1:** WAVE es un morph continuo (0 seno, 42 triángulo, 84 sierra, 126 cuadrada); SHAPE (centro = la forma pura): en el seno y el triángulo, a la derecha del centro los pliega (wavefold, hasta ×8; a la izquierda nada); en la sierra curva la rampa (izquierda: sube rápido y se aplana; derecha: empieza plana y sube al final; **desde RC4:** de sierra normal a la izquierda del todo a **supersaw** de 7 sierras a la derecha del todo, y en el triángulo, a la izquierda del centro, **rampas exponenciales**); **desde RC4: menos aliasing** (la sierra, las sierras de la supersaw y la cuadrada / el pulso con PolyBLEP: en las notas agudas, unos 40 dB menos de tonos ajenos a la nota; **arreglo de RC4.08 y la Beta 5.28:** el pulso con un ancho distinto del 50 % tenía sin corregir el flanco de subida; el wavefold limita su amplificación en las notas agudas: ×6,7 en la nota 72, ×3,9 en la 84, ×2,4 en la 96; **desde RC6:** BLEP de 4 muestras, unos −87 dB por debajo de 8 kHz; con un oscilador, **sub-oscilador y ruido** en K5 / K6 (Shift = envolvente) y LFO → sub / ruido en K8 / Shift + K8); en la cuadrada cambia el ancho del pulso (centro 50 %, hacia los extremos un pulso estrecho, del 3 % al 97 %). Con WAVE entre dos formas actúa sobre las dos. Envolvente y LFO mueven tono, forma y morph.
- **OSC 2 (pad 28):** su propio TUNE / FINE / WAVE / SHAPE; MIX, FM (OSC 2 → fase de OSC 1), RING y BITSYNC (sync suave cada N ciclos, xor, or, nor, and, nand; **desde RC6:** sync clásico (OSC 2 vuelve a empezar en cada ciclo de OSC 1; dentro de la zona, OSC 2 sube hasta unos 32 semitonos), el bitwise con un paso bajo suave, FM con centro: derecha OSC 2 → OSC 1, izquierda OSC 1 → OSC 2, los extremos 50 / 50, y el antialias de OSC 1 con el FM).
- **Parafonía:** una nota = unísono; dos = una por oscilador (**desde RC2**: con un oscilador la última nota manda; al soltarla vuelve la anterior).
""")

sec("va-drum", "D", "Motor VA-drum",
    ["Oscilador pensado para percusión: VCA de un disparo, envolventes de decay propias para pitch (knob Sustain) y filtro (knob Release), ruido blanco y valores aleatorios en lugar del LFO."],
    """
| Knob | En VA-drum |
|---|---|
| Ataque / Decay | ataque y decay del VCA (de un solo disparo) |
| Sustain | decay de la envolvente de pitch |
| Release | decay de la envolvente de filtro |
| Velocidad del LFO | nivel de ruido blanco |
| LFO → destino | valor aleatorio por bloque hacia ese destino |

- Pad 31: la velocity también fija el nivel de las envolventes de pitch y filtro.
- *Bombo:* seno, Decay ~70, Sustain ~30, Env → tono a la derecha. *Caja:* más ruido, Decay corto, paso banda.
""")

sec("granular", "D", "Sinte granular",
    ["Hasta **16 granos por pista** desde cualquier sample del pack o la captura, con interpolación y ventana.",
     "K1 tono, K2 posición, K3 scan / freeze, K4 tamaño, K5 densidad, K6 zona, K7 LFO → posición, K8 envolvente → posición; Shift: fino, dispersiones, reverso, ventana, slicer (o stretch, desde RC2), LFO → tamaño, fuente."],
    """
Estado **magenta** del pad 27; **pad 2** de la fila de páginas = página del granular.

| Knob | Solo | Con Shift |
|---|---|---|
| K1 | Tono, ±24 semitonos | Fino, ±1 semitono |
| K2 | Posición en el sample | Dispersión de la posición |
| K3 | Scan: centro = congelado, derecha avanza, izquierda retrocede | Desde RC4: bipolar, izquierda = probabilidad de grano al revés, derecha = dispersión del tono (±24 st). Antes de RC4: probabilidad de grano al revés |
| K4 | Tamaño del grano, 5-500 ms | Desde RC4: dispersión estéreo (cada grano a un lado; el panorama de la pista decide la proporción). Antes de RC4: dispersión del tono (±12 st) |
| K5 | Densidad, 1-16 granos solapados | Ventana: rectangular → triangular → percusiva |
| K6 | Longitud de la zona del scan | Modo de nota: tono / slicer / stretch (stretch desde RC2) |
| K7 | LFO → posición | LFO → tamaño |
| K8 | Envolvente → posición | **Fuente**: sample 1-64 del pack, a la izquierda la captura. **Desde RC2:** recorrido largo por cinco zonas: la captura (rojo) y el sample que tiene ahora Drum 1 (naranja), 2 (amarillo), 3 (violeta) y 4 (verde azulado); queda fijado aunque el drum cambie de sample; blanco tenue = ningún drum tiene ya ese sample |

- **Modo tono:** la nota cambia la altura de los granos; con dos notas se reparten entre las dos.
- **Modo slicer:** la nota elige una de 16 porciones del sample.
- **Modo stretch (desde RC2):** el tramo de K2 al final del sample dura **K3** pasos (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48 o 64; el LED de K3 lo enseña) a cualquier tempo, sin cambiar el tono, y vuelve a empezar alineado con el inicio del transporte; las notas cambian el tono como en el modo tono. Con el transporte parado se queda quieto. K7 / K8 casi no actúan en este modo.
- Pasa por el VCA-VCF de la página 1. Comparte los valores guardados con la página del oscilador.
""", [fig("Página del granular (pad 2, motor magenta).", pads={2: ("green", "Gran."), 27: ("magenta", "Motor")},
          knobs={1: "Tono", 2: "Posición", 3: "Scan", 4: "Tamaño", 5: "Densidad", 6: "Zona", 7: "LFO→pos", 8: "Env→pos"}, buttons={"MIDI 1": "orange"}, view="Granular")])

sec("glitch-dsp", "D", "Motor del Glitch",
    ["Una cabeza de cinta sobre un búfer circular estéreo del master (2,7 s): velocidad variable, repeticiones con fundidos, caos."],
    """
- El master se graba sin parar en un anillo estéreo de 2,7 s.
- Al pulsar, la cabeza empieza en «ahora − retraso» con una entrada gradual corta.
- Velocidad negativa = hacia atrás; cerca de 0 = frenada de cinta.
- Repetición: al acabar cada segmento vuelve a su inicio; al máximo, retraso continuo sin fundidos.
- Caos: saltos aleatorios atrás, silencios y cambios de sentido.
- Sobrecarga (K4 en la mitad de arriba, desde RC0.2): imita lo que se oyó al cargar de verdad la memoria de samples del DSP (SC35DB): en cada bloque de 32 muestras, con una probabilidad que sube con K4, el bloque «llega tarde» (la cabeza vuelve 32 muestras y, en el siguiente bloque tarde, recupera); desde K4 ≈ 96 la cabeza además frena hasta 0,43 ×. Es una simulación: no carga el DSP, así que el secuenciador, el reloj MIDI y el resto del audio no se ven afectados.
""")

sec("drums-dsp", "D", "DSP de los drums",
    ["Ring mod, envolventes de tono y filtro, LFO, filtros DJ / paso banda / notch / comb (ya no desde RC6) / tilt, bitcrush, start point, distorsiones y sidechain entre drums."],
    """
- Filtro de estado variable por drum (DJ, paso banda, notch), comb con realimentación (ya no desde RC6) y el EQ tilt de stock.
- Ring mod con oscilador propio, LFO trémolo / vibrato, distorsión suave / dura / plegada, bitcrush.
- **Sidechain entre drums:** Shift + FX y Octave ▼: páginas de ducking por drum (filas 3-4) y qué drum dispara (fila 1, pads 5-8). **Desde RC2:** los pads 1-4 de la fila 1 = Synth 1, Synth 2, MIDI 1, MIDI 2 como disparo (cada nota de su patrón).
""")

sec("entradas", "D", "Entradas de audio y retornos",
    ["Entrada de línea (normal o invertida) como fuente de los sintes; retornos de reverb / delay por las tiras 3 / 4 con realimentación."],
    """
- Los sintes pueden usar la entrada 1 / 2 (o invertidas) en lugar del ruido (A6).
- Con los retornos del Setup en las tiras 3 / 4, los envíos de esas tiras vuelven a mandar el retorno, ya procesado por el VCF / FX de la pista, al reverb y al delay.
""")

# ===== E. Miscelánea
sec("guardado", "E", "Qué se guarda y dónde",
    ["Patrón, proyecto, pack y ajustes del aparato: qué va en cada sitio, cómo asegurarte de que se guarda y qué se pierde al apagar, en el capítulo «Datos» de la guía por vistas."],
    """
| Qué | Dónde |
|---|---|
| Knobs nuevos de drums, huecos de Master FX, fuente de los sintes, reverb / delay | El proyecto |
| Motor de las pistas MIDI (pad 27, granular, secuenciador), valores de las páginas 1-2, step-drummer activado | Ajustes del aparato |
| Notas y fila de pitch del step-drummer, valores del secuenciador de efectos | El patrón |
| Capturas sustituidas en drums | El pack, al guardar (A8) |
| OSC 2, MIX, FM, RING, parámetros con Shift del granular, efectos fijados, song pointer | No se guardan |
""")

sec("pack-interno", "E", "El pack de la memoria interna: solo lectura",
    ["Nada del mod escribe ni borra en el pack de la memoria interna del Circuit (el primero de la vista de packs). Se puede leer de él y copiar desde él a un pack de la tarjeta, pero no al revés."],
    """
- **Se niega** (el LED de Save se enciende en rojo 1,5 s): guardar el sample capturado con el proyecto, intercambiar o copiar samples y patches hacia el pack interno, guardar patches del sinte o del sinte propio en él, copiar proyectos a él y borrarlo desde la vista de packs.
- **Funciona:** tocar y cargar lo que hay en el pack interno, y copiar de él a un pack de la tarjeta (Duplicate + A en el pack interno, cargar el otro pack, Duplicate + B).
- **No cambia:** los guardados del propio aparato (Save de un proyecto). Lo que el mod guarda dentro del proyecto (cadenas, Master FX por sesión…) va dentro de ese guardado normal, también en la memoria interna. Aun así, con las versiones que no acaban en «S» es mejor no usar la memoria interna para proyectos: es lo que pide el instalador.
- Las versiones «S» no escriben nada por su cuenta en ninguna memoria.
""")

sec("instalar", "E", "Instalar y volver atrás",
    ["`rc_uploader.html` parchea en el navegador el firmware oficial de Novation y lo envía por Web MIDI; solo acepta el firmware oficial 1.2.1. Recuperación: Scales + Preset + Note al encender."],
    """
0. **Sin compilar:** `tools/rc_uploader.html` parchea el firmware oficial ([descarga de Novation](https://components.novationmusic.com/api/v2/firmwares/168/file)) en el navegador y lo envía. Elige RC4, RC4S (o las anteriores RC2.11 / RC2.11S, RC2.10 / RC2.10S, RC2.09 / RC2.09S, RC2.08 / RC2.08S, RC2.06 / RC2.06S, RC2.05 / RC2.05S, RC2.04 / RC2.04S, RC2.02 / RC2.02S, RC2.01 / RC2.01S, RC2 / RC2S, RC0.9 / RC0.9S) u «Oficial».
1. Abre `tools/ct_uploader.html` en Chrome y conecta el Circuit Tracks por USB.
2. Elige el `.syx` de `firmware/<versión>/`: el uploader comprueba su SHA-256.
3. Envía. El bootloader de Novation no se modifica.
- **Volver atrás:** envía otra versión o el firmware oficial. Si el aparato no arranca: mantén **Scales + Preset + Note** al encender (modo de recuperación del bootloader).
- **App de la tarjeta y del aparato** ([en el navegador](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) o [`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip), vista **Hacks · Circuit Tracks**): packs, sintes, samples, parches custom, patrones y presets de CC, con la microSD o por USB; vista previa de las ocho pistas, exportar al ordenador, y snapshot y restauración del aparato. Uso: guía, apéndice.
- **App Hacks + Remix** ([en el navegador](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) o [`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)): samples, patrones (del Tracks al Rhythm, la nota más grave de cada paso) y parches FM de 8 operadores entre tarjetas del Circuit Tracks y del Circuit Rhythm, carpetas y snapshots.
- En la rama RC los `.syx` no se publican: se generan con `tools/patch_official.py` a partir del firmware oficial.
- **RC4** (versión candidata 4, marca `RC4`) = SC48.6 = RC2.11 + todo lo marcado **desde RC4** en este manual: lo de las betas 3.1-3.43 (resonancia del filtro master en Shift + Octave y filtro apagado con Shift + pad 25, granular en estéreo, LFO a tempo, destinos de la página 4 y foto con Record, motores en el pad 27, supersaw, FM de 4 operadores, el sinte propio guardado con el proyecto, modo General MIDI de los drums, Jankó, pantalla de acordes, fusión USB, polifonía y modos de voz con su limitador, modo muestra en estéreo, PolyBLEP, parejas estéreo de drums, curva de velocity, metrónomo en el cue, 128 patches propios, knobs no secuenciables, modificadores del arpegio, latch…) y sus arreglos (Synth 1 / 2 ya no callan con un acorde poly del sinte propio). Gran parte está sin probar en el aparato: úsala con una copia de la SD.
- **RC2.11** (ficheros y marca `R211`) = RC2.10 + un arreglo: el **editor de CC** de las pistas MIDI ya no deja knobs muertos al descartar un cambio; al guardar sale a la vista Preset.
- **RC2.10** (ficheros y marca `R210`) = RC2.09 + un arreglo: el **arpegiador con el transporte parado** (las notas mantenidas) iba siempre a unos 120 BPM; ahora sigue el tempo del proyecto.
- **RC2.09** (ficheros y marca `R209`) = RC2.08 + un arreglo: el **inicio del sample de los drums** (Shift + K3 a la izquierda) cubre ahora todo el sample; antes llegaba al final a un cuarto del recorrido del knob y más allá el golpe no sonaba. Los proyectos que ya usaban el inicio lo tienen 4 veces más cerca del principio.
- **RC2.08** (ficheros y marca `R208`) = RC2.06 + dos arreglos (RC2.07 no se publicó aparte): con la **longitud fija** de la vista Micro Step, el selector ya no deja sus luces al elegir y la longitud se pone en toda nota introducida a mano (los acordes, y aunque se suelte antes el paso o la nota); un **teclado externo** por el canal de MIDI 1 / 2 toca su sinte propio (antes solo se grababa).
- **RC2.06** (ficheros y marca `R206`) = RC2.05 + un arreglo: dos pads de la misma nota mantenidos a la vez (los pads 17 y 32, el mismo do) dejaban la nota sonando hasta volver a tocarla; ahora el segundo la vuelve a atacar y se para al soltar.
- **RC2.05** (ficheros y marca `R205`) = RC2.04 + un arreglo: cambiar la escala propia con el transporte en marcha podía colgar el aparato (una nota que no estaba en el teclado escribía la luz de su pad fuera de su sitio); ahora esas notas no encienden pad.
- **RC2.04** (ficheros y marca `R204`) = RC2.02 + tres arreglos: la cuenta atrás sigue el tempo del proyecto (RC2.03, que no se publicó aparte); las notas grabadas de 16 pasos o más ya no se cortan a 16 pasos (siguen ligadas hasta soltarlas, también las del arpegiador); en el selector de samples del modo muestra, mantener un sample y tocar pasos = el flip de esos pasos.
- **RC2.02** (ficheros y marca `R202`) = RC2.01 + todo lo marcado **desde RC2.02**: la matriz de modulación del sinte propio, el teclado partido con cualquier par de pistas de notas y el LFO con triángulo por defecto y sample & hold suavizado (lo de la Beta 3.0).
- **RC2.01** (ficheros y marca `R201`) = RC2 + el sample capturado antes del filtro master (el filtro le afecta al sonar; la captura graba la mezcla sin el filtro).
- **RC2** (versión candidata 2, marca `RC2`) = SC44 = RC0.9 + todo lo marcado **desde RC2** en este manual: lo de las betas 1.0-1.30 (gesto mecánico y Glitch en el pad 6, Digitise K3 / K4, Master FX por sesión, knobs del sidechain y del compresor, frecuencia, dinámicas y random-mutate por paso, cadenas de patrones y escenas, Nudge y órdenes de reproducción, patches del sinte propio, arpegiadores, rollers, escala propia, cuenta atrás, modo cue, sidechain desde las pistas de notas, cuantizar, formas del LFO, modo muestra…) y sus arreglos. Gran parte está sin probar en el aparato: úsala con una copia de la SD.
- **RC0.9** (décima versión candidata) = RC0.8 + el pack de la memoria interna, de solo lectura para el mod; RC0.8 = RC0.7 + un arreglo (los knobs de pitch del step-drummer conservan su valor: desde RC0 cada giro escribía solo su incremento); RC0.7 = RC0.6 + dos arreglos (el step-drummer, el secuenciador de efectos y el stretch siguen el patrón de su propia pista, antes el de otra; el knob selector del secuenciador de efectos, más lento); RC0.6 = RC0.5 + dos arreglos (el LFO del Auto-Filter y del Phaser arranca al activar el efecto; el blanco tenue de Clear ya no pulsa); RC0.5 = RC0.4 + el sample capturado delante de los efectos de Master FX; RC0.4 = RC0.3 + los arreglos de SC38.2-SC38.6; RC0.3 = SC38, RC0.2 = SC37.5, RC0.1 = SC37.4, RC0 = SC36.2.
- **Versión más segura:** RC4S (ficheros y marca `RC4S`; antes RC2.11S, RC2.10S, RC2.09S, RC2.08S, RC2.06S, RC2.05S, RC2.04S, RC2.02S, RC2.01S, RC2S) = RC4, pero todo lo que el mod pediría escribir o borrar en la tarjeta o en la memoria interna se rechaza (el LED de Save se pone rojo): no hacen nada guardar la captura con el proyecto (A8), los intercambios y copias de samples y patches entre packs, los patches del sinte propio, guardar el patch del sinte, copiar proyectos ni borrar packs; los guardados del original (proyectos, patches, ajustes) sí. Las anteriores: RC0.9S = RC0.9 sin esas funciones. **Haz una copia de la SD antes de instalar** cualquier versión.
- Novedades y arreglos de cada versión: [`docs/CHANGELOG.md`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/blob/main/docs/CHANGELOG.md).
""")

sec("herramientas", "E", "Herramientas de desarrollo y diagnóstico",
    ["Builders reproducibles, emuladores ARM / DSP con pruebas por rutas reales, `verify_builds.py`, diagnóstico remoto por USB (`ctremote.py`)."],
    """
- `tools/build_scNN.py`: cada versión se construye desde el firmware oficial; `verify_builds.py` comprueba que todas dan el mismo SHA-256.
- `tools/emu_*.py`: pruebas en emulación (Unicorn para el ARM, dsp56300 para el DSP).
- `tools/ctremote.py` + `rdiag`: el PC lee memoria, elementos de la tarjeta y la captura del aparato por SysEx. Solo en las builds de diagnóstico y en SC35 / SC36: **SC36.1, SC36.2, las RC (RC0 … RC2 y sus versiones más seguras) y las betas no lo llevan**, para no tocar el protocolo USB.
- `docs/NOTAS.md`: mapa técnico de todo lo descubierto.
""")

sec("tablas-midi", "E", "Tablas MIDI",
    ["Motor MIDI: CC 74/71/79/73/75/70/72/91/59/26/27/20/21/37/39/30/31/52/54 + NRPN 0:76 y 4:x; drums NRPN 5-8:1-14; Master FX NRPN 9:0-19 (canal 16)."],
    """
### Motor de las pistas MIDI — canal de la pista

| Valor | Mensaje | Valor | Mensaje |
|---|---|---|---|
| Filtro | CC 74 | TUNE | CC 26 |
| Resonancia | CC 71 | FINE | CC 27 |
| Env → filtro | CC 79 | WAVE | CC 20 |
| Ataque | CC 73 | SHAPE | CC 21 |
| Decay | CC 75 | TUNE 2 | CC 37 |
| Sustain | CC 70 | FINE 2 | CC 39 |
| Release | CC 72 | WAVE 2 | CC 30 |
| Efecto | CC 91 | SHAPE 2 | CC 31 |
| Gain | CC 59 | MIX | CC 52 |
| Velocidad LFO | NRPN 0:76 | RING | CC 54 |

El resto, NRPN MSB 4 con LSB = código (4, 12, 13, 15, 16, 21-26, 32, 33).

### Drums — NRPN MSB 5 / 6 / 7 / 8 = Drum 1-4
LSB 1 env. de tono, 2 ring (frecuencia), 3 LFO, 4 velocidad LFO, 5 env → corte, 6 resonancia, 7 forma de la envolvente, 8 ring (cantidad), 9 modo de filtro, 10 inicio (0-120; antes 0-15), 11 bitcrush, 12 tipo de distorsión, 13 corte (0-120), 14 ataque.

### Master FX — canal 16, NRPN MSB 9
LSB = 4 × conjunto + knob: Gater 0-3, Auto-Filter 4-7, Digitise 8-11, Phaser 12-15, Glitch 16-19 (en RC0.9, Vinyl).
""")


# ---------------------------------------------------------------------------------------------------- languages
UI_ES = dict(
    md_title="Glosario de funciones — CIRCUIT-HACKS ({v})",
    md_intro="Circuit Tracks con el firmware oficial 1.2.1 (build 4486) parcheado. Lo que no aparece aquí funciona como en el aparato original. "
             "**Las funciones viven ahora en el manual por vistas, la [guía por vistas](GUIA.md)** (en color: [guia.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html)): cada una es un apartado del capítulo de la vista donde se usa. Este es el **glosario**: todas las funciones con los grupos de la antigua lista de características, cada una enlazada con su apartado. Los CC / NRPN, en la [referencia MIDI](MIDI.md). English version: [`docs/MANUAL.en.md`](MANUAL.en.md).",
    conventions="**Convenciones:** pads 1-32 de arriba-izquierda a abajo-derecha (fila 1 = 1-8 … fila 4 = 25-32); knobs K1-K4 arriba, K5-K8 abajo; «Shift + X» = mantener Shift.",
    index="Índice",
    html_title="Glosario de funciones — CIRCUIT-HACKS",
    cover="Glosario de funciones del mod para Circuit Tracks",
    cover_fw="Firmware oficial 1.2.1 (build 4486) + {v}",
    html_conv="<strong>Convenciones.</strong> Pads 1-32 de arriba-izquierda a abajo-derecha (fila 1 = 1-8 … fila 4 = 25-32). Knobs K1-K4 arriba y K5-K8 abajo. «Shift + X» = mantener Shift mientras se usa X. "
              "Los colores de los diagramas son aproximados; un pad tenue se dibuja translúcido. Lo que no aparece aquí funciona como en el aparato original (consulta el manual oficial de Novation).",
    toc="Glosario",
    other='<p class="lang"><a href="en.html">English version</a> · <a href="guia.html"><strong>Guía por vistas (el manual)</strong></a> · <a href="midi.html">Referencia MIDI</a></p>',
    moved="**Las funciones viven ahora en el manual por vistas.** Cada una es un apartado del capítulo de la [guía por vistas](guia.html) donde se usa, con sus dibujos y sus animaciones. Esta página es el glosario: la lista de funciones con los grupos de la antigua lista de características; cada título lleva a su apartado de la guía y nombra su capítulo.",
    footer="CIRCUIT-HACKS {v} · Este mod no está afiliado a Novation. Circuit Tracks es una marca de Focusrite Audio Engineering Ltd.",
    features="Características ({v})",
    features_manual="**Las funciones viven ahora en el manual por vistas**: cada una es un apartado del capítulo de la vista donde se usa. Esta lista es el **glosario**, con los grupos de la antigua lista de características; cada título lleva a su apartado. Manual de uso: [guía por vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html) ([`docs/GUIA.md`](docs/GUIA.md)) · [referencia MIDI](docs/MIDI.md) · este glosario: [en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/index.html) · [en texto](docs/MANUAL.md) · **guía en palabras sencillas, ilustrada** ([web](https://ghillermo.github.io/CIRCUIT-HACKS-RC/sencilla.html), [PDF](https://ghillermo.github.io/CIRCUIT-HACKS-RC/sencilla.pdf); primer borrador de [reddit.com/u/luxurysoft1337](https://www.reddit.com/user/luxurysoft1337/), [su guía original](https://files.catbox.moe/xgogqy.pdf)). Novedades y arreglos de cada versión: [`docs/CHANGELOG.md`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/blob/main/docs/CHANGELOG.md). Lo marcado **desde RC2** es nuevo en RC2 / RC2S (no está en RC0.9).",
)
LANGS = {"es": dict(md="docs/MANUAL.md", html="index.html", lang="es"), "en": dict(md="docs/MANUAL.en.md", html="en.html", lang="en")}
PAGES = "https://ghillermo.github.io/CIRCUIT-HACKS-RC/"                                   # GitHub Pages of the public repository (branch gh-pages)
PAGES_URL = {"es": PAGES + "guia.html", "en": PAGES + "guide.html"}   # (2026-11-15) the README's colour-manual links: the manual by views (index.html / en.html = the glossary)
CUR = dict(S=S, GROUPS=GROUPS, UI=UI_ES, lang="es")


def english():
    """The sections with the English text of tools/manual_en.py (figures translated through its LABEL table)."""
    import manual_en as EN
    out = []
    for s_ in S:
        title, summary, detail, caps = EN.SEC[s_["id"]]
        assert len(caps) == len(s_["figs"]), s_["id"]
        tr = lambda t: EN.LABEL.get(t, t)
        figs = [dict(f, caption=c, view=tr(f["view"]), pads={n: (v[0], tr(v[1])) + tuple(v[2:]) for n, v in f["pads"].items()},
                     knobs={k: tr(v) for k, v in f["knobs"].items()}) for f, c in zip(s_["figs"], caps)]
        out.append(dict(s_, title=title, summary=summary, detail=detail.strip("\n"), figs=figs))
    assert set(EN.SEC) == {s_["id"] for s_ in S}
    return dict(S=out, GROUPS=[(g, EN.GROUPS[g]) for g, _ in GROUPS], UI=EN.UI, lang="en")


def use(lang):
    CUR.update(dict(S=S, GROUPS=GROUPS, UI=UI_ES, lang="es") if lang == "es" else english())


# ---------------------------------------------------------------------------------------------------- outputs
def numbered():
    out, cnt = [], {}
    for s_ in CUR["S"]:
        cnt[s_["group"]] = cnt.get(s_["group"], 0) + 1
        out.append((f'{s_["group"]}{cnt[s_["group"]]}', s_))
    return out


def anchor(code, s_): return f'{code.lower()}-{s_["id"]}'


def md_inline(t):
    return t


def beta_only(sid):
    """(docset) a feature of the beta only: its title (or the start of its summary) carries the beta's mark; judged on the Spanish source"""
    import docset
    s_ = next(x for x in S if x["id"] == sid)
    return docset.titled(s_["title"]) or docset.titled(" ".join(s_["summary"])[:60])


def set_version():
    """(2026-11-15) the version a page of docset's sets names: the rc set its release candidate (make_guide.RCNOW), the beta set the beta
    (make_guide.YBETA); outside the sets (the markdown) VERSION"""
    if SET in ("rc", "beta"):
        import docset
        return docset.rc_name() if SET == "rc" else docset.beta_title()
    return VERSION


def visible(sid):
    """the feature is in the set being written (the RC's set leaves out the beta's own features)"""
    return not (SET == "rc" and beta_only(sid))


def write_md():
    """(2026-11-15: the manual by views) docs/MANUAL.md / MANUAL.en.md = the glossary: every feature under the old groups, linking to its
    section in the guide (docs/GUIA.md); the old anchors (a1-atajos) and the section ids stay"""
    import make_guide as G
    lang = CUR["lang"]
    U = CUR["UI"]
    out = [f"# {U['md_title'].format(v=VERSION)}", "", U["md_intro"], "", U["conventions"], ""]
    out += G.glossary_md(lang, lambda sid: G.GUIDE_MD[lang], old_anchor=True)
    use(lang)
    (ROOT / LANGS[lang]["md"]).write_text("\n".join(out), encoding="utf-8", newline="")


def inline(t):
    t = html.escape(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


SET, OUT = None, "docs/manual"                  # (docset.py) the set being written ("rc": the beta's own parts left out) and where


def md2html(text):
    if SET:
        import docset
        text = docset.rc(text) if SET == "rc" else docset.beta(text)
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("### "):
            out.append(f"<h4>{inline(l[4:])}</h4>"); i += 1
        elif l.startswith("#### "):                                    # (2026-11-15) a subheading of one (the guide's arpeggio modifiers)
            out.append(f"<h5>{inline(l[5:])}</h5>"); i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>")
            for r in rows[2:]: out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            out.append("</tbody></table>")
        elif l.startswith("- "):
            out.append("<ul>")
            while i < len(lines) and lines[i].startswith("- "): out.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            out.append("</ul>")
        elif re.match(r"\d+\. ", l):
            out.append("<ol>")
            while i < len(lines) and re.match(r"\d+\. ", lines[i]): out.append(f"<li>{inline(re.sub(r'^\\d+\\. ', '', lines[i]))}</li>"); i += 1
            out.append("</ol>")
        elif l.strip() == "":
            i += 1
        else:
            out.append(f"<p>{inline(l)}</p>"); i += 1
    return "\n".join(out)


CSS = """
:root { --bg:#f6f4ef; --fg:#1d1d1f; --muted:#5b5f66; --card:#ffffff; --accent:#ff6a13; --line:#e1ddd3; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#121315; --fg:#ececec; --muted:#a3a8ae; --card:#1c1d20; --line:#2c2e33; } }
:root[data-theme="dark"] { --bg:#121315; --fg:#ececec; --muted:#a3a8ae; --card:#1c1d20; --line:#2c2e33; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.55 "Helvetica Neue", Arial, sans-serif; }
header.cover { background:#17181b; color:#fff; padding:56px 24px 40px; text-align:center; }
header.cover h1 { font-size:40px; margin:0 0 8px; letter-spacing:.5px; } header.cover p { color:#c9cdd2; margin:4px 0; }
header.cover .bar { height:6px; width:180px; margin:18px auto 0; background:linear-gradient(90deg,#ff3b30,#ff8a00,#ffd23f,#3ddc5a,#00c2a8,#2f7bff,#8e5cff,#e040fb); border-radius:3px; }
main { max-width:980px; margin:0 auto; padding:24px 16px 64px; }
nav.toc { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px 22px; }
nav.toc h2 { margin-top:0; } nav.toc ol { padding-left:20px; } nav.toc a { color:var(--fg); }
h2.group { margin-top:48px; padding-bottom:6px; border-bottom:3px solid var(--accent); }
section.feat { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:20px 24px; margin:22px 0; }
section.feat h3 { margin-top:0; } section.feat .code { color:var(--accent); font-weight:bold; margin-right:6px; }
.summary { color:var(--muted); border-left:4px solid var(--accent); padding-left:12px; }
figure { margin:16px 0; } figure svg { width:100%; height:auto; border-radius:14px; } figcaption { color:var(--muted); font-size:14px; margin-top:6px; text-align:center; }
table { border-collapse:collapse; width:100%; margin:12px 0; font-size:14.5px; display:block; overflow-x:auto; }
body { overflow-x:hidden; } th, td { border:1px solid var(--line); padding:6px 8px; text-align:left; vertical-align:top; }
th { background:rgba(255,106,19,.10); } code { background:rgba(127,127,127,.15); padding:1px 4px; border-radius:4px; }
footer { color:var(--muted); text-align:center; font-size:13px; padding:24px; }
p.lang { text-align:right; margin:0 0 8px; } p.lang a { color:var(--accent); font-weight:bold; }
section.feat a { color:var(--accent); text-underline-offset:2px; }
.anims { margin:18px 0 4px; } .anims p.anim-h { margin:0 0 6px; color:var(--muted); }
figure.anim { margin:10px 0 4px; } figure.anim img { display:block; width:100%; max-width:656px; height:auto; border-radius:14px; }
details.anim-steps { max-width:656px; margin:0 0 16px; font-size:.95em; } details.anim-steps summary { cursor:pointer; color:var(--muted); }
section.sub { border-top:2px solid var(--line); margin:30px 0 0; padding-top:14px; } section.sub h4 { margin:0 0 10px; font-size:1.15em; }
section.sub h5 { font-size:1em; margin:18px 0 6px; } section.sub .code { color:var(--accent); font-weight:bold; margin-right:6px; }
nav.vindex { background:rgba(255,106,19,.06); border:1px solid var(--line); border-radius:10px; padding:10px 16px; margin:14px 0; }
nav.vindex p { margin:4px 0; } nav.vindex ul { margin:4px 0; padding-left:20px; } nav.vindex a, ul.gloss a, .gl a { color:var(--accent); }
ul.gloss { padding-left:20px; } ul.gloss li { margin:6px 0; } ul.gloss .where { color:var(--muted); font-size:.92em; } ul.gloss .gsum { color:var(--muted); font-size:.95em; }
"""


def feature_html(code, s_, skip=(), anims=""):
    """(make_guide, 2026-11-15: the manual by views) one feature as a section of its view's chapter: id «f-<sid>» (view ids and section ids
    overlap), the summary, its figures (but those the view already shows: skip = their indexes), the detail (its ### one level down) and
    its animations (anims: anim_sets.html_list, each process once per chapter)"""
    import docset
    parts = [f'<section class="sub" id="f-{s_["id"]}"><h4><span class="code">{code}</span>{html.escape(s_["title"])}</h4>']
    summ = [docset.rc(b_) if SET == "rc" else b_ for b_ in s_["summary"]]
    parts.append('<div class="summary">' + "".join(f"<p>{inline(b_)}</p>" for b_ in summ if b_.strip()) + "</div>")
    for i, f in enumerate(s_["figs"]):
        if i in skip: continue
        if SET == "rc" and docset.titled(f["caption"]): continue          # (2026-11-13) a beta-only figure: not in the RC's set
        parts.append(f"<figure>{svg(f)}<figcaption>{html.escape(f['caption'])}</figcaption></figure>")
    parts.append(re.sub(r"<(/?)h4>", r"<\1h5>", md2html(s_["detail"])))
    if anims: parts.append(anims)
    parts.append("</section>")
    return "\n".join(parts)


def feature_md(code, s_, lang, anims=()):
    """(make_guide) one feature as a section of its view's chapter in docs/GUIA.md: its figures and animations as the wiki's images
    (docs/wiki/img, written by make_wiki), the detail's ### two levels down"""
    import make_anim as A
    import anim_sets
    alt = lambda t: t.replace("[", "(").replace("]", ")").replace("\n", " ")
    out = [f'<a id="f-{s_["id"]}"></a>', "", f'#### {code} {s_["title"]}', ""]
    out += [f"- {b_}" for b_ in s_["summary"]] + [""]
    for i, f in enumerate(s_["figs"]):
        out += [f'![{alt(f["caption"])}](wiki/img/feat-{s_["id"]}-{i + 1}-{lang}.svg)', "", f'*{f["caption"]}*', ""]
    out += [re.sub(r"(?m)^### ", "##### ", s_["detail"]), ""]
    for p in anims:
        t = anim_sets._title(p, lang)
        out += [f'![{alt(t)}](wiki/img/{A.file_name(p["id"], lang)})', "", f'*{anim_sets.HEAD[lang]}: {t}*', ""]
    return out


def write_html():
    """(2026-11-15, the user: «merge both manuals … An hyper linked glossary lists features with the old sections») index.html / en.html = the
    glossary: every feature of the set under the old groups A-E, its old anchor (a1-atajos) and its section id (morph) kept, linking to its
    section in the guide by views; the features themselves are in the guide (make_guide.write)"""
    import make_guide as G
    lang = CUR["lang"]
    U, L_ = CUR["UI"], LANGS[lang]
    parts = [f'<!doctype html><html lang="{L_["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{U["html_title"]}</title>',
             f"<style>{CSS}</style></head><body>",
             f'<header class="cover"><h1>CIRCUIT-HACKS</h1><p>{U["cover"]}</p><p>{U["cover_fw"].format(v=set_version())}</p><div class="bar"></div></header><main>',
             U["other"], f'<p>{inline(U["moved"])}</p>', f'<p>{U["html_conv"]}</p>']
    parts.append(G.glossary_html(lang, G.GUIDE_HTML[lang], page=True))
    use(lang)
    if SET == "rc":                                                    # (2026-11-15) an old link to a beta's own feature (not in this glossary): the beta's glossary
        parts.append(f'<script>(function(){{var h=location.hash;if(h&&!document.getElementById(decodeURIComponent(h.slice(1))))'
                     f'location.replace("../beta/{L_["html"]}"+h)}})()</script>')
    parts.append(f"<footer>{U['footer'].format(v=set_version())}</footer></main></body></html>")
    d = ROOT / OUT; d.mkdir(parents=True, exist_ok=True)
    (d / L_["html"]).write_text("\n".join(parts), encoding="utf-8", newline="")


BEGIN, END = "<!-- FEATURES:BEGIN -->", "<!-- FEATURES:END -->"
BEGIN_EN, END_EN = "<!-- FEATURES-EN:BEGIN -->", "<!-- FEATURES-EN:END -->"


FEATURE_DOCS = {"es": "docs/CARACTERISTICAS.md", "en": "docs/FEATURES.md"}     # (the user, 2026-10-24: the feature list out of the README, linked from it)
FEATURE_PTR = {
    "es": ("Las funciones están en el **manual por vistas**, la [guía por vistas]({pages}guia.html) ([`docs/GUIA.md`](docs/GUIA.md)): cada una en el capítulo "
           "de la vista donde se usa. El **glosario** (las funciones con los grupos de la antigua lista de características) está en "
           "[`docs/CARACTERISTICAS.md`](docs/CARACTERISTICAS.md) (en color: [index.html]({pages}rc/index.html)). [Referencia MIDI](docs/MIDI.md) · "
           "[guía en palabras sencillas]({pages}sencilla.html). Novedades y arreglos de cada versión: [`docs/CHANGELOG.md`](docs/CHANGELOG.md)."),
    "en": ("The features are in the **manual by views**, the [guide by views]({pages}guide.html) ([`docs/GUIA.en.md`](docs/GUIA.en.md)): each one in the chapter "
           "of the view where it is used. The **glossary** (the features under the groups of the former feature list) is in "
           "[`docs/FEATURES.md`](docs/FEATURES.md) (in colour: [en.html]({pages}rc/en.html)). [MIDI reference](docs/MIDI.en.md) · "
           "[guide in plain words]({pages}plain.html). New features and fixes of every version: [`docs/CHANGELOG.md`](docs/CHANGELOG.md#changelog)."),
}


def in_docs(md):
    """the README-relative links of a text that goes to docs/: docs/X -> X, the root's files one level up"""
    md = md.replace("](docs/", "](")
    return re.sub(r"\]\((LICENSE|LEEME\.md|README\.md|CLAUDE\.md|tools/[^)]*|firmware/[^)]*)\)", lambda m: "](../" + m.group(1) + ")", md)


def write_readme():
    """The feature lists in docs/CARACTERISTICAS.md / docs/FEATURES.md; the README's BEGIN / END (and BEGIN_EN / END_EN, where those markers are) blocks keep
    a heading and the links to them (inserted before «## Estado rápido» the first time)."""
    p = ROOT / "README.md"; s = p.read_text(encoding="utf-8")
    for lang, b, e in (("es", BEGIN, END), ("en", BEGIN_EN, END_EN)):
        use(lang); U = CUR["UI"]
        import make_guide as G                                        # (2026-11-15) the glossary, linking to the guide on the Pages
        gl = G.glossary_md(lang, lambda sid: PAGES + ("beta/" if beta_only(sid) else "rc/") + G.GUIDE_HTML[lang], old_anchor=False)
        use(lang); U = CUR["UI"]
        doc = f"# {U['md_title'].format(v=VERSION)}\n\n{U['features_manual']}\n\n" + "\n".join(gl)   # (2026-11-15) the glossary's own heading
        (ROOT / FEATURE_DOCS[lang]).write_text(in_docs(doc).rstrip("\n") + "\n", encoding="utf-8", newline="")
        block = f"{b}\n## {U['features'].format(v=VERSION)}\n\n{FEATURE_PTR[lang].format(pages=PAGES)}\n{e}"
        if b in s and e in s:
            s = s[:s.index(b)] + block + s[s.index(e) + len(e):]
        elif lang == "es":
            k = s.index("## Estado rápido")
            s = s[:k] + block + "\n\n" + s[k:].replace("## Estado rápido", "## Historial de versiones", 1)
    p.write_text(readme_links(s), encoding="utf-8", newline="")


TOP = "<!-- LANG-NOTICE -->"
SEC_LINK = {"es": f"📖 [Manual ilustrado en color]({PAGES_URL['es']})", "en": f"📖 [Illustrated colour manual]({PAGES_URL['en']})"}


def readme_links(s):
    """An English notice right under the title, and under every section heading (## / ###, outside the feature lists and code) the colour manual on Pages,
    in the language of that part of the README (English from the «english» anchor on)."""
    lines = [l for l in s.split("\n") if not (l.startswith("📖 [") and "ghillermo.github.io" in l) and TOP not in l
             and not l.startswith("> **English:** the English version of this README") and not l.startswith("**English:** [see below](#english)")]
    out, lang, code, feat = [], "es", False, False
    for i, l in enumerate(lines):
        out.append(l)
        if i == 0 and l.startswith("# "):
            out.append(f"\n{TOP}\n> **English:** the English version of this README is [further below](#english). "
                       f"Illustrated colour manual: [English]({PAGES_URL['en']}) · [Español]({PAGES_URL['es']}).")
            continue
        if '<a id="english"></a>' in l: lang = "en"
        if l.startswith("```"): code = not code
        if l.startswith("<!-- FEATURES"): feat = l.endswith(":BEGIN -->")
        if l.strip() in ("## Licencia", "### License"): continue                       # no manual link under the licence
        if not code and not feat and (l.startswith("## ") or l.startswith("### ") or (lang == "en" and l.startswith("# "))):
            out.append(""); out.append(SEC_LINK[lang])
    s = "\n".join(out)
    while "\n\n\n" in s: s = s.replace("\n\n\n", "\n\n")
    return s


if __name__ == "__main__":
    for lang in LANGS:
        use(lang); write_md(); write_html()
    write_readme()
    print(len(S), "sections,", ", ".join(LANGS))
