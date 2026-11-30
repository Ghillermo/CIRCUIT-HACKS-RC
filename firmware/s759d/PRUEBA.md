# S759D (diagnóstico) = Alpha 7.59 + `rdiag` (lectura de la RAM y del DSP por USB)

**Para qué:** el estudio de 128 samples por pack (`docs/NOTAS.md`, «Estudio: 128 samples por pack»). Todo lo de la Alpha 7.59 salvo el mapa del algoritmo FM (sitio para `rdiag`); la caja negra y la pregunta de versión no contestan por USB. El PC solo lee.

1. En la tarjeta, un pack de prueba con unos 100 samples (`NN_` hasta 63 y `NNN_` del 064 en adelante): la app o el ordenador.
2. Instala S759D en modo bootloader; carga ese pack.
3. Claude lee por USB: la tabla de nombres de la carpeta PCM y su capacidad, el montón libre, `X:$1D8D-$1F8C` y `X:$4000-$5FFF` del núcleo 0 y dónde acaba el sample 63.
