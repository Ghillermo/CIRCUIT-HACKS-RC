# Beta 7.60 — prueba en el aparato

Beta 7.60 (marca `B7.60`) = RC6.01 + `tools/s128.py` (**128 samples por pack**, mismo límite de 18 MB) + `m2lanes.use_half()` / `use_split()` (los carriles de Macros 2 con un valor por paso, 4 KB) + `smpcol.use_s128()`; sin el `hpbox` de RC6 (no cabe).

Cómo: la tabla de nombres de la carpeta PCM (`0x2000F2A8`, 40 B por sample) se muda entera a la ITCM `0x2C00-0x3FFF` justo después del envío del programa del DSP al encender (la ventana de `dspz` queda libre), con 128 huecos y su mapa en `0x20044E60`; la tabla de samples del DSP a `X:$4700`; la carga del pack y el oyente de sesión hasta 128; los descriptores del parámetro sample de Drum 1-4 (`0x08058FA0 + 56 d`) con máximo 127; la vista Preset de los drums con 4 páginas de 32 y la vista Note con 8 de 16. Macros 2: bloques 0-11 en la ITCM `0x2000`, 12-15 en la tabla vieja del montón; en la tarjeta `M2L2` + 4 KB (las secciones `M2L1` no se leen).

Probado en el aparato (B760D4-D6, 2026-12-01): arranca; un pack de 100 samples (64-99 escritos por USB) carga entero; las páginas 3 y 4 suenan; Components carga los 64 primeros sin romper nada; la vista Note pasa por 8 páginas (D6).

1. Un pack con más de 64 samples (`NN_Nombre.wav`, NN 64-127, en su carpeta PCM): cargarlo; vista Preset de un drum, Octave ▼ hasta la página 4: suenan.
2. Elegir un sample > 64, guardar, cargar otro proyecto y volver: sigue.
3. Vista Note del drum: Octave ▼ por las 8 páginas de 16.
4. Macros 2: grabar un carril, guardar, apagar, cargar: vuelve (un valor por paso).

Sin hacer (siguiente beta): el modo muestra y el selector de MIDI 1 / 2, la fuente del granular, la pareja estéreo, la copia entre packs y la app siguen con 64.

Emulación: `emu_s128.py`, `emu_m2lanes.py firmware/b7.60`, `emu_m2save.py firmware/b7.60`.
