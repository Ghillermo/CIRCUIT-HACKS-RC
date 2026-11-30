# S752D (diagnóstico) = Alpha 7.52 + `rdiag` (lectura por USB de la memoria compartida del DSP y de toda la RAM del ARM)

| Fichero | SHA-256 del `.syx` | Marca |
|---|---|---|
| `firmware/s752d/circuittracks-4486-S752D.syx` | `82cd14da84076b146abbb1210cdf1303f7c1a56688cc90293ae092efd3a6419e` | `S752D` |

**Para qué:** el DSP56724 tiene 32 K palabras de memoria compartida entre sus dos núcleos (`$030000-$037FFF`, manual de referencia de NXP, capítulo 3) que nunca se han mapeado: el stock usa el principio (las listas de lectura del núcleo 1) y nosotros `$37000-$37FFF`; el centro (≈ 24 K palabras) puede estar libre. Lo mismo la RAM del ARM (los 320 KB desde `0x20000000`: variables del stock, montón, pilas de las tareas, búferes DMA; cada tramo sale con su zona: `.data`, sin inicializar, `.bss`, montón, la nuestra, pila principal), con tres candidatos de los volcados de userx14 (objetos del stock a cero en los dos): `0x2000B404-0x2000C3DF` (4 KB), `0x20011873-0x20011B20`, `0x20038860-0x20038C47`. Este diagnóstico dice qué bloques no escribe nadie, antes de proponer usarlos (y el cambio de reparto de memoria del núcleo 0, MSW = 01: 8 K palabras más de programa).

**Qué hace:** todo lo de la Alpha 7.52 **salvo el mapa del algoritmo FM** (pad 7 de la página FM: fuera para dejar sitio) y, por USB, `rdiag`: lectura de la memoria del ARM y de la memoria del DSP (palabras enteras de 24 bits por la copia por bloques del sampler). **El PC solo lee: no escribe nada en el aparato.** En esta build la caja negra y la pregunta de versión no contestan por USB (`rdiag` atiende antes esos mensajes); lo demás, igual. Como la 7.52, ignora instalaciones con el firmware en marcha: se instala en modo bootloader (Scales + Preset + Note al encender).

## Qué probar
1. Instala S752D en modo bootloader. Enciende, conecta por USB y cierra Components y las apps (puertos MIDI libres).
2. Nada más encender: `python tools/sharedmap.py start` (unos minutos: 32 K palabras del DSP y 320 KB del ARM).
3. Usa el aparato un buen rato: reproducción con patrones; el sinte propio de MIDI 1 / 2 con todos los motores (FM poly en las dos pistas, granular, wavetable, muestra); el morph de Synth 1 / 2; Sample Rec y el bucle capturado; el Glitch (pad 6 de Master FX); **un pack grande** y cambios de proyecto; guardar.
4. Sin apagar: `python tools/sharedmap.py end` (escribe el mapa en `build/sharedmap.txt`).
5. Apaga, enciende y, **sin tocar nada**: `python tools/sharedmap.py boot`.

**Resultado:** por bloques (256 palabras / 256 B): CHANGED = en uso; NOISE = el contenido del encendido, que nadie escribe (**libre**); STATIC = escrito al arrancar (tablas, estado); ZERO = a cero (sin decidir); STACK-FILL = pila nunca usada tan hondo.

## Verificación en emulación
- `emu_s752d.py`: 29 comprobaciones (la entrada de SysEx de la 7.52 con `rdiag` delante de la caja negra; la lectura de 24 bits: registros de la copia en orden bajo el semáforo, copia ocupada = estado 3, copia que no acaba = estado 4).
