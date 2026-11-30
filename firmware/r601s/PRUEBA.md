# RC6.01S — prueba en el aparato

RC6.01S = RC6.01 sin escrituras propias en la tarjeta (como todas las «S»); RC6.01 = RC6 + `tools/vsan.py` (arreglo): los valores 1..26 del sinte propio de MIDI 1 / 2 se comprueban al cargar un patch o el sonido guardado de un proyecto, y en cada escritura (knobs, morph, carriles, CC de entrada). Un bipolar fuera de −64..63 = 0; otro por debajo de 0 = 0.

Causa (2026-11-30): el TUNE de OSC 1 de MIDI 2 valía 127 en el sonido guardado de los proyectos (el sonido del motor se copia al proyecto cada 256 ms): cada nota pasaba del final de la tabla de notas y sonaba siempre la misma altura aguda.

1. Cargar el proyecto que sonaba agudo (pad 25): MIDI 2 afinado.
2. Guardarlo; apagar, encender, cargarlo: sigue afinado.
3. Lo demás, como RC6 (`../rc6/PRUEBA.md`).

Emulación: `emu_vsan.py` (12). Imagen `0x6FFF4`.
