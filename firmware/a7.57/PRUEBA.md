# Alpha 7.57 — prueba en el aparato

Alpha 7.57 = Alpha 7.56 + `tools/clrload.py`: **Clear + Patterns / Mixer / FX / Projects / Note**, cada uno pregunta antes.

Sin probar en el aparato. Antes: **copia de la microSD**. Usa un proyecto guardado (los gestos que releen la tarjeta no funcionan con un proyecto nuevo sin guardar: Save se pone rojo).

## La pregunta (todos los gestos)
1. Mantén **Clear** y pulsa el botón: su LED parpadea en blanco unos 5 s; no cambia la vista ni nada más.
2. **Clear + el mismo botón otra vez** antes de que deje de parpadear = se hace.
3. Pasados ~5 s, la siguiente pulsación vuelve a preguntar.
4. **Shift + Clear + botón**: como siempre (sin pregunta).

## Cada gesto
1. **Clear + Patterns**: cambia notas en dos pistas (un sinte y un drum) y en patrones distintos; Clear + Patterns dos veces = los 64 patrones como están en la tarjeta (también los carriles extra de MIDI 1 / 2 y de Macros 2, un momento después). Tarda un poco (lee los 64).
2. **Clear + Mixer**: cambia niveles, panoramas y mutes (sintes, MIDI y drums); dos veces = como en la tarjeta. Los envíos de reverb / delay no se tocan.
3. **Clear + FX**: cambia envíos de reverb / delay, los parámetros de reverb / delay (Shift + knob en la vista FX), el sidechain (Shift + FX) y los knobs de Master FX; dos veces = como en la tarjeta. Los niveles no se tocan; las asignaciones de la fila de abajo de Master FX tampoco.
4. **Clear + Projects**: dos veces = el proyecto cargado vuelve a cargarse de la tarjeta (todo lo no guardado se pierde).
5. **Clear + Note** en una vista de pista (Note, Velocity, Gate, Pattern Settings…): dos veces = el patrón que editas, vacío (notas, automatización, ajustes, carriles extra). **Clear + Duplicate** lo devuelve (deshacer). Fuera de las vistas de pista (Mixer, Patterns…) Clear + Note hace lo de siempre.

## Lo de siempre
Clear + Duplicate (deshacer / patrón de la tarjeta), Shift + Play (fusa / semicorchea), guardar y cargar proyectos, Master FX.

Emulación: `emu_clrload.py` (21), `emu_patrev.py`, `emu_undo.py`, `emu_qz32.py firmware/a7.57 firmware/a7.55`. Imagen `0x6FF6C`.
