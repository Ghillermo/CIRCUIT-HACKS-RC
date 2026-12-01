# B760D6 — diagnóstico

= Beta 7.60 + `rdiag` (lecturas de memoria / ITCM / DSP, escritura y borrado de elementos del pack por USB) en el hueco de `dspz`, sin el mapa del algoritmo FM (sitio). Para escribir samples 64-127 en un pack de prueba (`ctremote.py put 4 IDX FICHERO --yes`) y leer la tabla de la carpeta (ITCM `0x2C00`) y la del DSP (`X:$4700`). **Nunca `itfill`: borraría la tabla de nombres.** Probado 2026-12-01 (las páginas de la vista Note: el arreglo de esta versión).
