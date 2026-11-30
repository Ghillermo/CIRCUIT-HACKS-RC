# Alpha 7.58 — prueba en el aparato

Alpha 7.58 = Alpha 7.57 + `clrload.use_patfix()` (arreglo; el usuario: «clear+pattern shows all patterns empty until play is pressed»).

**Causa:** la pegada de stock hace del patrón pegado el patrón editado; Clear + Patterns de la 7.57 pegaba los 64 en orden y dejaba cada pista editando el patrón 8 (casi siempre vacío) hasta Play. Ahora el patrón editado de cada pista se recarga el último y sigue siendo el editado.

1. En un proyecto guardado, edita el patrón 1 (o el que elijas) de un sinte y de un drum.
2. **Clear + Patterns** dos veces: las vistas Note siguen en el mismo patrón, con las notas de la tarjeta, sin pulsar Play; en Patterns, el patrón editado de cada pista sigue marcado.
3. El resto como en `firmware/a7.57/PRUEBA.md`.

Emulación: `emu_clrload.py` (21). Imagen `0x6FF6C`.
