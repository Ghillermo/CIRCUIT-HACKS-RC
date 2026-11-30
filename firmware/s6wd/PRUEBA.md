# S6WD — diagnóstico (2026-11-30)

S6WD = RC6 + `rdiag` (lecturas de memoria y la vigilancia por el DWT, órdenes 10-12), sin el mapa de algoritmos del FM (sitio).

Para qué: el tono agudo fijo de MIDI 2. En S759D el valor guardado del TUNE de OSC 1 de MIDI 2 (código 17, el byte con signo `0x200397B4`) era 127, fuera del −64..63 de un knob bipolar: todas las notas pasan del final de la tabla de notas y suenan a la misma altura.

1. Instalar en modo bootloader; Claude arma la vigilancia: `python tools/ctremote.py watch 0x200397B4 write 2`.
2. Clear + MIDI 2 (el TUNE vuelve a 0) y guardar el proyecto.
3. Tocar como cuando apareció (acordes en MIDI 2, MIDI 1 fijado…) hasta que vuelva el tono agudo.
4. `python tools/ctremote.py wlog`: cada código que dejó en ese byte un valor fuera de −64..63, con su LR.

La vigilancia se pierde al apagar el aparato: hay que armarla otra vez.
