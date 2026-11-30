# RC4.24S — prueba

RC4.24S = RC4.23S + `tools/latchaud.py` (arreglo, issue #26 del repositorio público, ledlaux: «When Note Latch is enabled using Shift + Note, changing the preset turns Note Latch off unexpectedly»).

**Causa:** al elegir un patch de Synth 1 / 2, la vista Preset del stock lo hace sonar (la tónica de la escala hacia C3; con un patch poly, el acorde: tónica, + 3, + 7) y lo apaga al elegir otro. Esa escucha usa la voz del sinte (en mono la única) y su note-off apaga una nota fijada del mismo número: el latch sigue puesto pero no suena nada, y la siguiente pulsación de la tecla solo lo quita. Con el arpegiador encendido no se notaba: el arpegio vuelve a tocar las notas fijadas.

**Ahora:** tras apagar la escucha, las notas fijadas de esa pista vuelven a sonar (patch mono: todas; poly: las que usó la escucha). Con el arpegiador encendido no se toca nada.

1. Synth 1, vista Note, arpegiador apagado, patch **mono**: Shift + una tecla (queda fijada, suena).
2. Preset de Synth 1: tocar un patch, luego otro. La nota fijada **sigue sonando** (con el sonido del patch nuevo) y Shift en la vista Note la sigue enseñando fijada.
3. Lo mismo con un patch **poly**, fijando la tónica de la escala (la escucha la usa): sigue sonando.
4. Con el arpegiador encendido y dos notas fijadas: como antes.
5. Shift + patch (selección sin escucha): ¿sigue sonando la nota fijada? Si no, el corte viene de la carga del patch, no de la escucha: avisar.

Emulación: `python tools/emu_latchaud.py firmware/r424s` (7).
