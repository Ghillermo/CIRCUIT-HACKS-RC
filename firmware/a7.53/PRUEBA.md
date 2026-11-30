# Alpha 7.53 — prueba

Alpha 7.53 = Alpha 7.52 + `tabpack.use_more()` + `tools/undo.py` (el usuario, 2026-11-27: «1 and 2», «Merge with Clear + Duplicate»).

**Deshacer la última edición destructiva del patrón** (en cualquier vista de una pista: Note, Velocity, Gate, Micro Step, Preset…; no en Sidechain ni en Patterns):
1. En la vista Note de Synth 1, con un patrón con notas: **Clear mantenido + uno o varios pasos** (los borra).
2. **Clear + Duplicate**: el patrón vuelve como estaba antes de ese Clear (todos los pasos borrados en esa pulsación de Clear). Duplicate parpadea en blanco como antes.
3. **Clear + Duplicate otra vez** mientras parpadea (≈ 5 s): el patrón como está guardado en la tarjeta (lo de siempre).
4. Probar también, cada uno seguido de Clear + Duplicate:
   - **Duplicate + pasos** (copiar un paso encima de otros);
   - **Clear + knob** (borrar la automatización de un knob);
   - **Record** y grabar algo (deshace toda la grabación desde que se encendió Record);
   - **Shift + Play** (cuantizar);
   - en un drum (Drum 1, vista Velocity): Clear + pasos.
5. Solo un nivel: un segundo Clear + Duplicate ya no deshace (pide la tarjeta).
6. Cargar otro proyecto: Clear + Duplicate ya no deshace nada del anterior (solo pregunta, como antes).
7. Se pierde al apagar (vive en la SRAM de respaldo).

No cubre: la vista Pattern Settings (Nudge, longitud, orden: se deshacen a mano; no había sitio), los carriles extra de MIDI 1 / 2.

**Tablas empaquetadas** (sin cambios de uso): la pendiente del FM y la tabla del Auto-Filter de Master FX se rehacen al encender. Comprobar que el FM y el Auto-Filter (Master FX pad 2) suenan como en la 7.52.

**Flash:** imagen `0x6FFFC` (4 B libres).

Emulación: `python tools/emu_undo.py firmware/a7.53/circuittracks-4486-A7.53.bin firmware/a7.53/manifest.json` (21) y `python tools/emu_tabpack.py … firmware/a7.52/…`.
