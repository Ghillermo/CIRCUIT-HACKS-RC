# RC6 — prueba en el aparato

RC6 = Alpha 7.59 como versión candidata: todo lo de las Betas 5.x y las Alphas 7.x hasta la 7.59 (la guía lo marca «desde RC6»), más:

- **Arreglo, nota fijada en poly:** con una nota fijada (Shift + tecla) y la misma nota en la secuencia, el note-off de la secuencia ya no suelta la voz fijada (antes la pista quedaba mono, con el gate abierto en la última altura).
- **Captura del tono agudo:** Save mantenido 2 s guarda en la caja negra el estado de las voces del sinte propio de MIDI 1 / 2.

Antes: copia de la microSD. Instala solo en modo bootloader.

1. **Nota fijada:** MIDI 1 en poly, fija una nota con Shift + tecla, graba esa misma nota en la secuencia y dale a Play un rato. La nota fijada sigue; los pads tocan otras voces y se callan al soltarlos.
2. **Save 2 s:** mantén Save 2 s (si empieza un guardado, cancélalo o deja que guarde). Save parpadea en violeta. Conecta el aparato, abre la app (vista Hacks → **Caja negra…**): «Captura del tono agudo» con las voces de MIDI 1 y MIDI 2. **Guardar…**, luego **Vaciar** (Save deja de parpadear).
3. Un toque a Save guarda como siempre; mantenerlo con un registro sin leer no hace nada.
4. **Si el tono agudo vuelve** (un tono fijo en todas las voces de MIDI 1 / 2 que sigue tras soltar los pads): antes de Clear + la pista, mantén Save 2 s y manda el fichero de la caja negra.
5. Lo de la Alpha 7.59 (colores de los samples), 7.58 y 7.57 (Clear + Patterns / Mixer / FX / Projects / Note): su `PRUEBA.md`.

Emulación: `emu_hpbox.py` (11), `emu_smpcol.py`, `emu_clrload.py`. Imagen `0x6FFF4`.
