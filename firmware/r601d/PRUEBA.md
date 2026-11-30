# R601D — diagnóstico (2026-11-30)

R601D = RC6.01 + `rdiag` (lecturas de memoria y del DSP por USB), sin el mapa de algoritmos del FM (sitio). Para leer con `tools/polydump.py` / `tools/ysdump.py` el motor de MIDI 1 / 2, el DSP y el sonido guardado del proyecto. Resultado (2026-11-30): el proyecto del pad 25 guarda TUNE = 127 en MIDI 2; RC6.01 lo carga como 0.
