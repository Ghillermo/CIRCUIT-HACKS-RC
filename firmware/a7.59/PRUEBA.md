# Alpha 7.59 — prueba en el aparato

Alpha 7.59 = Alpha 7.58 + `tools/smpcol.py`: **colores de los samples de drums** desde una etiqueta en el nombre del fichero.

**La etiqueta:** dos caracteres antes de `.wav`: `03_Deep Kick~K.wav`. Letras: **K** bombo (rojo), **S** caja (amarillo), **C** palmada (naranja), **H** charles cerrado (verde agua), **O** charles abierto (azul claro), **T** tom (magenta), **P** percusión (verde), **Y** platillo (azul), **X** efecto (violeta), **M** bajo / melódico (rosa), **V** voz (lima). Sin etiqueta = como siempre.

**Sin lecturas de la tarjeta:** el aparato ya guarda en RAM los nombres de los samples del pack cargado (S758D lo confirmó); el color sale de ahí.

Antes: copia de la microSD. Pon etiquetas con la app (pestaña **Samples** de una tarjeta del Tracks → **Colores…**) o a mano en el ordenador.

1. **Vista Preset de un drum:** los samples con etiqueta en el tono tenue de su categoría; el elegido, si tiene etiqueta, en blanco; los demás como siempre. Las dos páginas (1-16/17-32).
2. **Vistas de pasos del drum (Note, Velocity…):** un paso con sample flip a un sample con etiqueta, en el color de su categoría (brillante); a uno sin etiqueta, rosa como siempre. Los golpes normales como siempre.
3. **Vista cromática del drum:** sin cambios.
4. **Otro pack:** cargarlo cambia los colores a los suyos.
5. Mientras el aparato trabaja con otro pack (una copia entre packs, la app leyendo otro pack por USB) los samples salen sin color hasta volver al pack cargado.

Sin hacer todavía: elegir el color con K1 al guardar un sample capturado.

Emulación: `emu_smpcol.py` (8), `emu_clrload.py`, `emu_patrev.py`, `emu_undo.py`, `emu_ledstack.py`; la pila de la tarea de LEDs en la vista Preset de drums, igual que la 7.58 (1 468 B). App: `hr_app_test.html` (47). Imagen `0x6FFF4`.
