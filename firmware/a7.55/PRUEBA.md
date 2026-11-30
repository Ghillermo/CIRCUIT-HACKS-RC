# Alpha 7.55 — prueba

Alpha 7.55 = Alpha 7.54 + `vcf21_dsp.use_vdperc()` (el usuario, 2026-11-29: «quiero que el va drum permita hacer sonidos más percusivos, kicks, hats, snares»; eligió la fuente metálica en el extremo cuadrado de WAVE, el clic por velocity y el barrido doble). El programa del DSP crece (núcleo 0 hasta `P:$3F01`, 77 palabras libres): el deshacer pasa a un tramo muerto del stock.

Todo en el sinte propio de MIDI 1 / 2 con el motor **VA-drum** (pad 27 → fila de motores).

**1. Barrido de tono (bombo)**
1. Patch VA-drum con un seno, Env → tono (página 2, Shift + K1) al máximo, Sustain (= decay del tono) corto.
2. El golpe cae desde unas **4 octavas** por encima (antes 2). Con la mitad del knob, como antes con el máximo.
3. Los patches VA-drum del banco y de los ejemplos (`docs/bank`, `docs/patches`) tienen la mitad de Env → tono: deben sonar como antes en esta versión. **Tus patches VA-drum guardados barren el doble.**

**2. Clic**
1. Un golpe fuerte (velocity alta) lleva un clic corto de ruido al principio; uno suave casi nada. Pasa por el filtro de la pista (con un paso bajo muy cerrado se oye poco).

**3. Fuente metálica**
1. VA-drum con **un oscilador** (pad 28 apagado): WAVE (página 2, K3) a la derecha del todo = el banco metálico (seis cuadradas a razones no armónicas), entre la sierra y él, la mezcla. Con ruido y un paso alto: charles; con un paso banda resonante: cencerro.
2. Con dos osciladores, WAVE a la derecha sigue siendo una cuadrada.
3. El oscilador normal (no VA-drum) no cambia.

**4. Lo de siempre:** deshacer (Clear + Duplicate, movido de sitio), latch tras la escucha del patch, USB → MIDI Out (pad 24).

Emulación: `python tools/emu_vdperc_dsp.py firmware/a7.55 firmware/a7.54` (12), y las de la 7.54. Imagen `0x6FF6C`.
