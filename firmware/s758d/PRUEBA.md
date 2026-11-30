# S758D (diagnóstico) = Alpha 7.58 + `rdiag` (lectura de la RAM por USB)

**Para qué:** los colores de los samples de drums. El firmware guarda en RAM la tabla de nombres de la carpeta PCM (`0x2000F2A8`, 64 entradas de 40 B con el nombre del fichero). Si tras cargar un pack la tabla tiene los nombres de sus samples, el color puede ir en el nombre y leerse sin leer la tarjeta.

**Qué hace:** todo lo de la Alpha 7.58 salvo el mapa del algoritmo FM (sitio para `rdiag`); la caja negra y la pregunta de versión no contestan por USB. El PC solo lee.

1. Instala S758D en modo bootloader; enciende con un pack cuyos samples tengan nombre (no `NN_PCM.wav`).
2. Sin tocar nada: `python tools/pcmnames.py`.
3. Carga otro pack con nombres distintos: `python tools/pcmnames.py` otra vez.
4. Abre la vista Preset de un drum, toca samples: otra vez.

Emulación: la lectura de memoria por la entrada de SysEx real (ping y 48 B de la tabla = la RAM).
