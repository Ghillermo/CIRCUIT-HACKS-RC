# Alpha 7.54 — prueba

Alpha 7.54 = Alpha 7.53 + el código muerto del stock como sitio (`tools/deadruns.py`: los 2 648 B que S753D atrapó sin que nada pasara por ahí) + `tools/latchaud.py` (issue #26) + `usbmerge.use_din()` (issue #23). `usbmerge` pasa del hueco a un tramo muerto; `latchaud` a otro.

**1. Latch tras la escucha del patch (issue #26)**
1. Synth 1, vista Note, arpegiador apagado, patch mono: Shift + una tecla (fijada, suena).
2. Preset de Synth 1: tocar un patch, luego otro. La nota fijada sigue sonando (con el sonido nuevo).
3. Lo mismo con un patch poly fijando la tónica de la escala.
4. Con el arpegiador encendido y dos notas fijadas: como antes.
5. Shift + patch (sin escucha): ¿sigue sonando? Si no, avisar (el corte vendría de la carga del patch).

**2. USB → MIDI Out (issue #23)**
1. Advanced Setup: **pad 24** verde (encendido) / tenue (apagado); el pad 23 (fusión USB) sigue igual.
2. Con un sinte por DIN en MIDI Out: notas y CC enviados desde el ordenador por USB salen por MIDI Out (y por el jack Thru si está en Out 2 o Merge; no en Filter).
3. Con Clock Tx encendido, el reloj y el transporte del USB no pasan; sin Clock Tx sí. SysEx nunca.
4. Se guarda con los ajustes del aparato (apagar y encender: sigue como estaba).

**3. Lo de siempre** (el código movido): fusión USB (pad 23), deshacer (Clear + Duplicate), morph, Macros 2.

Emulación: `emu_latchaud.py firmware/a7.54` (7), `emu_usbdin.py firmware/a7.54` (13), `emu_usbmerge.py`, `emu_undo.py`, `emu_patrev.py`, `emu_knobhold.py`, `emu_m2x2.py`: pasan. Imagen `0x6FF50`.
