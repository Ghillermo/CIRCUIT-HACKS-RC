# Cambios — CIRCUIT-HACKS

*English version below: [Changelog](#changelog).*

Dos capítulos: **[Novedades](#novedades)**, cada función con un enlace a su página de la [guía por vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html), y **[Arreglos](#arreglos)**; en cada uno, las versiones de la más nueva a la más antigua. Los arreglos van a la versión candidata (RC) y a la beta; las funciones nuevas, solo a la beta hasta que pasan a una RC. Cada RC tiene una **versión más segura** (sufijo **S**) sin las funciones que escriben en la tarjeta SD por su cuenta (gestión del pack). Las referencias antiguas (A4, C6…) son las secciones de la [lista de características](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html). El detalle técnico está en [`docs/NOTAS.md`](NOTAS.md).

<a id="novedades"></a>
## Novedades

### Beta 7.60 — 2026-12-01

**Beta 7.60** (marca `B7.60`) = RC6.01 + esto. Probada en el aparato con un pack de 100 samples (las páginas, el sonido, guardar y cargar; Components carga los 64 primeros sin romper nada). Sin la captura del tono agudo de RC6 (Save mantenido 2 s): no cabe.

- **128 samples por pack** (antes 64), con el mismo límite de memoria de samples (18 MB): la vista Preset de los drums tiene **4 páginas** de 32 con Octave ▼ / ▲ y la vista Note **8 páginas** de 16. Los samples van en la carpeta PCM del pack como `NN_Nombre.wav` con NN de 00 a 127. Components sigue viendo solo los 64 primeros. Todavía con 64: el modo muestra y el selector de MIDI 1 / 2, la fuente del granular, la pareja estéreo, la copia entre packs y la app. → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-preset)
- **Carriles de Macros 2 con un valor por paso** (antes dos): sitio para los nombres de los 128 samples. Los guardados con RC6 o las Alpha 7.42-7.59 no se leen. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)

### RC6 / RC6S — 2026-11-30

**RC6 / RC6S** (marcas `RC6` / `RC6S`) = la Alpha 7.59: **todo lo de las Beta 5.x y las Alpha 7.x pasa a la versión candidata** (lo marcado en la guía «desde RC6»). La siguiente beta, la 7.60, ampliará los samples por pack. RC6S no escribe nada propio en la tarjeta (tampoco los carriles extra de MIDI 1 / 2, los de Macros 2 ni las cadenas de grupos de las escenas). Nuevo desde la Alpha 7.52 (sin probar en el aparato salvo lo indicado):

- **Deshacer:** Clear + Duplicate en una vista de pista deshace al momento el último cambio destructivo del patrón de esa pista (Clear + paso, pad o knob, Duplicate, grabar encima, Shift + Play, Clear + Note); otra vez, el patrón de la tarjeta. → [Guía: Botones de todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#botones)
- **Recargar de la tarjeta:** **Clear + Patterns / Mixer / FX / Projects**, dos veces (la primera pregunta: el botón parpadea en blanco): los 64 patrones, los niveles / panoramas / mutes, los efectos (envíos, reverb / delay, sidechain, Master FX) o el proyecto entero, como están guardados. **Clear + Note** dos veces vacía el patrón que editas (Clear + Duplicate lo devuelve). → [Guía: Botones de todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#botones)
- **Cuantizar a la fusa:** Shift + Play = a la fusa; con Shift aún pulsado, Play otra vez = a la semicorchea desde el patrón de antes. → [Guía: Botones de todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#botones)
- **VA-drum más percusivo:** envolvente de tono hasta unas 4 octavas, un clic por golpe según la velocity y, con WAVE hacia el extremo cuadrado, una fuente metálica; el banco Hacks y los ejemplos de VA-drum, ajustados. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **USB → MIDI Out / Thru** (Advanced Setup, pad 24; issue #23): lo que entra por USB sale también por el jack MIDI Out / Thru. → [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#advanced-setup)
- **Colores de los samples de drums:** una etiqueta en el nombre del sample (`03_Deep Kick~K.wav`: K bombo, S caja, C palmada, H charles cerrado, O abierto, T tom, P percusión, Y platillo, X efecto, M bajo / melódico, V voz) lo pinta en la vista Preset de los drums y en los pasos con sample flip; sin leer la tarjeta. → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-preset)
- **Captura del tono agudo:** Save mantenido 2 s guarda en la caja negra las voces del sinte propio de MIDI 1 / 2; si un tono agudo se queda sonando en todas las voces, mantén Save, conecta el aparato y manda el fichero de **Caja negra…** (la app y `tools/bbread.py` lo enseñan). → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#app-sd)
- **App:** **Colores…** (Drums / Samples): el color de los samples elegidos, o por palabras que se repiten en los nombres de uno o varios packs; **Aparato…** en «Entre los dos»: un Circuit Tracks y un Circuit Rhythm por USB, uno en cada columna; **barra de progreso** en toda tarea larga, también desde las vistas Hacks y Remix. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#app-sd)

### App de la tarjeta: banco de patches Hacks — 2026-11-25

- **Banco de patches Hacks:** 64 patches para el sinte propio de MIDI 1 / 2, ordenados como las 4 páginas de huecos de un pack, una categoría por fila de 8 (bajos, solos, pads, teclas y órganos, plucks y secuencias, metales / cuerdas / campanas, percusión VA-drum, efectos y texturas). Cada uno lleva sus knobs de la página 4 y de Shift + pad 4, su modo de voz y su **matriz de modulación** (velocity, deriva por nota, LFO 2, envolvente 2, golpe de drum, posición del patrón o azar por pasos). Para la Beta 5.27 / Alpha 7 y posteriores. Están en la app maestra y en [docs/bank](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/bank), y el instalador los enlaza. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html#app-sd)
- **Banco y sonidos de partida…** (antes «Sonidos de partida…») y **A varios packs…**: casilla **Todos los packs** y tres modos para los huecos ocupados: **sustituir**, **no sobrescribir: saltarlos** y **no sobrescribir: solo en los huecos libres, seguidos**. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html#app-sd)

### Alpha 7.52 — 2026-11-25

**Alpha 7.52** (marca `A7.52`) = la Alpha 7.51 + esto. Instalada en el aparato; sin probar. Sustituye a la 7.51 en el instalador.

- **Dos destinos en cada knob de Macros 2** de Synth 1 / 2: como las ranuras de los macros (pads 1 / 9 al girar el knob, pad 9 mantenido + knob elige el segundo, Duplicate + knob lo escribe); el knob mueve los dos, cada uno en su recorrido; también al reproducir sus carriles. Se guarda con el proyecto. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)

### Alpha 7.51 — 2026-11-24

**Alpha 7.51** (marca `A7.51`) = la Alpha 7.48 + esto (las 7.49 y 7.50 no se publicaron). Instalada y usada en el aparato salvo el color del EQ (7.51). Sustituye a la 7.48 en el instalador.

- **Colores por familia en los knobs de los sintes:** la envolvente y lo que modula rosa, el LFO y lo que modula violeta, el VCA amarillo, el VCF dorado, el efecto limón (en Synth 1 / 2, el EQ lima), en el sinte propio de MIDI 1 / 2 y en las páginas de sección de Synth 1 / 2. → [Guía: Páginas de knobs del motor](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Las páginas de sección de Synth 1 / 2 como las del sinte propio:** pad 2 OSC 1, 3 OSC 2, **4 VCA-VCF-FX**, 5 fuentes de modulación, **6 matriz**, 7 FX (chorus y EQ), y **cada página con capa Shift**. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)
- **La matriz de Synth 1 / 2:** cada fuente y cada destino con su color y su brillo; la profundidad en el color del destino; **las ranuras en los pads 9-24** (un toque elige una). En el sinte propio, los destinos de la matriz en el color de su familia. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)

### Alpha 7.48 — 2026-11-24

**Alpha 7.48** (marca `A7.48`) = la Alpha 7.37 + esto y los arreglos de abajo (las 7.38-7.47 no se publicaron). El solo / flip del Mixer, la página 2 de la vista de macros global y su guardado se han usado en el aparato; el resto, sin probar. Sustituye a la 7.37 en el instalador.

- **Mixer: un solo modo de solo en el pad 16:** un toque lo prepara (blanco); cada pista que toques entra o sale del grupo, que suena solo; otro toque vuelve a los mutes de antes. **Pad 16 mantenido + pistas** = un grupo nuevo. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Mixer: flip en el pad 15:** encendido / apagado (naranja); mientras mantienes una pista, cambia de silenciada a sonando (o al revés). Funciona encima de un solo. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Vista de macros global, página 2:** Octave ▲ / ▼ cambia de página; en la 2, una cuadrícula: columna = knob = pista (K1 Synth 1 … K8 Drum 4), filas = su K5 (corte), panorama, K3 (envolvente) y K8 (efecto); lo encendido es lo que mueve cada knob. Se guarda con el proyecto. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Automatización de Macros 2** en Synth 1 / 2: grabando, los 8 knobs de Macros 2 se graban en el patrón (dos valores por paso); paso mantenido + knob = ese paso; Clear + knob a la izquierda borra el carril, a la derecha el valor del patch. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)
- **Morph de Synth 1 / 2:** **K3** (la velocidad de los LFO) bipolar: a la derecha libre, a la izquierda a tempo (1/16T a 8 compases). → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Alpha 7.37 — 2026-11-23

**Alpha 7.37** (marca `A7.37`) = la Alpha 7.27 + esto (las 7.28-7.36 no se publicaron). Las páginas de sección, la asignación y sus luces se han usado en el aparato; el resto, sin probar. Sustituye a la 7.27 en el instalador.

- **Páginas de sección en Synth 1 / 2:** en la vista de la fuente (el botón del sinte otra vez), los **pads 1-8** eligen qué mueven los 8 knobs: Macros, OSC 1, OSC 2, VCA, VCF, FX, fuentes de modulación y matriz de modulación, con los parámetros del sinte directamente. La página elegida sigue en los knobs del sinte en sus otras vistas hasta que vuelves a Macros (pad 1). → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)
- **Macros 2:** **Shift + pad 1** = 8 knobs más, cada uno directo a un parámetro; se guardan con el proyecto. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)
- **Parámetros a los macros desde el panel:** al mover un macro, los **pads 1 / 9 / 17 / 25** enseñan sus 4 ranuras; **pad de ranura mantenido + el knob del macro** la elige y **Duplicate + knob** en una página de sección pone ahí ese parámetro con todo su recorrido (sin ranura elegida, en Macros 2). **Clear + pad de ranura** la libera; el knob afectado parpadea (blanco asignado, rojo liberado, naranja sin sitio). El editor de macros pasa al **pad 26** y el step-drummer del sinte al **pad 32**. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)
- **Sinte propio de MIDI 1 / 2:** un hueco de las páginas de knobs asignados se libera con **pad 1 mantenido + su knob** (Duplicate + knob ahí ya no libera), con los mismos parpadeos. → [Guía: Páginas de knobs del motor](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Shift + Mixer** = Master FX, como pulsar Mixer dos veces. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Alpha 7.22 — 2026-11-21

**Alpha 7.22** (marca `A7.22`) = la Alpha 7.18 + esto (las 7.19-7.21 no se publicaron). Instalada en el aparato (contesta y funciona por USB MIDI); lo demás, sin probar. Sustituye a la 7.18 en el instalador.

- **Clear + pista y Shift + Preset, intercambiados:** **Clear + Synth 1 / 2** (o **Clear + MIDI 1 / 2** con el sinte propio), en una vista de esa pista = **el sonido guardado en el proyecto** (como al cargarlo); **Shift + Preset** = **el estado inicial del preset** (Synth 1 / 2: sus macros como están en el pack; MIDI 1 / 2: los valores por defecto del sinte propio). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Sin Easy Start (la unidad USB):** el aparato es siempre USB MIDI; el pad de Easy Start en Setup no hace nada y queda apagado. Su código deja sitio para las funciones. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **≈ 2,2 KB más de flash libre** sin cambios de uso (código repetido convertido en bucles y tablas), para lo que venga.

### Alpha 7.18 — 2026-11-20

**Alpha 7.18** (marca `A7.18`) = la Alpha 7.16 + esto (la 7.17 no se publicó). Las filas, probadas en el aparato. Sustituye a la 7.16 en el instalador.

- **Vista de macros global: nivel, reverb y delay.** Con un knob elegido, los **pads 9-16** enlazan el **nivel del Mixer** de cada pista, los **pads 17-24** su **envío de reverb** y los **pads 25-32** su **envío de delay** (en el orden de los pads 1-8; brillante = enlazado, un toque cambia). El knob mueve a la vez todo lo que tiene enlazado en las cuatro filas, como su knob en el Mixer (página de niveles) o en la vista FX; el Mixer se queda en la página en que estaba. Se guarda con el proyecto; un proyecto guardado con la 7.16 carga sus enlaces en los pads 1-8. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **LEDs de los knobs más claros en esa vista:** el knob elegido, a tope en el color de su primera pista enlazada; los demás enlazados, en el color tenue de esa pista; sin enlaces, apagados. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- Clear + un patrón en la vista Patterns ya no borra los bytes 4..6 de sus ajustes (las reglas antiguas, sin uso con las cadenas de grupos): ahí guarda la vista de macros su firma.

### Alpha 7.16 — 2026-11-20

**Alpha 7.16** (marca `A7.16`) = la Alpha 7.14 + esto y los arreglos de abajo (RC4.21 y la Alpha 7.15, que no se publicó). Sin probar en el aparato (solo la instalación). Sustituye a la 7.14 en el instalador.

- **Vista de macros global:** **Mixer mantenido + Patterns** la abre y la cierra (los dos en blanco). Gira un knob y elige con los **pads 1-8** qué pistas mueve (brillante = enlazada): desde ahí, **ese knob mueve el mismo knob de todas ellas a la vez**, como si lo giraras en la vista de cada una (los macros de Synth 1 / 2, los knobs de los drums y, en MIDI 1 / 2, la página 4 del sinte propio). Cada knob tiene sus pistas, que se guardan con el proyecto; al empezar, ninguna. Mixer o Patterns solos la cierran. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)

### Alpha 7.13 — 2026-11-20

**Alpha 7.13** (marca `A7.13`) = la Alpha 7.09 + esto y los arreglos de RC4.19 (abajo); las Alphas 7.10-7.12 no se publicaron. Probada en el aparato: el borrado de packs (Alpha 7.11). Sustituye a la 7.09 en el instalador.

- **Liberar un knob de la página 4 borra su automatización:** en la página 4 (knobs secuenciables) del sinte propio de MIDI 1 / 2, **Duplicate + un knob** deja libre su hueco y borra su carril en los 8 patrones de la pista (las asignaciones son de la pista entera); antes el carril guardaba sus valores y movía el destino siguiente que se diera a ese hueco. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Alpha 7.09 — 2026-11-19

**Alpha 7.09** (marca `A7.09`) = la Alpha 7.08b + esto, sin probar en el aparato (solo la instalación). Sustituye a la 7.08b en el instalador.

- **La lista de algoritmos del FM en el pad 8:** en la página FM del sinte propio de MIDI 1 / 2, **mantén el pad 8**: los 56 algoritmos en los pads 9-32 mientras lo mantienes (Octave ▼ / ▲ = sus páginas; pulsa uno = elegido y suena). Un toque sigue abriendo la página FM. **Shift + pad 7 ya no hace nada** (antes, la lista). → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)

### Alpha 7.08 — 2026-11-19

**Alpha 7.08** (marca `A7.08`) = la Alpha 7.04 + las Alphas 7.05-7.07 (sin publicar) + esto, sin probar en el aparato (solo la instalación). Sustituye a la Alpha 7.04 en el instalador; el prototipo A7PROT sigue al lado (sus cambios del Mixer no están en la 7.08). El instalador avisa al elegir una alfa: si Save parpadea en violeta, no apagues el aparato, guarda la caja negra con la app y mándanosla.

- **Secuenciador de pasos en Master FX:** **mantén un pad de efecto y toca un paso** (pads 9-24): ese efecto suena en ese paso en cada vuelta; valen los efectos de arriba (pads 1-6), el sample (pad 7) y los huecos de abajo (pads 26-31), y se suman. **Clear + un paso vacío** = ese paso en silencio (el master entero; rojo); **Clear + un paso con algo** = vacío. **Duplicate + un paso** = aleatorio (violeta): en cada vuelta suena uno de sus efectos al azar. Se guarda con el proyecto. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx)
- **El secuenciador de efectos de MIDI 1 / 2 ya no está** (lo sustituye el de arriba): la fila de motores pasa de muestra a apagado. → [Guía: Vista Preset de MIDI](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Alpha 7.04 — 2026-11-18

**Alpha 7.04** (marca `A7.04`) = la Alpha 7.01 + las Alphas 7.02 / 7.03 (sin publicar) + esto. Probada en el aparato como el diagnóstico S704D (overdub, Clear + escena). Sustituye a la Alpha 7.01 en el instalador.

- **Overdub del sample capturado:** grabar con el pad 32 ya no para el sample del pad 7: sigue sonando como esté (pitch, reverso, zona de bucle, gate) y la toma nueva lleva lo que suena + el sample a 0,7. Un bucle que suena sobre lo que se graba repite sus ecos, cada vuelta a 0,7. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx)
- **Sin fuente externa en Synth 1 / 2:** los pads 25-29 de la vista de la fuente (ruido, entradas, entradas invertidas) desaparecen con su código, para dejar sitio; el ruido del patch suena como siempre. Los pads 30 (step-drummer) y 32 (destinos de los macros) siguen. → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-fuente)

### Alpha 7.01 — 2026-11-17

**Alpha 7.01** (marca `A7.01`) = la Alpha 7 + este aviso, sin probar en el aparato. Sustituye a la Alpha 7 en el instalador (que pasa al instalador antiguo).

- **Save parpadea en violeta mientras la caja negra tiene un registro por leer** (un cuelgue, un bloqueo, un reinicio solo o un valor saltado por una vista), hasta que la vacías con la app (vista Hacks → **Caja negra…** → Guardar…, Vaciar); antes solo parpadeaba unos 30 s tras un reinicio y un valor saltado no se veía. **No apagues el aparato antes de leerla:** al apagarlo se pierde. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)

### Alpha 7 — 2026-11-17

**Alpha 7** (marca `ALPHA7`) = la Beta 5.65: todo lo de las Betas 5.57-5.65 (abajo), publicado junto a RC4.11 / RC4.11S y la Beta 5.56. **Versión experimental, sin probar en el aparato:** úsala solo con una copia de la SD. Si el aparato se cuelga o se reinicia solo, Save parpadea en violeta al volver a arrancar: sin apagarlo, guarda la caja negra con la app (vista Hacks → **Caja negra…**) y adjúntala a tu informe. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)

### Beta 5.64 — 2026-11-17 (publicada dentro de la Alpha 7)

**Beta 5.64** (marca `B5.64`; = SC57.9) = la Beta 5.63 + lo siguiente, sin probar en el aparato.

- **Mute en el secuenciador de efectos:** el knob de cada par de pasos tiene un valor más, pasado el «al azar»: **mute** (LED rojo). En esos pasos el master entero se queda en silencio mientras dura el paso, con un fundido de 2 ms al entrar y al salir; la captura de Master FX y el clic del metrónomo no se silencian. → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)

### Beta 5.60 — 2026-11-13

**Beta 5.60** (marca `B5.60`; = SC57.5) = la Beta 5.59 + lo siguiente, sin probar en el aparato.

- **Volver al patrón guardado:** en cualquier vista de una pista (Preset, Note, Velocity, Gate, Micro Step, Pattern Settings, probabilidad, la vista cromática de los drums), **Clear + Duplicate** pregunta (Duplicate parpadea en blanco unos 5 s) y **Clear + Duplicate otra vez** devuelve el patrón que se ve a como está guardado en la tarjeta: los pasos, la automatización y los ajustes del patrón; en MIDI 1 / 2, también sus carriles extra. Save en rojo un momento = no se ha hecho (un proyecto nuevo sin guardar, un guardado pendiente, el fichero no está). En las demás vistas, Clear + Duplicate sigue terminando las listas del pattern mutate. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Beta 5.59 — 2026-11-13

**Beta 5.59** (marca `B5.59`; = SC57.4) = la Beta 5.58 + lo siguiente, sin probar en el aparato.

- **Cadenas de grupos de patrones (sustituyen a las reglas por patrón):** cada pista toca A × i → B × j → C × k y vuelve a A; A, B y C son tramos de patrones seguidos (por ejemplo 1-4, 3-5, 5-8) e i, j, k van de 1 a 16. En el modo cadena: Shift + pad de inicio + pad de final = el siguiente grupo; un pad de inicio y K1 = sus repeticiones; Clear + inicio de A = borra la cadena; Duplicate + inicio y una pista = la copia. Cada escena guarda la cadena de cada pista. Las reglas por patrón de proyectos anteriores no se usan. → [Guía: Vista Patterns y cadenas de patrones](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#patterns)

### Beta 5.58 — 2026-11-13

**Beta 5.58** (marca `B5.58`; = SC57.3) = la Beta 5.57 + lo siguiente, sin probar en el aparato.

- **Carriles extra del sinte propio de MIDI 1 / 2:** cada parámetro del motor que no está en los knobs secuenciables tiene su propio carril de automatización (hasta 25 por patrón, dos valores por paso: al principio y a la mitad). Se graban con Record + Play y valen Clear + knob, la foto de Record + paso, Nudge y los pasos que sueltan la automatización. Van en el fichero del proyecto, detrás de sus 160 780 bytes; los conservan el guardado en otro hueco, la copia de proyectos, Duplicate / Clear de patrones, la app de la tarjeta, cualquier copia de la carpeta y Components al volver a enviar el mismo proyecto. → [Guía: Páginas de knobs del motor](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Destinos con Duplicate + knob:** en otra página del motor, Duplicate + knob manda ese parámetro al primer hueco libre de los knobs secuenciables y después al de los no secuenciables; en esas páginas, Duplicate + knob deja el hueco libre. Shift + knob ya no elige el destino. → [Guía: Páginas de knobs del motor](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Sin los 48 instrumentos FM de fábrica:** el pad 8 mantenido ya no abre su lista (el pad 8 abre la página FM). Los mismos sonidos están como Parches demo en la app; deja sitio para los carriles extra. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.57 — 2026-11-13

**Beta 5.57** (marca `B5.57`; = SC57.1 + `jumprnd`) = la Beta 5.56 + lo siguiente (y un arreglo, en «Arreglos»), sin probar en el aparato.

- **Step flip con varias notas en un paso:** el salto va a uno de sus pasos al azar, todos con la misma probabilidad, y en cada vuelta se vuelve a elegir (antes ganaba siempre la última nota que enviaba el secuenciador). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.56 — 2026-11-13

**Beta 5.56** (marca `B5.56`; = SC57.1) = la Beta 5.55 + lo siguiente, probada en el aparato. Incluye las Betas 5.52-5.55, que no se publicaron.

- **Master FX mantenido.** En el Mixer, Mixer mantenido medio segundo o más enseña Master FX solo hasta que lo sueltas, y al soltar vuelve el Mixer; en Master FX, mantenido enseña el Mixer hasta que lo sueltas. Un toque cambia como siempre. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Morph de patches: ataque al momento.** Los pads 1 / 8 llevan la envolvente arriba de golpe; en Synth 1 / 2 todo el patch cambia en el mismo fotograma (antes 40 parámetros por fotograma: el ataque se notaba lento). K8 marca solo la caída; mantenidos, la envolvente se queda arriba. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Beta 5.55 — 2026-11-12

**Beta 5.55** (marca `B5.55`; = SC57) = la Beta 5.54 + lo siguiente, sin probar en el aparato.

- **Morph de patches: un morph a la vez.** Con un morph sonando, mantener patches 0,4 s en la vista Preset de otra pista abre el morph de esa pista y para el anterior (su sonido se queda donde está). Antes no se podía: esos patches solo se cargaban. Un toque en otra pista sigue cargando solo ese patch. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Beta 5.53 — 2026-11-12

**Beta 5.53** (marca `B5.53`; = SC56.8) = la Beta 5.52 + lo siguiente, sin probar en el aparato.

- **Retener knob: la luz se queda.** Mientras un knob retiene su asignación anterior, su luz sigue con el color y el brillo de antes del cambio de vista. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Caja negra: también los reinicios.** Además del panel colgado, apunta un fallo del procesador (dónde estaba el programa y qué falló), un bloqueo del aparato que acaba en reinicio y un reinicio por el vigilante (las últimas pulsaciones de antes), y el motivo del último reinicio. Lo apuntado sobrevive al reinicio y a seguir usando el aparato; solo se pierde si se queda sin corriente. La app de la tarjeta lo enseña con **Caja negra…**. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)

### Beta 5.52 — 2026-11-12

**Beta 5.52** (marca `B5.52`; = SC56.7) = la Beta 5.51 + lo siguiente, sin probar en el aparato.

- **Retener knob.** En la vista Setup, **Preset** lo enciende (verde) o lo apaga (de fábrica). Encendido, un knob que estás girando sigue con lo que hacía aunque cambies de vista, de pista o de página, o pulses o sueltes Shift a media vuelta, hasta que lo dejas quieto un segundo. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)

### Beta 5.51 — 2026-11-12

**Beta 5.51** (marca `B5.51`; = SC56.6) = la Beta 5.50 + lo siguiente, probada en el aparato.

- **Caja negra.** Si el panel se queda colgado mientras suena (la música sigue, nada responde), a los 15 s el aparato apunta lo último que pasó (las últimas pulsaciones, la vista, dónde estaba el programa) y se reinicia; al volver, Save parpadea en violeta 30 s. La app de la tarjeta lo lee con **Caja negra…** y lo guarda en un fichero para mandarlo. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)

### Beta 5.50 — 2026-11-11

**Beta 5.50** (marca `B5.50`; = SC56.5) = la Beta 5.49 + lo siguiente, sin probar en el aparato.

- **Morph de patches: morph lento, LFO cuadrado y colores.** K5 elige un destino y K6 la duración (al momento, o de ¼ a 32 compases del tempo): con K5 quieto medio segundo el sonido va de K1 a K5 y, al llegar, K1 toma el valor de K5. K1 y K5 muestran su patch en color (rojo, amarillo, verde, azul, con tonos intermedios). El LFO triangular pasa a cuadrado; K3 es la velocidad de los dos LFO; K8, además del tiempo de la envolvente, suaviza los LFO. El azar en cada paso desaparece. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Beta 5.49 — 2026-11-11

**Beta 5.49** (marca `B5.49`; = SC56.4) = la Beta 5.48 + lo siguiente, sin probar en el aparato.

- **El morph de patches con hasta 4 patches:** mantén hasta cuatro patches 0,4 s en la vista Preset (Synth 1 / 2 o el sinte propio de MIDI 1 / 2); K1 los recorre en el orden de los pads. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Beta 5.48 — 2026-11-11

**Beta 5.48** (marca `B5.48`; = SC56.3) = la Beta 5.47 + lo siguiente, sin probar en el aparato.

- **Mapa del algoritmo del FM de 8 operadores:** en la página FM, un toque al pad 7 lo fija (mantenido ½ s: mientras lo mantienes). En los pads 9-32 cada fila es una cadena que se lee de izquierda (moduladora) a derecha (portadora); un hueco = no interactúan. El color dice la relación armónica del ratio (verde entero, verde azulado x,5, naranja inarmónico, rojo fijo; violeta el feedback) y el brillo, el nivel. Un toque elige el operador (todas sus copias laten), Shift + operador lo calla mientras se ve el mapa, y mantener uno y tocar otro los enlaza o desenlaza: un algoritmo propio que se guarda con el patch y el proyecto. La lista de los 56 algoritmos pasa a **Shift + pad 7**. → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)

### Beta 5.47 — 2026-11-11

**Beta 5.47** (marca `B5.47`; = SC56.2) = la Beta 5.46 + lo siguiente, sin probar en el aparato.

- **El aparato dice qué firmware lleva, y las apps se adaptan:** la app de la tarjeta le pregunta al conectarlo por USB; la Beta 5.47 y las posteriores contestan con su nombre y la app ofrece todo. Con el firmware oficial (o una versión anterior, que no contesta) solo quedan las funciones que entiende el oficial: sin Parches custom ni Importar DX7…, sin el sinte propio en Sonidos del proyecto y sin los campos propios al editar un patrón. Un selector **Firmware: automático / solo stock / Hacks** lo fija a mano (Hacks para una versión anterior a la 5.47). El Editor de patches de la app Hacks + Remix pregunta lo mismo y, sin respuesta, no envía nada al aparato. Si el aparato no contesta, o lleva una versión más antigua que la última publicada de su serie, las dos enlazan el instalador. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)

### Beta 5.44 — 2026-11-10

**Beta 5.44** (marca `B5.44`; = SC55.9) = la Beta 5.43 + lo siguiente, sin probar en el aparato.

- **Mutate de patrones: Amount en ocho pasos y final de escena.** En la página de ajustes, Amount ocupa las columnas 4 y 5 (de todo a 1/8 de los huecos de la cadena; Repeats y Keep slot 1 pasan a las columnas 6 y 7). Para una pista que muta, su cadena termina con el último patrón de su lista: con escenas encadenadas, la escena cambia cuando la lista termina entera. → [Guía: Vista Patterns y cadenas de patrones](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#patterns)

### Beta 5.43 — 2026-11-10

**Beta 5.43** (marca `B5.43`; = SC55.8) = la Beta 5.42 + lo siguiente, sin probar en el aparato.

- **Mutate de patrones** (portado de [Rhythm Plus de mefisme](https://github.com/mefisme/rhythm-plus), MIT): en la vista Patterns o el Mixer, **Shift + un toque a Duplicate** da a cada pista una lista corta de patrones de su cadena en otro orden, que suena en bucle; **Shift + Duplicate mantenido** abre sus ajustes (longitud, tipo de longitud, cuánto cambia, repeticiones, mantener el primero); **Clear + Duplicate** lo termina. La misma semilla da la misma lista, también al volver a una escena. → [Guía: Vista Patterns y cadenas de patrones](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#patterns)

### Beta 5.42 — 2026-11-10

**Beta 5.42** (marca `B5.42`; = SC55.7) = la Beta 5.41 + lo siguiente, sin probar en el aparato.

- **Patches de ejemplo del sinte propio de MIDI 1 / 2:** [81 ficheros `.ctm`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches): 33 sonidos clásicos (bajos, solos, pads, metales, plucks, órgano, campana y percusión del VA-drum) y los 48 instrumentos del FM de 8 operadores, cada uno con los destinos de la página 4 (knobs secuenciables) y de Shift + pad 4 (no secuenciables) elegidos para su sonido. Se suben con la app de la tarjeta (Parches custom → Subir .ctm). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Los instrumentos FM traen sus destinos:** al cargar uno de la lista del pad 8, la página 4 y Shift + pad 4 pasan a los knobs que convienen a su familia (teclados, bajos, leads, pads, punteados, percusión, campanas, vientos). → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)

### Beta 5.40 — 2026-11-08

**Beta 5.40** (marca `B5.40`; = SC55.5) = la Beta 5.38 + lo siguiente (la 5.39 no se publicó: va dentro). Probada en el aparato la parte de la 5.39 (morph y colores).

- **Colores por categoría:** **Bass en azul acero** y **SFX en rojo** (antes rojo / rosa). → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### Beta 5.38 — 2026-11-08

**Beta 5.38** (marca `B5.38`; = SC55.3) = la Beta 5.33 + lo siguiente (las 5.34-5.37 no se publicaron: van dentro), sin probar en el aparato.

- **Morph de patches** de Synth 1 / 2 y del sinte propio de MIDI 1 / 2 (con su FM de 8 operadores): en la vista Preset, **mantén dos o más patches** 0,4 s y se abre la vista del morph. **K1** pasa de un patch al siguiente; **K2-K8** = LFO triangular, LFO de pasos al azar, azar por paso y envolvente; **pads 1 / 8** disparan la envolvente (sostenida mientras los mantienes); **pad 32** sale; **Clear + knob** = 0, **Clear + el botón de la pista** = todos a 0. En Synth 1 / 2 es su vista alternativa (Synth o Preset dos veces); en MIDI 1 / 2, **Preset** cambia entre el morph y los huecos. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)
- **Patches por categoría:** en la vista Preset de Synth 1 / 2 cada patch se ve en el color de su **categoría de Components**; None en el color de la pista, los huecos vacíos en blanco tenue. Al guardar (Clear + pad), **K1** elige la categoría (los demás knobs se apagan). → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)
- **Teclado externo a un paso:** con **Note** de la vista Setup encendido, mantén un paso en la vista de Synth 1 / 2 o MIDI 1 / 2 y toca un teclado MIDI externo: las notas entran en ese paso como los pads. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)

### Beta 5.33 — 2026-11-07

**Beta 5.33** (marca `B5.33`; = SC53) = la Beta 5.32 + lo siguiente, sin probar en el aparato.

- **Segunda página de instrumentos FM:** con el pad 8 mantenido, **Octave ▼ / ▲** pasa a una página con 24 nuevos: pianos (Grand Piano, Mellow Piano, Honky-Tonk, Tine Piano, Toy Piano), cuerdas (Slow Strings, Ensemble, Cello, Violin, Pizzicato, String Swell), vientos (Clarinet, Oboe, Bassoon, Alto Sax, French Horn, Trumpet, Pan Flute, Recorder, Harmonica) y sonidos largos (Cathedral, Bowed Glass, Evolving Pad, Long Bell). Los de la primera página tienen el release más largo. → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)

### Beta 5.32 — 2026-11-07

**Beta 5.32** (marca `B5.32`; = SC52.9) = la Beta 5.29 + lo siguiente (las 5.30 y 5.31 no se publicaron: van dentro), sin probar en el aparato.

- **Vista de flip** (pad 26 de la vista Preset de MIDI 1 / 2): el pad 26 abre y cierra la vista sin cambiar el modo; en la **fila 3**, **pad 17 = patch flip (PGM seq)** y **pad 18 = step flip**, uno u otro (tocar el encendido lo apaga); con step flip, la **fila 2** son las pistas destino. Step flip sin destino elegido = el último usado. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Funciones propias del modo de un oscilador** (página OSC 1, sin los dos osciladores): **K5 = sub-oscilador**, **K6 = ruido**, con Shift la envolvente → ellos; **K8 = LFO → sub**, Shift + K8 = LFO → ruido. Con dos osciladores siguen LFO / envolvente → FM / ring / mix. Se guardan con el patch y con el proyecto. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Antialias de 4 muestras** (BLEP) en la sierra, la supersaw y el pulso: por debajo de 8 kHz, unos −87 dB en las notas agudas (antes unos −60). → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- Arreglo de la beta: en la página FM, con los algoritmos en los pads 1-32 (Shift + K1), los pads 1 y 4 salían intercambiados. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.29 — 2026-11-06

**Beta 5.29** (marca `B5.29`; = SC52.6) = la Beta 5.28 + lo siguiente, sin probar en el aparato.

- **Duplicate + un hueco vacío = guardar el patch** del sinte propio ahí, al momento (Duplicate + un hueco ocupado sigue siendo el intercambio). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Fila de páginas reordenada:** pad 1 = knobs secuenciables (Shift + pad 1 = no secuenciables), pad 2 OSC 1, pad 3 OSC 2, **pad 4 = Filtro / VCA**, pad 5 modulación. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Knobs bipolares en dos tonos:** a la izquierda del centro un tono más claro del mismo color, en el centro tenue (motor de MIDI 1 / 2, drums, Digitise K4, la velocidad a tempo de Auto-Filter / Phaser); **K5 FM** pasado el máximo (el recíproco), en violeta. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Wavetable:** los patches de wavetable en **arena** en la lista; **Clear + pad 7** = el cuadro que señala K3 vuelve al de su tabla; **mucho menos aliasing con el warp** (SHAPE lejos del centro; en los extremos, algo más apagado). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Jankó:** con teclas mantenidas en las filas 2 y 4, Octave ▲ / ▼ mueve solo las filas 1 y 3 (medio tono; mantenido, una octava). → [Guía: Vista Scales y escala propia](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#escalas)
- **Advanced Setup, K3 = ganancia de las entradas externas:** de 0 a +24 dB, con el número en los pads; se guarda en los ajustes. → [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#advanced-setup)

### Beta 5.27 — 2026-11-06 (publicada dentro de la Beta 5.28)

**Beta 5.27** (marca `B5.27`; = SC52.4) = la Beta 5.26 + lo siguiente, sin probar en el aparato.

- **Sinte propio de MIDI 1 / 2, las páginas de los osciladores reordenadas** (oscilador, VA-drum y wavetable): OSC 2 = K1 ratio, K2 detune, K3 onda, K4 shape, K5 FM, K6 ring, K7 sync + bitwise, K8 mix; OSC 1 = K1 pitch, K2 fino, K3 onda, K4 shape / warp, K7 LFO → onda, y con Shift las envolventes / LFO a pitch, onda y shape. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **LFO y envolvente → FM, ring y mix** (K5, K6 y K8 de OSC 1; con Shift, la envolvente), guardados con el patch y el proyecto. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **FM con centro** (K5 de OSC 2): a la derecha OSC 2 modula a OSC 1, a la izquierda OSC 1 a OSC 2; pasado el máximo, las dos a la vez hasta 50 / 50. Más recorrido en las cantidades bajas. Los patches anteriores se cargan con la misma cantidad. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Sync clásico** (zona sync de K7): OSC 2 vuelve a empezar en cada ciclo de OSC 1; dentro de la zona, el knob sube OSC 2 (el barrido del sync). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Grabando, un knob sin carril toma uno libre:** con Record y Play, girar un knob del sinte propio que no está en los 8 carriles de la página 4 lo pone en el primer carril sin nada grabado en el patrón y lo graba. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.26 — 2026-11-06 (publicada dentro de la Beta 5.28)

**Beta 5.26** (marca `B5.26`; = SC52.3) = la Beta 5.25 + lo siguiente, sin probar en el aparato.

- **Wavetable: cambiar un cuadro y escuchar:** K7 (la posición de OSC 1) elige el cuadro; con el pad 8 mantenido, un sample pone su ciclo en ese cuadro; con el pad 7 mantenido, Shift + una tabla Nova cambia solo ese cuadro (sin Shift, la tabla entera). Cada toque en las listas suena la tónica hasta soltar el pad, y las listas funcionan también con la fila de motores abierta. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.25 — 2026-11-05

**Beta 5.25** (marca `B5.25`; = SC52.2; incluye las 5.17-5.24, que no se publicaron) = la Beta 5.16 + lo siguiente. Del FM de 8 operadores se probó en el aparato la Beta 5.20; lo demás, sin probar en el aparato.

- **FM de 8 operadores:** el motor FM del sinte propio de MIDI 1 / 2 pasa a 8 operadores con las envolventes del DX7 (rates / levels separados), 56 algoritmos (8 de ellos con los ocho operadores) y 24 instrumentos de partida; pad 7 mantenido = los algoritmos (tres páginas con Octave), pad 8 mantenido = los instrumentos, pad 3 = la envolvente de pitch. Los patches FM antiguos se cargan en el nuevo. Se guarda con cada patch propio y con el proyecto. → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)
- **Fila de motores nueva** (pad 27 de la vista Preset de MIDI 1 / 2): sin voz, VCA / VCF / FX, oscilador, VA-drum, wavetable, muestra, granular y FM; el secuenciador de efectos pasa al pad 31; los huecos de patches en el color de su motor. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Motor wavetable** (pad 21 de la fila de motores): el oscilador lee una tabla de hasta 9 cuadros, para los dos osciladores; K7 de OSC 1 / OSC 2 = la posición, K8 = LFO → posición, Shift + K8 = envolvente → posición, SHAPE = warp. Pad 7 mantenido = las 16 wavetables del sinte de stock (un toque llena la tabla); pad 8 mantenido = los samples del pack (un toque añade o quita un ciclo del sample). Se guarda con los patches propios y con el proyecto. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Página OSC 2 nueva** (oscilador, VA-drum, wavetable): K1 = **ratio** de OSC 2 respecto a su nota (centro = 1; ½ y ¼ a la izquierda; 2 … 31 a la derecha), K2 = **detune** ±50 cents, K3 SHAPE, K4 mezcla, K5 FM, K6-K8 como antes. Con el granular, la página sigue igual. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Latch en la vista Note:** con Shift y notas fijadas, los pasos ya no se ponen amarillos; el paso en que escribes las notas fijadas (Shift + paso) se ve turquesa, el color del latch, mientras lo mantienes. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **App de la tarjeta:** **Importar DX7…** (pestaña Parches custom) convierte un `.syx` del DX7 en parches custom con el FM de 8 operadores; reordenar un sinte Nova o un sample que usan proyectos pregunta si sus referencias se mueven; **Sonidos del proyecto…** (pestaña Patrones) cambia el sonido inicial de cada pista de un proyecto. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)
- **App Hacks + Remix** ([`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)): samples, patrones (del Tracks al Rhythm, la nota más grave de cada paso) y parches FM de 8 operadores entre tarjetas de un Circuit Tracks y de un Circuit Rhythm, carpetas y snapshots. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)

- **Step flip desde el patch flip:** el destino del secuenciador de saltos se elige ahora con el patch flip encendido (pad 26 de la vista Preset de MIDI 1 / 2): los pads 17-24 son las ocho pistas; una pista = step flip hacia ella (el pad 26 parpadea en su color), la misma otra vez = patch flip, el pad 26 lo apaga todo. La fila de motores (pad 27) ya no apunta. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

- **Sitio para funciones nuevas:** el segundo núcleo del DSP arranca con 8 K palabras de programa en lugar de 2 K (el mismo modo de memoria que el aparato usa en el primero); nada cambia en el uso ni en el sonido. Si el aparato no arranca: Scales + Preset + Note e instalar la Beta 5.16. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)

- **Más voces FM:** las voces FM del sinte propio de MIDI 1 / 2 las calcula ahora el otro núcleo del DSP: 6 por pista también con las dos pistas en FM poly (12 en total; antes 3 + 3), sin quitar tiempo al resto del sonido. Si ese núcleo no llega (unas 10 voces FM, unas 8 con el granular sonando), el límite de voces apaga una voz FM. El FM suena 1,3 ms más tarde que el resto, como el granular. → [Guía: Voces del sinte propio: polifonía y límite de voces](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-voces)

### Beta 5.16 — 2026-11-04

**Beta 5.16** (marca `B5.16`; = SC51.3; incluye las 5.13-5.15, que no se publicaron) = la Beta 5.12 + lo siguiente, sin probar en el aparato.

- **El bucle del sample capturado sigue al cambiar de proyecto o de pack:** con el bucle enganchado (Shift + pad 7 en Master FX) sonando, cargar otro proyecto u otro pack ya no lo para. Play parpadea en verde y el proyecto nuevo empieza cuando el bucle da la vuelta, a tiempo con él; el bucle sigue sonando y el sample capturado no se borra. Play otra vez = empezar ya. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx)
- **Accent del random-mutate más fuerte:** pad 27 (accent staccato en las notas, hi en los drums) sube la velocity de 0 a +64 (antes +32); en las notas, +64 = la mitad de la longitud. El ghost sigue de 0 a −32. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)
- **Velocity global para los sintes:** vista Setup, **K1** = velocity → amplitud y **K2** = velocity → filtro (0 = apagado, de fábrica), para los patches de Synth 1 / 2 que no usan velocity y el sinte propio de MIDI 1 / 2 con su fuente velocity a 0. LEDs en blanco. La curva de velocity de los pads (K1 de Advanced Setup) desaparece. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)

### Beta 5.12 — 2026-11-03

**Beta 5.12** (marca `B5.12`; = SC50.9) = la Beta 5.11 + lo siguiente, sin probar en el aparato.

- **Solo y solo flip en el Mixer:** pad 16 mantenido + pistas = solo, que se queda (pad 16 blanco) hasta otro toque al pad 16, que devuelve los mutes de antes. Sin solo, un toque al pad 16 = flip (naranja): mientras mantienes pistas suenan solo ellas y al soltarlas el Mixer vuelve a como estaba. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Dinámicas del random-mutate rehechas:** pad 25 sin dinámicas, pad 26 ghost (velocity −32 a 0), pad 27 accent staccato (velocity 0 a +32 y la nota más corta en proporción), pad 28 longitud (gate de la mitad al doble). En los drums: pad 26 = más suave con un roller al azar, pad 27 = más fuerte sin roller. El factor de Octave queda en ×0, ×1, ×2, ×4, ×8. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)

### Beta 5.11 — 2026-11-03

**Beta 5.11** (marca `B5.11`; = SC50.8) = la Beta 5.10 + lo siguiente, sin probar en el aparato.

- **Sitio para funciones nuevas:** los programas del DSP van comprimidos en el firmware y se descomprimen al cargarlos en el DSP, al encender. Deja libres unos 22 KB de memoria del firmware para funciones futuras; nada cambia en el uso ni en el sonido. Si el aparato no arranca: Scales + Preset + Note e instalar la Beta 5.10. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)

### Beta 5.10 — 2026-11-02

**Beta 5.10** (marca `B5.10`; = SC50.7) = la Beta 5.9 + lo siguiente, sin probar en el aparato.

- **Pads del random-mutate de los drums rehechos:** pad 25 = velocity ±16, pad 26 = roller en el micropaso 4, pad 27 = roller en los micropasos 3 y 6 (uno de los tres por paso; pad 28 apagado); el pad 32 adelanta o atrasa el paso entero 1 o 2 micropasos sin salir de él. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)

### Beta 5.9 — 2026-11-02

**Beta 5.9** (marca `B5.9`; = SC50.6; las Betas 5.7 y 5.8, = SC50.4 y SC50.5, no se publicaron: esta las incluye) = la Beta 5.6 + los arreglos de RC4.07 + lo siguiente, sin probar en el aparato.

- **Solo en el Mixer:** pad 16 mantenido + pads 1-8: esas pistas suenan y las demás se silencian; al soltarlo, los mutes se quedan. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Rollers en el random-mutate de los drums:** pad 27 = roller de velocity (el golpe mueve su velocity ±16 y se repite en la mitad del paso), pad 28 = roller de tresillo (se repite 2 y 4 micropasos después), con probabilidad de 25 % × factor. El ±16 del pad 28 pasa al roller de velocity; el pad 32 sigue siendo los micropasos. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)
- **Acorde inverso:** el pad 16 de la pantalla de acordes refleja el acorde hacia abajo desde la fundamental, que suena como nota más aguda. Sustituye al latch de ese pad; **Shift + fundamental** sigue fijando el acorde. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Destello del clic:** con el volumen del clic a 0 (K5 de Tempo / Swing), Clear destella en naranja en cada clic de la cuenta atrás y del metrónomo. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Beta 5.6 — 2026-11-02

**Beta 5.6** (marca `B5.6`; = SC50.3; la Beta 5.5, = SC50.2, no se publicó: esta la incluye) = la Beta 5.4 + los arreglos de [Arreglos](#arreglos) + lo siguiente, sin probar en el aparato.

- **Saltos parados:** con el transporte parado, un pad de una pista que apunta a otra hace sonar ese paso de la otra pista mientras lo mantienes, sin saltar. En los drums, su golpe con el sample elegido. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Saltos o motor:** el pad 27 parpadea en el color de la pista apuntada; apuntar apaga el motor y encender un motor deja de apuntar. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Saltos, solo 32 pasos:** al apuntar, la pista pasa a los pasos 1-16 y Octave solo se mueve entre 1-16 y 17-32; el Octave que ya no puede moverse se apaga, y en la Note ampliada los dos. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Filtro, VCA, efecto de fábrica:** el orden de la cadena del sinte propio pasa a ser filtro → VCA → efecto; con el pad 29 encendido, VCA → efecto → filtro. Un proyecto o patch guardado conserva el pad, así que su orden se invierte. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Knobs de tipos más lentos:** al menos 16 clics por tipo en la forma del LFO, el algoritmo FM y el modo de nota del granular. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Random-mutate:** los pads 17 y 25 en blanco; el número del factor se ve 0,6 s. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)

### Beta 5.4 — 2026-11-01

**Beta 5.4** (marca `B5.4`; = SC50.1; las Betas 5.1, 5.2 y 5.3, = SC49.8, SC49.9 y SC50, no se publicaron: esta las incluye) = la Beta 5.0 + los arreglos de [Arreglos](#arreglos) + lo siguiente, sin probar en el aparato.

- **Random-mutate rediseñado, en notas y drums:** en el modo 2 de la vista de probabilidad las filas 3 y 4 son una sola botonera por paso: pad 17 apagado, pads 18-20 otra nota de la escala (probabilidad ×1, ×2, ×4), pads 21 / 22 una octava arriba (probabilidad baja / alta), pads 23 / 24 una octava arriba o abajo (baja / alta), pad 25 dinámicas sí / no, pads 26-28 sus modos (acentos; acentos y longitud; longitud al azar), pad 32 micropasos sí / no. **Octave en esa vista = un factor de ×0 a ×8** que multiplica las probabilidades de la pista. En los drums, el sample en lugar de la nota; sus micropasos valen para todo el drum y solo retrasan el golpe. Los valores que ya estaban en los pasos cambian de significado. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)
- **La resonancia del filtro master, en Octave:** en la vista FX, con Shift, los Octave enseñan el valor como las octavas del original: Octave ▼ brillante en la mitad alta, tenue en la baja y apagado en 0; Octave ▲ al revés, apagado en 127. → [Guía: Vista FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#vista-fx)
- **Sweep entre dos pasos de automatización:** en la vista Velocity de Synth 1 / 2 y MIDI 1 / 2 con Shift, mantén un paso amarillo y pulsa otro paso amarillo: cada carril con valor en los dos queda en línea recta entre ellos, en los pasos de en medio. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Secuenciador de saltos en MIDI 1 / 2:** con la fila de motores abierta, los pads 9-16 apuntan la pista a cualquiera de las otras siete; sus notas dejan de sonar y hacen saltar el patrón de esa pista al paso que indican, en el mismo paso de la nota. En su vista Note, los pads 17-32 son los pasos 1-16 (Octave ▲, 17-32); en la ampliada, los 32 pads son los pasos 1-32; la escala no cambia nada. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Buscar versiones nuevas en el instalador:** un enlace en el paso 2 consulta las versiones publicadas y añade a la lista las que tu instalador no lleva, listas para enviar. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)
- **Jankó rediseñado:** una sola disposición, Shift + pad 8 (fuera el pad 24): en la Note ampliada la pareja de filas de arriba repite la de abajo y, con una tecla mantenida, Octave mueve solo la pareja a la que no pertenece la tecla. → [Guía: Vista Scales y escala propia](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#escalas)
- **Destello de cada nota:** con Shift mantenido, en cualquier vista, el botón de cada pista destella en **blanco** durante 100 ms con cada nota que toca, venga del secuenciador, de los pads, del arpegiador o de MIDI (antes se quedaba encendido mientras la nota sonaba). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Beta 5.0 — 2026-10-29

**Beta 5.0** (marca `B5.0`; = SC49.7; las betas que amplían RC4 se numeran 5.x) = RC4.02 (sus arreglos, en [Arreglos](#arreglos)) + lo siguiente, sin probar en el aparato (las Betas 3.44 a 3.49, = SC48.8 / SC48.9 / SC49.1 / SC49.2 / SC49.5 / SC49.6, no se publicaron: están incluidas; SC49, SC49.3 y SC49.7 dejan sitio en la flash quitando código y tablas que ya no se usaban y calculando seis tablas del DSP al encender, SC49.4 quitando el modo comb de los drums y lo que quedaba del Vinyl).

- **Record mantenido + paso se ve:** mientras mantienes el paso de una foto (Record mantenido + paso, en todas las pistas), su pad se ve en amarillo. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Bloqueos de estado y rampas de los drums:** Record mantenido + 1-16/17-32 en las vistas de un drum cambia su carril extra a **bloqueos de estado**: cada paso guarda un estado con los 14 valores de los knobs nuevos del drum (16 niveles cada uno) o queda dentro de una **rampa** entre dos estados, que suena micropaso a micropaso. Grabando, girar esos knobs guarda estados y los que quedan en línea recta se vuelven rampa (de un barrido quedan el inicio, las paradas y los giros); Record mantenido + paso = un estado con los valores de ahora. Hasta 80 estados por proyecto. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Vista de automatización de los drums:** la vista Velocity de un drum con Shift (o fijada pulsando Velocity otra vez; en los drums la velocity fija queda en Shift + Velocity) funciona como la de Synth 1 / 2: en **amarillo** los pasos con automatización (pitch, decay, distorsión, EQ o el carril extra; en bloqueos de estado, en amarillo tenue los de rampa), en **rojo** los marcados. **Shift + un paso amarillo** pone sus valores en los knobs y en el sonido, con los knobs que mueve en amarillo, hasta soltar Shift; **Shift + un paso sin automatización** lo marca (otra vez, lo desmarca): al sonar, el pitch, el decay, la distorsión, el EQ y el parámetro del carril extra vuelven a los valores guardados en el proyecto; **Clear + paso** (con la vista fijada, o Clear antes que Shift) borra su automatización y deja el golpe. En bloqueos de estado, mantener un paso lo escucha y tocar otro mientras tanto dibuja una rampa. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Quitado: el modo comb del filtro de los drums** (para dejar sitio): Shift + K5 pasa por EQ tilt, paso banda, notch y DJ; un proyecto guardado con el comb suena con el EQ tilt. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Carril extra de los drums:** cada drum tiene un carril de automatización más, guardado en los bits libres de cada paso de su patrón. De fábrica lleva el **pitch cromático** (los pads de la vista cromática graban ahí y el carril de pitch queda para K1); **Record mantenido + un knob** le asigna otro parámetro (K2, K4, K6, K7 y su capa Shift con K1, K2, K4, K7), **Record mantenido + un pad cromático** vuelve al pitch cromático; el knob asignado se ve blanco mientras mantienes Record (el pitch cromático: Preset parpadea). Grabando, girar ese knob escribe el paso que suena; Clear + ese knob a la izquierda lo borra; la foto (Record mantenido + paso) lo incluye. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Shift + Preset = el sonido del proyecto:** en las vistas de Synth 1 / 2, Shift + Preset devuelve el patch entero del sinte a como está guardado en el proyecto (o como se cargó); en las de MIDI 1 / 2 con el sinte propio encendido, el sinte propio guardado con el proyecto (sin él, sus valores por defecto). Con Shift, Preset se ilumina en amarillo donde funciona. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Knobs en amarillo al escuchar la automatización de un paso:** en la vista Velocity, Shift + un paso amarillo enciende en **amarillo** los knobs que mueve, con el brillo de su valor, hasta soltar Shift. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Clear + paso en la vista Velocity = borrar solo la automatización:** con o sin Shift (Clear primero), borra la automatización de los knobs de ese paso y deja sus notas. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)

- **Shift = las pistas que suenan:** con Shift mantenido, en cualquier vista, el botón de cada pista (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) se enciende en **blanco** mientras suena una nota suya y se apaga cuando termina. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Vista Velocity con Shift (soltar la automatización):** los pasos conservan su color y solo se ven en **amarillo los que tienen automatización** (los marcados, en rojo); **Shift + un paso amarillo** pone sus valores de automatización en los knobs y en el sonido hasta soltar Shift, y al soltarlo todo vuelve a como estaba. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **La foto (Record mantenido + paso) también en Synth 1 / 2 y los drums:** en la vista de pista de Synth 1 / 2, Record mantenido + un paso escribe en ese paso los macros que no están donde los guarda el patch cargado; en la de un drum, el pitch, el decay, la distorsión y el EQ que no están en su valor por defecto; cada uno en su carril (Mixer y FX sin tocar). → [Guía: Vista de pista de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)

### RC4 / RC4S — 2026-10-28

**RC4** (marca `RC4`; = SC48.6) = RC2.11 + **todas las funciones de las betas**: las publicadas hasta la Beta 3.41 (abajo) + las de la Beta 3.42 + un arreglo (ver [Arreglos](#arreglos)); la Beta 3.43 (= RC4) no se publicó aparte. El limitador de voces y el arreglo, probados en el aparato; muchas funciones de las betas, todavía no: usa una copia de la SD. **RC4S** (`RC4S`): la misma, sin escrituras propias en la SD ni en la memoria interna. La guía explica ahora cómo se comportan las voces del sinte propio (cuántas, el volumen de los acordes, el límite de voces). → [Guía: Voces del sinte propio](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-voces)

### Beta 3.42 — no publicada (incluida en RC4)

- **MIDI 1 / 2 otra vez = su vista Preset:** con la vista Note de MIDI 1 / 2 en pantalla, pulsar su botón otra vez abre su vista Preset, sin prisa (ya no hay que pulsar dos veces seguidas). Desde las demás vistas de la pista el botón lleva a su Note, como siempre. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Limitador de voces del sinte propio:** si el DSP se va a quedar sin tiempo (muchas voces con releases largos, sobre todo en FM), se apaga la voz soltándose más baja (o, si no hay, la nota mantenida más antigua) antes de que se oiga un traqueteo; después el sinte toca con las voces que caben y cada 2 s prueba con una más. También en los unísonos. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Acordes más fuertes:** en poly y en los unísonos cada voz baja menos según cuántas suenan (una o dos notas, igual; cuatro, a 0,71; seis, a 0,58). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Poly por defecto:** un proyecto que nunca eligió modo de voz toca MIDI 1 / 2 en poly. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

### Beta 3.41 / Beta 3.41S — 2026-10-28

**Beta 3.41** (marca `B3.41`; = SC48.4) = Beta 3.40 (y con ella las 3.38-3.40, que no se publicaron) + lo siguiente, sin probar en el aparato. **Beta 3.41S** (`B3.41S`): la misma, sin escrituras propias en la SD ni en la memoria interna.

- **Notas fijadas en verde azulado:** con Shift mantenido, las teclas de las notas fijadas (Shift + tecla) se ven **verde azulado brillante**; las demás no cambian. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Shift + paso = las notas fijadas en ese paso:** en la vista Note, con notas fijadas en la pista, **Shift + un paso** las escribe en él (las que ya están no se repiten; hasta 6; un paso de largo, velocity 100); con Shift mantenido y notas fijadas, los pads de paso en amarillo. Sin notas fijadas, Shift + paso es el de stock. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Pantalla de acordes, cambio al momento:** cambiar el tipo, la inversión o un modificador con un acorde sonando (mantenido o fijado) cambia el acorde al instante, sin volver a pulsar la fundamental; las notas comunes siguen sonando y el **arpegiador** sigue con las notas nuevas. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Latch de acordes:** en la pantalla de acordes, **Shift + fundamental** fija el acorde entero hasta volver a pulsar esa fundamental (o Clear + el botón de la pista); con Shift, su fundamental en verde azulado. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Modificadores del arpegio:** las octavas (Shift + pads 1-4) en **arena**, para distinguirlas de cuándo cambia la octava (pads 5-8, azul cielo). → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

### Beta 3.40 — no publicada (incluida en la Beta 3.41)

**Beta 3.40** (marca `B3.40`; = SC48.3) = Beta 3.39 + el arreglo de RC2.11 (el editor de CC ya no deja knobs muertos al descartar un cambio y al guardar sale a la vista Preset: ver [Arreglos](#arreglos)) + lo siguiente, sin probar en el aparato:

- **128 patches del sinte propio:** la vista Preset de MIDI 1 / 2 tiene **8 páginas** de 16 huecos (Octave ▼ / ▲), en el relleno de los 128 registros de patch del pack (antes 4 páginas, 64). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Knobs no secuenciables:** la página 4 del sinte propio pasa a llamarse **knobs secuenciables**, y **Shift + pad 4** abre otra página de **8 knobs con destino asignable** igual (Shift + knob = el destino entre los 33 parámetros; Clear mantenido, luego Shift + knob = el de fábrica) que **no se graban** como automatización; de fábrica Ataque, Decay, Sustain, SHAPE, LFO → filtro, Env → tono, MIX OSC 1 / 2 y Gain del VCA. Sus destinos se guardan con los patches propios (y con el proyecto). → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Modificadores del arpegio:** con el arpegiador del patrón encendido, **Shift + pads 1-16** de Pattern Settings: **octavas** (pads 1-4: sin ampliar, +1, +1 / -1, +2 / -1), **cuándo cambia la octava** (pads 5-8: al terminar la vuelta, en cada nota, cada 3, cada 4), **groove** (pads 9-12: ninguno, nota / nota con puntillo, swing, cada nota dos veces) y **reinicio** (pads 13-16: tras una vuelta entera, 1 / 3 / 5 notas más y vuelve al principio). Las octavas se cuentan sobre lo que sale del groove y del reinicio. Con el arpegiador apagado, Shift + pad sigue siendo el primer paso de stock. Se guardan con el proyecto. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)
- **Nudge nuevo:** el pad 26 de Pattern Settings mueve el **tramo elegido** (del primer al último paso) **un paso atrás**, y **Shift + pad 26 un paso adelante**: el tramo mantiene su largo, el paso que ocupa pasa al hueco que deja, y si toca el paso 1 o el final (16 / 32) rota el patrón entero. En las pistas de notas y en los drums. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)
- **Latch sin colores:** con Shift en la vista Note, las teclas ya no se ven en amarillo / verde; la nota que suena se ve blanca como siempre. **Clear + el botón de la pista** suelta todas sus notas fijadas.
- **Dobles pulsaciones = atajos con Shift:** **Scales dos veces** = el editor de la escala propia (Shift + Scales); **Velocity dos veces** = velocity fija (Shift + Velocity); y al revés, **Shift + Synth 1 / 2** = la vista de la fuente y **Shift + MIDI 1 / 2** = su vista Preset (lo que da pulsarlos dos veces). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Páginas de knobs de MIDI 1 / 2:** un toque deja la página; **mantener el pad ½ s o más** la enseña solo mientras lo mantienes. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset) → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)

### Beta 3.39 — no publicada (incluida en la Beta 3.41)

**Beta 3.39** (marca `B3.39`; = SC48.2) = Beta 3.38 + lo siguiente, sin probar en el aparato:

- **Jankó como el teclado cromático:** **Shift + pad 8** del editor de la escala propia enciende ahora una disposición con las filas **por parejas**: la de abajo empieza en la tónica (C D E F♯ G♯ A♯ C D) y la de encima es **medio tono más grave** (B C♯ D♯ F G A B C♯), como en el teclado cromático de stock; en la Note ampliada la pareja de arriba es una octava más aguda. La disposición anterior (cada fila medio tono más aguda) pasa a **Shift + pad 24**; los proyectos guardados con ella la conservan. Con las dos, los pads de la **tónica** se ven en el color de la tónica. **Octave: un toque = medio tono, mantenido = una octava.** → [Guía: Vista Scales y escala propia](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#escalas)

### Beta 3.38 — no publicada (incluida en la Beta 3.41)

**Beta 3.38** (marca `B3.38`; = SC48.1) = Beta 3.37 + lo siguiente, sin probar en el aparato:

- **Metrónomo en el cue:** con el modo cue del Mixer encendido, el clic del metrónomo y el de la cuenta atrás suenan **solo en el cue** (salida derecha): la mezcla de la izquierda sale sin clic. Sin el modo cue, por las dos salidas, como siempre. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)

### Beta 3.37 — 2026-10-27

**Beta 3.37** (marca `B3.37`; = SC48) = Beta 3.36 + lo siguiente, sin probar en el aparato. **Beta 3.37S** (marca `B3.37S`) = la Beta 3.37 sin escrituras propias en la SD (como RC2.10S): lo que el mod escribiría en la tarjeta no hace nada.

- **Sonidos de partida del FM:** con el FM encendido, **mantén el pad 8**: los pads 9-24 son 16 instrumentos listos para tocar (piano, piano eléctrico, órgano, pluck, arpa, marimba, bajo, campana, cuerdas, pad, flauta, clarinete, metales, bombo, caja, hi-hat), en el color de su familia. Pulsar uno carga todo el FM de ese sonido y suena la tónica (con Shift, sin sonar). El pad 7 mantenido sigue enseñando los 16 algoritmos. → [Guía: FM de 4 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm)
- **MIDI 1 / MIDI 2 dos veces** = su vista Preset (la del sinte propio), como el botón Preset; ahí, con el motor apagado, el pad 27 se ve gris. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Teclado externo al arpegiador en el botón Note de la vista Setup** (verde encendido, rojo tenue apagado); antes era el pad 22 de Advanced Setup. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Note con el step-drummer:** en MIDI 1 / 2 con el step-drummer encendido, **Note** pasa por Note → Note ampliada → step-drummer. → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)
- **Secuenciador de efectos:** un hueco de la fila inferior sin efecto asignado toca el efecto de arriba de su columna (pad 26 = pad 1 … pad 30 = pad 5). → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)
- **Escucha previa en el cue:** con el modo cue, elegir un patch de sinte (toque o Shift) y **Shift + sample** de un drum se oyen solo en el cue; un golpe en vivo de ese drum vuelve a la mezcla. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Curva de velocity de los pads:** en **Advanced Setup, K1** = −8 … +8 (el centro es el original): a la derecha los pads son más sensibles, a la izquierda más duros. Al girarlo, el número en los pads y Velocity encendido. Vale para todas las vistas y se guarda en los ajustes. → [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#advanced-setup)

### Beta 3.36 — 2026-10-27

**Beta 3.36** (marca `B3.36`; = SC47.9) = Beta 3.35 + lo siguiente, sin probar en el aparato. **Beta 3.36S** (marca `B3.36S`) = la Beta 3.36 sin escrituras propias en la SD (como RC2.10S): lo que el mod escribiría en la tarjeta no hace nada.

- **Parejas estéreo de drums:** mantén **Drum 1** y pulsa **Drum 2** (o Drum 3 + Drum 4): Drum 1 / 3 suena a la izquierda y Drum 2 / 4 a la derecha con el sample siguiente del pack (un sample estéreo = dos huecos seguidos), los dos con los knobs, el patrón, el nivel, los envíos y el sidechain de Drum 1 / 3. El patrón de Drum 2 / 4 no suena mientras dura la pareja; sus pads y sus notas MIDI lo tocan solo, a la derecha. Los knobs de Drum 2 / 4 = **apertura estéreo** (K2), **desafinación** en cents (K1) y desviaciones de decay, filtro, resonancia, LFO, envolventes, ring mod e inicio. Elegir otro sample en Drum 2 / 4 fija la distancia. Se guarda con el proyecto; el mismo gesto vuelve a dos drums separados. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Selector de samples del sinte propio (modo muestra):** poner un flip en un paso sin nota añade allí **la última nota que tocaste** en la pista (60 si ninguna), para que el flip suene. Los pasos enseñan notas y flips: **melocotón** = nota con flip, **verde azulado** = nota sin flip, **violeta** = flip sin nota. **Borrar la nota** de un paso con flip en la vista Note (Clear + paso, o el paso mantenido + su tecla) **deja el flip**, que solo se ve en el selector. → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)

### Beta 3.35 — 2026-10-26

**Beta 3.35** (marca `B3.35`; = SC47.8) = RC2.10 + lo de la Beta 3.34 + lo siguiente; **probada en el aparato** (2026-10-26):

- **Menos aliasing en el oscilador del sinte propio de MIDI 1 / 2:** la sierra, las siete sierras de la supersaw y la cuadrada / el pulso se generan con PolyBLEP. En las notas agudas desaparecen los tonos metálicos que no pertenecen a la nota (unos 40 dB menos: en el do 7, de −18 a −60 dB por debajo de 8 kHz); en las graves suenan igual. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **El wavefold limita su amplificación en las notas agudas** (unas 6,7 veces en la nota 72, 3,9 una octava más arriba, 2,4 dos), para no llenar el sonido de aliasing; en las graves y medias, como antes. El seno y el triángulo sin pliegue no cambian. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Beta 3.34 — 2026-10-26

**Beta 3.34** (marca `B3.34`; = SC47.7) = RC2.09 + lo de la Beta 3.22 + funciones nuevas sin probar en el aparato (reúne las betas 3.23-3.33, que no se publicaron):

- **Polifonía del sinte propio de MIDI 1 / 2** en todos sus motores salvo el granular (una voz): el oscilador (también la supersaw), dos osciladores, el VA-drum (cada golpe con su envolvente de tono y de volumen y su ruido), el FM (cada nota con sus cuatro operadores) y el modo muestra (también en estéreo). Hasta 4 notas por pista, cada una con su velocity; la envolvente, el filtro y el efecto son los de la pista; soltar una nota con otras pulsadas la apaga y la última suena con el release; una nota de más quita la voz de la más antigua. **El FM tiene 6 voces compartidas:** una pista sola en FM poly o unísono, 6; MIDI 1 y MIDI 2 en FM, 3 cada una. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Modo de voz en el pad 32** de la vista Preset de MIDI 1 / 2: un toque abre los ocho modos en los pads 17-24: **retrigger**, **legato**, **glide** (como legato, pero la altura se desliza entre las notas ligadas), **uni retrig**, **uni legato**, **uni glide**, **uni always-glide** (el unísono se desliza siempre, también tras soltar todas las teclas) y **poly**. Los que se llaman igual, del mismo color (retrigger / uni retrig verde, legato / uni legato amarillo, glide / uni glide verde azulado; uni always-glide violeta, poly magenta). Con el desplegable abierto, **K1 = la cantidad del glide** y **K2 = la desafinación del unísono** (las voces en la misma nota, desafinadas de forma simétrica). Shift + pad 29 los recorre en ese orden. Se guarda con el patch del sinte propio y con el proyecto. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Motor FM mejorado:** feedback como el del DX7, operadores casi senoidales, envolventes sin escalones, sin aliasing en notas y ratios altos, el timbre igual a lo largo del teclado, las fases a cero en cada golpe de los percusivos y las campanas; la velocity y la altura de la nota cambian el brillo (según el algoritmo); SHAPE, Env → forma y LFO → forma de la página OSC 1 (y con ellos la ADSR, el LFO, la matriz y los carriles) cambian cuánto modulan los moduladores; **Shift + K1-K4 con centro** (derecha el ataque, izquierda el operador percusivo con su propio decay); los clics de cada ratio desafinan +2,5 cents cada uno; **manteniendo el pad 7, los pads 9-24 son los 16 algoritmos** (pulsar uno lo elige y suena; con Shift, sin sonar); **Clear + pad 7** = una voz tocable del algoritmo elegido. Arreglos: el VCA cortaba el release y el principio de cada golpe, los ratios altos se quedaban en 16, la desafinación de las cuerdas era la mitad, una nota muy corta o la nota de escucha no sonaban, Clear + MIDI 1 / 2 no reiniciaba el FM. → [Guía: FM de 4 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm)
- **Modo muestra en estéreo:** el **K7 de la página OSC 1** (WAVE) es la anchura: a la izquierda mono; al girarlo, el sample elegido a la izquierda y el segundo a la derecha (de fábrica el siguiente del pack: un sample estéreo = dos huecos seguidos). En el selector, **Shift + el sample ya elegido** pasa a elegir el segundo (parpadea en verde azulado) y **Shift + el segundo** vuelve al primero; al cambiar el primero el segundo lo sigue; **Shift + sample** = elegirlo sin que suene. Dura lo del sample más largo. La parte estéreo pasa por el filtro del motor y sigue el VCA, el nivel, el panorama, el mute y el sidechain de la pista (también la del granular con Shift + K4, que salía casi mono). → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)
- **Arpegiador** (issues #13 y #14): **el paso mantenido** con el transporte parado se arpegia (antes sus notas sonaban a la vez); **teclado externo al arpegiador** (Advanced Setup, **pad 22**; apagado de fábrica): las notas que llegan por MIDI al canal de Synth 1 / 2 o MIDI 1 / 2 se arpegian como los pads; **Shift + tecla = latch** en la vista Note de las pistas de notas, hasta la siguiente pulsación de esa nota (con Shift, las teclas en amarillo y las fijadas en verde). → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings) · [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#advanced-setup) · [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Shift + pad de un patch** del sinte propio = cargarlo sin la nota de escucha. **Matriz:** el primer paso de cada destino = cantidad 0; **Clear + MIDI 1 / 2** pone a cero las cantidades sin borrar los destinos. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset) · [Guía: Matriz de modulación](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-matriz)

### Beta 3.22 — 2026-10-25

**Beta 3.22** (marca `B3.22`; = SC46.5) = RC2.09 + lo de la Beta 3.21 + lo siguiente, sin probar en el aparato:

- **Drums, K7 a la izquierda = scan del inicio:** en lugar del vibrato, cada golpe empieza donde está el LFO del drum, desde el inicio de Shift + K3 hasta |valor| / 64 del sample más allá (sin pasar nunca el corte). El LFO ya no vuelve a empezar con cada golpe; con el LFO a tempo, el primer tiempo cae en el inicio. A la derecha, el trémolo de siempre. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)

### Beta 3.21 — 2026-10-24

**Beta 3.21** (marca `B3.21`; = SC46.4) = la Beta 3.20 + lo siguiente, sin probar en el aparato:

- **Fusión USB** (petición del issue #10): en Advanced Setup, el **pad 23** hace que lo que entra por el **DIN In** (un teclado conectado con cable MIDI) salga también por **USB** hacia el ordenador, junto al MIDI del propio aparato. Verde encendida; se guarda en los ajustes. Con Clock Tx encendido no se copian el reloj ni el transporte del DIN In; el SysEx no se copia; lo que entra por USB no se reenvía. → [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#advanced-setup)

### Beta 3.20 — 2026-10-24

**Beta 3.20** (marca `B3.20`; = SC46.3) = RC2.08 + lo de la Beta 3.17 + lo siguiente, sin probar en el aparato (reúne las Betas 3.18 y 3.19, que no se publicaron):

- **Modo General MIDI de los drums** (vista Setup): **K4** lo enciende (a la derecha, verde) y lo apaga (a la izquierda); **K5-K8**, los knobs sobre las pistas de drums, eligen la nota GM de Drum 1-4 (35-81; de fábrica 36 bombo, 38 caja, 42 y 46 charles). Encendido, cada golpe de Drum 1-4 sale por MIDI con su nota GM en lugar de 60 / 62 / 64 / 65, por el canal de drums del Setup (10 de fábrica). Cada nota nueva suena una vez y su número se ve en los pads; **Shift** o salir de Setup lo confirma; apagar K4 cierra el número y los drums vuelven a salir como en stock. Se guarda en los ajustes del aparato. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Disposición isomórfica Jankó** (un caso de la escala propia): en el editor (Shift + Scales), **Shift + pad 8** la enciende. Cada fila sube un semitono y cada columna un tono desde la tónica de stock: cada tipo de acorde tiene la misma forma en cualquier tono. **Octave = medio tono**. Se guarda con el proyecto. → [Guía: Vista Scales y escala propia](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#escalas)
- **Pantalla de acordes** (Note ampliada de Synth 1 / 2 y MIDI 1 / 2, **Shift + pad 8**): fila 1 el tipo (mayor, menor, 7, m7, maj7, sus4, dim, aum; con Shift sus2, 6, m6, add9, 9, 7sus4, quinta), fila 2 la inversión, voicing abierto, la fundamental una octava abajo, diatónico y latch; las filas 3-4 son las fundamentales y tocan su acorde mientras se mantienen. Se graba como notas normales del patrón; el arpegiador arpegia el acorde. El tipo no se guarda. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)

### Beta 3.17 — 2026-10-21

**Beta 3.17** (marca `B3.17`; = SC46) = RC2.06 + lo de la Beta 3.15 + lo siguiente, sin probar en el aparato (reúne la Beta 3.16, que no se publicó):

- **El sinte propio de MIDI 1 / 2 se guarda con el proyecto:** al guardar, el motor, sus valores, la matriz de modulación, los destinos de la página 4 y la FM de las dos pistas van con el proyecto; al cargarlo vuelven como sonaban (antes eran globales: cargar otro proyecto dejaba el sonido del anterior). Van en bytes que el original no usa de los patrones 1-5 de MIDI 1 / 2 (no cambian lo que suenan); un proyecto de antes no lo lleva y el sonido se queda como estaba. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset) · [Guía: Qué vuelve tras reiniciar y dónde se guarda](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#guardado)
- **Página 4 del motor (los carriles): con Shift + knob, los pads 9-24 enseñan dónde está el destino** elegido, como la matriz de modulación (su página y su knob); mientras se ve, esos pads no cargan patches. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Beta 3.15 — 2026-10-21

**Beta 3.15** (marca `B3.15`; = SC45.8) = RC2.06 + lo de la Beta 3.14 + lo siguiente, sin probar en el aparato:

- **Teclado partido: mantén un botón de pista** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4): mientras lo mantienes, los 8 knobs (y sus luces) son los de esa pista; al soltarlo vuelven a la primera. Un toque corto (sin girar un knob) lo cierra, como antes. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)

### Beta 3.14 — 2026-10-21

**Beta 3.14** (marca `B3.14`; = SC45.7) = RC2.05 + lo de la Beta 3.12 + lo siguiente, sin probar en el aparato (reúne la Beta 3.13, que no se publicó):

- **FM de 4 operadores** como variante del oscilador del sinte propio de MIDI 1 / 2: **pad 24** de la fila de motores (violeta); sus knobs en el **pad 7**: K1-K4 ratio de cada operador, K5-K8 nivel; Shift + K1-K4 ataque, Shift + K5 algoritmo, Shift + K6 feedback, Shift + K7 ruido, Shift + K8 release (más largo con más velocity). Envolventes A/R con sustain fijo por operador. **16 algoritmos:** los clásicos (pila, ramas, órgano…), percusivos (bombo con caída de tono, caja con ruido, metal / charles, tom), campanas (campana, tubular) y cuerdas (cuerdas, ensemble). Se guarda con los patches del sinte propio. → [Guía: FM de 4 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm)

### Beta 3.12 — 2026-10-20

**Beta 3.12** (marca `B3.12`; = SC45.5) = RC2.04 + funciones nuevas sin probar en el aparato (reúne las betas 3.3-3.11; de ellas solo se publicó la 3.3, su entrada abajo):

- **Granular en estéreo:** Shift + K4 = dispersión estéreo de los granos, el panorama de la pista = la proporción izquierda / derecha; Shift + K3 bipolar: izquierda reverso, derecha dispersión del tono ±24. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **LFO a tempo:** los knobs de velocidad de LFO (motor de MIDI 1 / 2, LFO 2 de la matriz, drums, Auto-Filter y Phaser de Master FX) son bipolares: derecha = libre, izquierda = a tempo, con el ciclo en el primer tiempo del compás. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Página 4 del motor de MIDI 1 / 2 (los carriles de automatización): Shift + knob = el destino de ese carril** (los 33 parámetros, en el orden y los colores de la matriz; Clear mantenido y luego Shift + knob = el de fábrica), guardado con los patches del sinte propio. **Record mantenido + un paso** = los valores que no están en su inicial, escritos en los carriles de ese paso (reasignando carriles si hace falta). → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Vista Velocity: Shift + pad de paso = ese paso suelta la automatización** (Synth 1 / 2, MIDI 1 / 2): ningún carril suena y lo automatizado vuelve a la posición de su knob. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **Pad 27 de la vista Preset de MIDI 1 / 2 = la fila de motores** en los pads 17-23 (pad 27 otra vez = la lista de patches). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Banco de acordes:** con Record de Setup en amarillo (grabar los ruteos internos), nada se graba en una pista de notas silenciada en el Mixer; sus pasos suenan y se graban solo en el sinte del canal compartido. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Mixer con Shift:** la repetición de escena que suena, en blanco, mientras suena una escena con 2 repeticiones o más. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Arpegiador:** en el orden en que se pulsan las notas (una nota soltada deja su hueco y la siguiente lo ocupa), y con el random-mutate del paso del acorde, también en vivo. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)
- **Motor de MIDI 1 / 2, SHAPE:** en la sierra, de sierra normal (izquierda del todo) a **supersaw** de 7 sierras (derecha del todo); en el triángulo, a la izquierda del centro, **rampas exponenciales**. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Beta 3.3 — 2026-10-19

**Beta 3.3** (marca `B3.3`; = SC44.6) = RC2.02 + funciones nuevas sin probar en el aparato (reúne Beta 3.1 / 3.2, que no se publicaron):

- **Vista FX: Shift + Octave ▲ / ▼ = resonancia del filtro master** de 16 en 16, con tope en 127 / 0 (Octave en amarillo con Shift). El botón 1-16 / 17-32 vuelve a ser el de stock. → [Guía: Vista FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#vista-fx)
- **Vista FX: Shift + pad 25 = filtro master apagado / encendido.** Apagado suena como con el filtro al centro aunque se mueva su knob (el LED del knob en rojo); al encenderlo vuelve en la posición actual del knob. → [Guía: Vista FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#vista-fx)

### RC2.02 / RC2.02S — 2026-10-18

**RC2.02** (ficheros y marca `R202`; = SC44.3) = RC2.01 + todo lo de la **Beta 3.0** (su entrada, abajo: matriz de modulación del sinte propio, teclado partido con cualquier par de pistas de notas, LFO con triángulo por defecto y sample & hold suavizado, el código del ARM compactado). **RC2.02S** (`R202S`) = RC2.02 sin escrituras propias en la SD, como RC2.01S. La Beta 3.0 no se publicó por separado.

### Beta 3.0 — 2026-10-18

**Beta 3.0** (marca `B3.0`; = SC44.3) = RC2.01 + lo siguiente (reúne las betas 1.31 y 1.32, que no se publicaron). Las RC siguen en RC2.01 / RC2.01S. Las betas ya no tienen versión «S»: solo las RC.

#### Novedades (solo Beta 3.0)

- **Matriz de modulación del sinte propio de MIDI 1 / 2 (C16):** con el motor encendido, el **pad 6** de la vista Preset es una página de knobs nueva (azul claro). **K1-K8 = ocho fuentes:** velocity, nota (C3 = 0), azar por nota, LFO 2, envolvente 2, golpe de un drum, posición en el patrón, azar por pasos. **La posición de cada knob es el destino y la cantidad:** a la izquierda del todo apagado; al girar se pasa por los 33 parámetros de las páginas de knobs, un tramo cada uno, y dentro del tramo la cantidad crece. Knobs lentos (dos clics por paso, 16 pasos por destino); el LED en el color de la página del destino y el brillo de la cantidad; mientras giras, los pads enseñan dónde está el destino. **Shift + K4 / K5 / K6 / K8** = forma y velocidad del LFO 2, ataque y caída de la envolvente 2, qué drum y su caída, cada cuántos pasos. **Clear + knob** = fuente apagada; **Clear + pad 6** = todas. Se guarda con los patches del sinte propio (también al intercambiarlos o copiarlos entre packs). → [Guía: Matriz de modulación](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-matriz)
- **Teclado partido con cualquier par de pistas de notas:** mantén uno de Synth 1, Synth 2, MIDI 1, MIDI 2 y pulsa otro: arriba la pista que mantuviste primero, abajo la otra. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- **LFO del sinte propio de MIDI 1 / 2** (página 5, Shift + K8): una séptima forma, **sample & hold suavizado** (violeta): se desliza de un valor al azar al siguiente durante cada vuelta. El sample & hold de escalones (blanco) sigue. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **LFO 2 de la matriz de modulación** (Shift + K4): también **sample & hold suavizado** (violeta), y sus colores son los del LFO del motor (triángulo verde, sierra magenta, cuadrada roja, sample & hold blanco). → [Guía: Matriz de modulación](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-matriz)

#### Cambios (solo Beta 3.0)

- El código del ARM ocupa 3 264 B menos (las constantes de 32 bits en tablas compartidas); el comportamiento es el mismo.
- En el teclado partido de Synth 1 + Synth 2, si mantienes primero Synth 2, Synth 2 queda arriba. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-nota)
- El LFO del sinte propio empieza en **triángulo** cuando el proyecto no guarda forma (un proyecto nuevo o de antes); antes, el diente de sierra inverso. Un patch propio de antes de las formas sigue cargando el diente de sierra inverso. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### RC2.01 / RC2.01S — 2026-10-18

**RC2.01** (ficheros y marca `R201`; = SC44.1) = RC2 + lo siguiente; **RC2.01S** (`R201S`) = RC2.01 sin escrituras propias en la SD, como RC2S.

- **El sample capturado de Master FX va antes del filtro master:** el filtro master actúa sobre el sample que suena (pad 7 y los huecos), y la captura (pad 32) graba la mezcla sin el filtro. Hasta RC2 iba después: la captura llevaba el filtro y el sample sonaba sin él. Los efectos de Master FX siguen detrás de los dos. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)

### RC2 / RC2S — 2026-10-17

**RC2** (marca `RC2`) = **Beta 1.30** (SC44) como segunda versión candidata: RC0.9 + todo lo de las betas 1.0-1.30 (sus entradas, abajo). **RC2S** (marca `RC2S`) = la versión más segura: RC2, pero nada del mod escribe ni borra en la tarjeta o en la memoria interna: esas peticiones se rechazan en cualquier pack (el LED de Save en rojo) y los guardados del original pasan. En RC2S no hacen nada guardar la captura con el proyecto, intercambiar o copiar samples y patches entre packs, los patches del sinte propio, guardar el patch del sinte, copiar proyectos y borrar packs. Lo marcado «solo Beta 1.x» en los manuales anteriores es ahora «desde RC2».

- Modo muestra: las filas 1-2 del selector (los pasos) tienen fondo verde azulado. → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-muestra)

### Beta 1.30 — 2026-10-17

**Beta 1.30** (marca `B1.30`; = SC44) = Beta 1.29 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Novedades (solo Beta 1.30)

- **Modo muestra del sinte propio de MIDI 1 / 2 (C15):** un estado nuevo del pad 27 (verde azulado, entre el granular y el secuenciador de efectos): la pista toca **un sample del pack de un golpe** a la altura de cada nota (**C3 = como se grabó**), por el filtro, el efecto y el LFO del motor; el VCA se queda abierto y el sample suena hasta el final (una voz por pista: cada nota lo vuelve a empezar). → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)
- **Selector de samples en la vista Note ampliada** (Note dos veces, en ese modo): filas 3-4 = 16 samples, **Octave ▼ / ▲** = 4 páginas (los 64 del pack); tocar uno = el sample de la pista (y suena). Filas 1-2 = los pasos: **mantener un paso y tocar un sample** = **sample flip** de ese paso; **Clear + paso** lo quita; **1-16 / 17-32** = la otra mitad. Con **Record + Play**, tocar un sample graba la nota y su flip. → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)

#### Cambios (solo Beta 1.30)

- El pad 27 llega al secuenciador de efectos una pulsación más tarde (el modo muestra va antes). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- Los flips van en el carril de la automatización de nivel de la pista MIDI: un flip sustituye el nivel grabado en su paso. → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)

### Beta 1.29 — 2026-10-17

**Beta 1.29** (marca `B1.29`; = SC43.9) = Beta 1.28 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Novedades (solo Beta 1.29)

- **Formas del LFO del sinte propio de MIDI 1 / 2:** en la página 5 de knobs, **Shift + K8** elige la forma del LFO: diente de sierra inverso (azul, la de siempre), diente de sierra (magenta), triángulo (verde), cuadrada (roja), seno (verde azulado) y sample & hold (blanco: un valor al azar en cada vuelta). Un paso cada 4 clics, sin dar la vuelta. Con Shift, el LED de K8 enseña la forma en su color. Se guarda con el proyecto y en los patches propios (los guardados antes cargan la de siempre). Con el motor VA-drum el LFO sigue siendo su ruido. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

#### Interno (solo Beta 1.29)

- **El programa del DSP, más corto:** el código propio del núcleo 0 usa la forma de una palabra de las lecturas y escrituras de memoria con desplazamiento (la que usan las voces del original): 441 palabras menos y el mismo sonido (comprobado en emulación, memoria idéntica bloque a bloque). Deja sitio para lo siguiente: 372 palabras libres tras las formas del LFO (antes 8).

### Beta 1.28 — 2026-10-17

**Beta 1.28** (marca `B1.28`; = SC43.8) = Beta 1.27 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

- **Sidechain de los drums con Synth 1 / 2 y MIDI 1 / 2:** en las páginas de drums de la vista Sidechain (**Shift + FX**, luego **Octave ▼**), los **pads 1-4 de la fila 1** eligen **Synth 1, Synth 2, MIDI 1 o MIDI 2** como disparo del drum del último preset tocado: cada nota del **patrón** de esa pista abre su envolvente, como un golpe de drum (las notas tocadas en directo no). La elegida se ve en el color del drum; un pad 5-8 vuelve a un drum. Como el resto del sidechain entre drums, no se guarda con el proyecto. → [Guía: Vista Sidechain](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#sidechain)

### Beta 1.27 — 2026-10-17

**Beta 1.27** (marca `B1.27`; = SC43.7) = Beta 1.26 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Cambios (solo Beta 1.27)

- **Pitch de los drums:** **K1 vuelve a ser el pitch de stock**, continuo y lineal como en el original (se guarda, se automatiza, sale por CC). Los **pads de la vista cromática transponen encima** en semitonos (los dos se multiplican) y, grabando, cada pad queda en su paso dentro del **mismo carril de pitch** del drum: un paso guarda un movimiento del knob o una nota cromática. Shift + K6 vuelve a ser el de stock. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista) · [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)
- **Clear + K1:** a la izquierda (sostenido, como en el original) borra la automatización de pitch, pasos cromáticos incluidos; a la derecha, el pitch al centro. Las dos ponen además el cromático al centro. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Clear + el botón de un drum:** borra la automatización de sus knobs en el patrón que suena y pone sus ocho knobs a los valores por defecto. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Resolución del arpegiador** (Shift + pads 17-24 de Pattern Settings, en las pistas de notas y en los drums): ahora en el orden de los pads de sync rate de stock, **más lenta a la izquierda y más rápida a la derecha**: pad 17 = 1/4 … pad 21 = 1/16 … pad 24 = 1/32T (antes iba al revés). Lo guardado en los proyectos conserva su resolución. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

#### Novedades (solo Beta 1.27)

- **Shift + Play = cuantizar** el patrón que suena en la pista elegida (la de la vista en pantalla): las notas y los golpes grabados fuera de la rejilla van al paso más cercano (en los micropasos 1-2, al inicio de su paso; en los 3-5, al inicio del siguiente; los del último paso, al primero). En los drums, un paso con varios golpes (un redoble) se queda como está. Con Shift pulsado el LED de Play se ve amarillo, y verde después de cuantizar. Sustituye al Shift + Play del original (otra forma de arrancar la reproducción). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Gate retrigger del sinte propio de MIDI 1 / 2:** en su vista Preset, **Shift + pad 29** lo enciende / apaga (con Shift: verde = encendido, por defecto; amarillo = apagado). Apagado = **legato**: con otras notas pulsadas, una nota nueva cambia la altura sin volver a disparar la envolvente. Se guarda con el proyecto. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 1.26 — 2026-10-17

**Beta 1.26** (marca `B1.26`; = SC43.6) = Beta 1.25 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Novedades (solo Beta 1.26)

- **Modo cue en el Mixer:** en la página de panorama (Octave ▼), **Shift + un knob a la derecha** lo enciende y **a la izquierda** lo apaga (Octave ▼ rosa encendido, blanco apagado; se guarda en el aparato). En el modo, la **salida izquierda** lleva la mezcla en mono como siempre y la **derecha** solo las pistas que mandas al cue: cada knob de panorama es el envío de esa pista al cue, desde el centro hacia la derecha (a la izquierda no hace nada; Clear + knob = sin cue). Una pista silenciada también se puede escuchar en el cue: sigue el patrón en el paso en que está y suena solo por la derecha; su pad sigue tenue y los pads de pista (también Shift + pad, al compás siguiente) la sacan o la meten en la mezcla. Los paneos de las pistas no se tocan y vuelven al salir; la reverb, el delay y Master FX son los de la mezcla (el cue los oye). → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Vista cromática de los drums:** grabando, cada pad vuelve a quedar en su paso (el valor cromático de K1); Clear + K1 a la izquierda borra los pasos cromáticos del patrón que suena. → [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)

#### Cambios (solo Beta 1.26)

- Los drums ya no graban ni reproducen automatización de **panorama**: ese carril del patrón guarda ahora sus pasos cromáticos (ninguna de las 173 sesiones de la copia lo usaba). → [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)
- **Sinte propio de MIDI 1 / 2, página 3 (OSC 2):** sus ocho valores en los ocho knobs, sin Shift, según la serigrafía: K1 Oscillator = TUNE 2, K2 Osc mod = SHAPE 2, K3 Amp envelope = MIX OSC 1 ↔ OSC 2, K4 Filter envelope = FM, K5 Filter frequency = FINE 2, K6 Resonance = BITSYNC, K7 Modulation = WAVE 2, K8 FX = RING. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Beta 1.25 — 2026-10-17

**Beta 1.25** (marca `B1.25`; = SC43.5) = Beta 1.24 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Cambios (solo Beta 1.25)

- **Pitch de los drums en dos partes:** **K1 = cromático** (un semitono por paso del knob, propio del mod; se guarda con el proyecto; LED tenue en el centro) y **Shift + K6 = el pitch de stock**, continuo y lineal como en el Circuit original. El pitch guardado en los proyectos, su automatización y su CC son el continuo, así que un proyecto de stock suena igual. Clear + K1 a la derecha = cromático al centro; Clear + K6 a la derecha = también el continuo al centro. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Vista cromática de los drums:** los pads fijan el valor cromático (K1); ya no se graba la altura por paso. → [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)

#### Novedades (solo Beta 1.25)

- **Clear + Synth 1 / 2** (con su vista en pantalla): sus ocho macros vuelven a los valores del patch cargado (leído otra vez del pack). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Beta 1.24 — 2026-10-16

**Beta 1.24** (marca `B1.24`; = SC43.4) = Beta 1.23 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

#### Novedades (solo Beta 1.24)

- **Sidechain disparado por patrones de Synth 1 / 2 y MIDI 1 / 2:** en la vista Sidechain (Shift + FX), los pads 1-4 de la fila 1 (antes apagados) eligen Synth 1, Synth 2, MIDI 1 o MIDI 2 como fuente del ducking de la pista elegida, junto a los drums 1-4 (pads 5-8). Cada nota del patrón de esa pista dispara la envolvente, como un golpe de drum. Se guarda con el proyecto. → [Guía: Vista Sidechain](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#sidechain)
- **Mixer, Shift + pad de pista (1-8):** silencia / activa esa pista **en el compás siguiente**; el pad parpadea mientras espera; otra vez lo cancela. Parado, al momento. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Clear + botón de un drum** (con su vista en pantalla): sus ocho knobs (las dos capas) vuelven a sus valores por defecto. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

#### Cambios (solo Beta 1.24)

- **Step-drummer de MIDI 1 / 2:** todos los destinos son bipolares: un par vacío está en el centro (64, LED tenue) y el knob suma o resta al valor que tenga el parámetro en la página del motor; el LED se ilumina más cuanto más se aleja, hacia los dos lados (Beta 1.23 dejaba WAVE, FM, MIX, SHAPE y decay en 0). → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)

### Beta 1.23 — 2026-10-16

**Beta 1.23** (marca `B1.23`; = SC43.3) = Beta 1.22 + un cambio en el step-drummer. Las RC siguen en RC0.9 / RC0.9S.

- **Step-drummer de MIDI 1 / 2:** el punto sin modulación de cada knob depende de su destino: el centro (64) para los bipolares (tono de los dos osciladores, tono del OSC 2, envolvente → filtro) y 0 para los unipolares (WAVE, FM, MIX, SHAPE, decay, que solo suman). Un par vacío empieza ahí, y el LED del knob enseña la cantidad: tenue = sin modulación, más brillante cuanto más se aleja (hacia arriba o hacia abajo). Antes todos empezaban en 64 y el LED enseñaba el valor (a media luz sin modulación). Lo mismo en la página 2 con destino y en el toggle pitch-vel (la transposición cuenta desde ese punto). → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)

### Beta 1.20 — 2026-10-16

**Beta 1.20** (marca `B1.20`; = SC43) = Beta 1.19 + las funciones de Pattern Settings en los drums y tres arreglos de grabación. Las RC siguen en RC0.9 / RC0.9S.

- **Frecuencia, dinámicas y random-mutate en los drums**, en su vista de probabilidad (Pattern Settings dos veces = modo 1; pad 25 de su Pattern Settings = modo 2), como en las pistas de notas. El random-mutate cambia el sample del golpe: 25 % de ±1 (el de al lado en su fila), 25 % de ±8 (otra fila), 12 % de cada uno. Las dinámicas solo retrasan el golpe dentro de su paso. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)

### Beta 1.19 — 2026-10-16

**Beta 1.19** (marca `B1.19`; = SC42.9) = Beta 1.18 + la grabación del arpegiador de los drums. Las RC siguen en RC0.9 / RC0.9S.

- **El arpegio de los drums se graba con Record** (en marcha, no en la cuenta atrás): cada golpe escribe en el patrón su micropaso, su sample como sample flip del paso (uno por paso: queda el último) y, en un paso vacío, su velocity. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

### Beta 1.18 — 2026-10-16

**Beta 1.18** (marca `B1.18`; = SC42.8) = Beta 1.17 + el arpegiador de los drums. Las RC siguen en RC0.9 / RC0.9S.

- **Arpegiador de los drums:** en el Pattern Settings de un drum, **Shift + pad 25** lo enciende para el patrón que suena, **Shift + pads 27-32** = orden, **Shift + pads 17-24** = resolución (como en las pistas de notas). En la vista Preset del drum, al mantener varios samples a la vez el drum salta de sample en sample en ese orden (a la rejilla del drum en marcha, al tempo parado); al soltarlos vuelve a su sample elegido. No se graba. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

### Beta 1.17 — 2026-10-16

**Beta 1.17** (marca `B1.17`; = SC42.7) = Beta 1.16 + lo pedido tras probarla. Las RC siguen en RC0.9 / RC0.9S.

- **Step-drummer:** en Synth 1 / 2 un par vacío empieza en 0 (empezaba en la posición del macro: con el macro arriba, todos los knobs al máximo). La transposición del toggle pitch-vel es de un grado cada 8 pasos del knob (MIDI −8 … +8 desde el centro, sintes 0 … +16) y, con el toggle, los destinos de tono de la página pitch ya no mueven además el sinte propio (la nota salía de la escala). → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)
- **Vista Micro Step, pads 31 / 32:** con los dos apagados, el pad 31 abre el selector y elegir una longitud enciende la longitud fija; el pad 32 enciende el gate por pulsación. Con uno encendido, pulsarlo otra vez lo apaga y pulsar el otro cambia de uno a otro. Ya no hay pulsación larga. → [Guía: Vista Micro Step (pistas de notas)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#micropasos)
- **Rollers de los drums con el transporte parado:** suenan al tempo del proyecto mientras se mantienen. → [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)
- **Pad 29 de MIDI 1 / 2** (orden de la cadena) en el color de la página VCA-VCF. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 1.16 — 2026-10-16

**Beta 1.16** (marca `B1.16`; = SC42.6) sustituye a Beta 1.3: lleva todo lo nuevo desde entonces (Beta 1.4-1.15 no se publicaron). Las RC siguen en RC0.9 / RC0.9S. En el manual, lo de la beta va marcado **solo Beta 1.16**.

- **Arpegiador por patrón** (C, Pattern Settings): **Shift + pad 25** lo enciende, **Shift + pads 27-32** = orden (fractal, deconstruido, arriba, abajo, ping-pong, aleatorio), **Shift + pads 17-24** = su resolución, distinta del tempo de la pista. Arpegia los acordes de la secuencia y las notas mantenidas en vivo. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)
- **Escala propia** (**Shift + Scales**): hasta 7 notas y un periodo en un piano de dos octavas desde la tónica; se guarda con el proyecto. → [Guía: Vista Scales y escala propia](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#escalas)
- **Metrónomo con cuenta atrás** (**Shift + Clear**): sin metrónomo (rojo), metrónomo (verde), solo cuenta atrás (magenta), las dos (verde azulado); con la cuenta atrás, Record + Play = un compás antes de grabar. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Vista Micro Step** (Gate dos veces): **pad 32** = la duración de una nota introducida a mano es lo que se mantiene el pad; **pad 31** = longitud fija con selector. → [Guía: Vista Micro Step (pistas de notas)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#micropasos)
- **Rollers de micropasos** en las filas 1-3 de la vista Note ampliada de los drums; con Record se graban. → [Guía: Vista cromática y de escala de los drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-cromatica)
- **Step-drummer:** destino propio de la página velocity (pads 17-24) y **toggle pitch-vel** (pad 32): la página pitch transpone las notas en grados de la escala y la página velocity cambia la velocity, además de sus destinos. → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#step-drummer)
- **K3 de los drums partido:** izquierda = decay de stock, derecha (pasado 127) = ataque; **Shift + K3**: izquierda = inicio del sample, derecha = corte. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-pista)
- **Sidechain de los drums con los knobs:** en las páginas de drums de la vista Sidechain, K1-K4 = ataque, hold, decay y profundidad del drum del último preset tocado. → [Guía: Vista Sidechain](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#sidechain)
- **Canales de Program Change** del proyecto en Setup (pads 29 / 30): escucha y salida, 16 por defecto; lo recibido se reenvía por el de salida. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Clear + pad 25** en Pattern Settings borra las dinámicas y el random-mutate del patrón; **Clear + knob** del sinte propio: derecha = valor por defecto (lavanda), izquierda = borrar su automatización (rojo). → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings) · [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)
- **Preset otra vez** en la vista Preset de un drum = vista cromática encendida / apagada. → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-preset)

### RC0.9 / RC0.9S y Beta 1.3 — 2026-10-14

RC0.9 = RC0.8 + una protección. RC0.9S = RC0.8S con el nombre nuevo (no escribe nada por su cuenta: no la necesita). **Beta 1.3** (marca `B1.3`; = SC41.3) = Beta 1.2 + la misma protección.

- **El pack de la memoria interna es de solo lectura para el mod.** Nada del mod escribe ni borra en él (guardar el sample capturado, copiar o intercambiar samples y patches hacia él, guardar patches del sinte o del sinte propio, copiar proyectos, borrar el pack): se niega y el LED de Save se enciende en rojo un momento. Se puede leer de él y copiar desde él a un pack de la tarjeta. Los guardados del propio aparato no cambian. → [Guía: Vista de packs](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#packs)

### RC0.8 / RC0.8S y Beta 1.1 — 2026-10-14

RC0.8 = RC0.7 + un arreglo. RC0.8S = RC0.7S + el mismo (**S**). **Beta 1.1** (marca `B1.1` en el aparato; = SC41.1) sustituye a Beta 1.0.

- **Secuenciador de efectos: valor random** (LED blanco, al final del recorrido del knob): en cada paso con nota suena uno de la lista al azar (los huecos con efecto asignado y el gesto mecánico del pad 31). → [Guía: Vista del step-drummer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#step-drummer)

### RC0.7 / RC0.7S y Beta 1.0 — 2026-10-14

RC0.7 = RC0.6 + dos arreglos. RC0.7S = RC0.6S + los mismos (**S**). **Beta 1.0** (marca `B1.0` en el aparato; = SC40.9) sustituye a BETA5: lleva los arreglos y todo lo nuevo desde entonces. En el manual, lo de la beta va marcado **solo Beta 1.0**.

- **Cadenas de patrones** con un **modo cadena** de todo el proyecto (Shift + Octave ▲ / ▼ en Patterns) que cada escena recuerda; escenas encadenadas en otro color, pistas que parpadean, **repeticiones de escena** (Shift + pads 9-16 del Mixer). → [Guía: Vista Patterns y cadenas de patrones](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#patterns) · [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#mixer)
- **Nudge** y **órdenes de reproducción fractal y deconstruido** (pads 26-28 de Pattern Settings), en todas las pistas. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#pattern-settings)
- **Frecuencia** del paso (cada n vueltas) y **dinámicas** aleatorias (velocity, posición, duración) en la vista de probabilidad. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#probabilidad)
- **Master FX:** gesto mecánico en el pad 31 y Glitch en el pad 6; Digitise K3 = envío momentáneo al delay, K4 = envolvente; **los 20 knobs, los huecos y el compresor se guardan con cada proyecto**. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)
- **Knobs en la vista Sidechain:** K1-K4 = ataque, hold, decay y profundidad; K7 / K8 = ataque y release del compresor master. → [Guía: Vista Sidechain](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#sidechain)
- **Patches del sinte propio de MIDI 1 / 2 de un pack a otro** (Duplicate + A, otro pack, Duplicate + B). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Record en la vista Setup** = grabar también en el sinte lo que le manda una pista MIDI por el canal compartido. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#setup)
- El LFO del Auto-Filter y del Phaser arranca al activar el efecto (ya en RC0.6). → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)

#### Probado en el aparato (2026-10-14)

Frecuencia y dinámicas, cadenas de patrones y escenas, Nudge y órdenes (pistas de notas), gesto mecánico, Glitch en el pad 6, Digitise K3 / K4, knobs de tipo en color, knobs del sidechain, guardar el patch del sinte, patches del sinte propio (también entre packs) y copiar proyectos. Sin probar: lo añadido en la Beta 1.0 sobre eso (modo cadena global, drums, Master FX por sesión, compresor en Sidechain, Record en Setup) y los dos arreglos.

### BETA5 — 2026-10-12

Versión beta (= SC39.6): BETA4 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». Acompaña a RC0.5 / RC0.5S, que no cambian. En el manual van marcadas **solo BETA5** (también las de las betas anteriores).

#### Novedades

- **Copiar proyectos a otro hueco o a otro pack** (A17). En la vista Projects, Duplicate + pad A elige el proyecto y Duplicate + pad B lo copia; sobre un hueco ocupado pregunta antes. → [Guía: Vista Projects](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#projects)
- **Knobs de tipo en colores.** Con Shift, el modo de filtro de drums (K5), el tipo de distorsión de drums (K8) y el modo de nota del granular (K6) enseñan el tipo elegido como un color, no como un brillo. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-pista)

#### Cambios

- La vista de efectos del master se llama **Master FX** en toda la documentación.

### BETA4 — 2026-10-12

Versión beta (= SC39.4): BETA3 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». Acompaña a RC0.5 / RC0.5S, que no cambian. En el manual van marcadas **solo BETA4** (también las de las betas anteriores).

#### Novedades

- **Guardar el patch del sinte en el pack** (A15). En la vista Preset de Synth 1 / 2, Clear + pad pregunta (el hueco parpadea en blanco) y Clear + el mismo pad otra vez guarda el patch tal como suena, con sus cambios. El original solo puede con Components. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-preset)
- **Destinos de los macro knobs** (A16). En la vista de la fuente del sinte el pad 32 abre un editor: un knob elige su macro y Octave ▼ / ▲ recorre ranura, inicio, fin, destino y profundidad; los pads dibujan el número (el destino por su CC / NRPN). → [Guía: Vista de la fuente del sinte](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-fuente) · [Guía: Matriz de modulación y destinos de los macros](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#destinos)
- **`tools/patchtool.py`** (A14): en el PC, los patches del sinte propio de un pack (Components no los conoce): cada patch es un fichero `.ctm`: lista los 64 huecos con su índice, sube y baja patches, los copia entre huecos y packs, lee y edita el motor y los parámetros, crea patches nuevos, los nombra y vacía huecos.
- **Escucha al cargar un patch del sinte propio** (A14): mientras mantienes el pad suena la tónica de la escala. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Clear + botón MIDI 1 / 2** (A14): los valores del motor de esa pista a los iniciales. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

#### Cambios

- **Patches del sinte propio de MIDI 1 / 2** (A14): el guardado pasa a **Clear + pad dos veces** (como el del sinte); **Duplicate + A + B intercambia** dos huecos; los huecos vacíos se ven en violeta. Ya no existen Duplicate + pad = guardar ni Clear + pad = vaciar (BETA2 / BETA3). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **rc_uploader:** las versiones que escriben en la tarjeta (todas menos las «S») piden marcar una casilla antes de enviar: copia de la microSD hecha y no usar la memoria interna para guardar proyectos. → [Guía: Instalar y volver atrás](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#instalar)

### RC0.5 / RC0.5S — 2026-10-12

RC0.5 = RC0.4 + un cambio. RC0.5S = RC0.4S + el mismo cambio (**S**). La beta que la acompaña es **BETA3** (= SC39.2: RC0.5 + las funciones de BETA2).

- **El sample capturado pasa por los efectos de Master FX** (C5, **S**). El sample que se dispara con el pad 7 (o desde un hueco de la fila inferior) sonaba sin los efectos de Master FX; ahora pasa por todos. A cambio, la captura (pad 32) graba la salida **sin** los efectos de Master FX (antes los llevaba). El Glitch queda también delante de los otros efectos. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)

### BETA2 — 2026-10-12

Versión beta (= SC39.1): BETA1 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». En el manual van marcadas **solo BETA2** (también las de las betas anteriores).

#### Novedades

- **Patches del sinte propio de MIDI 1 / 2** (A14). En la vista Preset de MIDI 1 / 2 las filas 2 y 3 son 16 huecos de patch del motor de la pista: tocar carga, Duplicate + pad guarda, Clear + pad vacía; Octave ▼ / ▲ cambia entre 4 páginas (64 huecos por pack, compartidos por las dos pistas). Un patch guarda el motor elegido y todos sus valores. Se guardan en la tarjeta, en el espacio libre que hay detrás de los patches de sinte del pack. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)
- **Selector de fuente del granular** (D5). Shift + K8 de la página granular recorre la captura (rojo) y el sample que tiene en ese momento cada drum (naranja, amarillo, violeta, verde azulado); el elegido queda fijado aunque el drum cambie después. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-knobs)

#### Cambios

- **Clear + pad de página** (C1). En la vista Preset de MIDI 1 / 2, Clear + un pad de página (1-5) devuelve a los valores iniciales los knobs de esa página. Clear + pad 27 (BETA0 / BETA1: todo el motor a la vez) ya no reinicia nada. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

### BETA1 — 2026-10-12

Versión beta (= SC39): BETA0 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». En el manual van marcadas **solo BETA1** (también las de BETA0).

- **Random-mutate por paso** (C8). En la vista de probabilidad (Shift + Pattern Settings) la fila 4 (pads 25-32, melocotón) da a cada paso una probabilidad de que sus notas salten de octava y / o cambien a otra nota de la escala del proyecto al sonar: apagado, octava 6 %, escala 6 %, las dos 6 %, escala 12 %, octava 12 %, escala 25 %, octava 25 % + escala 50 %. Sin Record la nota cambiada suena esa vez; con Record se escribe en el paso. En Synth 1 / 2 y MIDI 1 / 2. La fila 3 sigue siendo la probabilidad del original. → [Guía: Vista de probabilidad (pistas de notas y drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#probabilidad)
- **Teclado partido Synth 1 + Synth 2** (A12). Mantén un Synth y pulsa el otro: las dos filas de arriba tocan Synth 1 y las dos de abajo Synth 2, cada uno con su escala, octava y velocity. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-nota)
- **Patches de sinte por modo de voz** (A13). En la vista Preset de Synth 1 / 2: mono azul oscuro, glide lavanda, poly como siempre. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-preset)

### BETA0 — 2026-10-11

Versión beta (= SC38.7): RC0.4 + funciones nuevas aún sin probar en el aparato. Sin versión «S». En el manual van marcadas **solo BETA0**.

- **Stretch del granular** (D5). Shift + K6 tiene un tercer modo de nota, **stretch**: el tramo de K2 al final del sample dura K3 pasos (1 a 64) a cualquier tempo sin cambiar el tono, alineado con el inicio del transporte. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-knobs)
- **MIDI Thru: Merge y Filter** (B5). Duplicate en Advanced Setup pasa por Thru → Out 2 → **Merge** (el DIN In y el MIDI del aparato por el jack Thru, LED amarillo) → **Filter** (el DIN In sin los canales en los que escucha el aparato, LED azul). Se guarda en los ajustes. → [Guía: Vista Advanced Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#advanced-setup)
- **Clear + pad 27 = el motor de la pista a sus valores iniciales** (C1). En la vista Preset de MIDI 1 / 2, todos los valores de todas las páginas (con y sin Shift) vuelven a los iniciales de una vez; el motor elegido no cambia. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

### RC0.3 / RC0.3S — 2026-10-11

RC0.3 = SC38. RC0.3S = RC0.2S + todo lo de esta versión que no toca la SD (marcado con **S**).

#### Novedades

- **Mixer: Shift + knob = nivel a 100 / 0** (A11, **S**). En la página de niveles, Shift + girar a la derecha pone la pista a 100 y a la izquierda a 0. Funciona como un giro del knob (sale por MIDI y se graba en la automatización). En el original Shift + knob hacía lo mismo que el knob solo; panorama, Clear + knob y Master FX no cambian. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#mixer)
- **Clear + knob en Master FX** (A4, **S**). Con Clear pulsado, girar a la derecha un knob del efecto elegido lo devuelve a su valor por defecto (efectos 1-6, Glitch y sample); mientras Clear está pulsado, esos knobs se ven azules en su valor por defecto y rojos si no. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)
- **Copias entre packs en su sitio** (A8). Si el sample copiado cabe en el sitio del sample sustituido, va ahí y no gasta la memoria de importación (≈ 44 s), que además vuelve a empezar cuando ningún sample la usa. → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-preset)

#### Cambios

- **Sustituir un drum por la captura = Clear + pad dos veces** (A9, **S**). Antes era Shift + pad, que en el original es la selección silenciosa de un sample: Shift + pad vuelve a hacer eso. → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-preset)

### RC0.2 / RC0.2S — 2026-10-10

RC0.2 = SC37.5. RC0.2S = RC0.1S + la sobrecarga del Glitch.

- **Sobrecarga en el Glitch** (C6, D6, **S**). K4 en la mitad de arriba imita un DSP sobrecargado: bloques que llegan tarde (chasquidos) y, desde ~3/4, todo más grave y lento. Es una simulación: no carga el DSP de verdad. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)

### RC0.1 / RC0.1S — 2026-10-10

RC0.1 = SC37.4. RC0.1S = RC0S + lo de esta versión que no toca la SD.

#### Novedades

- **Copiar samples y patches de sinte entre packs** (A8): Duplicate + A en un pack, Duplicate + B en otro; el pack de origen no cambia. Dentro del mismo pack, Duplicate + A + B intercambia (también los patches de sinte). → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-preset) · [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-preset)

#### Cambios

- **Borrar un pack = Clear, el pack, Clear** (A8). En RC0 era Clear mantenido + pack, que no funcionaba en el aparato. → [Guía: Vista de packs](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#packs)

### RC0 / RC0S — 2026-10-09

Primera versión candidata (= SC36.2; RC0S = SC362S, sin escrituras propias en la SD): todo lo descrito en el manual hasta entonces, entre otras cosas el sinte granular, el Glitch, el secuenciador de efectos, Master FX, el motor de las pistas MIDI, el step-drummer, los knobs nuevos de drums y la gestión del pack.

<a id="arreglos"></a>
## Arreglos

### RC6.01 / RC6.01S — 2026-12-01

- **El sinte propio de MIDI 1 / 2 sonaba en una sola altura aguda** (todas las notas, cualquier motor o patch): un valor de afinación fuera de rango (TUNE = 127) quedó guardado en el sonido de los proyectos. Ahora un valor fuera del recorrido de su knob se pone a 0 al cargar un patch o un proyecto y en cada cambio. Carga cada proyecto afectado y guárdalo para que quede bien. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

### RC6 / RC6S — 2026-11-30

- **Una nota fijada (Shift + tecla) con la misma nota en la secuencia, en poly:** el note-off de la secuencia soltaba la voz de la nota fijada en lugar de la suya; el gate se quedaba abierto y cada pad siguiente sonaba en esa misma voz (mono, con la última altura colgada). Ahora un note-off suelta la voz más reciente de esa nota. → [Guía: Vista de pista de Synth 1 / 2 (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-nota)
- **Una nota fijada (latch) sigue sonando** tras escuchar un patch en la vista Preset de Synth 1 / 2 (issue #26). → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-preset)
- **App:** abierta como fichero en Chrome, las vistas Hacks, Remix y el editor ya pueden usar MIDI («Midi has been disabled in this document by permissions policy»).

### RC4.23 / RC4.23S y Alpha 7.48 — 2026-11-24

**RC4.23 / RC4.23S** (marcas `R423` / `R423S`) = RC4.22 / RC4.22S + este arreglo. **Alpha 7.48** lleva este arreglo y los de abajo.

- **Instalar solo en modo bootloader.** Una instalación enviada al aparato **encendido de forma normal** (no en modo bootloader) puede escribir sobre la memoria interna y dañar el sistema de ficheros del aparato: se pierden el pack 0 y los ajustes (le pasó a un aparato el 2026-11-24; se reparó). Ahora el firmware en marcha **ignora una instalación**: solo instala el bootloader (**mantén Scales + Preset + Note al encender**). El instalador solo envía con el aparato en modo bootloader. → [Guía: Instalación](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#instalar)
- **Alpha 7.48: el morph de Synth 1 / 2 mueve todo el patch** (antes se saltaba los osciladores, el mezclador, el filtro, la envolvente de amplitud y parte de los destinos de los macros), y los osciladores sin escalones con el LFO. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)
- **Alpha 7.48:** ≈ 3,5 KB más de flash libre (fuera el modo de prueba de fábrica del original), sin cambios de uso.

### RC4.22 / RC4.22S y Alpha 7.27 — 2026-11-22

**RC4.22 / RC4.22S** (marcas `R422` / `R422S`) = RC4.21 / RC4.21S + este arreglo. **Alpha 7.27** (marca `A7.27`) = la Alpha 7.22 + este arreglo y los de abajo (las 7.23-7.26 no se publicaron); instalada en el aparato.

- **El song pointer de Master FX a tiempo:** cada vez que la frase daba la vuelta (o un paso mantenido se repetía) se perdía un pulso de reloj: el paso de inicio sonaba un poco tarde, el paso de después del final se encendía un instante y, tras varias vueltas, el reloj se atrasaba. Ahora la frase vuelve justo a tiempo, el paso de inicio suena en su sitio de la rejilla (el siguiente 1/16) y el reloj no se atrasa. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)
- **Alpha 7.27: Easy Start apagado de verdad.** Las Alpha 7.21 y 7.22 lo dejaban encendido sin querer: el aparato se presentaba al ordenador como MIDI y además como una unidad USB que no funcionaba. Ahora es solo USB MIDI, como el original con Easy Start apagado. → [Guía: Vista Setup](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#setup)
- **Alpha 7.27:** ≈ 0,6 KB más de flash libre (código repetido convertido en bucles), sin cambios de uso.

### RC4.21 / RC4.21S — 2026-11-20

**RC4.21 / RC4.21S** (marcas `R421` / `R421S`) = RC4.20 / RC4.20S + este arreglo (también en la **Alpha 7.16**). El arreglo está probado en el aparato con una build de diagnóstico: una hora de cadenas y cambios de escena sin fallo (antes fallaba a los 15-30 minutos).

- **Un cuelgue con cadenas de patrones y escenas:** una pista que tocaba un patrón fuera de su cadena (por las reglas o los grupos de cadena, el mutate de patrones o un cambio de escena) pasaba a un patrón 9 que no existe; el aparato escribía entonces fuera de su sitio y, antes o después, se colgaba (es el cuelgue de las Betas 5.63 / 5.64 al crear una cadena para una escena nueva). Ahora, fuera de su cadena, la pista sigue por el primer patrón de la cadena. → [Guía: Vista Patterns y cadenas de patrones](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#patterns)
- **Alpha 7.16 (de la Alpha 7.15): la caja negra** ya no puede colgar el aparato al vaciarla mientras suena, y esperar a la tarjeta (copiar o borrar packs desde el panel) ya no se apunta como un bloqueo. → [Guía: App de la tarjeta y del aparato](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#app-sd)

### RC4.20 / RC4.20S — 2026-11-20

**RC4.20 / RC4.20S** (marcas `R420` / `R420S`) = RC4.19 / RC4.19S + este arreglo (también en la **Alpha 7.14** = la Alpha 7.13 + este arreglo). Probado en el aparato.

- **Un cuelgue del firmware oficial al recibir MIDI:** un **CC 27** o un **NRPN 1:27** por el canal 16 (el del proyecto) colgaba el aparato al momento, también con el firmware de Novation. **Un Circuit Rhythm lo manda al cambiar el recorte de −12 dB de su vista de grabación de samples** (con CC out y el mismo canal de proyecto). Ahora se ignora. → [Guía: MIDI propio](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi)

### RC4.19 / RC4.19S — 2026-11-20

**RC4.19 / RC4.19S** (marcas `R419` / `R419S`) = RC4.17 / RC4.17S + estos arreglos (también en la Alpha 7.13; RC4.18 no se publicó).

- **La pregunta de borrado de packs se olvida a los 5 s:** Clear, un pack y sin confirmar: antes la pregunta volvía cada 65 s (los pads parpadeaban otra vez) y **Clear entonces borraba el pack preguntado mucho antes**. → [Guía: Vista de packs](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#packs)
- **Un pack borrado apaga su pad al momento** y el hueco admite Duplicate sin reiniciar (antes seguía encendido y ocupado hasta reiniciar; probado en el aparato). En la RC4.19S el mod no borra packs: no cambia nada. → [Guía: Vista de packs](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#packs)
- **Alpha 7.13:** copiar o borrar un pack ya no pone Save en violeta un momento (la caja negra lo tomaba por un bloqueo). → [Guía: Vista de packs](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#packs)

### RC4.17 / RC4.17S — 2026-11-19

**RC4.17 / RC4.17S** (marcas `R417` / `R417S`) = RC4.16 / RC4.16S + este arreglo (en las alfas desde la 7.06, probado en el aparato).

- **Salir de la página de una pista:** con la página de Synth 1 / 2 (la vista de la fuente) o de MIDI 1 / 2 (su vista Preset) en pantalla, **Shift + el mismo botón** vuelve a su vista Note; antes volvía a abrir la página. Shift + otro botón de pista sigue abriendo la página de esa pista. → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#botones)

### Alpha 7.08 — 2026-11-19

**Alpha 7.08** (marca `A7.08`) = la Alpha 7.04 + estos arreglos (los de las Alphas 7.05 / 7.06, sin publicar) y 1,2 KB más de flash libre (Alpha 7.07, sin cambios de uso).

- **Alpha 7.08b: los pasos con el sample (pad 7) del secuenciador de pasos se ven en amarillo** (en la 7.08 salían apagados). La marca es `A7.08b` para que se instale encima de la 7.08. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx)
- **Menos trabajo del DSP con 4 voces o más del FM de 8 operadores:** cada voz se envía al DSP cada 4 ms (antes, cada ms): un 30 % menos de trabajo del FM. → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)
- **Carriles extra de MIDI 1 / 2:** lo que hacen en segundo plano (guardar, cargar, rellenar, volver al patrón guardado) usa su propia ventana de la memoria del DSP; antes podía cruzarse con la del bucle principal y leer o escribir datos de la otra. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Shift + Synth 1 / 2 / MIDI 1 / 2 con su página ya en pantalla** vuelve a su vista Note (antes la página se quedaba). → [Guía: Botones que funcionan en todas las vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#botones)

### Alpha 7.04 — 2026-11-18

**Alpha 7.04** (marca `A7.04`) = la Alpha 7.01 + estos arreglos (y los de las Alphas 7.02 / 7.03, sin publicar).

- **El tempo se arrastraba con 6 voces del FM de 8 operadores:** el firmware original corre con la caché de instrucciones del procesador apagada; ahora se enciende al arrancar (probado en el aparato: el arrastre desaparece). → [Guía: FM de 8 operadores](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-fm8)
- **Los datos de cada patrón siguen al patrón que suena, también con cadenas y pattern mutate:** la frecuencia de los drums («1 de N») cuenta las pasadas de cada patrón (antes volvía a 0 en cada cambio); los carriles extra de MIDI 1 / 2 de un patrón que empieza suenan un micropaso tarde y no medio paso. → [Guía: Vista de probabilidad](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#probabilidad)
- **Grabar con el sample sonando:** podía sonar la toma a medio escribir (ahora: overdub, arriba). → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx)
- **Clear + pad de escena** borra también el modo de cadena y las repeticiones de esa escena y sus listas de pattern mutate. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- Cadenas de patrones: nada propio en la pila de la tarea de LEDs mientras corre la cadena (la regla del arreglo de la issue #22); una escena se ve encadenada solo si su cadena está guardada; el secuenciador de saltos comprueba más su firma (basura en proyectos viejos). → [Guía: Vista Patterns y cadenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#patterns)

### RC4.16 / RC4.16S — 2026-11-18

**RC4.16 / RC4.16S** (marcas `R416` / `R416S`) = RC4.15 / RC4.15S + estos arreglos; reúne las RC4.12-4.15, sin publicar (abajo). Sin probar en el aparato (el mismo código, en el diagnóstico S704D: bien).

- **Grabar la captura con el sample sonando:** mientras el pad 32 graba, nada arranca el sample (pad 7, bucle enganchado, un hueco de Master FX, el secuenciador de efectos); antes podía sonar la toma a medio escribir. → [Guía: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)
- **Clear + pad de escena** borra también el modo de cadena y las repeticiones de esa escena. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#mixer)
- Cadenas de patrones: nada propio en la pila de la tarea de LEDs mientras corre la cadena. → [Guía: Vista Patterns y cadenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#patterns)

### Alpha 7 — 2026-11-17

**Alpha 7** (marca `ALPHA7`) = la Beta 5.65 = la Beta 5.64 + este arreglo (y los de las Betas 5.57-5.64, abajo), sin probar en el aparato.

- **Reinicio al pulsar Play / Record tras crear cadenas de patrones o escenas, o grabando drums** (las Betas 5.63 / 5.64; cazado en el aparato): el pintor de stock de la vista de probabilidad enciende tantos pads como el byte de probabilidad del paso elegido; con un valor que no puede ser (≥ 32) se salía de sus 16 pads y pisaba el objeto siguiente; el de la barra de velocity de un drum, igual con una velocity ≥ 129. Ahora los dos se saltan un valor que no pueden dibujar, y la primera vez la caja negra se congela con los gestos de antes (para encontrar quién deja ese valor). → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

### Beta 5.64 — 2026-11-17 (publicada dentro de la Alpha 7)

**Beta 5.64** (marca `B5.64`; = SC57.9) = la Beta 5.63 + estos arreglos, sin probar en el aparato.

- **Reinicio al crear una cadena de grupos para una escena nueva** (la Beta 5.63; caja negra del 2026-11-15): con el transporte parado, la confirmación de un almacén de Drum 4 llamaba como «oyente» a la ranura 7 de la vista Note de drums (nuestro código de los rollers y de los cuadros duplicados) con un objeto que no era esa vista: una palabra de la barra de velocity de Drum 4 había cambiado un byte. Esa ranura ya no toca nada si el objeto no es la vista Note de drums (en el firmware original esa ranura era inofensiva con cualquier objeto). Quién cambia ese byte sigue sin encontrarse: el diagnóstico **S579D** congela la caja negra en el momento del cambio para verlo con la app. *(También en RC4.15.)* → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#drum-preset)
- **Secuenciador de saltos:** un proyecto con basura en la cola del registro (y la firma por casualidad) podía escribir un byte fuera de su sitio al apuntar a otra pista; ahora el destino se comprueba (1-8). → [Guía: Vista Preset de MIDI](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### RC4.15 / RC4.15S — 2026-11-18 (publicada dentro de RC4.16)

**RC4.15 / RC4.15S** (marcas `R415` / `R415S`) = RC4.14 / RC4.14S + el arreglo de la ranura 7 de la vista Note de drums (arriba, en la Beta 5.64) y el código inalcanzable de SC49 / SC49.3 que las RC no habían recibido (unos 2 KB de flash; nada cambia en el uso). → [Guía: Vista Preset de drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-preset)

### Beta 5.63 — 2026-11-17 (publicada dentro de la Alpha 7)

**Beta 5.63** (marca `B5.63`; = SC57.8) = la Beta 5.62 + estos arreglos (y los de las Betas 5.61 / 5.62, sin publicar), sin probar en el aparato.

- **Los carriles extra y las cadenas de grupos se guardaban en otro proyecto** (Betas 5.58-5.62): el hueco y el pack iban al revés, así que la cola del proyecto acababa en el proyecto *pack* del pack *hueco* (un fichero fantasma de unos 187 KB, o un proyecto de otro pack que crecía) y el aparato cambiaba de pack para las lecturas siguientes. Ahora van al proyecto guardado; en el pack interno no se escribe nada (y Save ya no se pone rojo). **Si guardaste proyectos con esas betas:** en el pack cuyo número es el hueco de tu proyecto, borra con la app, sin cargarlo, el proyecto cuyo número es tu pack. → [Guía: Qué guarda un patrón](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#datos-patron)
- **Cuelgue al grabar knobs del VA-drum** (y otros parámetros de los carriles extra): dos copias de memoria del original sobre direcciones no alineadas. → [Guía: Páginas de knobs de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Carriles extra:** las ediciones con el transporte parado se perdían (el bloque en memoria era el del patrón que sonaba, no el editado); un guardado interrumpido podía dejar la cola a medias (ahora la cabecera se escribe la última); una copia fallida al DSP dejaba un bloque viejo (se reintenta). → [Guía: Páginas de knobs de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Clear + pad de escena no borraba sus cadenas de grupos** (desde la Beta 5.59): la escena borrada seguía trayéndolas. → [Guía: Vista Mixer y escenas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#mixer)
- **Un hueco secuenciable liberado (Duplicate + knob) apagaba el motor y mandaba un CC 0** al sonar su carril; la foto de Record + paso lo escribía. → [Guía: Páginas de knobs de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)
- **Step flip:** un salto pendiente al parar se disparaba al volver a dar Play; la nota de la escucha parada se quedaba colgada si Play empezaba antes de soltar el pad; con un drum como destino, un pad sobre un paso sin flip sonaba con el flip del anterior; con varias notas en un paso, una nota en un micropaso posterior podía saltar dos veces y las cuentas de una pista reiniciaban las de la otra; tras Play, el primer acorde a veces no saltaba. → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Arpegiador con un reloj MIDI externo:** las notas armadas entre dos micropasos se temporizaban con el tempo del proyecto, no con el del reloj (un reloj más rápido traía el swing de vuelta; uno más lento, notas adelantadas). *(También en RC4.14.)* → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)
- **Captura fijada tras un reinicio que conserva la memoria** (instalar una versión, la caja negra): grababa en silencio. → [Guía: Vista Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#master-fx) *(También en RC4.14.)*
- Los arreglos de las Betas 5.61 / 5.62, sin publicar: **el arpegio a tiempo entre dos micropasos** (x4 sobre la base sonaba a tresillos), **la captura fijada / armada sigue al cargar un proyecto** y **Play ya no cuelga el aparato con el arpegiador** (el fallo de la 5.61). → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#pattern-settings)

### RC4.14 / RC4.14S — 2026-11-18 (publicada dentro de RC4.16)

**RC4.14 / RC4.14S** (marcas `R414` / `R414S`) = RC4.13 / RC4.13S + los dos arreglos marcados «también en RC4.14» en la Beta 5.63 (el arpegiador con un reloj externo → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#pattern-settings); la captura tras un reinicio → [Guía: Vista Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#master-fx)), y los de RC4.12 / RC4.13, sin publicar: el arpegio a tiempo entre dos micropasos, la captura que sigue al cargar un proyecto y el cuelgue de RC4.12 al dar Play con el arpegiador. → [Guía: Vista Pattern Settings](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#pattern-settings)

### Beta 5.57 — 2026-11-13

**Beta 5.57** (marca `B5.57`; = SC57.2) = la Beta 5.56 + este arreglo, sin probar en el aparato.

- **Step flip con el transporte parado: con un drum como destino, todos los pads sonaban igual** (desde la Beta 5.5). La escucha tocaba siempre el sample elegido del drum; ahora toca el sample flip del paso (y, sin flip, el sample elegido, como antes). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)

### Beta 5.54 — 2026-11-12

**Beta 5.54** (marca `B5.54`; = SC56.9) = la Beta 5.53 + este arreglo, sin probar en el aparato.

- **El aparato se colgaba y se reiniciaba a los 3 s al entrar en el morph de Synth 1 / 2** (desde la Beta 5.34; encontrado con la caja negra de la Beta 5.53). El morph recorre los parámetros del sinte desde un contador que nunca se ponía a cero: al encender, la memoria del aparato trae lo que tenía, y con un valor fuera de rango y nada que cambiar el recorrido no terminaba. Ahora el contador se comprueba antes de empezar.

### Beta 5.52 — 2026-11-12

**Beta 5.52** (marca `B5.52`; = SC56.7) = la Beta 5.51 + este arreglo, sin probar en el aparato.

- **El aparato se reiniciaba al abrir la vista Preset de MIDI 1 / 2** (desde la Beta 5.48; issue #22). Dos funciones de las últimas betas, el mapa del algoritmo FM y el mutate de patrones, dejaban 36 bytes cada una en la pila de la tarea que dibuja el panel, y en esa vista la pila va justa. Ahora no dejan nada mientras dibuja lo demás: en emulación, la vista vuelve a gastar lo que gastaba en la Beta 5.41.

### Beta 5.46 — 2026-11-10

**Beta 5.46** (marca `B5.46`; = SC56.1) = la Beta 5.44 + estas mejoras internas (la 5.45 = la primera sola), sin probar en el aparato. Nada cambia en el uso.

- **Más sitio en la flash para lo que venga** (5,8 KB): los programas del DSP se guardan con un empaquetado más fuerte y se quitó código al que ya no llegaba nada. Al encender, el aparato tarda unos 50 ms más en cargar el DSP.
- **El oscilador del sinte propio de MIDI 1 / 2 gasta mucho menos DSP** (un 22-62 % menos por voz, según la onda): ya no calcula las ondas del morph que no suenan. El sonido es exactamente el mismo; caben más voces antes de que el DSP se quede sin tiempo.

### RC4.11 / RC4.11S / Beta 5.41 — 2026-11-09

**RC4.11** / **RC4.11S** (marcas `R411` / `R411S`) = RC4.10 / RC4.10S + este arreglo; **Beta 5.41** (marca `B5.41`; = SC55.6) = la Beta 5.40 + el mismo. Sin probar en el aparato.

- **El reloj se retrasaba al cargar un patch propio del sinte de MIDI 1 / 2** (sobre todo con FM o con el morph): la carga leía la tarjeta una vez por cada parte del patch (7 lecturas seguidas en la RC, 11 en la beta) y el secuenciador esperaba. Ahora el patch se lee una vez y cada parte lo toma de la memoria (1 lectura en la RC, 2 en la beta). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-preset)

### Beta 5.40 — 2026-11-08

- **Entrar en el morph de Synth 1 / 2 paraba la reproducción y reiniciaba el aparato** a los pocos segundos: sus escrituras esperaban al servicio del DSP desde la tarea de los LEDs; ahora las hace el propio servicio. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)
- **Tras instalar una versión, los colores por categoría seguían siendo los de la anterior** hasta apagar el aparato (la instalación no borra la RAM); ahora se ponen al momento. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#synth-preset)

### RC4.10 / RC4.10S / Beta 5.38 — 2026-11-08

**RC4.10** / **RC4.10S** (marcas `R410` / `R410S`) = RC4.08 / RC4.08S + este arreglo; **Beta 5.38** (marca `B5.38`; = SC55.3) = la Beta 5.33 + los dos. Sin probar en el aparato.

- **Vista Preset de Synth 1 / 2: a veces se cargaba el patch inicial al elegir un patch** y los pads parpadeaban en el color de la pista. Lo causaban las lecturas de la tarjeta de los colores del modo de voz (desde RC2), que chocaban con la carga del patch. En las RC los patches vuelven a los colores del original; en la beta los colores son por categoría y la tarjeta solo se lee al entrar en la vista, al cambiar de página o de pack y tras guardar, nunca al tocar un patch. → [Guía: Vista Preset de Synth 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#synth-preset)
- Solo la beta: **el FM del sinte propio perdía volumen en las notas agudas** desde el antialias (unos −4 a −7 dB con FM fuerte); ahora el paso que ve el antialias se limita a 3 veces el del oscilador y vuelve el nivel. → [Guía: Páginas de knobs del motor de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-knobs)

### Beta 5.30 — 2026-11-06

**Beta 5.30** (marca `B5.30`; = SC52.7) = la Beta 5.29 + lo siguiente. Sin probar en el aparato.

- **Menos aliasing en sierra, pulso y supersaw del sinte propio:** el antialias pasa del PolyBLEP de 2 muestras al BLEP de 4 (el de Circuit Remix RD43). En emulación, por debajo de 8 kHz en las notas 72 y 96: sierra y pulso de −58…−67 dB a −87 dB, supersaw en la nota 96 de −65 a −95 dB; FM a la derecha de −52 a −69 dB. Un pelo más apagado arriba (≈ −2,5 dB a 10 kHz). Seno y triángulo, igual. Cuesta algo más de DSP por voz en notas agudas (hasta un 30 % del oscilador).

### RC4.08 / RC4.08S / Beta 5.28 — 2026-11-06

**RC4.08** / **RC4.08S** (marcas `R408` / `R408S`) = RC4.07 / RC4.07S + este arreglo; **Beta 5.28** (marca `B5.28`; = SC52.5) = la Beta 5.27 + el mismo. Sin probar en el aparato.

- **Pulso del sinte propio con un ancho distinto del 50 %:** el antialias (PolyBLEP, desde RC4) corregía el flanco de subida en un sitio donde no hay salto y lo dejaba sin corregir; ahora los dos flancos (nota 96, aliasing por debajo de 8 kHz: de −22 a −73 dB; al 50 % igual). En todos los motores con oscilador (uno o dos osciladores, VA-drum, poly).

### Beta 5.27 — 2026-11-06 (publicada dentro de la Beta 5.28)

**Beta 5.27** (marca `B5.27`); sin probar en el aparato:

- **Ruido en FM, sync y bitwise:** el antialias de OSC 1 corregía en el sitio equivocado con FM (crepitaba): ahora usa el paso real de la fase (medido en emulación, nota 84, ruido bajo 8 kHz: FM de −37 a −63 dB, FM al máximo de −18 a −57 dB); el sync daba subarmónicos que no casaban con la nota (−5 dB: casi todo ruido; ahora −36 dB); el bitwise lleva un paso bajo suave.
- **Poly con dos osciladores:** con el ratio de OSC 2 distinto de 1, OSC 2 se iba al tope de afinación (desde la Beta 5.25).

### Beta 5.26 — 2026-11-06 (publicada dentro de la Beta 5.28)

**Beta 5.26** (marca `B5.26`); sin probar en el aparato:

- **Wavetable:** el pad 27 se veía verde (el color del oscilador) en lugar de arena; el pad 8 no hacía nada, porque un sample se añadía al final de la tabla y la tabla de partida ya estaba llena.

### Beta 5.25 — 2026-11-05

**Beta 5.25** (marca `B5.25`); sin probar en el aparato. Los dos están también en RC4.07 y van a la próxima RC:

- **Intercambio de patches propios** (Duplicate + A + B en la vista Preset de MIDI 1 / 2): estropeaba las páginas de knobs no secuenciables y el modo de voz de los dos patches; ahora se intercambian enteros.
- **Destinos en los pads con la fila de motores abierta:** con la fila de motores (pad 27) o un modo flip a la vista, Shift + knob en las páginas 4 / 8 y los knobs de la matriz no enseñaban su destino en los pads 9-24 (y un pad de la fila podía cambiar de motor mientras tanto); ahora el destino se ve encima.

### RC4.07 / RC4.07S / Beta 5.9 — 2026-11-02

**RC4.07** (marca `R407`) / **RC4.07S** (`R407S`), con lo de RC4.06, que no se publicó; sin probar en el aparato:

- **LEDs de Sidechain:** los knobs K1-K4 enseñaban su valor con un brillo casi igual en todos los presets; ahora suben en curva y los presets se distinguen.
- **Arpegio en una pista silenciada:** con la pista silenciada en el Mixer y el transporte en marcha, el arpegio de lo que tocas se quedaba en la primera nota; ahora sigue, a tiempo.
- **Dos acordes con notas comunes:** en la pantalla de acordes, soltar un acorde ya no quita las notas que comparte con otro; cada nota suena una vez.
- **Cuenta atrás con reloj externo:** como esclavo, va al tempo del reloj, no al del proyecto (no se alinea con su compás).
- **Rollers y arpegio de drums parados:** seguían a unos 120 BPM; ahora, al tempo del proyecto.

### RC4.05 / RC4.05S / Beta 5.6 — 2026-11-02

**RC4.05** (marca `R405`; = RC4.02 + estos arreglos; RC4.03 y RC4.04 no se publicaron) / **RC4.05S** (`R405S`, sin escrituras propias en la tarjeta), sin probar en el aparato.

- **Formas del LFO:** con seno, sample & hold y sample & hold suavizado (verde azulado, blanco y violeta) el motor del sinte propio se quedaba sin sonar. Fallo desde RC2.
- **Pad 23 de la fila de motores:** apagado se veía casi igual que encendido; ahora es un azul tenue.
- **Record con el modo 2 de la vista de probabilidad:** lo que suena se escribía también en los patrones de las demás pistas de notas, sin verlas en pantalla. Ahora solo en la pista de la vista. Sin probar en el aparato.
- **Nudge:** movía el primer y el último paso, pero la vista no enseñaba el contenido movido hasta el siguiente Play: parecía que las notas no se movían. Ahora **mueve el contenido del tramo** un paso atrás (Shift + pad 26, adelante), lo que sale por un extremo entra por el otro, **el primer y el último paso se quedan** y la vista lo enseña al momento, en notas y drums. Sin probar en el aparato.
- **Guardar mientras suena vuelve a ser como en el original, con opción:** el guardado que espera a que pares (RC4.02 / Beta 5.0) pasa a ser un interruptor, **Advanced Setup, pad 22** (verde encendido, tenue apagado), apagado de fábrica. Apagarlo con un guardado pendiente lo escribe en ese momento. Sin probar en el aparato.

### Beta 5.4 — 2026-11-01

- **Colores de la documentación:** la guía, la lista de características y sus dibujos daban nombres de color cambiados (se leía la tabla de colores de los LEDs al revés): por ejemplo, el Nudge y la longitud fija son azules, no naranjas; el VA-drum es naranja, no rojo. Ahora dicen el color real.

### RC4.02 / RC4.02S / Beta 5.0 — 2026-10-29

**RC4.02** (marca `R402`; = RC4.01 + estos arreglos) / **RC4.02S** (`R402S`, sin escrituras propias en la tarjeta), sin probar en el aparato.

- **Grabar con los pads cromáticos de los drums:** con Record, un pad de la vista cromática solo guardaba el tono, en el paso que sonaba, y los golpes tenían que estar ya: el tono caía en el golpe de otro paso o en un paso sin golpe, y los pasos sin tono sonaban con el último pad pulsado («se quedan en la misma nota o se cambian»). Ahora cada pulsación graba **un golpe con su tono** en su paso (en el micropaso de la pulsación, con su velocity; en un paso vacío, probabilidad 7), como un pad de la vista Note; los pasos sin tono grabado suenan con el pitch del knob. **Shift + Play** (cuantizar) mueve el tono con su golpe. → [Guía: Vista de pista de un drum (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#drum-pista)
- **Guardar el proyecto mientras suena:** guardar (Save dos veces) con el secuenciador en marcha escribía en la tarjeta mientras sonaba y el reloj se descompasaba. Ahora el guardado espera a que pares (Save parpadea en amarillo mientras tanto) y se escribe al parar; si pides otra cosa del proyecto antes (cargar, otro hueco), se guarda primero. Además, al guardar se lee el DSP una vez en lugar de 65 cuando no hay samples capturados por guardar.
- **La envolvente de Digitise (K4 de Master FX) no arrancaba:** lo que quedaba del Vinyl en el DSP borraba en cada bloque la hora de inicio que usa la envolvente (desde que existe, también en RC4). Fuera ese código, funciona.

### RC4.01 / RC4.01S — no publicadas (incluidas en RC4.02 y en la Beta 5.0)

**RC4.01** (marca `R401`; = RC4 + estos arreglos) / **RC4.01S** (`R401S`, sin escrituras propias en la tarjeta), sin probar en el aparato.

- **Soltar la automatización no volvía a los valores iniciales:** un paso marcado (vista Velocity, Shift + paso) devolvía cada parámetro a la posición de su knob antes de la automatización; después de una foto (Record + paso) los knobs siguen en los valores de la foto, así que no cambiaba nada. Ahora vuelve a los valores del proyecto: en Synth 1 / 2, los macros del patch tal como está guardado en el proyecto (o como se cargó); en MIDI 1 / 2, el sinte propio guardado con el proyecto (sin él, sus valores por defecto).
- **Sinte propio de MIDI 1 / 2 y el editor de CC (issue #15):** con el sinte propio encendido, sus knobs mandan sus propios CC / NRPN (nunca la plantilla); el pad 25 (editor de CC) se apaga y no hace nada, y un editor abierto se cierra al encenderse el motor.
- **Pad 31 del VA-drum:** solo actúa con el VA-drum (en el secuenciador de efectos, un toque pasaba el motor al modo muestra).
- **Fila de motores:** el VA-drum con el pad 31 encendido ya no se ve como el granular.

### RC4 / RC4S — 2026-10-28

- **Synth 1 / 2 callaban con un acorde poly del sinte propio:** con 4 notas o más del sinte propio de MIDI 1 / 2 en poly (oscilador, VA-drum o FM), Synth 1 / 2 dejaban de sonar a veces y volvían al soltar el acorde. El aparato tiene su propio limitador de voces para Synth 1 / 2: cuando le sobra poco tiempo al DSP, apaga sus voces; las del sinte propio le quitaban ese tiempo. Ahora, mientras suenan dos voces propias o más, el aparato no apaga voces de Synth 1 / 2; si de verdad falta tiempo, se apagan las del sinte propio. Mientras el DSP va justo, una nota nueva de Synth 1 / 2 puede reusar una voz de su sinte (lo que hace el aparato con carga).

### RC2.11 / RC2.11S / Beta 3.40 — 2026-10-28 (con la Beta 3.41)

- **Editor de CC de los macros MIDI (pad 25):** salir con un cambio sin guardar (pad 25 o un botón de vista) dejaba sin función varios knobs de la plantilla (LED apagado, sin CC; en una prueba solo seguían K4 y K5): la copia que se devuelve al descartar se guardaba en una memoria que usan también otras funciones (patches del sinte propio, cadenas de patrones, contadores de pasos), que la pisaban; al copiarla, además, pisaba lo de ellas. Ahora va en su propia memoria. Si ya te pasó: apaga y enciende el aparato (vuelve la plantilla guardada), salvo que guardaras después. Además, **al guardar sales del editor** a la vista Preset (antes te quedabas en él sin knob elegido). → [Guía: Editor de CC de los macros MIDI (pad 25)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guia.html#midi-cc)

### Beta 3.37 — 2026-10-27

- **Polifonía del sinte propio (poly):** con 4 notas o más la suma de las voces recortaba (chasquidos, sobre todo con FM fuertes). Ahora cada voz baja según cuántas suenan (una nota, igual que antes; cuatro, a la mitad). → [Guía: Vista Preset de MIDI 1 / 2](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-preset)
- **Selector de samples del sinte propio:** la nota que añade un flip se ve al momento en la vista Note (antes solo al dar Play) y los pasos con nota y flip se ven en melocotón. → [Guía: Modo muestra y selector de samples](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guia.html#midi-muestra)

### Beta 3.34 — 2026-10-26

**Beta 3.34** (marca `B3.34`; = SC47.7) = RC2.09 + lo de la Beta 3.22 + funciones nuevas sin probar en el aparato (reúne las betas 3.23-3.33, que no se publicaron):

- **Arreglos:** el reloj se volvía inestable con FM poly (demasiadas escrituras al DSP: ahora solo lo que cambia); la introducción manual de notas en MIDI 1 / 2 no funcionaba hasta usar Record; el FM con clics y notas cortísimas tras instalar sin apagar; el arpegiador con el transporte parado iba siempre a unos 120 BPM (el arreglo de RC2.10).

### RC2.10 / RC2.10S — 2026-10-26

**RC2.10** (ficheros y marca `R210`; = RC2.09 + un arreglo) / **RC2.10S** (`R210S`). El mismo arreglo va en la Beta 3.29.

- **El arpegiador con el transporte parado** (las notas mantenidas) iba siempre a unos 120 BPM: leía otro valor en lugar del tempo. Ahora sigue el tempo del proyecto.

### Beta 3.22 — 2026-10-25

**Beta 3.22** (marca `B3.22`; = SC46.5) = RC2.09 + lo de la Beta 3.21 + lo siguiente, sin probar en el aparato:

- El arreglo de RC2.09.

### RC2.09 / RC2.09S — 2026-10-25

**RC2.09** (ficheros y marca `R209`; = RC2.08 + un arreglo) / **RC2.09S** (`R209S`). El mismo arreglo va en la Beta 3.22.

- **El inicio del sample de los drums** (Shift + K3 a la izquierda) llegaba al final del sample a un cuarto del recorrido del knob, y más allá el golpe sonaba un instante y se callaba (el DSP cuenta la posición en unidades de 4 muestras). Ahora el knob recorre todo el sample (hasta 120/128), como dice el manual. Los proyectos guardados desde RC2 que ya usaban el inicio lo tienen 4 veces más cerca del principio.

### Beta 3.20 — 2026-10-24

**Beta 3.20** (marca `B3.20`; = SC46.3) = RC2.08 + lo de la Beta 3.17 + lo siguiente, sin probar en el aparato (reúne las Betas 3.18 y 3.19, que no se publicaron):

- **Arreglo (solo beta):** el sample & hold del LFO a tempo (motor del sinte propio y LFO 2 de la matriz) no cambiaba de valor con el transporte en marcha.
- Los arreglos de RC2.08.

### RC2.08 / RC2.08S — 2026-10-24

**RC2.08** (ficheros y marca `R208`; = RC2.06 + dos arreglos; RC2.07 no se publicó aparte) / **RC2.08S** (`R208S`; sin escrituras propias en la SD, como RC2.06S). Los mismos arreglos van en la Beta 3.20.

- **Longitud fija** (vista Micro Step, pad 31): elegir una longitud no redibujaba la vista (los pads se quedaban con las luces del selector) y la longitud no llegaba a todas las notas (al soltar antes el paso que la nota, en el paso 1 o en pasos borrados, y en los acordes solo a la última). Ahora la vista se redibuja y la longitud se pone en cada nota al introducirla.
- **Teclado externo:** las notas que entran por MIDI (USB o DIN) en el canal de MIDI 1 / 2 se grababan pero no tocaban su sinte propio (el original no reenvía esas notas, y el motor las coge en la salida). Ahora lo tocan; siguen sin reenviarse a la salida MIDI.

### RC2.06 / RC2.06S — 2026-10-21

**RC2.06** (ficheros y marca `R206`; = RC2.05 + un arreglo) / **RC2.06S** (`R206S`; sin escrituras propias en la SD, como RC2.05S). El mismo arreglo va en la Beta 3.15.

- **Dos pads de la misma nota mantenidos a la vez** (en el teclado de una pista de notas la última nota de una fila es la primera de la de arriba: los pads 17 y 32, el mismo do) **dejaban la nota sonando** hasta volver a tocarla: el original mandaba dos note-on y un solo note-off (viene del firmware original). Ahora el segundo pad la vuelve a atacar (note-off y note-on) y se para al soltar el último.

### Beta 3.15 — 2026-10-21

**Beta 3.15** (marca `B3.15`; = SC45.8) = RC2.06 + lo de la Beta 3.14 + lo siguiente, sin probar en el aparato:

- **Arreglo** (el de RC2.06): dos pads de la misma nota mantenidos a la vez ya no dejan la nota colgada.

### RC2.05 / RC2.05S — 2026-10-21

**RC2.05** (ficheros y marca `R205`; = RC2.04 + un arreglo) / **RC2.05S** (`R205S`; sin escrituras propias en la SD, como RC2.04S). El mismo arreglo va en la Beta 3.14.

- **Cambiar la escala propia con el transporte en marcha podía colgar el aparato:** una nota que no estaba en el teclado de la vista Note (justo después de cambiar la escala, o con un periodo corto que no cubre todas las notas) escribía la luz de su pad fuera de su sitio, dentro de los datos de otra pista. Ahora esas notas no encienden pad.

### Beta 3.14 — 2026-10-21

**Beta 3.14** (marca `B3.14`; = SC45.7) = RC2.05 + lo de la Beta 3.12 + lo siguiente, sin probar en el aparato (reúne la Beta 3.13, que no se publicó):

- **Arreglo** (el de RC2.05): cambiar la escala propia con el transporte en marcha ya no puede colgar el aparato.

### RC2.04 / RC2.04S — 2026-10-21

**RC2.04** (ficheros y marca `R204`; = RC2.02 + arreglos) / **RC2.04S** (`R204S`; sin escrituras propias en la SD, como RC2.02S). Reúne RC2.03, que no se publicó aparte. Los mismos arreglos van en la Beta 3.12.

- **La cuenta atrás sigue el tempo del proyecto** (antes leía otro valor: los cuatro clics no iban al BPM).
- **Las notas grabadas de 16 pasos o más ya no se cortan a 16 pasos:** el grabador original cortaba toda nota a 16 pasos; ahora la nota (o cada nota de un acorde) queda ligada y sigue hasta soltarla, también un acorde del arpegiador en un patrón de 32 pasos.
- **Selector de samples del modo muestra:** mantener un sample y tocar pasos = el flip de esos pasos (antes solo funcionaba paso mantenido + sample).

### Beta 3.12 — 2026-10-20

**Beta 3.12** (marca `B3.12`; = SC45.5) = RC2.04 + funciones nuevas sin probar en el aparato (reúne las betas 3.3-3.11; de ellas solo se publicó la 3.3, su entrada abajo):

- **Arreglos** (los de RC2.04): la cuenta atrás sigue el tempo del proyecto; las notas grabadas de 16 pasos o más ya no se cortan a 16 pasos; en el selector de samples del modo muestra, sample mantenido + paso = flip.

### Beta 1.28 — 2026-10-17

**Beta 1.28** (marca `B1.28`; = SC43.8) = Beta 1.27 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

- **El sinte propio de MIDI 1 / 2 al apagar:** los valores de la página OSC 2, los knobs con Shift del granular (Shift + K1-K5 y K7) y del oscilador (Shift + K2 / K3), los pads 28 (dos osciladores) y 29 (orden de la cadena) y la página de knobs volvían a sus valores iniciales en cada encendido. Ahora se guardan en el aparato con el resto del motor. La primera vez que enciendas con Beta 1.28 salen todavía los iniciales: lo guardado antes no los tenía.

### Beta 1.27 — 2026-10-17

**Beta 1.27** (marca `B1.27`; = SC43.7) = Beta 1.26 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

- **Arpegiador en MIDI 1 / 2:** al empezar el arpegio de las notas mantenidas, la primera nota no se apagaba: en MIDI 1 / 2 seguía sonando debajo de todo el arpegio (por la salida MIDI y en el sinte propio, cuya puerta no se cerraba); en Synth 1 / 2, hasta que el arpegio volvía a ella. Ahora se apaga al empezar el arpegio.
- **Step-drummer de Synth 1 / 2:** Play y Record ya no sacan de su vista; al volver al sinte (su botón) vuelve a salir el step-drummer si estaba abierto (se cierra con su pad 30).
- **Rollers:** sonando, los rollers de un drum silenciado en el Mixer no sonaban (el original no ejecuta el paso de una pista silenciada); ahora suenan.
- **Panorama de los drums:** en Beta 1.26 los pasos cromáticos iban al carril de automatización de panorama y el original también los aplicaba como panorama. Ahora el carril de panorama vuelve a ser solo del panorama (se graba y se reproduce como en el original). Los pasos cromáticos grabados con Beta 1.26 sonarán como movimientos de panorama: bórralos con Clear + K5 de ese drum en el Mixer (página de panorama, a la izquierda) o vuelve a grabarlos.

### Beta 1.26 — 2026-10-17

**Beta 1.26** (marca `B1.26`; = SC43.6) = Beta 1.25 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

- **Un oscilador:** con una nota pulsada, otra nota disparaba la puerta pero no cambiaba la altura (iba al segundo oscilador, que no suena). Ahora **la última nota manda**; al soltarla vuelve la anterior, sin volver a disparar.
- **Granular:** el primer grano de cada nota sonaba a la altura de la nota anterior (la nota del segundo oscilador llegaba después del disparo); ahora llega antes y cada nota empieza en su altura.

### Beta 1.24 — 2026-10-16

**Beta 1.24** (marca `B1.24`; = SC43.4) = Beta 1.23 + lo siguiente. Las RC siguen en RC0.9 / RC0.9S.

- **Clear + K8 de drums** ya pone a 0 el bitcrush (la zona a la izquierda del 0), no solo la distorsión.

### Beta 1.22 — 2026-10-16

**Beta 1.22** (marca `B1.22`; = SC43.2) = Beta 1.21 + un arreglo. Las RC siguen en RC0.9 / RC0.9S.

- **Grabar con el arpegiador:** la segunda nota de un acorde (y las siguientes) llegaba al grabador pero nunca su note-off, así que el grabador la daba por mantenida y la ignoraba cuando se volvía a tocar, hasta pulsar Record otra vez: en un patrón de 32 pasos los acordes de la segunda página se grababan solo con su primera nota y el arpegiador no los arpegiaba. Ahora al soltar esas notas el grabador también recibe su note-off.

### Beta 1.21 — 2026-10-16

**Beta 1.21** (marca `B1.21`; = SC43.1) = Beta 1.20 + un arreglo. Las RC siguen en RC0.9 / RC0.9S.

- **Rollers y arpegio de drums con el transporte parado:** sus golpes no recibían el note-off, así que los cuadros del drum en la vista Note (pads 27-30 para los drums 1 y 2) se quedaban en blanco y la nota MIDI del drum colgada. Ahora cada golpe se suelta 100 ms después.

### Beta 1.20 — 2026-10-16

**Beta 1.20** (marca `B1.20`; = SC43) = Beta 1.19 + las funciones de Pattern Settings en los drums y tres arreglos de grabación. Las RC siguen en RC0.9 / RC0.9S.

- **Los golpes grabados por los rollers y por el arpegio de los drums ya no se pierden** en la siguiente edición del patrón (el stock volvía a escribir su propia copia de los pasos).
- **El Nudge de los drums** ya no se deshace con la siguiente edición, y mueve también los valores nuevos de cada paso.

### Beta 1.16 — 2026-10-16

**Beta 1.16** (marca `B1.16`; = SC42.6) sustituye a Beta 1.3: lleva todo lo nuevo desde entonces (Beta 1.4-1.15 no se publicaron). Las RC siguen en RC0.9 / RC0.9S. En el manual, lo de la beta va marcado **solo Beta 1.16**.

- **El stutter del delay** al mover los knobs o cambiar de modo del motor de MIDI 1 / 2: el mod guardaba los ajustes del aparato en la tarjeta en cada cambio y releía la tarjeta cada pocos segundos en las vistas Preset; ahora el guardado espera al transporte parado y la relectura también.
- **Samples de drums como en el Circuit de stock** en proyectos nuevos o sin tocar (el modo de filtro guardado 0 es el EQ de stock).
- **Setup abierto desde la vista de Synth 1 / 2**: ese sinte ya se puede elegir.
- **El patch flip** sale solo por el canal de su pista MIDI.
- **Random-mutate con la escala propia** cuenta los grados desde la tónica.

### Beta 1.2 — 2026-10-14

**Beta 1.2** (marca `B1.2`; = SC41.2) = Beta 1.1 + un arreglo encontrado al revisar. Las RC siguen en RC0.8 / RC0.8S.

- **Una regla de cadena pedida para una pista o un patrón fuera de rango ya no lee fuera de la memoria.** Con un estado inesperado del secuenciador, las cadenas y los órdenes fractal / deconstruido podían leer una dirección inexistente y bloquear el aparato; ahora ese patrón suena como en el original.

### RC0.8 / RC0.8S y Beta 1.1 — 2026-10-14

RC0.8 = RC0.7 + un arreglo. RC0.8S = RC0.7S + el mismo (**S**). **Beta 1.1** (marca `B1.1` en el aparato; = SC41.1) sustituye a Beta 1.0.

#### Arreglos (RC0.8, RC0.8S y Beta 1.1)

- **Los knobs de pitch del step-drummer conservan su valor** (**S**). Desde RC0 cada giro escribía en el par de pasos solo su incremento: el knob no avanzaba, su LED se quedaba casi apagado y el tono saltaba al mínimo.

#### Arreglos (solo Beta 1.1)

- **La vista Master FX ya no pisa el estado de otras funciones.** Con la vista en pantalla y muchas cosas sonando, Synth 2 dejaba de sonar, las cadenas de patrones y el orden fractal se reiniciaban y la frecuencia por paso contaba mal.

### RC0.7 / RC0.7S y Beta 1.0 — 2026-10-14

RC0.7 = RC0.6 + dos arreglos. RC0.7S = RC0.6S + los mismos (**S**). **Beta 1.0** (marca `B1.0` en el aparato; = SC40.9) sustituye a BETA5: lleva los arreglos y todo lo nuevo desde entonces. En el manual, lo de la beta va marcado **solo Beta 1.0**.

- **El step-drummer, el secuenciador de efectos y el stretch del granular siguen el patrón de su propia pista** (**S**). Leían el patrón, el paso y los ticks de otra pista; no se notaba mientras todas tenían la misma longitud. La captura armada con el transporte en marcha vuelve a esperar al siguiente compás.
- **Knob selector del secuenciador de efectos, tres veces más lento** (**S**): un hueco cada ~48 pasos de giro.
- Manual: el secuenciador de efectos dispara los huecos de la fila inferior de Master FX; **un hueco sin efecto asignado no hace nada**.

### RC0.6 / RC0.6S — 2026-10-14

RC0.6 = RC0.5 + dos arreglos. RC0.6S = RC0.5S + los mismos (**S**). La beta sigue siendo **BETA5**, que no cambia (lleva el segundo arreglo; el primero, aún no).

#### Arreglos

- **El LFO del Auto-Filter y del Phaser arranca al activar el efecto** (C5, **S**). El barrido solo empezaba desde la pulsación cuando el Gater se activaba en el mismo instante; si no, seguía desde un arranque anterior y cada pulsación empezaba en un punto distinto.
- **Blanco tenue fijo en Clear** (**S**). El pad 8 de Master FX sin efectos fijados, y Clear en la vista de packs, usaban un código de color que el aparato hace pulsar.

#### Manual

- La tabla de knobs de Master FX corregida según el código: Auto-Filter = velocidad, profundidad, resonancia, frecuencia central; Digitise = muestreo y bits (K3 y K4 no hacen nada); Vinyl = crackle, siseo, tono, desgaste.

### BETA5 — 2026-10-12

Versión beta (= SC39.6): BETA4 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». Acompaña a RC0.5 / RC0.5S, que no cambian. En el manual van marcadas **solo BETA5** (también las de las betas anteriores).

- El blanco tenue del pad 8 de Master FX (sin nada que apagar) y de los huecos sin asignar pulsaba despacio: ahora es fijo.

### BETA1 — 2026-10-12

Versión beta (= SC39): BETA0 + más funciones nuevas aún sin probar en el aparato. Sin versión «S». En el manual van marcadas **solo BETA1** (también las de BETA0).

- **Advanced Setup:** los pads 22 / 23 ya no se encienden (allí no hacían nada).

### RC0.4 / RC0.4S — 2026-10-11

RC0.4 = RC0.3 + arreglos (SC38.2-SC38.6, sin sus funciones nuevas). RC0.4S = RC0.3S + los arreglos que no tocan la SD (marcados con **S**).

- **Captura armada desde parado** (C5, **S**). Shift + pad 32 y Play empezaba a grabar un compás tarde y terminaba al final del segundo; ahora empieza en el primer pulso de Play y graba ese compás.
- **Shift + pad 7 = bucle enganchado** (C5, **S**). Desde SC34.1 el bucle de Shift + 7 sonaba solo mientras se mantenía el pad (como el modo loop); ahora sigue, en cualquier modo, hasta volver a pulsar el 7 (o el pad 8). Igual con Shift + un hueco del sample. El modo loop (K2) sigue sonando solo mientras se mantiene.
- **Duplicate entre packs a un hueco vacío** (A8). Copiar un sample o un patch de sinte a un pad vacío no hacía nada; ahora se copia. Un patch más allá del final de su banco deja vacíos los huecos de en medio, como el guardado del original.
- **Vista de packs:** Clear parpadeaba al abrirla; ahora se ve blanco fijo (A8).

### RC0.3 / RC0.3S — 2026-10-11

RC0.3 = SC38. RC0.3S = RC0.2S + todo lo de esta versión que no toca la SD (marcado con **S**).

- **Clear + knob en drums:** el LED a la derecha es el **azul** del original; antes salía un rojo anaranjado tenue (A4, **S**).
- **Borrar un pack:** Clear se queda blanco fijo mientras pregunta (antes parpadeaba) y los packs vuelven a su color al terminar o cancelar (antes podían quedarse apagados hasta salir de la vista) (A8).
- **Memoria de importación:** cuando estaba llena, una copia entre packs podía escribirse encima de un sample que aún sonaba (sonaba mal hasta recargar el pack; los ficheros estaban bien). Ahora no cambia nada si no hay sitio (A8).
- **Patches en la vista de la fuente:** con Duplicate pulsado antes de abrir la vista de la fuente del sinte, sus pads copiaban o intercambiaban patches; ya no (A8).

### RC0.2 / RC0.2S — 2026-10-10

RC0.2 = SC37.5. RC0.2S = RC0.1S + la sobrecarga del Glitch.

- **Borrar un pack:** el LED de Clear no se encendía en la vista de packs (A8).

### RC0.1 / RC0.1S — 2026-10-10

RC0.1 = SC37.4. RC0.1S = RC0S + lo de esta versión que no toca la SD.

- **Duplicate en las vistas Preset de drums y de sinte:** no se encendía ni hacía nada en el aparato (A8).
- **Intercambio de samples dentro del pack:** dejaba un clic al final (el fichero se reescribía desde la memoria del DSP); ahora los ficheros se mueven tal cual (A8).
- **Cambio de motor del pad 27 con una nota sostenida:** sin clic (C1, **S**).
- **Pad 28** de MIDI 1 / 2 oculto mientras no hay osciladores (C1, **S**).
- **Dos huecos con Glitch a la vez:** ya no se copian los knobs (C6, **S**).
- **Colores:** Vinyl en melocotón y los retornos de reverb / delay del Setup en sus colores (**S**).

---

<a id="changelog"></a>
# Changelog — CIRCUIT-HACKS

Two chapters: **[New features](#new-features)**, each one linked to its page of the [guide by views](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html), and **[Fixes](#fixes)**; in each, the versions from newest to oldest. Fixes go to the release candidate (RC) and to the beta; new features only to the beta until they move to an RC. Every RC has a **safer build** (suffix **S**) without the features that write to the SD card on their own (pack management). The old references (A4, C6…) are the sections of the [feature list](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html).

<a id="new-features"></a>
## New features

### Beta 7.60 — 2026-12-01

**Beta 7.60** (marker `B7.60`) = RC6.01 + this. Tested on the device with a 100-sample pack (the pages, the sound, saving and loading; Components loads the first 64 without breaking anything). Without RC6's high-pitch capture (Save held 2 s): no room.

- **128 samples per pack** (before 64), within the same sample memory (18 MB): the drums' Preset view has **4 pages** of 32 with Octave ▼ / ▲ and the Note view **8 pages** of 16. Samples go into the pack's PCM folder as `NN_Name.wav` with NN from 00 to 127. Components still sees only the first 64. Still at 64: MIDI 1 / 2's sample mode and picker, the granular's source, the stereo pair, copying between packs and the app. → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-preset)
- **Macros 2 lanes with one value a step** (before two): room for the names of the 128 samples. Lanes saved with RC6 or Alpha 7.42-7.59 are not read. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)

### RC6 / RC6S — 2026-11-30

**RC6 / RC6S** (markers `RC6` / `RC6S`) = Alpha 7.59: **everything of the Beta 5.x and Alpha 7.x builds goes into the release candidate** (marked «from RC6» in the guide). The next beta, 7.60, will raise the number of samples per pack. RC6S writes nothing of its own to the card (nor MIDI 1 / 2's extra lanes, the Macros 2 lanes or the scenes' pattern-group chains). New since Alpha 7.52 (not tested on the device unless said):

- **Undo:** Clear + Duplicate in a track view undoes at once the last destructive change to that track's pattern (Clear + step, pad or knob, Duplicate, recording over it, Shift + Play, Clear + Note); again, the card's pattern. → [Guide: Buttons of every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#botones)
- **Reload from the card:** **Clear + Patterns / Mixer / FX / Projects**, twice (the first time it asks: the button blinks white): the 64 patterns, the levels / pans / mutes, the effects (sends, reverb / delay, sidechain, Master FX) or the whole project, as saved. **Clear + Note** twice empties the pattern you edit (Clear + Duplicate brings it back). → [Guide: Buttons of every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#botones)
- **Quantize to the 32nd:** Shift + Play = to the 32nd; with Shift still held, Play again = to the 16th from the pattern before. → [Guide: Buttons of every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#botones)
- **A more percussive VA-drum:** a pitch envelope of up to about 4 octaves, a click on every hit by velocity and, with WAVE towards its square end, a metallic source; the Hacks bank and the VA-drum examples retuned. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **USB → MIDI Out / Thru** (Advanced Setup, pad 24; issue #23): what comes in over USB also goes out of the MIDI Out / Thru jack. → [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#advanced-setup)
- **Drum sample colours:** a tag in a sample's name (`03_Deep Kick~K.wav`: K kick, S snare, C clap, H closed hat, O open hat, T tom, P perc, Y cymbal, X FX, M bass / melodic, V vocal) colours it in the drums' Preset view and on the sample-flip steps; no card reads. → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-preset)
- **High-pitch capture:** Save held for 2 s stores MIDI 1 / 2's own-synth voices in the black box; if a high pitch gets stuck on every voice, hold Save, connect the device and send the **Black box…** file (the app and `tools/bbread.py` show it). → [Guide: The card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#app-sd)
- **App:** **Colours…** (Drums / Samples): the chosen samples' colour, or by words that repeat in the names of one or several packs; **Device…** in «Between the two»: a Circuit Tracks and a Circuit Rhythm over USB, one per column; a **progress bar** on every long task, from the Hacks and Remix views too. → [Guide: The card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#app-sd)

### Card app: the Hacks patch bank — 2026-11-25

- **Hacks patch bank:** 64 patches for the own synth of MIDI 1 / 2, laid out as a pack's 4 pages of slots, a category per row of 8 (basses, leads, pads, keys and organs, plucks and sequences, brass / strings / bells, VA-drum drums, effects and textures). Each one carries its page-4 and Shift + pad 4 knobs, its voice mode and its **mod matrix** (velocity, per-note drift, LFO 2, envelope 2, drum hit, pattern position or step random). For Beta 5.27 / Alpha 7 and later. They are in the master app and in [docs/bank](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/bank), and the installer links them. → [Guide: Card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html#app-sd)
- **Bank and starter sounds…** (formerly «Starter sounds…») and **To several packs…**: an **All the packs** box and three modes for the slots in use: **replace**, **do not overwrite: skip them** and **do not overwrite: only into free slots, in order**. → [Guide: Card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html#app-sd)

### Alpha 7.52 — 2026-11-25

**Alpha 7.52** (marker `A7.52`) = Alpha 7.51 + this. Installed on the device; untested. It replaces 7.51 in the installer.

- **Two destinations on each Macros 2 knob** of Synth 1 / 2: like the macros' slots (pads 1 / 9 when the knob turns, pad 9 held + knob picks the second, Duplicate + knob writes it); the knob moves both, each over its own range; also when its lanes play. Saved with the project. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)

### Alpha 7.51 — 2026-11-24

**Alpha 7.51** (marker `A7.51`) = Alpha 7.48 + these (7.49 and 7.50 were not published). Installed and used on the device except the EQ colour (7.51). It replaces 7.48 in the installer.

- **Colour families on the synths' knobs:** the envelope and what it modulates pink, the LFO and what it modulates violet, the VCA yellow, the VCF gold, the effect lemon (on Synth 1 / 2, the EQ lime), on MIDI 1 / 2's own synth and on Synth 1 / 2's section pages. → [Guide: The engine's knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Synth 1 / 2's section pages like the own synth's:** pad 2 OSC 1, 3 OSC 2, **4 VCA-VCF-FX**, 5 mod sources, **6 matrix**, 7 FX (chorus and EQ), and **every page with a Shift layer**. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)
- **Synth 1 / 2's matrix:** each source and each destination with its own colour and brightness; the depth in the destination's colour; **the slots on pads 9-24** (a tap picks one). On the own synth, the matrix destinations in their family's colour. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)

### Alpha 7.48 — 2026-11-24

**Alpha 7.48** (marker `A7.48`) = Alpha 7.37 + these and the fixes below (7.38-7.47 were not published). The Mixer solo / flip, the global macro view's page 2 and its saving have been used on the device; the rest is untested. It replaces 7.37 in the installer.

- **Mixer: one solo mode on pad 16:** a tap arms it (white); each track you tap goes in or out of the group, which sounds alone; another tap brings back the mutes from before. **Pad 16 held + tracks** = a new group. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Mixer: flip on pad 15:** on / off (orange); while you hold a track it switches from muted to sounding (or the other way). It works on top of a solo. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Global macro view, page 2:** Octave ▲ / ▼ switches pages; page 2 is a grid: column = knob = track (K1 Synth 1 … K8 Drum 4), rows = its K5 (cutoff), pan, K3 (envelope) and K8 (FX); what is lit is what each knob moves. Saved with the project. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Macros 2 automation** on Synth 1 / 2: recording, the 8 Macros 2 knobs are recorded into the pattern (two values a step); a held step + knob = that step; Clear + knob left clears the lane, right = the patch's value. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)
- **Synth 1 / 2 morph:** **K3** (the LFOs' rate) bipolar: right free, left synced (1/16T to 8 bars). → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Alpha 7.37 — 2026-11-23

**Alpha 7.37** (marker `A7.37`) = Alpha 7.27 + this (7.28-7.36 were not released). The section pages, the assignment and its lights were used on the device; the rest is untested. It replaces 7.27 in the installer.

- **Section pages on Synth 1 / 2:** in the source view (the synth's button again), **pads 1-8** pick what the 8 knobs move: Macros, OSC 1, OSC 2, VCA, VCF, FX, mod sources and mod matrix, the synth's parameters directly. The picked page stays on the synth's knobs in its other views until you go back to Macros (pad 1). → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)
- **Macros 2:** **Shift + pad 1** = 8 more knobs, each one straight to one parameter; saved with the project. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)
- **Parameters onto the macros from the panel:** moving a macro shows its 4 slots on **pads 1 / 9 / 17 / 25**; **a slot pad held + the macro's knob** picks it and **Duplicate + knob** on a section page puts that parameter there over its whole range (no slot picked: on Macros 2). **Clear + slot pad** frees it; the knob concerned blinks (white assigned, red freed, orange no room). The macro editor moves to **pad 26** and the synth's step-drummer to **pad 32**. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)
- **MIDI 1 / 2 own synth:** a slot of the assigned-knob pages is freed with **pad 1 held + its knob** (Duplicate + knob there no longer frees), with the same blinks. → [Guide: Engine knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Shift + Mixer** = Master FX, like pressing Mixer twice. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Alpha 7.22 — 2026-11-21

**Alpha 7.22** (marker `A7.22`) = Alpha 7.18 + this (7.19-7.21 were not released). Installed on the device (answers and works over USB MIDI); the rest untested. It replaces 7.18 in the installer.

- **Clear + track and Shift + Preset swapped:** **Clear + Synth 1 / 2** (or **Clear + MIDI 1 / 2** with the own synth on), in a view of that track = **the sound saved in the project** (as when it was loaded); **Shift + Preset** = **the preset's initial state** (Synth 1 / 2: its macros as stored in the pack; MIDI 1 / 2: the own synth's defaults). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **No Easy Start (the USB drive):** the device is always USB MIDI; Easy Start's pad in Setup does nothing and stays dark. Its code makes room for features. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **≈ 2.2 KB more free flash** with no change in use (repeated code turned into loops and tables), for what comes next.

### Alpha 7.18 — 2026-11-20

**Alpha 7.18** (marker `A7.18`) = Alpha 7.16 + this (7.17 was not released). The rows were tested on the device. It replaces 7.16 in the installer.

- **Global macro view: level, reverb and delay.** With a knob picked, **pads 9-16** link each track's **Mixer level**, **pads 17-24** its **reverb send** and **pads 25-32** its **delay send** (in the order of pads 1-8; bright = linked, a tap toggles). The knob moves everything it has linked in the four rows at once, as its knob in the Mixer (levels page) or in the FX view; the Mixer stays on the page it was on. Saved with the project; a project saved with 7.16 loads its links into pads 1-8. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Clearer knob LEDs in that view:** the picked knob full in its first linked track's colour; the other linked ones in that track's dim colour; with no links, off. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- Clear + a pattern in the Patterns view no longer clears bytes 4..6 of its settings (the old rules, unused with group chains): the macro view keeps its signature there.

### Alpha 7.16 — 2026-11-20

**Alpha 7.16** (marker `A7.16`) = Alpha 7.14 + this and the fixes below (RC4.21 and the unreleased Alpha 7.15). Untested on the device (install only). It replaces 7.14 in the installer.

- **Global macro view:** **Mixer held + Patterns** opens and closes it (both white). Turn a knob and pick with **pads 1-8** which tracks it moves (bright = linked): from then on **that knob moves the same knob on all of them at once**, as if you turned it in each track's view (Synth 1 / 2's macros, the drums' knobs and, on MIDI 1 / 2, the own synth's page 4). Each knob has its own tracks, saved with the project; at first, none. Mixer or Patterns alone closes it. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)

### Alpha 7.13 — 2026-11-20

**Alpha 7.13** (marker `A7.13`) = Alpha 7.09 + this and RC4.19's fixes (below); Alphas 7.10-7.12 were not published. Tested on the device: deleting packs (Alpha 7.11). It replaces 7.09 in the installer.

- **Freeing a page-4 knob clears its automation:** on the MIDI 1 / 2 own synth's page 4 (sequenceable knobs), **Duplicate + a knob** frees its slot and clears its lane in the track's 8 patterns (the assignments belong to the whole track); before, the lane kept its values and drove the next destination given to that slot. → [Guide: MIDI 1 / 2 engine knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Alpha 7.09 — 2026-11-19

**Alpha 7.09** (marker `A7.09`) = Alpha 7.08b + this, untested on the device (install only). It replaces 7.08b in the installer.

- **The FM algorithm list on pad 8:** on the FM page of the MIDI 1 / 2 own synth, **hold pad 8**: the 56 algorithms on pads 9-32 while held (Octave ▼ / ▲ = its pages; press one = picked, and it sounds). A tap still opens the FM page. **Shift + pad 7 no longer does anything** (before, the list). → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)

### Alpha 7.08 — 2026-11-19

**Alpha 7.08** (marker `A7.08`) = Alpha 7.04 + Alphas 7.05-7.07 (unreleased) + this, untested on the device (install only). It replaces Alpha 7.04 in the installer; the A7PROT prototype stays next to it (its Mixer changes are not in 7.08). The installer shows a notice when an alpha is picked: if Save blinks violet, do not switch the device off, save the black box with the app and send it to us.

- **Step sequencer on Master FX:** **hold an effect pad and touch a step** (pads 9-24): that effect plays on that step every cycle; the top effects (pads 1-6), the sample (pad 7) and the bottom slots (pads 26-31) all count and add up. **Clear + an empty step** = that step silent (the whole master; red); **Clear + a step with something** = empty. **Duplicate + a step** = random (violet): each cycle one of its effects plays, picked at random. Saved with the project. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx)
- **The MIDI 1 / 2 FX sequencer is gone** (the one above replaces it): the engine row goes from sample to off. → [Guide: MIDI Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Alpha 7.04 — 2026-11-18

**Alpha 7.04** (marker `A7.04`) = Alpha 7.01 + Alphas 7.02 / 7.03 (unreleased) + this. Tested on the device as the S704D diagnostic (overdub, Clear + scene). It replaces Alpha 7.01 in the installer.

- **Overdub on the captured sample:** recording on pad 32 no longer stops the sample on pad 7: it keeps playing as it is set (pitch, reverse, loop region, gate) and the new take holds what sounds + the sample at 0.7. A loop playing over what is being recorded repeats its echoes, each pass at 0.7. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx)
- **No external source on Synth 1 / 2:** pads 25-29 of the source view (noise, inputs, inverted inputs) are gone with their code, to make room; the patch's noise sounds as always. Pads 30 (step-drummer) and 32 (macro destinations) stay. → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-fuente)

### Alpha 7.01 — 2026-11-17

**Alpha 7.01** (marker `A7.01`) = Alpha 7 + this notice, untested on the device. It replaces Alpha 7 in the installer (Alpha 7 moves to the old installer).

- **Save blinks violet while the black box holds a record to read** (a crash, a lock-up, a restart by itself or a value a view skipped), until you clear it with the app (Hacks view → **Black box…** → Save…, Clear); before, it blinked only for about 30 s after a restart and a skipped value showed nothing. **Do not switch the device off before reading it:** switching off loses it. → [Guide: Install and go back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)

### Alpha 7 — 2026-11-17

**Alpha 7** (marker `ALPHA7`) = Beta 5.65: everything from Betas 5.57-5.65 (below), released next to RC4.11 / RC4.11S and Beta 5.56. **Experimental, not tested on the device:** use it only with a backup of the SD card. If the device hangs or restarts by itself, Save blinks violet when it starts again: without switching it off, save the black box with the app (Hacks view → **Black box…**) and add it to your report. → [Guide: Install and go back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)

### Beta 5.64 — 2026-11-17 (released within Alpha 7)

**Beta 5.64** (marker `B5.64`; = SC57.9) = Beta 5.63 + the following, untested on the device.

- **Mute in the FX sequencer:** the knob of each pair of steps has one more value past «random»: **mute** (red LED). On those steps the whole master goes silent for the length of the step, with a 2 ms fade in and out; the Master FX capture and the metronome click are not muted. → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)

### Beta 5.60 — 2026-11-13

**Beta 5.60** (marker `B5.60`; = SC57.5) = Beta 5.59 + the following, untested on the device.

- **Back to the saved pattern:** in any view of a track (Preset, Note, Velocity, Gate, Micro Step, Pattern Settings, Probability, the drums' chromatic view), **Clear + Duplicate** asks (Duplicate blinks white for about 5 s) and **Clear + Duplicate again** puts the pattern it shows back as it is saved on the card: the steps, the automation and the pattern settings; on MIDI 1 / 2, its extra lanes too. Save red for a moment = not done (a new project not saved, a save pending, the file missing). In the other views, Clear + Duplicate still ends the pattern mutate lists. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Beta 5.59 — 2026-11-13

**Beta 5.59** (marker `B5.59`; = SC57.4) = Beta 5.58 + the following, untested on the device.

- **Chains of pattern groups (they replace the per-pattern rules):** each track plays A × i → B × j → C × k and back to A; A, B and C are runs of consecutive patterns (for example 1-4, 3-5, 5-8) and i, j, k go from 1 to 16. In the chain mode: Shift + a start pad + an end pad = the next group; a start pad and K1 = its repeats; Clear + A's start = the chain gone; Duplicate + a start and a track = a copy. Each scene keeps each track's chain. Older projects' per-pattern rules are not used. → [Guide: Patterns view and pattern chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#patterns)

### Beta 5.58 — 2026-11-13

**Beta 5.58** (marker `B5.58`; = SC57.3) = Beta 5.57 + the following, untested on the device.

- **Extra lanes for MIDI 1 / 2's own synth:** every parameter of the engine that is not on the sequenceable knobs has an automation lane of its own (up to 25 a pattern, two values a step: at its start and halfway). They record with Record + Play, and Clear + knob, the Record + step snapshot, Nudge and the steps that release the automation work on them. They live in the project's file, after its 160 780 bytes; saving to another slot, the project copy, Duplicate / Clear of patterns, the SD card app, any copy of the folder and Components sending the same project back keep them. → [Guide: The engine's knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Destinations with Duplicate + knob:** on another page of the engine, Duplicate + knob sends that parameter to the first free slot of the sequenceable knobs, then of the non-sequenceable ones; on those pages, Duplicate + knob frees the slot. Shift + knob no longer picks the destination. → [Guide: The engine's knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **The 48 built-in FM instruments removed:** holding pad 8 no longer opens their list (pad 8 opens the FM page). The same sounds are Demo patches in the app; this makes room for the extra lanes. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.57 — 2026-11-13

**Beta 5.57** (marker `B5.57`; = SC57.1 + `jumprnd`) = Beta 5.56 + the following (and a fix, under «Fixes»), untested on the device.

- **Step flip with several notes on a step:** the jump goes to one of their steps at random, each with the same chance, and every loop picks again (before, the last note the sequencer sent always won). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.56 — 2026-11-13

**Beta 5.56** (marker `B5.56`; = SC57.1) = Beta 5.55 + the following, tested on the device. It holds Betas 5.52-5.55, which were not released.

- **Master FX held.** In the Mixer, Mixer held for half a second or more shows Master FX only until you let go, then the Mixer is back; in Master FX, held shows the Mixer until you let go. A tap switches as always. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Patch morph: instant attack.** Pads 1 / 8 take the envelope to the top at once; on Synth 1 / 2 the whole patch changes in the same frame (before, 40 parameters a frame: the attack sounded slow). K8 sets only the fall; held, the envelope stays at the top. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Beta 5.55 — 2026-11-12

**Beta 5.55** (marker `B5.55`; = SC57) = Beta 5.54 + the following, untested on the device.

- **Patch morph: one morph at a time.** With a morph running, holding patches for 0.4 s in another track's Preset view opens that track's morph and stops the previous one (its sound stays where it is). Before, it could not be done: those patches only loaded. A tap on another track still just loads that patch. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Beta 5.53 — 2026-11-12

**Beta 5.53** (marker `B5.53`; = SC56.8) = Beta 5.52 + the following, untested on the device.

- **Knob hold: the light stays.** While a knob keeps its old assignment, its light keeps the colour and brightness it had before the view changed. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Black box: restarts too.** Besides a hung panel, it records a processor fault (where the program was and what failed), a lock-up that ends in a restart and a watchdog restart (the last presses before it), and the cause of the last restart. The record survives the restart and further use; it is only lost if the power goes. The SD app shows it with **Black box…**. → [Guide: SD and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)

### Beta 5.52 — 2026-11-12

**Beta 5.52** (marker `B5.52`; = SC56.7) = Beta 5.51 + the following, untested on the device.

- **Knob hold.** In the Setup view, **Preset** switches it on (green) or off (the default). On, a knob you are turning keeps doing what it did even if you change view, track or page, or press or release Shift mid-turn, until you leave it still for a second. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)

### Beta 5.51 — 2026-11-12

**Beta 5.51** (marker `B5.51`; = SC56.6) = Beta 5.50 + the following, tested on the device.

- **Black box.** If the panel hangs while playing (the music goes on, nothing answers), after 15 s the device records what happened last (the last presses, the view, where the program was) and restarts; when it comes back, Save blinks violet for 30 s. The SD app reads it with **Black box…** and saves it to a file to send. → [Guide: SD and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)

### Beta 5.50 — 2026-11-11

**Beta 5.50** (marker `B5.50`; = SC56.5) = Beta 5.49 + the following, untested on the device.

- **Patch morph: slow morph, square LFO and colours.** K5 picks a destination and K6 the length (at once, or ¼ to 32 bars of the tempo): with K5 left alone for half a second the sound moves from K1 to K5 and, once there, K1 takes K5's value. K1 and K5 show their patch in colour (red, yellow, green, blue, with shades in between). The triangle LFO becomes a square; K3 is the rate of both LFOs; K8, besides the envelope's time, smooths the LFOs. The random-on-each-step modulation is gone. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Beta 5.49 — 2026-11-11

**Beta 5.49** (marker `B5.49`; = SC56.4) = Beta 5.48 + the following, untested on the device.

- **Patch morph with up to 4 patches:** hold up to four patches for 0.4 s in the Preset view (Synth 1 / 2 or the own synth of MIDI 1 / 2); K1 runs through them in pad order. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Beta 5.48 — 2026-11-11

**Beta 5.48** (marker `B5.48`; = SC56.3) = Beta 5.47 + the following, untested on the device.

- **Algorithm map of the 8-operator FM:** on the FM page, a tap on pad 7 pins it (held ½ s: while held). On pads 9-32 each row is a chain read left (modulator) to right (carrier); a gap = no interaction. The colour tells the ratio's harmonic relation (green integer, teal x.5, orange inharmonic, red fixed; violet the feedback) and the brightness, the level. A tap picks the operator (all its copies pulse), Shift + operator silences it while the map shows, and holding one and tapping another links or unlinks them: an own algorithm saved with the patch and the project. The list of the 56 algorithms moves to **Shift + pad 7**. → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)

### Beta 5.47 — 2026-11-11

**Beta 5.47** (marker `B5.47`; = SC56.2) = Beta 5.46 + the following, untested on the device.

- **The device says which firmware it runs, and the apps adapt:** the card app asks it when it is connected by USB; Beta 5.47 and later answer with their name and the app offers everything. With the official firmware (or an older build, which does not answer) only what the official firmware understands is left: no Custom patches or Import DX7…, no own synth in Project sounds and no Hacks-only fields when editing a pattern. A **Firmware: automatic / stock only / Hacks** selector sets it by hand (Hacks for a build older than 5.47). The Patch editor of the Hacks + Remix app asks the same and, with no answer, sends nothing to the device. When the device does not answer, or runs an older version than the newest published one of its series, both link the installer. → [Guide: Card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)

### Beta 5.44 — 2026-11-10

**Beta 5.44** (marker `B5.44`; = SC55.9) = Beta 5.43 + the following, untested on the device.

- **Pattern mutate: Amount in eight steps and the scene's end.** On the settings page, Amount takes columns 4 and 5 (from all to 1/8 of the chain's slots; Repeats and Keep slot 1 move to columns 6 and 7). For a mutating track, its chain ends with the last pattern of its list: with chained scenes, the scene moves on when the whole list is over. → [Guide: Patterns view and pattern chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#patterns)

### Beta 5.43 — 2026-11-10

**Beta 5.43** (marker `B5.43`; = SC55.8) = Beta 5.42 + the following, untested on the device.

- **Pattern mutate** (ported from [mefisme's Rhythm Plus](https://github.com/mefisme/rhythm-plus), MIT): in the Patterns view or the Mixer, **Shift + a tap on Duplicate** gives each track a short list of patterns from its chain in another order, played in a loop; **Shift + Duplicate held** opens its settings (length, length type, how much changes, repeats, keep the first); **Clear + Duplicate** ends it. The same seed gives the same list, also when going back to a scene. → [Guide: Patterns view and pattern chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#patterns)

### Beta 5.42 — 2026-11-10

**Beta 5.42** (marker `B5.42`; = SC55.7) = Beta 5.41 + the following, untested on the device.

- **Example patches for the MIDI 1 / 2 own synth:** [81 `.ctm` files](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches): 33 classic sounds (basses, leads, pads, brass, plucks, organ, bell and VA-drum percussion) and the 48 instruments of the 8-operator FM, each with page 4's (sequenceable knobs) and Shift + pad 4's (non-sequenceable) destinations chosen for its sound. Upload them with the card app (Custom patches → Upload .ctm). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **The FM instruments bring their destinations:** loading one from the pad 8 list sets page 4 and Shift + pad 4 to the knobs that suit its family (keys, basses, leads, pads, plucks, percussion, bells, winds). → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)

### Beta 5.40 — 2026-11-08

**Beta 5.40** (marker `B5.40`; = SC55.5) = Beta 5.38 + the following (5.39 was not published: it is inside). The 5.39 part (morph and colours) was tested on the device.

- **Colours by category:** **Bass in steel blue** and **SFX in red** (were red / pink). → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### Beta 5.38 — 2026-11-08

**Beta 5.38** (marker `B5.38`; = SC55.3) = Beta 5.33 + the following (5.34-5.37 were not published: they are inside), not tested on the device.

- **Patch morph** of Synth 1 / 2 and of the own synth of MIDI 1 / 2 (with its 8-operator FM): in the Preset view, **hold two or more patches** for 0.4 s and the morph view opens. **K1** moves from one patch to the next; **K2-K8** = triangle LFO, random-step LFO, random per step and envelope; **pads 1 / 8** fire the envelope (held while you hold them); **pad 32** leaves; **Clear + knob** = 0, **Clear + the track button** = all to 0. On Synth 1 / 2 it is their alternative view (Synth or Preset twice); on MIDI 1 / 2, **Preset** switches between the morph and the slots. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)
- **Patches by category:** in the Synth 1 / 2 Preset view each patch shows in the colour of its **Components category**; None in the track colour, empty slots dim white. When saving (Clear + pad), **K1** picks the category (the other knobs go dark). → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)
- **External keyboard into a step:** with the Setup view's **Note** on, hold a step in the Synth 1 / 2 or MIDI 1 / 2 view and play an external MIDI keyboard: the notes go into that step like the pads. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)

### Beta 5.33 — 2026-11-07

**Beta 5.33** (marker `B5.33`; = SC53) = Beta 5.32 + the following, untested on the device.

- **A second page of FM instruments:** with pad 8 held, **Octave ▼ / ▲** goes to a page of 24 new ones: pianos (Grand Piano, Mellow Piano, Honky-Tonk, Tine Piano, Toy Piano), strings (Slow Strings, Ensemble, Cello, Violin, Pizzicato, String Swell), winds (Clarinet, Oboe, Bassoon, Alto Sax, French Horn, Trumpet, Pan Flute, Recorder, Harmonica) and long sounds (Cathedral, Bowed Glass, Evolving Pad, Long Bell). The first page's have longer releases. → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)

### Beta 5.32 — 2026-11-07

**Beta 5.32** (marker `B5.32`; = SC52.9) = Beta 5.29 + the following (5.30 and 5.31 were not released: they are inside), untested on the device.

- **Flip view** (pad 26 of the MIDI 1 / 2 Preset view): pad 26 opens and closes the view without changing the mode; on **row 3**, **pad 17 = patch flip (PGM seq)** and **pad 18 = step flip**, one or the other (tapping the one on turns it off); with step flip, **row 2** is the target tracks. Step flip with no target picked = the last one used. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **The one-oscillator mode's own functions** (OSC 1 page, two oscillators off): **K5 = sub-oscillator**, **K6 = noise**, with Shift the envelope → them; **K8 = LFO → sub**, Shift + K8 = LFO → noise. With two oscillators they stay LFO / envelope → FM / ring / mix. Saved with the patch and with the project. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **4-sample antialiasing** (BLEP) on the saw, the supersaw and the pulse: below 8 kHz, about −87 dB on high notes (about −60 before). → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- Beta fix: on the FM page, with the algorithms on pads 1-32 (Shift + K1), pads 1 and 4 came out swapped. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.29 — 2026-11-06

**Beta 5.29** (marker `B5.29`; = SC52.6) = Beta 5.28 + the following, untested on the device.

- **Duplicate + an empty slot = save the own-synth patch** there at once (Duplicate + a slot in use is still the swap). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Page row reordered:** pad 1 = sequenceable knobs (Shift + pad 1 = non-sequenceable), pad 2 OSC 1, pad 3 OSC 2, **pad 4 = Filter / VCA**, pad 5 modulation. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Bipolar knobs in two shades:** left of the centre a lighter shade of the same colour, dim at the centre (the MIDI 1 / 2 engine, drums, Digitise K4, the synced rate of Auto-Filter / Phaser); **K5 FM** past the maximum (the reciprocal), violet. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Wavetable:** wavetable patches in **sand** in the list; **Clear + pad 7** = the frame K3 points at goes back to its table's; **far less aliasing with the warp** (SHAPE away from the centre; at the ends, a little duller). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Jankó:** with keys held in rows 2 and 4, Octave ▲ / ▼ moves only rows 1 and 3 (a semitone; held, an octave). → [Guide: Scales view and custom scale](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#escalas)
- **Advanced Setup, K3 = external input gain:** 0 to +24 dB, the number on the pads; saved in the settings. → [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#advanced-setup)

### Beta 5.27 — 2026-11-06 (released inside Beta 5.28)

**Beta 5.27** (marker `B5.27`; = SC52.4) = Beta 5.26 + the following, untested on the device.

- **MIDI 1 / 2 own synth, the oscillator pages re-laid out** (oscillator, VA-drum and wavetable): OSC 2 = K1 ratio, K2 detune, K3 wave, K4 shape, K5 FM, K6 ring, K7 sync + bitwise, K8 mix; OSC 1 = K1 pitch, K2 fine, K3 wave, K4 shape / warp, K7 LFO → wave, and with Shift the envelope / LFO to pitch, wave and shape. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **LFO and envelope → FM, ring and mix** (OSC 1's K5, K6 and K8; with Shift, the envelope), saved with the patch and the project. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **FM with a centre** (OSC 2's K5): to the right OSC 2 modulates OSC 1, to the left OSC 1 modulates OSC 2; past the maximum, both at once up to 50 / 50. More travel for the low amounts. Older patches load with the same amount. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Classic sync** (K7's sync zone): OSC 2 starts again on every cycle of OSC 1; inside the zone, the knob raises OSC 2 (the sync sweep). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **While recording, a knob without a lane takes a free one:** with Record and Play, turning an own-synth knob that is not one of page 4's 8 lanes puts it in the first lane with nothing recorded in the pattern and records it. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.26 — 2026-11-06 (released inside Beta 5.28)

**Beta 5.26** (marker `B5.26`; = SC52.3) = Beta 5.25 + the following, untested on the device.

- **Wavetable: change one frame and listen:** K7 (OSC 1's position) picks the frame; with pad 8 held, a sample puts its cycle in that frame; with pad 7 held, Shift + a Nova table changes only that frame (without Shift, the whole table). Every tap on the lists sounds the tonic until the pad is let go, and the lists also work with the engine row open. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.25 — 2026-11-05

**Beta 5.25** (marker `B5.25`; = SC52.2; holds 5.17-5.24, which were not released) = Beta 5.16 + the following. Of the 8-operator FM, Beta 5.20 was tested on the device; the rest is untested on the device.

- **8-operator FM:** the FM engine of MIDI 1 / 2's own synth becomes 8 operators with the DX7's envelopes (rates / levels apart), 56 algorithms (8 of them with all eight operators) and 24 starting instruments; pad 7 held = the algorithms (three pages with Octave), pad 8 held = the instruments, pad 3 = the pitch envelope. Old FM patches load into the new one. Saved with every own patch and with the project. → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)
- **New engine row** (pad 27 of the MIDI 1 / 2 Preset view): no voice, VCA / VCF / FX, oscillator, VA-drum, wavetable, sample, granular and FM; the FX sequencer moves to pad 31; patch slots in their engine's colour. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Wavetable engine** (pad 21 of the engine row): the oscillator reads a table of up to 9 frames, for both oscillators; K7 of OSC 1 / OSC 2 = the position, K8 = LFO → position, Shift + K8 = envelope → position, SHAPE = warp. Pad 7 held = the stock synth's 16 wavetables (a tap fills the table); pad 8 held = the pack's samples (a tap adds or removes a cycle of the sample). Saved with own patches and with the project. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **New OSC 2 page** (oscillator, VA-drum, wavetable): K1 = OSC 2's **ratio** to its note (centre = 1; ½ and ¼ to the left; 2 … 31 to the right), K2 = **detune** ±50 cents, K3 SHAPE, K4 mix, K5 FM, K6-K8 as before. With the granular the page stays as it was. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Latch in the Note view:** with Shift and latched notes the steps no longer turn yellow; the step you write the latched notes into (Shift + step) lights teal, the latch colour, while you hold it. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Card app:** **Import DX7…** (Custom patches tab) turns a DX7 `.syx` into custom patches with the 8-operator FM; reordering a Nova synth or a sample used by projects asks whether their references move; **Project sounds…** (Patterns tab) changes the starting sound of each track of a project. → [Guide: Card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)
- **Hacks + Remix app** ([`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)): samples, patterns (Tracks to Rhythm, each step's lowest note) and 8-operator FM patches between Circuit Tracks and Circuit Rhythm cards, folders and snapshots. → [Guide: Card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)

- **Step flip from patch flip:** the jump sequencer's destination is now chosen with patch flip on (pad 26 of the MIDI 1 / 2 Preset view): pads 17-24 are the eight tracks; a track = step flip to it (pad 26 blinks in its colour), the same one again = patch flip, pad 26 turns everything off. The engine row (pad 27) no longer points. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

- **Room for new features:** the DSP's second core starts with 8 K words of program memory instead of 2 K (the memory mode the device already uses on the first one); nothing changes in use or in the sound. If the device does not start: Scales + Preset + Note and install Beta 5.16. → [Guide: Installing and going back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)

- **More FM voices:** the own synth's FM voices on MIDI 1 / 2 are now computed by the DSP's other core: 6 a track even with both tracks in FM poly (12 in all; was 3 + 3), without taking time from the rest of the sound. When that core cannot keep up (about 10 FM voices, about 8 with the granular playing), the voice limiter switches an FM voice off. FM sounds 1.3 ms later than the rest, as the granular does. → [Guide: Own-synth voices: polyphony and the voice limiter](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-voces)

### Beta 5.16 — 2026-11-04

**Beta 5.16** (marker `B5.16`; = SC51.3; holds 5.13-5.15, which were not released) = Beta 5.12 + the following, not tested on the device.

- **The captured sample's loop goes on through a project or pack change:** with the latched loop (Shift + pad 7 in Master FX) playing, loading another project or pack no longer stops it. Play blinks green and the new project starts when the loop comes round, in time with it; the loop keeps playing and the captured sample is not erased. Play again = start now. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx)
- **A stronger random-mutate accent:** pad 27 (accent staccato on notes, hi on drums) raises the velocity by 0 to 64 (was 32); on notes, +64 = half the length. Ghost stays 0 to −32. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)
- **Global velocity for the synths:** Setup view, **K1** = velocity → amplitude and **K2** = velocity → filter (0 = off, the default), for Synth 1 / 2 patches that use no velocity and the MIDI 1 / 2 own synth with its velocity source at 0. White LEDs. The pads' velocity curve (Advanced Setup K1) goes. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)

### Beta 5.12 — 2026-11-03

**Beta 5.12** (marker `B5.12`; = SC50.9) = Beta 5.11 + the following, not tested on the device.

- **Solo and solo flip in the Mixer:** pad 16 held + tracks = a solo that stays (pad 16 white) until another tap on pad 16, which brings back the mutes from before. With no solo, a tap on pad 16 = flip (orange): while you hold tracks only they sound, and when you let go the Mixer goes back to how it was. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **The random-mutate's dynamics redone:** pad 25 no dynamics, pad 26 ghost (velocity −32 to 0), pad 27 accent staccato (velocity 0 to +32 and the note shorter in proportion), pad 28 length (the gate a half to double). On the drums: pad 26 = softer with a random roller, pad 27 = louder with no roller. The Octave factor becomes ×0, ×1, ×2, ×4, ×8. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)

### Beta 5.11 — 2026-11-03

**Beta 5.11** (marker `B5.11`; = SC50.8) = Beta 5.10 + the following, not tested on the device.

- **Room for new features:** the DSP programs are stored compressed in the firmware and unpacked as they are loaded into the DSP at power-on. This frees about 22 KB of firmware memory for future features; nothing changes in use or in the sound. If the device does not start: Scales + Preset + Note and install Beta 5.10. → [Guide: Installing and going back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)

### Beta 5.10 — 2026-11-02

**Beta 5.10** (marker `B5.10`; = SC50.7) = Beta 5.9 + the following, untested on the device.

- **The drums' random-mutate pads redone:** pad 25 = velocity ±16, pad 26 = a roller on micro step 4, pad 27 = a roller on micro steps 3 and 6 (one of the three a step; pad 28 dark); pad 32 moves the whole step 1 or 2 micro steps earlier or later without leaving it. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)

### Beta 5.9 — 2026-11-02

**Beta 5.9** (marker `B5.9`; = SC50.6; Betas 5.7 and 5.8, = SC50.4 and SC50.5, were not released: this one holds them) = Beta 5.6 + the RC4.07 fixes + the following, untested on the device.

- **Solo in the Mixer:** pad 16 held + pads 1-8: those tracks sound and the others are muted; when you let go, the mutes stay. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Rollers in the drums' random-mutate:** pad 27 = velocity roller (the hit moves its velocity ±16 and repeats halfway through the step), pad 28 = triplet roller (it repeats 2 and 4 micro steps later), at a chance of 25 % × the factor. The ±16 of pad 28 moves to the velocity roller; pad 32 stays the micro steps. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)
- **Inverse chord:** pad 16 of the chord screen mirrors the chord downwards from the root, which sounds as the highest note. It replaces that pad's latch; **Shift + a root** still latches the chord. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Click flash:** with the click's level at 0 (K5 of Tempo / Swing), Clear flashes orange on each click of the count-in and the metronome. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Beta 5.6 — 2026-11-02

**Beta 5.6** (marker `B5.6`; = SC50.3; Beta 5.5, = SC50.2, was not released: this one holds it) = Beta 5.4 + the fixes in [Fixes](#fixes) + the following, untested on the device.

- **Jumps while stopped:** with the transport stopped, a pad of a track pointing at another one sounds that step of the other track while you hold it, with no jump. On the drums, its hit with the chosen sample. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Jumps or an engine:** pad 27 blinks in the colour of the track pointed at; pointing turns the engine off and turning an engine on stops pointing. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Jumps, only 32 steps:** when it starts pointing the track goes to steps 1-16, and Octave only moves between 1-16 and 17-32; the Octave that cannot move any further goes dark, both in the expanded Note view. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Filter, VCA, effect by default:** the own synth's chain order becomes filter → VCA → effect; with pad 29 on, VCA → effect → filter. A saved project or patch keeps the pad, so its order swaps. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Slower type knobs:** at least 16 clicks a type on the LFO shape, the FM algorithm and the granular's note mode. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Random-mutate:** pads 17 and 25 in white; the factor's number shows for 0.6 s. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)

### Beta 5.4 — 2026-11-01

**Beta 5.4** (marker `B5.4`; = SC50.1; Betas 5.1, 5.2 and 5.3, = SC49.8, SC49.9 and SC50, were not published: this one holds them) = Beta 5.0 + the fixes in [Fixes](#fixes) + the following, not tested on the device.

- **Random-mutate redesigned, on notes and drums:** in mode 2 of the probability view rows 3 and 4 are one set of pads per step: pad 17 off, pads 18-20 another note of the scale (chance ×1, ×2, ×4), pads 21 / 22 an octave up (low / high chance), pads 23 / 24 an octave up or down (low / high), pad 25 dynamics on / off, pads 26-28 its modes (accents; accents and length; random length), pad 32 micro steps on / off. **Octave in that view = a factor of ×0 to ×8** that multiplies the track's chances. On the drums, the sample instead of the note; their micro steps work for the whole drum and only delay the hit. Values already in the steps change meaning. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)
- **The master filter's resonance on Octave:** in the FX view, with Shift, Octave shows the value the way the original shows octaves: Octave ▼ bright in the upper half, dim in the lower and off at 0; Octave ▲ the other way round, off at 127. → [Guide: FX view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#vista-fx)
- **Sweep between two automation steps:** in the Velocity view of Synth 1 / 2 and MIDI 1 / 2 with Shift, hold a yellow step and press another yellow step: every lane with a value at both becomes a straight line between them, on the steps in between. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **A jump sequencer on MIDI 1 / 2:** with the engine row open, pads 9-16 point the track at any of the other seven; its notes stop sounding and make that track's pattern jump to the step they indicate, on the note's own step. In its Note view pads 17-32 are steps 1-16 (Octave ▲, 17-32); in the expanded view the 32 pads are steps 1-32; the scale changes nothing. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Check for new builds in the installer:** a link in step 2 looks up the published builds and adds to the list those your installer does not carry, ready to send. → [Guide: Installing and going back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)
- **Jankó redesigned:** one layout, Shift + pad 8 (pad 24 is gone): in the expanded Note view the upper pair of rows repeats the lower one and, with a key held, Octave moves only the pair the key does not belong to. → [Guide: Scales view and custom scale](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#escalas)
- **A flash on every note:** with Shift held, in every view, each track's button flashes **white** for 100 ms on every note it plays, from the sequencer, the pads, the arpeggiator or MIDI (it used to stay lit while the note sounded). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Beta 5.0 — 2026-10-29

**Beta 5.0** (marker `B5.0`; = SC49.7; the betas that extend RC4 are numbered 5.x) = RC4.02 (its fixes in [Fixes](#fixes)) + the following, not tested on the device (Betas 3.44 to 3.49, = SC48.8 / SC48.9 / SC49.1 / SC49.2 / SC49.5 / SC49.6, were not released: they are included; SC49, SC49.3 and SC49.7 make room in the flash by leaving out code and tables no longer used and computing six DSP tables at power-up, SC49.4 by leaving out the drums' comb mode and what was left of the Vinyl).

- **Record held + step shows:** while you hold the step of a snapshot (Record held + step, on every track), its pad lights yellow. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **The drums' state locks and ramps:** Record held + 1-16/17-32 in a drum's views switches its extra lane to **state locks**: each step holds a state with the drum's 14 new knob values (16 levels each) or sits inside a **ramp** between two states, played micro step by micro step. While recording, turning those knobs stores states and the ones on a straight line become a ramp (a sweep keeps its start, its stops and its turns); Record held + a step = a state of the values now. Up to 80 states per project. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **The drums' automation view:** a drum's Velocity view with Shift (or latched by pressing Velocity again; on the drums fixed velocity stays on Shift + Velocity) works as Synth 1 / 2's: the steps with automation **yellow** (pitch, decay, distortion, EQ or the extra lane; in state locks, the ramp steps dim yellow), the marked ones **red**. **Shift + a yellow step** puts its values on the knobs and into the sound, the knobs it moves yellow, until Shift is let go; **Shift + a step without automation** marks it (again: unmarks): when it plays, the pitch, decay, distortion, EQ and the extra lane's parameter go back to the values saved in the project; **Clear + a step** (with the view latched, or Clear before Shift) erases its automation and keeps the hit. In state locks, holding a step previews it and tapping another meanwhile draws a ramp. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **Removed: the drums' comb filter mode** (to make room): Shift + K5 goes through tilt EQ, band-pass, notch and DJ; a project saved with the comb plays the tilt EQ. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **The drums' extra lane:** each drum has one more automation lane, kept in the spare bits of each step of its pattern. From the factory it carries the **chromatic pitch** (the chromatic view's pads record there and the pitch lane stays K1's); **Record held + a knob** assigns another parameter (K2, K4, K6, K7 and its Shift layer with K1, K2, K4, K7), **Record held + a chromatic pad** goes back to the chromatic pitch; the assigned knob lights white while Record is held (the chromatic pitch: Preset blinks). While recording, turning that knob writes the step that plays; Clear + that knob to the left erases it; the snapshot (Record held + step) includes it. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **Shift + Preset = the project's sound:** in Synth 1 / 2's views, Shift + Preset brings the synth's whole patch back to how the project saved it (or how it was loaded); in MIDI 1 / 2's views with the own synth on, the own synth saved with the project (without it, its defaults). With Shift, Preset lights yellow where it works. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Yellow knobs while hearing a step's automation:** in the Velocity view, Shift + a yellow step lights the knobs it moves **yellow**, as bright as their value, until Shift is let go. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Clear + a step in the Velocity view = erase only the automation:** with or without Shift (Clear first), it erases that step's knob automation and keeps its notes. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)

- **Shift = the tracks that sound:** with Shift held, in every view, each track's button (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) lights **white** while one of its notes sounds and goes dark when it ends. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Velocity view with Shift (letting go of the automation):** the steps keep their colour and only **the ones with automation are yellow** (the marked ones, red); **Shift + a yellow step** puts its automation values on the knobs and into the sound until Shift is let go, and letting go puts everything back. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **The snapshot (Record held + step) on Synth 1 / 2 and the drums too:** in Synth 1 / 2's track view, Record held + a step writes into that step the macros that are not where the loaded patch keeps them; in a drum's, the pitch, decay, distortion and EQ that are not at their default; each into its lane (Mixer and FX untouched). → [Guide: Synth 1 / 2 track view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)

### RC4 / RC4S — 2026-10-28

**RC4** (marker `RC4`; = SC48.6) = RC2.11 + **every feature of the betas**: the ones released up to Beta 3.41 (below) + Beta 3.42's + a fix (see [Fixes](#fixes)); Beta 3.43 (= RC4) was not released on its own. The voice limiter and the fix were tried on the device; many beta features have not been yet: use a copy of the SD card. **RC4S** (`RC4S`): the same, without the mod's own writes to the SD card or the internal memory. The guide now explains how the own synth's voices behave (how many, the chord level, the voice limiter). → [Guide: Own-synth voices](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-voces)

### Beta 3.42 — not released (included in RC4)

- **MIDI 1 / 2 again = its Preset view:** with the Note view of MIDI 1 / 2 on the screen, pressing its button again opens its Preset view, with no hurry (no more double press in a row). From the track's other views the button goes to its Note, as always. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Voice limiter of the own synth:** when the DSP is about to run out of time (many voices with long releases, above all in FM), the quietest voice ringing out (or, with none, the oldest held note) is switched off before any rattle is heard; then the synth plays with the voices that fit and tries one more every 2 s. The unison modes too. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Louder chords:** in poly and the unison modes each voice is turned down less by how many are sounding (one or two notes, the same; four, at 0.71; six, at 0.58). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Poly by default:** a project that never chose a voice mode plays MIDI 1 / 2 in poly. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

### Beta 3.41 / Beta 3.41S — 2026-10-28

**Beta 3.41** (marker `B3.41`; = SC48.4) = Beta 3.40 (and with it 3.38-3.40, which were not released) + the following, not tested on the device. **Beta 3.41S** (`B3.41S`): the same, without the mod's own writes to the SD card or the internal memory.

- **Latched notes in teal:** while Shift is held, the keys of the latched notes (Shift + key) light **bright teal**; the others keep their colours. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Shift + step = the latched notes into that step:** in the Note view, with notes latched on the track, **Shift + a step** writes them into it (notes already there are not repeated; up to 6; one step long, velocity 100); while Shift is held with notes latched, the step pads light yellow. With nothing latched, Shift + step is the stock one. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Chord screen, changes at once:** changing the type, the inversion or a modifier while a chord sounds (held or latched) changes the chord at once, without pressing the root again; the common notes keep sounding and the **arpeggiator** goes on with the new notes. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Chord latch:** on the chord screen, **Shift + a root** latches the whole chord until that root is pressed again (or Clear + the track's button); with Shift, its root lights teal. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Arpeggio modifiers:** the octaves (Shift + pads 1-4) in **sand**, to tell them from when the octave moves (pads 5-8, sky blue). → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

### Beta 3.40 — not released (included in Beta 3.41)

**Beta 3.40** (marker `B3.40`; = SC48.3) = Beta 3.39 + the fix of RC2.11 (the CC editor no longer leaves dead knobs when a change is discarded, and saving goes back to the Preset view: see [Fixes](#fixes)) + the following, not tested on the device:

- **128 own-synth patches:** the Preset view of MIDI 1 / 2 has **8 pages** of 16 slots (Octave ▼ / ▲), in the padding of the pack's 128 synth patch records (before: 4 pages, 64). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Non-sequenceable knobs:** the own synth's page 4 is now called the **sequenceable knobs**, and **Shift + pad 4** opens another page of **8 knobs with an assignable destination** in the same way (Shift + knob = the destination among the 33 parameters; Clear held, then Shift + knob = the factory one) that are **not recorded** as automation; by default Attack, Decay, Sustain, SHAPE, LFO → filter, Env → pitch, MIX OSC 1 / 2 and VCA gain. Their destinations are saved with the own patches (and with the project). → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Arpeggio modifiers:** with the pattern's arpeggiator on, **Shift + pads 1-16** of Pattern Settings: **octaves** (pads 1-4: no spread, +1, +1 / -1, +2 / -1), **when the octave moves** (pads 5-8: after the pass, every note, every 3, every 4), **groove** (pads 9-12: none, note / dotted note, swing, every note twice) and **reset** (pads 13-16: after a whole pass, 1 / 3 / 5 more notes and back to the start). The octaves count what comes out of the groove and the reset. With the arpeggiator off, Shift + pad is still the stock's first step. Saved with the project. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)
- **New Nudge:** pad 26 of Pattern Settings moves the **selected range** (first to last step) **one step back**, and **Shift + pad 26 one step forward**: the range keeps its length, the step it moves onto goes to the gap it leaves, and if it touches step 1 or the end (16 / 32) the whole pattern rotates. On note tracks and drums. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)
- **Latch without colours:** with Shift in the Note view, the keys no longer light yellow / green; a sounding note lights white as always. **Clear + the track's button** lets go of all its latched notes.
- **Double presses = Shift shortcuts:** **Scales twice** = the custom scale editor (Shift + Scales); **Velocity twice** = fixed velocity (Shift + Velocity); and the other way round, **Shift + Synth 1 / 2** = the source view and **Shift + MIDI 1 / 2** = its Preset view (what pressing them twice gives). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **MIDI 1 / 2 knob pages:** a tap keeps the page; **holding the pad ½ s or more** shows it only while held. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset) → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)

### Beta 3.39 — not released (included in Beta 3.41)

**Beta 3.39** (marker `B3.39`; = SC48.2) = Beta 3.38 + the following, not tested on the device:

- **Jankó like the chromatic keyboard:** **Shift + pad 8** in the custom scale's editor now turns on a layout with the rows **in pairs**: the lower one starts on the root (C D E F♯ G♯ A♯ C D) and the one above is **a semitone lower** (B C♯ D♯ F G A B C♯), as on the stock's chromatic keyboard; in the expanded Note view the upper pair is an octave up. The earlier layout (every row a semitone higher) moves to **Shift + pad 24**; projects saved with it keep it. With both, the **root** pads show in the root colour. **Octave: a tap = a semitone, held = an octave.** → [Guide: Scales view and custom scale](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#escalas)

### Beta 3.38 — not released (included in Beta 3.41)

**Beta 3.38** (marker `B3.38`; = SC48.1) = Beta 3.37 + the following, not tested on the device:

- **Metronome in the cue:** with the Mixer's cue mode on, the metronome's click and the count-in's sound **only in the cue** (right output): the mix on the left goes out without the click. Without the cue mode, on both outputs as always. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)

### Beta 3.37 — 2026-10-27

**Beta 3.37** (marker `B3.37`; = SC48) = Beta 3.36 + the following, not tested on the device. **Beta 3.37S** (marker `B3.37S`) = Beta 3.37 with no writes of its own to the SD card (like RC2.10S): what the mod would write to the card does nothing.

- **FM starter sounds:** with FM on, **hold pad 8**: pads 9-24 are 16 ready-to-play instruments (piano, electric piano, organ, pluck, harp, marimba, bass, bell, strings, pad, flute, clarinet, brass, kick, snare, hi-hat), in their family's colour. Pressing one loads that sound's whole FM and plays the tonic (with Shift, silently). Pad 7 held still shows the 16 algorithms. → [Guide: 4-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm)
- **MIDI 1 / MIDI 2 twice** = their Preset view (the own synth's), like the Preset button; there, with the engine off, pad 27 shows grey. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **External keyboard to the arpeggiator on the Setup view's Note button** (green on, dim red off); it was Advanced Setup's pad 22. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Note with the step-drummer:** on MIDI 1 / 2 with the step-drummer on, **Note** goes Note → expanded Note → step-drummer. → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)
- **FX sequencer:** a bottom-row slot with no effect assigned plays the effect at the top of its column (pad 26 = pad 1 … pad 30 = pad 5). → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)
- **Cue preview:** with the cue mode, choosing a synth patch (a press or Shift) and a drum's **Shift + sample** are heard in the cue only; a live hit of that drum goes back to the mix. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **The pads' velocity curve:** in **Advanced Setup, K1** = −8 … +8 (the centre is the original): to the right the pads are more sensitive, to the left harder. While turning it, the number on the pads and Velocity lit. It applies to every view and is saved in the settings. → [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#advanced-setup)

### Beta 3.36 — 2026-10-27

**Beta 3.36** (marker `B3.36`; = SC47.9) = Beta 3.35 + the following, not tested on the device. **Beta 3.36S** (marker `B3.36S`) = Beta 3.36 with no writes of its own to the SD card (like RC2.10S): what the mod would write to the card does nothing.

- **Stereo drum pairs:** hold **Drum 1** and press **Drum 2** (or Drum 3 + Drum 4): Drum 1 / 3 sounds on the left and Drum 2 / 4 on the right with the pack's next sample (a stereo sample = two slots in a row), both driven by Drum 1 / 3's knobs, pattern, level, sends and side-chain. Drum 2 / 4's pattern does not play while the pair lasts; its pads and MIDI notes play it alone, on the right. Drum 2 / 4's knobs = **stereo width** (K2), **detune** in cents (K1) and deviations of decay, filter, resonance, LFO, envelopes, ring mod and start. Picking another sample on Drum 2 / 4 sets the distance. Saved with the project; the same gesture goes back to two separate drums. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **The own synth's sample picker (sample mode):** putting a flip on a step with no note adds **the last note you played** on the track there (60 if none), so the flip sounds. The steps show notes and flips: **peach** = a note with a flip, **teal** = a note without a flip, **violet** = a flip without a note. **Erasing the note** of a step with a flip in the Note view (Clear + step, or the step held + its key) **keeps the flip**, which only shows in the picker. → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)

### Beta 3.35 — 2026-10-26

**Beta 3.35** (marker `B3.35`; = SC47.8) = RC2.10 + what Beta 3.34 has + the following; **tested on the device** (2026-10-26):

- **Less aliasing in the MIDI 1 / 2 own synth's oscillator:** the saw, the supersaw's seven saws and the square / pulse are made with PolyBLEP. On high notes the metallic tones that do not belong to the note are gone (about 40 dB less: at C7, from −18 to −60 dB below 8 kHz); low notes sound the same. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **The wavefold limits its gain on high notes** (about 6.7 times at note 72, 3.9 an octave higher, 2.4 two), so as not to fill the sound with aliasing; on low and middle notes, as before. The sine and the triangle without folding do not change. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Beta 3.34 — 2026-10-26

**Beta 3.34** (marker `B3.34`; = SC47.7) = RC2.09 + what Beta 3.22 has + new features not yet tested on the device (gathers betas 3.23-3.33, which were not published):

- **Polyphony of the MIDI 1 / 2 own synth** in every engine but the granular (one voice): the oscillator (the supersaw too), two oscillators, the VA-drum (every hit with its own pitch and level envelopes and its own noise), FM (every note with its own four operators) and the sample mode (stereo too). Up to 4 notes per track, each with its own velocity; the envelope, the filter and the effect are the track's; letting go of a note while others are held silences it and the last one rings through its release; one note too many takes the voice of the oldest. **FM has 6 shared voices:** a track alone in FM poly or unison, 6; MIDI 1 and MIDI 2 both in FM, 3 each. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Voice mode on pad 32** of the MIDI 1 / 2 Preset view: a touch opens the eight modes on pads 17-24: **retrigger**, **legato**, **glide** (like legato, but the pitch slides between held notes), **uni retrig**, **uni legato**, **uni glide**, **uni always-glide** (the unison always slides, after letting go of every key too) and **poly**. Modes with the same name share a colour (retrigger / uni retrig green, legato / uni legato yellow, glide / uni glide teal; uni always-glide violet, poly magenta). With the row open, **K1 = the glide amount** and **K2 = the unison detune** (the voices on the same note, detuned symmetrically). Shift + pad 29 steps through them in that order. Saved with the own-synth patch and with the project. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Improved FM engine:** the DX7's feedback, near-sine operators, envelopes without steps, no aliasing at high notes and ratios, the same timbre along the keyboard, the phases at zero on every hit of the percussive and bell algorithms; velocity and the note's height change the brightness (by algorithm); SHAPE, Env → shape and LFO → shape of the OSC 1 page (and with them the ADSR, the LFO, the matrix and the lanes) change how much the modulators modulate; **Shift + K1-K4 centre-zero** (to the right the attack, to the left the operator percussive with its own decay); each ratio's clicks detune +2.5 cents each; **holding pad 7, pads 9-24 are the 16 algorithms** (a press picks it and plays it; with Shift, silently); **Clear + pad 7** = a playable voice of the chosen algorithm. Fixes: the VCA cut the release and the start of every hit, high ratios stopped at 16, the strings' detune was half, a very short note or the audition note did not play, Clear + MIDI 1 / 2 did not reset the FM. → [Guide: 4-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm)
- **Sample mode in stereo:** **K7 of the OSC 1 page** (WAVE) is the width: fully left mono; turned up, the chosen sample on the left and the second on the right (by default the pack's next one: a stereo sample = two slots in a row). In the picker, **Shift + the sample already chosen** switches to picking the second (it blinks teal) and **Shift + the second** goes back to the first; when the first changes the second follows; **Shift + sample** = pick it silently. It lasts as long as the longer sample. The stereo part goes through the engine's filter and follows the track's VCA, level, pan, mute and sidechain (the granular's with Shift + K4 too, which came out nearly mono). → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)
- **Arpeggiator** (issues #13 and #14): **the held step** with the transport stopped is arpeggiated (its notes sounded at once before); **external keyboard to the arpeggiator** (Advanced Setup, **pad 22**; off by default): the notes coming in over MIDI on the channel of Synth 1 / 2 or MIDI 1 / 2 are arpeggiated like the pads; **Shift + a key = latch** in the note tracks' Note view, until the next press of that note (with Shift the keys light yellow and the latched ones green). → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings) · [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#advanced-setup) · [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Shift + an own-synth patch pad** = load it without the audition note. **Matrix:** the first step of each destination = amount 0; **Clear + MIDI 1 / 2** zeroes the amounts and keeps the destinations. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset) · [Guide: Mod matrix](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-matriz)

### Beta 3.22 — 2026-10-25

**Beta 3.22** (marker `B3.22`; = SC46.5) = RC2.09 + what Beta 3.21 has + the following, not yet tested on the device:

- **Drums, K7 to the left = start scan:** instead of the vibrato, every hit starts where the drum's LFO is, from the Shift + K3 start up to |value| / 64 of the sample further (never past the cut). The LFO no longer restarts with each hit; with the synced LFO, the first beat falls on the start. To the right, the usual tremolo. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)

### Beta 3.21 — 2026-10-24

**Beta 3.21** (marker `B3.21`; = SC46.4) = Beta 3.20 + the following, not yet tested on the device:

- **USB merge** (the request of issue #10): in Advanced Setup, **pad 23** makes what comes in on the **DIN In** (a keyboard on a MIDI cable) also go out over **USB** to the computer, together with the device's own MIDI. Green on; saved in the settings. With Clock Tx on, the DIN In's clock and transport are not copied; SysEx is not copied; what comes in over USB is not sent on. → [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#advanced-setup)

### Beta 3.20 — 2026-10-24

**Beta 3.20** (marker `B3.20`; = SC46.3) = RC2.08 + what Beta 3.17 has + the following, not yet tested on the device (it gathers Betas 3.18 and 3.19, which were not published):

- **General MIDI mode of the drums** (Setup view): **K4** turns it on (to the right, green) and off (to the left); **K5-K8**, the knobs over the drum tracks, pick the GM note of Drum 1-4 (35-81; by default 36 kick, 38 snare, 42 and 46 hats). While on, every hit of Drum 1-4 goes out over MIDI with its GM note instead of 60 / 62 / 64 / 65, on the Setup's drums channel (10 by default). Every new note sounds once and its number shows on the pads; **Shift** or leaving Setup confirms it; turning K4 off closes the number and the drums go out as on stock again. Saved in the device settings. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Isomorphic Jankó layout** (a case of the custom scale): in the editor (Shift + Scales), **Shift + pad 8** turns it on. Every row goes up a semitone and every column a whole tone from the stock root: every chord type has the same shape in any key. **Octave = a semitone**. Saved with the project. → [Guide: Scales view and custom scale](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#escalas)
- **Chord screen** (expanded Note view of Synth 1 / 2 and MIDI 1 / 2, **Shift + pad 8**): row 1 the type (major, minor, 7, m7, maj7, sus4, dim, aug; with Shift sus2, 6, m6, add9, 9, 7sus4, fifth), row 2 the inversion, open voicing, the root an octave down, diatonic and latch; rows 3-4 are the roots and play their chord while held. Recorded as plain notes of the pattern; the arpeggiator arpeggiates the chord. The type is not saved. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)

### Beta 3.17 — 2026-10-21

**Beta 3.17** (marker `B3.17`; = SC46) = RC2.06 + what Beta 3.15 has + the following, not yet tested on the device (it gathers Beta 3.16, which was not published):

- **The MIDI 1 / 2 own synth is saved with the project:** saving takes both tracks' engine, values, mod matrix, page 4 destinations and FM along with the project; loading it brings them back as they sounded (before they were global: loading another project kept the sound of the one before). They go into bytes of MIDI 1 / 2's patterns 1-5 the original does not use (what those patterns play does not change); an older project does not carry it and the sound stays as it was. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset) · [Guide: What comes back after a restart and where it is saved](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#guardado)
- **Engine page 4 (the lanes): with Shift + knob, pads 9-24 show where the chosen destination lives**, as the mod matrix does (its page and its knob); meanwhile those pads do not load patches. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Beta 3.15 — 2026-10-21

**Beta 3.15** (marker `B3.15`; = SC45.8) = RC2.06 + what Beta 3.14 has + the following, not yet tested on the device:

- **Split keyboard: hold a track button** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4): while you hold it, the 8 knobs (and their lights) are that track's; let go and they go back to the first one. A short tap (no knob turned) closes it, as before. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)

### Beta 3.14 — 2026-10-21

**Beta 3.14** (marker `B3.14`; = SC45.7) = RC2.05 + what Beta 3.12 has + the following, not yet tested on the device (it gathers Beta 3.13, which was not published):

- **4-operator FM** as a variant of the MIDI 1 / 2 own synth's oscillator: **pad 24** of the engine row (violet); its knobs on **pad 7**: K1-K4 each operator's ratio, K5-K8 level; Shift + K1-K4 attack, Shift + K5 algorithm, Shift + K6 feedback, Shift + K7 noise, Shift + K8 release (longer with more velocity). A/R envelopes with a fixed sustain per operator. **16 algorithms:** the classic ones (stack, branches, organ…), percussive (kick with a pitch drop, snare with noise, metal / hi-hat, tom), bells (bell, tubular) and strings (strings, ensemble). Saved with the own-synth patches. → [Guide: 4-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm)

### Beta 3.12 — 2026-10-20

**Beta 3.12** (marker `B3.12`; = SC45.5) = RC2.04 + new features not yet tested on the device (it gathers betas 3.3-3.11; of those only 3.3 was published, its entry below):

- **Stereo granular:** Shift + K4 = the grains' stereo spread, the track's pan = the left / right proportion; Shift + K3 bipolar: left reverse, right pitch spread ±24. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Tempo-synced LFO:** the LFO speed knobs (MIDI 1 / 2 engine, the matrix's LFO 2, drums, Master FX Auto-Filter and Phaser) are bipolar: right = free, left = synced to the tempo, the cycle starting on the bar's first beat. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Page 4 of the MIDI 1 / 2 engine (the automation lanes): Shift + knob = that lane's destination** (the 33 parameters, in the matrix's order and colours; hold Clear, then Shift + knob = the factory one), saved with the own synth's patches. **Hold Record + a step** = the values that are not at their initial one, written to that step's lanes (reassigning lanes if needed). → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Velocity view: Shift + step pad = that step releases the automation** (Synth 1 / 2, MIDI 1 / 2): no lane plays and what was automated goes back to its knob's position. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **Pad 27 of the MIDI 1 / 2 Preset view = the engine row** on pads 17-23 (pad 27 again = the patch list). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Chord bank:** with the Setup Record yellow (recording the internal routings), nothing is recorded on a note track muted in the Mixer; its steps play and are recorded only into the synth on the shared channel. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Mixer with Shift:** the scene repetition that is playing, in white, while a scene with 2 or more repetitions plays. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Arpeggiator:** in the order the notes are pressed (a released note leaves its slot and the next one takes it), and with the random-mutate of the chord's step, live too. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)
- **MIDI 1 / 2 engine, SHAPE:** on the saw, from a plain saw (fully left) to a **supersaw** of 7 saws (fully right); on the triangle, left of centre, **exponential ramps**. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Beta 3.3 — 2026-10-19

**Beta 3.3** (marker `B3.3`; = SC44.6) = RC2.02 + new features not yet tested on the device (it gathers Beta 3.1 / 3.2, which were not published):

- **FX view: Shift + Octave ▲ / ▼ = master filter resonance** in steps of 16, stopping at 127 / 0 (Octave yellow with Shift). The 1-16 / 17-32 button is the stock one again. → [Guide: FX view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#vista-fx)
- **FX view: Shift + pad 25 = master filter off / on.** While off it sounds as with the filter at the centre even if its knob moves (the knob's LED red); switching it on brings it back at the knob's current position. → [Guide: FX view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#vista-fx)

### RC2.02 / RC2.02S — 2026-10-18

**RC2.02** (files and marker `R202`; = SC44.3) = RC2.01 + everything of **Beta 3.0** (its entry, below: mod matrix of the own synth, split keyboard with any pair of note tracks, LFO with a triangle by default and slewed sample & hold, the compacted ARM code). **RC2.02S** (`R202S`) = RC2.02 without writes of its own to the SD card, as RC2.01S. Beta 3.0 was not published on its own.

### Beta 3.0 — 2026-10-18

**Beta 3.0** (marker `B3.0`; = SC44.3) = RC2.01 + the following (it gathers betas 1.31 and 1.32, never published). The RCs stay at RC2.01 / RC2.01S. Betas no longer get an «S» build: only the RCs do.

#### New (Beta 3.0 only)

- **Mod matrix of the MIDI 1 / 2 own synth (C16):** with the engine on, **pad 6** of the Preset view is a new knob page (light blue). **K1-K8 = eight sources:** velocity, note (C3 = 0), random per note, LFO 2, envelope 2, a drum hit, the pattern position, stepped random. **Each knob's position is the destination and the amount:** fully left = off; turning goes through the 33 parameters of the knob pages, one stretch each, and the amount grows inside the stretch. Slow knobs (two clicks a step, 16 steps a destination); the LED in the destination page's colour, the brightness the amount; while you turn, the pads show where the destination is. **Shift + K4 / K5 / K6 / K8** = LFO 2's shape and rate, envelope 2's attack and decay, which drum and its decay, every how many steps. **Clear + knob** = source off; **Clear + pad 6** = all. Saved with the own-synth patches (also when swapping or copying them between packs). → [Guide: Mod matrix](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-matriz)
- **Split keyboard with any pair of note tracks:** hold one of Synth 1, Synth 2, MIDI 1, MIDI 2 and press another: the track you held first on top, the other below. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- **The MIDI 1 / 2 own synth's LFO** (page 5, Shift + K8): a seventh shape, **slewed sample & hold** (violet): it glides from one random value to the next during each cycle. The stepped sample & hold (white) stays. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **The mod matrix's LFO 2** (Shift + K4): **slewed sample & hold** too (violet), and its colours are the engine LFO's (triangle green, saw magenta, square red, sample & hold white). → [Guide: Mod matrix](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-matriz)

#### Changes (Beta 3.0 only)

- The ARM code is 3,264 B smaller (the 32-bit constants in shared tables); same behaviour.
- On the Synth 1 + Synth 2 split keyboard, holding Synth 2 first puts Synth 2 on top. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-nota)
- The own synth's LFO starts as a **triangle** when the project saves no shape (a new or older project); before, the reverse saw. An own-synth patch from before the shapes still loads the reverse saw. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### RC2.01 / RC2.01S — 2026-10-18

**RC2.01** (files and marker `R201`; = SC44.1) = RC2 + the following; **RC2.01S** (`R201S`) = RC2.01 without writes of its own to the SD card, as RC2S.

- **The captured sample of Master FX sits before the master filter:** the master filter acts on the sample that plays (pad 7 and the slots), and the capture (pad 32) records the mix without the filter. Up to RC2 it sat after it: the capture held the filter and the sample played without it. The Master FX effects still come after both. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)

### RC2 / RC2S — 2026-10-17

**RC2** (marker `RC2`) = **Beta 1.30** (SC44) as the second release candidate: RC0.9 + everything of betas 1.0-1.30 (their entries, below). **RC2S** (marker `RC2S`) = the safer build: RC2, but nothing of the mod writes or deletes on the card or in the internal memory: those requests are refused on every pack (the Save LED red) and the original's saves pass. In RC2S saving the capture with the project, exchanging or copying samples and patches between packs, the own-synth patches, saving the synth patch, copying projects and deleting packs do nothing. What the earlier manuals marked «Beta 1.x only» is now «since RC2».

- Sample mode: rows 1-2 of the picker (the steps) have a teal background. → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-muestra)

### Beta 1.30 — 2026-10-17

**Beta 1.30** (marker `B1.30`; = SC44) = Beta 1.29 + the following. The RCs stay RC0.9 / RC0.9S.

#### New (Beta 1.30 only)

- **Sample mode of the own synth of MIDI 1 / 2 (C15):** a new state of pad 27 (teal, between the granular and the FX sequencer): the track plays **a pack sample one-shot** at the pitch of each note (**C3 = as recorded**), through the engine's filter, effect and LFO; the VCA stays open and the sample plays to its end (one voice per track: every note restarts it). → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)
- **Sample picker in the expanded Note view** (Note twice, in that mode): rows 3-4 = 16 samples, **Octave ▼ / ▲** = 4 pages (all 64 of the pack); touching one = the track's sample (and it sounds). Rows 1-2 = the steps: **hold a step and touch a sample** = that step's **sample flip**; **Clear + step** removes it; **1-16 / 17-32** = the other half. With **Record + Play**, touching a sample records the note and its flip. → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)

#### Changes (Beta 1.30 only)

- Pad 27 reaches the FX sequencer one press later (the sample mode comes first). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- The flips live in the MIDI track's level automation lane: a flip replaces the level recorded on its step. → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)

### Beta 1.29 — 2026-10-17

**Beta 1.29** (marker `B1.29`; = SC43.9) = Beta 1.28 + the following. The RCs stay RC0.9 / RC0.9S.

#### New (Beta 1.29 only)

- **LFO shapes of the own synth of MIDI 1 / 2:** on knob page 5, **Shift + K8** picks the LFO's shape: reverse saw (blue, the one it always had), saw (magenta), triangle (green), square (red), sine (teal) and sample & hold (white: a random value each cycle). One step every 4 clicks, no wrap. With Shift, K8's LED shows the shape in its colour. Saved with the project and in the own-synth patches (patches saved before load the usual one). With the VA-drum engine the LFO stays its noise. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

#### Internal (Beta 1.29 only)

- **A shorter DSP program:** the mod's code on core 0 uses the one-word form of the memory reads and writes with a displacement (the one the original's voices use): 441 words fewer and the same sound (checked in emulation: the memory identical block by block). It leaves room for what comes next: 372 words free after the LFO shapes (8 before).

### Beta 1.28 — 2026-10-17

**Beta 1.28** (marker `B1.28`; = SC43.8) = Beta 1.27 + the following. The RCs stay RC0.9 / RC0.9S.

- **Drum side-chain from Synth 1 / 2 and MIDI 1 / 2:** on the drum pages of the Sidechain view (**Shift + FX**, then **Octave ▼**), **row 1 pads 1-4** pick **Synth 1, Synth 2, MIDI 1 or MIDI 2** as the trigger of the drum whose preset was touched last: every **pattern** note of that track opens its envelope, as a drum hit does (notes played live do not). The chosen one shows in the drum's colour; a pad 5-8 goes back to a drum. Like the rest of the side-chain between drums, it is not saved with the project. → [Guide: Sidechain view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#sidechain)

### Beta 1.27 — 2026-10-17

**Beta 1.27** (marker `B1.27`; = SC43.7) = Beta 1.26 + the following. The RCs stay RC0.9 / RC0.9S.

#### Changes (Beta 1.27 only)

- **Drum pitch:** **K1 is the stock pitch again**, continuous and linear as on the original (saved, automated, sent as CC). The **pads of the chromatic view transpose on top** in semitones (the two multiply) and, while recording, each pad stays on its step inside the drum's **own pitch lane**: a step holds a knob movement or a chromatic note. Shift + K6 is the stock one again. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista) · [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)
- **Clear + K1:** to the left (held, as on the original) deletes the pitch automation, chromatic steps included; to the right, the pitch to the centre. Both also put the chromatic value back to the centre. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **Clear + a drum's button:** deletes the automation of its knobs in the playing pattern and puts its eight knobs back to their defaults. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Arpeggiator resolution** (Shift + pads 17-24 of Pattern Settings, on the note tracks and the drums): now in the order of the stock's sync rate pads, **slower to the left and faster to the right**: pad 17 = 1/4 … pad 21 = 1/16 … pad 24 = 1/32T (it was the other way round). What projects hold keeps its resolution. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

#### New (Beta 1.27 only)

- **Shift + Play = quantize** the pattern the selected track plays (the one whose view is on the screen): notes and hits recorded off the grid go to the nearest step (on micro steps 1-2, to the start of their step; on 3-5, to the start of the next one; the last step's, to the first). On the drums, a step with several hits (a roll) stays as it is. While Shift is held the Play LED is yellow, and green after quantizing. It replaces the original's Shift + Play (another way to start playback). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Gate retrigger of the own synth of MIDI 1 / 2:** in its Preset view, **Shift + pad 29** turns it on / off (with Shift: green = on, the default; yellow = off). Off = **legato**: with other notes held, a new note changes the pitch without restarting the envelope. Saved with the project. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 1.26 — 2026-10-17

**Beta 1.26** (marker `B1.26`; = SC43.6) = Beta 1.25 + the following. The RCs stay RC0.9 / RC0.9S.

#### New (Beta 1.26 only)

- **Cue mode in the Mixer:** on the pan page (Octave ▼), **Shift + a knob turned right** turns it on and **turned left** turns it off (Octave ▼ pink on, white off; stored in the unit). In the mode the **left output** carries the mix in mono as always and the **right** one only the tracks you send to the cue: each pan knob is that track's cue send, from the centre to the right (to the left it does nothing; Clear + knob = no cue). A muted track can be heard in the cue too: it follows the pattern at the step it is on and plays only on the right; its pad stays dim and the track pads (Shift + pad too, on the next bar) take it out of or into the mix. The tracks' pans are not touched and come back when you leave; reverb, delay and Master FX are the mix's (the cue hears them). → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **The drums' chromatic view:** while recording, each pad is written to its step again (K1's chromatic value); Clear + K1 to the left deletes the chromatic steps of the playing pattern. → [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)

#### Changes (Beta 1.26 only)

- The drums no longer record or play **pan** automation: that lane of the pattern now holds their chromatic steps (none of the 173 sessions of the card's copy used it). → [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)
- **The own synth of MIDI 1 / 2, page 3 (OSC 2):** its eight values on the eight knobs, no Shift, following the printed labels: K1 Oscillator = TUNE 2, K2 Osc mod = SHAPE 2, K3 Amp envelope = MIX OSC 1 ↔ OSC 2, K4 Filter envelope = FM, K5 Filter frequency = FINE 2, K6 Resonance = BITSYNC, K7 Modulation = WAVE 2, K8 FX = RING. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Beta 1.25 — 2026-10-17

**Beta 1.25** (marker `B1.25`; = SC43.5) = Beta 1.24 + the following. The RCs stay RC0.9 / RC0.9S.

#### Changes (Beta 1.25 only)

- **Drum pitch in two parts:** **K1 = chromatic** (one semitone per knob step, the mod's own; saved with the project; LED dim at the centre) and **Shift + K6 = the stock pitch**, continuous and linear as on the original Circuit. The pitch saved in projects, its automation and its CC are the continuous one, so a stock project sounds the same. Clear + K1 right = chromatic back to the centre; Clear + K6 right = the continuous one back to the centre too. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **The drums' chromatic view:** the pads set the chromatic value (K1); the pitch is no longer recorded per step. → [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)

#### New (Beta 1.25 only)

- **Clear + Synth 1 / 2** (with its view on screen): its eight macros go back to the values of the loaded patch (read again from the pack). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Beta 1.24 — 2026-10-16

**Beta 1.24** (marker `B1.24`; = SC43.4) = Beta 1.23 + the following. The RCs stay RC0.9 / RC0.9S.

#### New (Beta 1.24 only)

- **Sidechain triggered by Synth 1 / 2 and MIDI 1 / 2 patterns:** in the Sidechain view (Shift + FX), row 1 pads 1-4 (dark before) pick Synth 1, Synth 2, MIDI 1 or MIDI 2 as the ducking source of the chosen track, next to drums 1-4 (pads 5-8). Every pattern note of that track fires the envelope, as a drum hit does. Saved with the project. → [Guide: Sidechain view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#sidechain)
- **Mixer, Shift + a track pad (1-8):** mutes / unmutes that track **on the next bar**; the pad blinks while it waits; again cancels it. Stopped, at once. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **Clear + a drum's button** (with its view on screen): its eight knobs (both layers) back to their defaults. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

#### Changes (Beta 1.24 only)

- **MIDI 1 / 2 step-drummer:** every destination is bipolar: an empty pair sits at the centre (64, LED dim) and the knob adds to or takes from the value the parameter has on the engine's page; the LED gets brighter the further it goes, either way (Beta 1.23 had WAVE, FM, MIX, SHAPE and decay at 0). → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)

### Beta 1.23 — 2026-10-16

**Beta 1.23** (marker `B1.23`; = SC43.3) = Beta 1.22 + a change to the step-drummer. The RCs stay RC0.9 / RC0.9S.

- **MIDI 1 / 2 step-drummer:** each knob's point of no modulation follows its destination: the centre (64) for the bipolar ones (pitch of both oscillators, OSC 2 pitch, envelope → filter) and 0 for the unipolar ones (WAVE, FM, MIX, SHAPE, decay, which only add). An empty pair starts there, and the knob LED shows the amount: dim = no modulation, brighter the further it goes (up or down). Before, every pair started at 64 and the LED showed the value (half lit with no modulation). The same on page 2 with a destination and for the pitch-vel toggle (the transposition counts from that point). → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)

### Beta 1.20 — 2026-10-16

**Beta 1.20** (marker `B1.20`; = SC43) = Beta 1.19 + the Pattern Settings features on the drums and three recording fixes. The RCs stay RC0.9 / RC0.9S.

- **Frequency, dynamics and random-mutate on the drums**, in their probability view (Pattern Settings twice = mode 1; pad 25 of their Pattern Settings = mode 2), as on the note tracks. The random-mutate changes the hit's sample: 25 % of ±1 (the next one in its row), 25 % of ±8 (another row), 12 % of each. The dynamics only delay the hit inside its step. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)

### Beta 1.19 — 2026-10-16

**Beta 1.19** (marker `B1.19`; = SC42.9) = Beta 1.18 + recording the drums' arpeggiator. The RCs stay RC0.9 / RC0.9S.

- **The drums' arpeggio is recorded with Record** (playing, not in the count-in): every hit writes its micro step into the pattern, its sample as the step's sample flip (one a step: the last one stays) and, on an empty step, its velocity. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

### Beta 1.18 — 2026-10-16

**Beta 1.18** (marker `B1.18`; = SC42.8) = Beta 1.17 + the drums' arpeggiator. The RCs stay RC0.9 / RC0.9S.

- **The drums' arpeggiator:** in a drum's Pattern Settings, **Shift + pad 25** turns it on for the pattern it plays, **Shift + pads 27-32** = order, **Shift + pads 17-24** = resolution (as on the note tracks). In the drum's Preset view, holding several samples at once makes the drum jump from sample to sample in that order (on the drum's grid while playing, at the tempo when stopped); when they are let go it goes back to its chosen sample. Not recorded. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

### Beta 1.17 — 2026-10-16

**Beta 1.17** (marker `B1.17`; = SC42.7) = Beta 1.16 + what was asked after testing it. The RCs stay RC0.9 / RC0.9S.

- **Step-drummer:** on Synth 1 / 2 an empty pair starts at 0 (it started at the macro's position: with the macro at the top, every knob at maximum). The pitch-vel toggle's transposition is one degree every 8 knob steps (MIDI −8 … +8 from the centre, synths 0 … +16) and, with the toggle, the pitch page's pitch destinations no longer move the own synth too (the note left the scale). → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)
- **Micro Step view, pads 31 / 32:** with both off, pad 31 opens the selector and picking a length turns the fixed length on; pad 32 turns the gate by holding on. With one on, pressing it again turns it off and pressing the other one switches. No long press any more. → [Guide: Micro Step view (note tracks)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#micropasos)
- **Drum rollers with the transport stopped:** they play at the project's tempo while held. → [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)
- **Pad 29 of MIDI 1 / 2** (the chain order) in the VCA-VCF page's colour. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 1.16 — 2026-10-16

**Beta 1.16** (marker `B1.16`; = SC42.6) replaces Beta 1.3: it carries everything new since then (Beta 1.4-1.15 were not published). The RCs stay RC0.9 / RC0.9S. In the manual, the beta's features are marked **Beta 1.16 only**.

- **Per-pattern arpeggiator** (C, Pattern Settings): **Shift + pad 25** turns it on, **Shift + pads 27-32** = order (fractal, deconstructed, up, down, ping-pong, random), **Shift + pads 17-24** = its own resolution, independent of the track's tempo. It arpeggiates the sequence's chords and notes held live. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)
- **Custom scale** (**Shift + Scales**): up to 7 notes and a period on a two-octave piano from the root; saved with the project. → [Guide: Scales view and custom scale](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#escalas)
- **Metronome with count-in** (**Shift + Clear**): no metronome (red), metronome (green), count-in only (magenta), both (teal); with the count-in, Record + Play = one bar before recording. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Micro Step view** (Gate twice): **pad 32** = a note entered by hand lasts as long as its pad is held; **pad 31** = fixed length with a selector. → [Guide: Micro Step view (note tracks)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#micropasos)
- **Micro-step rollers** on rows 1-3 of the drums' expanded Note view; recorded with Record. → [Guide: Chromatic and scale view of the drums](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-cromatica)
- **Step-drummer:** the velocity page gets its own destination (pads 17-24) and a **pitch-vel toggle** (pad 32): the pitch page transposes the notes in degrees of the scale and the velocity page sets the velocity, on top of their destinations. → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#step-drummer)
- **Split drum K3:** left = stock decay, right (past 127) = attack; **Shift + K3**: left = sample start, right = cut. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-pista)
- **Drum sidechain on the knobs:** on the Sidechain view's drum pages, K1-K4 = attack, hold, decay and depth of the drum whose preset was touched last. → [Guide: Sidechain view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#sidechain)
- **Program Change channels** of the project in Setup (pads 29 / 30): listen and send, 16 by default; what comes in is forwarded on the send channel. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Clear + pad 25** in Pattern Settings clears the pattern's dynamics and random-mutate; **Clear + knob** of the own synth: right = default value (lavender), left = clear its automation (red). → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings) · [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)
- **Preset again** in a drum's Preset view = chromatic view on / off. → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-preset)

### RC0.9 / RC0.9S and Beta 1.3 — 2026-10-14

RC0.9 = RC0.8 + one safeguard. RC0.9S = RC0.8S under the new name (it writes nothing of its own: it does not need it). **Beta 1.3** (marker `B1.3`; = SC41.3) = Beta 1.2 + the same safeguard.

- **The internal memory pack is read only for the mod.** Nothing of the mod writes or deletes in it (saving the captured sample, copying or exchanging samples and patches into it, saving synth or own-synth patches, copying projects, deleting the pack): it is refused and the Save LED lights red for a moment. You can read it and copy from it to a pack of the card. The device’s own saves are unchanged. → [Guide: Packs view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#packs)

### RC0.8 / RC0.8S and Beta 1.1 — 2026-10-14

RC0.8 = RC0.7 + one fix. RC0.8S = RC0.7S + the same one (**S**). **Beta 1.1** (marker `B1.1` on the device; = SC41.1) replaces Beta 1.0.

- **FX sequencer: random value** (white LED, at the end of the knob’s travel): on every step with a note one of the list plays at random (the slots with an effect assigned and the mechanical gesture of pad 31). → [Guide: Step-drummer view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#step-drummer)

### RC0.7 / RC0.7S and Beta 1.0 — 2026-10-14

RC0.7 = RC0.6 + two fixes. RC0.7S = RC0.6S + the same ones (**S**). **Beta 1.0** (marker `B1.0` on the device; = SC40.9) replaces BETA5: it carries the fixes and everything new since then. In the manual, what only the beta has is marked **Beta 1.0 only**.

- **Pattern chains** with a project-wide **chain mode** (Shift + Octave ▲ / ▼ in Patterns) that every scene remembers; chained scenes in another colour, blinking tracks, **scene repeats** (Shift + pads 9-16 of the Mixer). → [Guide: Patterns view and pattern chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#patterns) · [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#mixer)
- **Nudge** and the **fractal and deconstructed play orders** (pads 26-28 of Pattern Settings), on every track. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#pattern-settings)
- Step **frequency** (every n plays) and random **dynamics** (velocity, position, length) in the probability view. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#probabilidad)
- **Master FX:** mechanical gesture on pad 31 and Glitch on pad 6; Digitise K3 = momentary send to the delay, K4 = envelope; **the 20 knobs, the slots and the compressor are saved with every project**. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)
- **Knobs in the Sidechain view:** K1-K4 = attack, hold, decay and depth; K7 / K8 = attack and release of the master compressor. → [Guide: Sidechain view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#sidechain)
- **Own-synth patches of MIDI 1 / 2 from one pack to another** (Duplicate + A, another pack, Duplicate + B). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Record in the Setup view** = also record into the synth what a MIDI track sends it over the shared channel. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#setup)
- The LFO of the Auto-Filter and of the Phaser starts when the effect comes on (already in RC0.6). → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)

#### Tested on the device (2026-10-14)

Frequency and dynamics, pattern chains and scenes, Nudge and the orders (note tracks), mechanical gesture, Glitch on pad 6, Digitise K3 / K4, type knobs as colours, side-chain knobs, saving the synth patch, own-synth patches (between packs too) and copying projects. Untested: what Beta 1.0 adds on top (project-wide chain mode, drums, Master FX per session, compressor in the Sidechain view, Record in Setup) and the two fixes.

### BETA5 — 2026-10-12

Beta (= SC39.6): BETA4 + more new features not yet tested on the device. No “S” build. It goes with RC0.5 / RC0.5S, which do not change. The manual marks them **BETA5 only** (the earlier betas’ too).

#### New

- **Copying projects to another slot or another pack** (A17). In the Projects view, Duplicate + pad A picks the project and Duplicate + pad B copies it; onto a slot in use it asks first. → [Guide: Projects view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#projects)
- **Type knobs as colours.** With Shift, the drums’ filter mode (K5), the drums’ distortion type (K8) and the granular note mode (K6) show the chosen type as a colour, not as a brightness. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-pista)

#### Changed

- The master effects view is called **Master FX** throughout the documentation.

### BETA4 — 2026-10-12

Beta (= SC39.4): BETA3 + more new features not yet tested on the device. No “S” build. It goes with RC0.5 / RC0.5S, which do not change. The manual marks them **BETA4 only** (the earlier betas’ too).

#### New

- **Saving the synth’s patch into the pack** (A15). In the Preset view of Synth 1 / 2, Clear + pad asks (the slot blinks white) and Clear + the same pad again saves the patch as it sounds, with its changes. The original can only do it with Components. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-preset)
- **Macro knob destinations** (A16). In the synth source view, pad 32 opens an editor: a knob picks its macro and Octave ▼ / ▲ steps slot, start, end, destination and depth; the pads draw the number (the destination by its CC / NRPN). → [Guide: Synth source view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-fuente) · [Guide: Mod matrix and macro destinations](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#destinos)
- **`tools/patchtool.py`** (A14): on the PC, the own-synth patches of a pack (Components does not know them): each patch is a `.ctm` file: lists the 64 slots with their index, uploads and downloads patches, copies them between slots and packs, reads and edits the engine and the parameters, makes new patches, names them and empties slots.
- **Audition when loading an own-synth patch** (A14): while you hold the pad, the root of the scale sounds. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Clear + the MIDI 1 / 2 button** (A14): the values of that track’s engine back to the initial ones. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

#### Changed

- **Patches of the MIDI 1 / 2 own synth** (A14): saving is now **Clear + pad twice** (like the synth’s); **Duplicate + A + B exchanges** two slots; empty slots are violet. Duplicate + pad = save and Clear + pad = empty (BETA2 / BETA3) are gone. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **rc_uploader:** the versions that write to the card (all but the “S” ones) ask for a tick box before sending: the microSD backed up, and the internal memory not used to save projects. → [Guide: Installing and going back](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#instalar)

### RC0.5 / RC0.5S — 2026-10-12

RC0.5 = RC0.4 + one change. RC0.5S = RC0.4S + the same change (**S**). The beta that goes with it is **BETA3** (= SC39.2: RC0.5 + BETA2’s features).

- **The captured sample goes through the Master FX effects** (C5, **S**). The sample triggered with pad 7 (or from a slot of the bottom row) played without the Master FX effects; now it goes through all of them. In exchange, the capture (pad 32) records the output **without** the Master FX effects (it used to hold them). The Glitch also sits in front of the other effects now. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)

### BETA2 — 2026-10-12

Beta (= SC39.1): BETA1 + more new features not yet tested on the device. No “S” build. The manual marks them **BETA2 only** (the earlier betas’ too).

#### New

- **Patches of the MIDI 1 / 2 own synth** (A14). In the Preset view of MIDI 1 / 2, rows 2 and 3 are 16 patch slots of the track engine: touch loads, Duplicate + pad saves, Clear + pad empties; Octave ▼ / ▲ steps through 4 pages (64 slots per pack, shared by both tracks). A patch holds the chosen engine and all its values. They are kept on the card, in the free space behind the pack’s synth patches. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)
- **Granular source selector** (D5). Shift + K8 of the granular page travels over the capture (red) and the sample each drum has at that moment (orange, yellow, violet, teal); the chosen one stays fixed even if the drum changes later. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-knobs)

#### Changed

- **Clear + page pad** (C1). In the Preset view of MIDI 1 / 2, Clear + a page pad (1-5) puts the knobs of that page back to their initial values. Clear + pad 27 (BETA0 / BETA1: the whole engine at once) no longer resets anything. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

### BETA1 — 2026-10-12

Beta (= SC39): BETA0 + more new features not yet tested on the device. No “S” build. The manual marks them **BETA1 only** (BETA0’s too).

- **Random-mutate per step** (C8). In the probability view (Shift + Pattern Settings) row 4 (pads 25-32, peach) gives each step a chance of its notes jumping an octave and / or moving to another note of the project’s scale when they play: off, octave 6 %, scale 6 %, both 6 %, scale 12 %, octave 12 %, scale 25 %, octave 25 % + scale 50 %. Without Record the changed note plays that once; with Record it is written into the step. On Synth 1 / 2 and MIDI 1 / 2. Row 3 is still the original’s probability. → [Guide: Probability view (note tracks and drums)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#probabilidad)
- **Split keyboard Synth 1 + Synth 2** (A12). Hold one Synth and press the other: the two top rows play Synth 1 and the two bottom rows Synth 2, each with its scale, octave and velocity. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-nota)
- **Synth patches by voice mode** (A13). In the Preset view of Synth 1 / 2: mono dark blue, glide lavender, poly as always. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-preset)

### BETA0 — 2026-10-11

Beta (= SC38.7): RC0.4 + new features not yet tested on the device. No “S” build. The manual marks them **BETA0 only**.

- **Granular stretch** (D5). Shift + K6 gets a third note mode, **stretch**: the stretch from K2 to the end of the sample lasts K3 steps (1 to 64) at any tempo without changing the pitch, in step with the start of the transport. → [Guide: Knob pages of the MIDI 1 / 2 engine](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-knobs)
- **MIDI Thru: Merge and Filter** (B5). Duplicate in Advanced Setup steps Thru → Out 2 → **Merge** (DIN In and the device’s MIDI out of the Thru jack, yellow LED) → **Filter** (DIN In without the channels the device listens to, blue LED). Saved in the settings. → [Guide: Advanced Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#advanced-setup)
- **Clear + pad 27 = the track engine back to its initial values** (C1). In the MIDI 1 / 2 Preset view, every value of every page (with and without Shift) goes back to its initial value at once; the selected engine stays. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

### RC0.3 / RC0.3S — 2026-10-11

RC0.3 = SC38. RC0.3S = RC0.2S + everything of this version that does not touch the SD card (marked **S**).

#### New

- **Mixer: Shift + knob = level to 100 / 0** (A11, **S**). On the levels page, Shift + turning right sets the track to 100 and turning left to 0. It works like a turn of the knob (it goes out over MIDI and is recorded into the automation). On the original Shift + knob did the same as the plain knob; pan, Clear + knob and Master FX do not change. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#mixer)
- **Clear + knob in Master FX** (A4, **S**). With Clear held, turning a knob of the selected effect right takes it back to its default (effects 1-6, Glitch and sample); while Clear is held those knobs show blue at their default and red elsewhere. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)
- **Copies between packs in place** (A8). If the copied sample fits in the place of the replaced sample, it goes there and uses none of the import memory (≈ 44 s), which also starts again once no sample uses it. → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-preset)

#### Changed

- **Replace a drum with the capture = Clear + pad twice** (A9, **S**). It was Shift + pad, which on the original is the silent selection of a sample: Shift + pad does that again. → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-preset)

### RC0.2 / RC0.2S — 2026-10-10

RC0.2 = SC37.5. RC0.2S = RC0.1S + the Glitch overload.

- **Overload in the Glitch** (C6, D6, **S**). K4 in the upper half imitates an overloaded DSP: late blocks (clicks) and, from ~3/4, everything lower and slower. It is a simulation: the DSP is not really loaded. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)

### RC0.1 / RC0.1S — 2026-10-10

RC0.1 = SC37.4. RC0.1S = RC0S + what this version adds outside the SD card.

#### New

- **Copy samples and synth patches between packs** (A8): Duplicate + A in one pack, Duplicate + B in another; the source pack does not change. Inside one pack, Duplicate + A + B swaps (synth patches too). → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-preset) · [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-preset)

#### Changed

- **Delete a pack = Clear, the pack, Clear** (A8). In RC0 it was Clear held + pack, which did not work on the device. → [Guide: Packs view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#packs)

### RC0 / RC0S — 2026-10-09

First release candidate (= SC36.2; RC0S = SC362S, no writes of its own to the SD card): everything in the manual up to then, among other things the granular synth, the Glitch, the FX sequencer, Master FX, the MIDI track engine, the step-drummer, the new drum knobs and the pack management.

<a id="fixes"></a>
## Fixes

### RC6.01 / RC6.01S — 2026-12-01

- **MIDI 1 / 2's own synth played one fixed high pitch** (every note, any engine or patch): an out-of-range tuning value (TUNE = 127) got saved in the projects' sound. Now a value outside its knob's range becomes 0 when a patch or a project loads and on every change. Load each affected project and save it to store the fix. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

### RC6 / RC6S — 2026-11-30

- **A note latched with Shift + key and the same note in the sequence, in poly:** the sequence's note-off let go of the latched note's voice instead of its own; the gate stayed open and every next pad played in that one voice (mono, the last pitch hanging). Now a note-off lets go of the newest voice of its note. → [Guide: Synth 1 / 2 track view (Note, Velocity, Gate)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-nota)
- **A latched note keeps sounding** after auditioning a patch in Synth 1 / 2's Preset view (issue #26). → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-preset)
- **App:** opened as a file in Chrome, the Hacks, Remix and editor views can use MIDI again («Midi has been disabled in this document by permissions policy»).

### RC4.23 / RC4.23S and Alpha 7.48 — 2026-11-24

**RC4.23 / RC4.23S** (markers `R423` / `R423S`) = RC4.22 / RC4.22S + this fix. **Alpha 7.48** has this fix and the ones below.

- **Install only in bootloader mode.** An install sent to a unit **switched on normally** (not in bootloader mode) can write over the internal memory and damage the unit's file system: pack 0 and the settings are lost (it happened to one unit on 2026-11-24; it was repaired). Now the running firmware **ignores an install**: only the bootloader installs (**hold Scales + Preset + Note while switching on**). The installer only sends with the unit in bootloader mode. → [Guide: Installing](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#instalar)
- **Alpha 7.48: the Synth 1 / 2 morph moves the whole patch** (it skipped the oscillators, the mixer, the filter, the amp envelope and some macro destinations), and the oscillators without steps under the LFO. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)
- **Alpha 7.48:** ≈ 3.5 KB more free flash (the original's factory-test mode removed), no change in use.

### RC4.22 / RC4.22S and Alpha 7.27 — 2026-11-22

**RC4.22 / RC4.22S** (markers `R422` / `R422S`) = RC4.21 / RC4.21S + this fix. **Alpha 7.27** (marker `A7.27`) = Alpha 7.22 + this fix and the ones below (7.23-7.26 were not released); installed on the device.

- **Master FX's song pointer on time:** every time the phrase wrapped around (or a held step repeated) one clock pulse was lost: the start step played a little late, the step after the end lit up for an instant and, after several loops, the clock fell behind. Now the phrase wraps exactly on time, the start step plays on its place in the grid (the next 1/16) and the clock does not fall behind. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)
- **Alpha 7.27: Easy Start really off.** Alpha 7.21 and 7.22 left it on by mistake: the device showed up on the computer as MIDI plus a USB drive that did not work. Now it is USB MIDI only, as the original with Easy Start off. → [Guide: Setup view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#setup)
- **Alpha 7.27:** ≈ 0.6 KB more free flash (repeated code turned into loops), no change in use.

### RC4.21 / RC4.21S — 2026-11-20

**RC4.21 / RC4.21S** (markers `R421` / `R421S`) = RC4.20 / RC4.20S + this fix (also in **Alpha 7.16**). The fix was tested on the device with a diagnostic build: an hour of chains and scene changes without a fault (before, it failed after 15-30 minutes).

- **A hang with pattern chains and scenes:** a track playing a pattern outside its chain (through chain rules or groups, pattern mutate or a scene change) went on to a pattern 9 that does not exist; the device then wrote outside its place and, sooner or later, hung (the Betas 5.63 / 5.64 hang when making a chain for a new scene). Now, outside its chain, the track goes on with the chain's first pattern. → [Guide: Patterns view and pattern chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#patterns)
- **Alpha 7.16 (from Alpha 7.15): the black box** can no longer hang the device when cleared while playing, and waiting for the card (copying or deleting packs from the panel) is no longer recorded as a lock-up. → [Guide: The card and device app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#app-sd)

### RC4.20 / RC4.20S — 2026-11-20

**RC4.20 / RC4.20S** (markers `R420` / `R420S`) = RC4.19 / RC4.19S + this fix (also in **Alpha 7.14** = Alpha 7.13 + this fix). Tested on the device.

- **A crash of the official firmware on incoming MIDI:** a **CC 27** or an **NRPN 1:27** on channel 16 (the project channel) crashed the device at once, with Novation's firmware too. **A Circuit Rhythm sends it when its sample record view's −12 dB trim is toggled** (with CC out and the same project channel). Now it is ignored. → [Guide: The mod's MIDI](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi)

### RC4.19 / RC4.19S — 2026-11-20

**RC4.19 / RC4.19S** (markers `R419` / `R419S`) = RC4.17 / RC4.17S + these fixes (also in Alpha 7.13; RC4.18 was not published).

- **The pack delete question is forgotten after 5 s:** Clear, a pack and no confirmation: before, the question came back every 65 s (the pads blinked again) and **Clear then deleted the pack asked long before**. → [Guide: Packs view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#packs)
- **A deleted pack's pad goes dark at once** and the slot takes a Duplicate without a restart (before, it stayed lit and taken until a restart; tested on the device). In RC4.19S the mod does not delete packs: nothing changes. → [Guide: Packs view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#packs)
- **Alpha 7.13:** copying or deleting a pack no longer turns Save violet for a moment (the black box took it for a lock-up). → [Guide: Packs view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#packs)

### RC4.17 / RC4.17S — 2026-11-19

**RC4.17 / RC4.17S** (markers `R417` / `R417S`) = RC4.16 / RC4.16S + this fix (in the alphas since 7.06, tested on the device).

- **Leaving a track's page:** with the page of Synth 1 / 2 (the source view) or of MIDI 1 / 2 (its Preset view) on screen, **Shift + the same button** goes back to its Note view; before, it opened the page again. Shift + another track button still opens that track's page. → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#botones)

### Alpha 7.08 — 2026-11-19

**Alpha 7.08** (marker `A7.08`) = Alpha 7.04 + these fixes (those of Alphas 7.05 / 7.06, unreleased) and 1.2 KB more free flash (Alpha 7.07, no change in use).

- **Alpha 7.08b: the step sequencer's steps with the sample (pad 7) light yellow** (in 7.08 they stayed dark). The marker is `A7.08b` so that it installs over 7.08. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx)
- **Less DSP work with 4 or more voices of the 8-operator FM:** each voice goes to the DSP every 4 ms (before, every ms): 30 % less FM work. → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)
- **MIDI 1 / 2 extra lanes:** their background work (save, load, fill, back to the saved pattern) uses its own window of the DSP memory; before, it could cross the main loop's and read or write the other's data. → [Guide: MIDI 1 / 2 engine knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Shift + Synth 1 / 2 / MIDI 1 / 2 with its page already on screen** goes back to its Note view (before, the page stayed). → [Guide: Buttons that work in every view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#botones)

### Alpha 7.04 — 2026-11-18

**Alpha 7.04** (marker `A7.04`) = Alpha 7.01 + these fixes (and those of Alphas 7.02 / 7.03, unreleased).

- **Tempo dragging with 6 voices of the 8-operator FM:** the stock firmware runs with the processor's instruction cache off; it is now switched on at power-up (tested on the device: the drag is gone). → [Guide: 8-operator FM](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-fm8)
- **Each pattern's data follows the pattern that plays, also with chains and pattern mutate:** the drums' frequency («1 in N») counts each pattern's passes (it went back to 0 at every change); MIDI 1 / 2's extra lanes of a pattern that starts play one micro step late instead of half a step. → [Guide: Probability view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#probabilidad)
- **Recording while the sample plays:** the half-written take could play (now: overdub, above). → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx)
- **Clear + scene pad** also clears that scene's chain mode and repeats and its pattern-mutate lists. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- Pattern chains: nothing of ours on the LED task's stack while the chain runs (the rule of the issue #22 fix); a scene shows as chained only when its chain is saved; the jump sequencer checks its signature more (garbage in old projects). → [Guide: Patterns view and chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#patterns)

### RC4.16 / RC4.16S — 2026-11-18

**RC4.16 / RC4.16S** (markers `R416` / `R416S`) = RC4.15 / RC4.15S + these fixes; it gathers RC4.12-4.15, unreleased (below). Untested on the device (the same code, in the S704D diagnostic: fine).

- **Recording the capture while the sample plays:** while pad 32 records, nothing starts the sample (pad 7, a latched loop, a Master FX slot, the FX sequencer); the half-written take could play before. → [Guide: Master FX](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)
- **Clear + scene pad** also clears that scene's chain mode and repeats. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#mixer)
- Pattern chains: nothing of ours on the LED task's stack while the chain runs. → [Guide: Patterns view and chains](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#patterns)

### Alpha 7 — 2026-11-17

**Alpha 7** (marker `ALPHA7`) = Beta 5.65 = Beta 5.64 + this fix (and those of Betas 5.57-5.64, below), untested on the device.

- **A restart on Play / Record after making pattern or scene chains, or while recording drums** (Betas 5.63 / 5.64; caught on the device): the stock painter of the probability view lights as many pads as the selected step's probability byte; with an impossible value (≥ 32) it ran past its 16 pads over the next object; a drum's velocity bar did the same with a velocity ≥ 129. Both now skip a value they cannot draw, and the first time the black box freezes with the gestures before it (to find who leaves that value). → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

### Beta 5.64 — 2026-11-17 (released within Alpha 7)

**Beta 5.64** (marker `B5.64`; = SC57.9) = Beta 5.63 + these fixes, untested on the device.

- **Reset when making a pattern-group chain for a new scene** (Beta 5.63; the black box record of 2026-11-15): with the transport stopped, a store commit of Drum 4 called slot 7 of the drum Note view (our rollers / mirrored squares code) as a «listener», with an object that was not that view: a word of Drum 4's velocity bar had lost one byte. That slot now does nothing when the object is not the drum Note view (in the stock firmware the slot was harmless with any object). Who changes that byte is still unknown: the **S579D** diagnostic freezes the black box the moment it changes, to read it with the app. *(Also in RC4.15.)* → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#drum-preset)
- **Jump sequencer:** a project with garbage in the record's tail (and the signature by chance) could write a byte out of place when pointing at another track; the target is checked now (1-8). → [Guide: MIDI Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### RC4.15 / RC4.15S — 2026-11-18 (released within RC4.16)

**RC4.15 / RC4.15S** (markers `R415` / `R415S`) = RC4.14 / RC4.14S + the drum Note view slot-7 fix (above, under Beta 5.64) and the SC49 / SC49.3 unreachable-code trims the RCs never had (about 2 KB of flash; nothing changes in use). → [Guide: Drum Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-preset)

### Beta 5.63 — 2026-11-17 (released within Alpha 7)

**Beta 5.63** (marker `B5.63`; = SC57.8) = Beta 5.62 + these fixes (and those of Betas 5.61 / 5.62, unreleased), untested on the device.

- **The extra lanes and the pattern-group chains were saved into another project** (Betas 5.58-5.62): the slot and the pack were swapped, so the project's tail landed in project *pack* of pack *slot* (a phantom file of about 187 KB, or a project of another pack that grew) and the device switched packs for the reads that followed. Now they go to the project being saved; nothing is written in the internal pack (and Save no longer turns red). **If you saved projects with those betas:** in the pack whose number is your project's slot, delete with the app, without loading it, the project whose number is your pack. → [Guide: What a pattern saves](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#datos-patron)
- **A hang when recording VA-drum knobs** (and other extra-lane parameters): two of the original's memory copies on unaligned addresses. → [Guide: MIDI 1 / 2 knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Extra lanes:** edits made with the transport stopped were lost (the block in memory was the playing pattern's, not the edited one's); an interrupted save could leave half a tail (the header is now written last); a failed copy to the DSP left a stale block (it is retried). → [Guide: MIDI 1 / 2 knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Clear + a scene pad did not clear its group chains** (since Beta 5.59): the cleared scene still brought them back. → [Guide: Mixer view and scenes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#mixer)
- **A freed sequenceable slot (Duplicate + knob) turned the engine off and sent a CC 0** when its lane played; the Record + step snapshot wrote into it. → [Guide: MIDI 1 / 2 knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)
- **Step flip:** a jump left pending at Stop fired on the next Play; the stopped pre-listen's note hung if Play started before the pad was let go; with a drum as the target, a pad on a step without a flip sounded with the previous one's flip; with several notes on a step, a note on a later micro step could jump twice and one track's counts restarted the other's; after Play, the first chord sometimes did not jump. → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **Arpeggiator with an external MIDI clock:** the notes armed between two micro steps were timed with the project's tempo, not the clock's (a faster clock brought the swing back; a slower one, early notes). *(Also in RC4.14.)* → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)
- **A latched capture after a restart that keeps the memory** (installing a version, the black box): it recorded in silence. → [Guide: Master FX view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#master-fx) *(Also in RC4.14.)*
- The fixes of Betas 5.61 / 5.62, unreleased: **the arpeggio on time between two micro steps** (x4 over the base sounded like triplets), **a latched / armed capture goes on through a project load** and **Play no longer hangs the device with the arpeggiator** (5.61's bug). → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#pattern-settings)

### RC4.14 / RC4.14S — 2026-11-18 (released within RC4.16)

**RC4.14 / RC4.14S** (markers `R414` / `R414S`) = RC4.13 / RC4.13S + the two fixes marked «also in RC4.14» under Beta 5.63 (the arpeggiator with an external clock → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#pattern-settings); the capture after a restart → [Guide: Master FX view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#master-fx)), and those of RC4.12 / RC4.13, unreleased: the arpeggio on time between two micro steps, the capture that goes on through a project load and RC4.12's hang on Play with the arpeggiator. → [Guide: Pattern Settings view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#pattern-settings)

### Beta 5.57 — 2026-11-13

**Beta 5.57** (marker `B5.57`; = SC57.2) = Beta 5.56 + this fix, untested on the device.

- **Step flip with the transport stopped: with a drum as the target, every pad sounded the same** (since Beta 5.5). The pre-listen always played the drum's chosen sample; now it plays the step's sample flip (and, without a flip, the chosen sample, as before). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)

### Beta 5.54 — 2026-11-12

**Beta 5.54** (marker `B5.54`; = SC56.9) = Beta 5.53 + this fix, untested on the device.

- **The unit hung and restarted after 3 s when entering Synth 1 / 2's morph** (since Beta 5.34; found with Beta 5.53's black box). The morph walks the synth's parameters from a counter that was never reset: at power-up the unit's memory holds whatever it had, and with a value out of range and nothing to change the walk never ended. Now the counter is checked before starting.

### Beta 5.52 — 2026-11-12

**Beta 5.52** (marker `B5.52`; = SC56.7) = Beta 5.51 + this fix, untested on the device.

- **The unit restarted when opening MIDI 1 / 2's Preset view** (since Beta 5.48; issue #22). Two features of the latest betas, the FM algorithm map and the pattern mutate, each left 36 bytes on the stack of the task that draws the panel, and in that view the stack is tight. Now they leave nothing while the rest draws: in emulation the view uses again what it used in Beta 5.41.

### Beta 5.46 — 2026-11-10

**Beta 5.46** (marker `B5.46`; = SC56.1) = Beta 5.44 + these internal improvements (5.45 = the first one alone), untested on the device. Nothing changes in use.

- **More room in the flash for what comes next** (5.8 KB): the DSP programs are stored with a stronger packing, and code that nothing reached any more is gone. At power-up the unit takes about 50 ms longer to load the DSP.
- **The MIDI 1 / 2 own synth's oscillator uses much less DSP** (22-62 % less per voice, depending on the wave): it no longer computes the morph's waves that are silent. The sound is exactly the same; more voices fit before the DSP runs out of time.

### RC4.11 / RC4.11S / Beta 5.41 — 2026-11-09

**RC4.11** / **RC4.11S** (markers `R411` / `R411S`) = RC4.10 / RC4.10S + this fix; **Beta 5.41** (marker `B5.41`; = SC55.6) = Beta 5.40 + the same. Untested on the device.

- **The clock lagged when loading an own patch of the MIDI 1 / 2 synth** (mostly with FM or the morph): the load read the SD card once for each part of the patch (7 reads in a row in the RC, 11 in the beta) and the sequencer waited. Now the patch is read once and each part takes it from memory (1 read in the RC, 2 in the beta). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-preset)

### Beta 5.40 — 2026-11-08

- **Entering the Synth 1 / 2 morph stopped playback and reset the unit** a few seconds later: its writes waited for the DSP service from the LED task; the service makes them now. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)
- **After installing a version, the category colours stayed the previous one's** until the unit was switched off (an install does not clear the RAM); now they change at once. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#synth-preset)

### RC4.10 / RC4.10S / Beta 5.38 — 2026-11-08

**RC4.10** / **RC4.10S** (markers `R410` / `R410S`) = RC4.08 / RC4.08S + this fix; **Beta 5.38** (marker `B5.38`; = SC55.3) = Beta 5.33 + both. Untested on the device.

- **Synth 1 / 2 Preset view: picking a patch sometimes loaded the initial patch** and the pads flickered in the track colour. The voice-mode colours' card reads (since RC2) collided with the patch load. On the RCs the patches go back to the original's colours; on the beta the colours are by category and the card is only read on entering the view, on a new page or pack and after a save, never on a patch tap. → [Guide: Synth 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#synth-preset)
- Beta only: **the own synth's FM lost level on high notes** since the antialiasing (about −4 to −7 dB with strong FM); the step the antialiasing sees is now held to 3 times the oscillator's and the level is back. → [Guide: MIDI 1 / 2 engine knob pages](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-knobs)

### Beta 5.30 — 2026-11-06

**Beta 5.30** (marker `B5.30`; = SC52.7) = Beta 5.29 + the following. Not tested on the device.

- **Less aliasing on the own synth's saw, pulse and supersaw:** the antialiasing moves from the 2-sample PolyBLEP to a 4-sample BLEP (Circuit Remix RD43's). In emulation, below 8 kHz at notes 72 and 96: saw and pulse from −58…−67 dB to −87 dB, supersaw at note 96 from −65 to −95 dB; FM to the right from −52 to −69 dB. A touch duller at the top (≈ −2.5 dB at 10 kHz). Sine and triangle unchanged. A little more DSP per voice on high notes (up to 30 % of the oscillator).

### RC4.08 / RC4.08S / Beta 5.28 — 2026-11-06

**RC4.08** / **RC4.08S** (markers `R408` / `R408S`) = RC4.07 / RC4.07S + this fix; **Beta 5.28** (marker `B5.28`; = SC52.5) = Beta 5.27 + the same. Untested on the device.

- **The own synth's pulse at a width other than 50 %:** the antialiasing (PolyBLEP, since RC4) corrected the rising edge where nothing jumps and left the edge itself uncorrected; now both edges (note 96, aliasing below 8 kHz: from −22 to −73 dB; at 50 % the same). In every engine with the oscillator (one or two oscillators, VA-drum, poly).

### Beta 5.27 — 2026-11-06 (released inside Beta 5.28)

**Beta 5.27** (marker `B5.27`); untested on the device:

- **Noise in FM, sync and bitwise:** OSC 1's antialiasing corrected in the wrong place with FM (it crackled): it now uses the phase's real step (measured in emulation, note 84, noise below 8 kHz: FM from −37 to −63 dB, FM at its maximum from −18 to −57 dB); the sync made subharmonics off the note (−5 dB: nearly all noise; now −36 dB); the bitwise has a soft low-pass.
- **Poly with two oscillators:** with OSC 2's ratio other than 1, OSC 2 went to the top of the pitch range (since Beta 5.25).

### Beta 5.26 — 2026-11-06 (released inside Beta 5.28)

**Beta 5.26** (marker `B5.26`); untested on the device:

- **Wavetable:** pad 27 showed green (the oscillator's colour) instead of sand; pad 8 did nothing, because a sample was added at the end of the table and the starting table was already full.

### Beta 5.25 — 2026-11-05

**Beta 5.25** (marker `B5.25`); untested on the device. Both are also in RC4.07 and go into the next RC:

- **Swapping own patches** (Duplicate + A + B in the MIDI 1 / 2 Preset view): spoiled both patches' non-sequenceable knob pages and voice mode; they now swap whole.
- **Destinations on the pads with the engine row open:** with the engine row (pad 27) or a flip mode on screen, Shift + knob on pages 4 / 8 and the matrix's knobs did not show their destination on pads 9-24 (and a row pad could change the engine meanwhile); the destination now shows on top.

### RC4.07 / RC4.07S / Beta 5.9 — 2026-11-02

**RC4.07** (marker `R407`) / **RC4.07S** (`R407S`), with what RC4.06 held, which was not released; untested on the device:

- **Sidechain LEDs:** knobs K1-K4 showed their value at nearly the same brightness in every preset; they now rise in a curve, so the presets can be told apart.
- **Arpeggio on a muted track:** with the track muted in the Mixer and the transport running, the arpeggio of what you play stayed on the first note; it now goes on, in time.
- **Two chords sharing notes:** on the chord screen, letting a chord go no longer takes away the notes it shares with another; each note sounds once.
- **Count-in with an external clock:** as a slave it runs at the clock's tempo, not the project's (it does not align to its bar).
- **Rollers and the drums' arpeggio, stopped:** they stayed near 120 BPM; now they follow the project's tempo.

### RC4.05 / RC4.05S / Beta 5.6 — 2026-11-02

**RC4.05** (marker `R405`; = RC4.02 + these fixes; RC4.03 and RC4.04 were not released) / **RC4.05S** (`R405S`, without the mod's own writes to the card), untested on the device.

- **LFO shapes:** with sine, sample & hold and slewed sample & hold (teal, white and violet) the own synth's engine went silent. A bug since RC2.
- **Pad 23 of the engine row:** off it looked almost the same as on; now it is a dim blue.
- **Record with mode 2 of the probability view:** what plays was also written into the patterns of the other note tracks, with no view of them on the screen. Now only into the view's track. Not tested on the device.
- **Nudge:** it moved the first and last steps, but the view did not show the moved content until the next Play: the notes seemed not to move. Now it **moves the content of the range** one step back (Shift + pad 26, forward), what leaves at one end comes in at the other, **the first and last steps stay** and the view shows it at once, on notes and drums. Not tested on the device.
- **Saving while it plays is back to the original's, with an option:** the save that waits until you stop (RC4.02 / Beta 5.0) is now a switch, **Advanced Setup, pad 22** (green on, dim off), off by default. Turning it off with a save pending writes it right then. Not tested on the device.

### Beta 5.4 — 2026-11-01

- **Colours in the documentation:** the guide, the feature list and their drawings gave swapped colour names (the LED colour table was read backwards): for instance the Nudge and the fixed length are blue, not orange; the VA-drum is orange, not red. They now give the real colour.

### RC4.02 / RC4.02S / Beta 5.0 — 2026-10-29

**RC4.02** (marker `R402`; = RC4.01 + these fixes) / **RC4.02S** (`R402S`, no writes of its own to the card), not tested on the device.

- **Recording with the drums' chromatic pads:** with Record, a pad of the chromatic view only stored the pitch, at the step that played, and the hits had to be there already: the pitch landed on another step's hit or on a step without one, and the steps without a pitch played the last pad pressed («they stay on the same note or have their notes switched»). Now each press records **a hit with its pitch** on its own step (at the press's micro step, with its velocity; on an empty step, probability 7), as a pad of the Note view does; the steps without a recorded pitch play the knob's pitch. **Shift + Play** (quantize) moves the pitch with its hit. → [Guide: Drum track view (knobs)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#drum-pista)
- **Saving the project while it plays:** saving (Save twice) with the sequencer running wrote to the card while it played and the clock stumbled. Now the save waits until you stop (Save blinks yellow meanwhile) and is written when you stop; if you ask the project for something else first (a load, another slot), it is saved first. Saving also reads the DSP once instead of 65 times when no captured sample is waiting to be saved.
- **Digitise's envelope (Master FX K4) never started:** what was left of the Vinyl in the DSP cleared, every block, the start time the envelope uses (ever since it exists, RC4 too). With that code gone, it works.

### RC4.01 / RC4.01S — not released (included in RC4.02 and Beta 5.0)

**RC4.01** (marker `R401`; = RC4 + these fixes) / **RC4.01S** (`R401S`, no writes of its own to the card), not tested on the device.

- **Letting go of the automation did not go back to the initial values:** a marked step (Velocity view, Shift + step) put each parameter back to its knob's position before the automation; after a snapshot (Record + step) the knobs stay at the snapshot's values, so nothing changed. Now it goes back to the project's values: on Synth 1 / 2, the macros of the patch as the project saved it (or as it was loaded); on MIDI 1 / 2, the own synth saved with the project (without it, its defaults).
- **MIDI 1 / 2's own synth and the CC editor (issue #15):** with the own synth on, its knobs send its own CC / NRPN (never the template's); pad 25 (the CC editor) goes dark and does nothing, and an open editor closes when the engine turns on.
- **The VA-drum's pad 31:** acts only with the VA-drum (in the effects sequencer, a tap turned the engine into the sample mode).
- **Engine row:** the VA-drum with pad 31 on no longer shows as the granular.

### RC4 / RC4S — 2026-10-28

- **Synth 1 / 2 went silent under a poly chord of the own synth:** with 4 or more notes of the MIDI 1 / 2 own synth in poly (oscillator, VA-drum or FM), Synth 1 / 2 sometimes stopped and came back when the chord was let go. The device has its own voice limiter for Synth 1 / 2: when the DSP has little time to spare, it switches their voices off; the own synth's voices took that time. Now, while two or more own voices sound, the device does not switch Synth 1 / 2 voices off; when time really runs out, the own synth's voices go. While the DSP is short, a new Synth 1 / 2 note may reuse a voice of its synth (what the device does under load).

### RC2.11 / RC2.11S / Beta 3.40 — 2026-10-28 (with Beta 3.41)

- **CC editor of the MIDI macros (pad 25):** leaving it with an unsaved change (pad 25 or a view button) killed several knobs of the template (LED off, no CC; in one test only K4 and K5 kept working): the copy put back on a discard lived in memory that other features (own-synth patches, pattern chains, step counters) also use and overwrote; taking the copy also overwrote theirs. It now has its own memory. If it already happened: switch the unit off and on (the saved template comes back), unless you saved afterwards. Also, **saving leaves the editor**, back to the Preset view (before, you stayed in it with no knob selected). → [Guide: CC editor of the MIDI macros (pad 25)](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/guide.html#midi-cc)

### Beta 3.37 — 2026-10-27

- **The own synth's polyphony (poly):** with 4 or more notes the voices' sum clipped (crackles, mostly with loud FM). Now each voice is turned down by how many are sounding (one note as before; four, at half). → [Guide: MIDI 1 / 2 Preset view](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-preset)
- **The own synth's sample picker:** the note a flip adds shows at once in the Note view (before, only after Play) and steps with a note and a flip show peach. → [Guide: Sample mode and sample picker](https://ghillermo.github.io/CIRCUIT-HACKS-RC/beta/guide.html#midi-muestra)

### Beta 3.34 — 2026-10-26

**Beta 3.34** (marker `B3.34`; = SC47.7) = RC2.09 + what Beta 3.22 has + new features not yet tested on the device (gathers betas 3.23-3.33, which were not published):

- **Fixes:** the clock became unstable with FM poly (too many writes to the DSP: now only what changes); manual note input on MIDI 1 / 2 did not work until Record was used; FM clicking with very short notes after installing without switching off; the arpeggiator with the transport stopped always ran at about 120 BPM (RC2.10's fix).

### RC2.10 / RC2.10S — 2026-10-26

**RC2.10** (files and marker `R210`; = RC2.09 + a fix) / **RC2.10S** (`R210S`). Beta 3.29 has the same fix.

- **The arpeggiator with the transport stopped** (the held notes) always ran at about 120 BPM: it read another value instead of the tempo. It now follows the project's tempo.

### Beta 3.22 — 2026-10-25

**Beta 3.22** (marker `B3.22`; = SC46.5) = RC2.09 + what Beta 3.21 has + the following, not yet tested on the device:

- RC2.09's fix.

### RC2.09 / RC2.09S — 2026-10-25

**RC2.09** (files and marker `R209`; = RC2.08 + a fix) / **RC2.09S** (`R209S`). Beta 3.22 has the same fix.

- **The drums' sample start** (Shift + K3 to the left) reached the end of the sample at a quarter of the knob's travel, and beyond that the hit sounded for an instant and went silent (the DSP counts the position in units of 4 samples). Now the knob covers the whole sample (up to 120/128), as the manual says. Projects saved since RC2 that already used the start have it 4 times closer to the beginning.

### Beta 3.20 — 2026-10-24

**Beta 3.20** (marker `B3.20`; = SC46.3) = RC2.08 + what Beta 3.17 has + the following, not yet tested on the device (it gathers Betas 3.18 and 3.19, which were not published):

- **Fix (beta only):** the sample & hold of the synced LFO (the own synth's engine and the mod matrix's LFO 2) never changed value with the transport running.
- RC2.08's fixes.

### RC2.08 / RC2.08S — 2026-10-24

**RC2.08** (files and marker `R208`; = RC2.06 + two fixes; RC2.07 was not published on its own) / **RC2.08S** (`R208S`; no writes of its own to the SD card, as RC2.06S). Beta 3.20 has the same fixes.

- **Fixed length** (Micro Step view, pad 31): picking a length did not redraw the view (the pads kept the selector's lights) and the length did not reach every note (with the step let go before the note, on step 1 or on cleared steps, and in chords only the last note got it). Now the view is redrawn and the length goes to every note as it is entered.
- **External keyboard:** notes coming in over MIDI (USB or DIN) on the channel of MIDI 1 / 2 were recorded but did not play its own synth (the original does not send those notes on, and the engine takes its notes at the output). Now they play it; they are still not sent again to the MIDI out.

### RC2.06 / RC2.06S — 2026-10-21

**RC2.06** (files and marker `R206`; = RC2.05 + a fix) / **RC2.06S** (`R206S`; no writes of its own to the SD card, as RC2.05S). Beta 3.15 has the same fix.

- **Two pads of the same note held together** (on a note track's keyboard the last note of a row is the first of the row above: pads 17 and 32, the same C) **left the note sounding** until touched again: the original sent two note-ons and a single note-off (it comes from the original firmware). Now the second pad strikes it again (note-off and note-on) and it stops when the last one is let go.

### Beta 3.15 — 2026-10-21

**Beta 3.15** (marker `B3.15`; = SC45.8) = RC2.06 + what Beta 3.14 has + the following, not yet tested on the device:

- **Fix** (RC2.06's): two pads of the same note held together no longer leave the note hanging.

### RC2.05 / RC2.05S — 2026-10-21

**RC2.05** (files and marker `R205`; = RC2.04 + a fix) / **RC2.05S** (`R205S`; no writes of its own to the SD card, as RC2.04S). Beta 3.14 has the same fix.

- **Changing the custom scale with the transport running could hang the device:** a note not on the Note view's keyboard (right after changing the scale, or with a short period that does not cover every note) wrote its pad's light out of place, into another track's data. Now those notes light no pad.

### Beta 3.14 — 2026-10-21

**Beta 3.14** (marker `B3.14`; = SC45.7) = RC2.05 + what Beta 3.12 has + the following, not yet tested on the device (it gathers Beta 3.13, which was not published):

- **Fix** (RC2.05's): changing the custom scale with the transport running can no longer hang the device.

### RC2.04 / RC2.04S — 2026-10-21

**RC2.04** (files and marker `R204`; = RC2.02 + fixes) / **RC2.04S** (`R204S`; no writes of its own to the SD card, as RC2.02S). It gathers RC2.03, which was not published on its own. Beta 3.12 has the same fixes.

- **The count-in follows the project's tempo** (it read another value: the four clicks were not at the BPM).
- **Recorded notes of 16 steps or more are no longer cut to 16 steps:** the original recorder cut every note to 16 steps; now the note (or each note of a chord) stays tied and goes on until released, an arpeggiator's chord in a 32-step pattern too.
- **Sample mode's sample picker:** holding a sample and tapping steps = those steps' flip (before, only held step + sample worked).

### Beta 3.12 — 2026-10-20

**Beta 3.12** (marker `B3.12`; = SC45.5) = RC2.04 + new features not yet tested on the device (it gathers betas 3.3-3.11; of those only 3.3 was published, its entry below):

- **Fixes** (those of RC2.04): the count-in follows the project's tempo; recorded notes of 16 steps or more are no longer cut to 16 steps; in the sample mode's sample picker, held sample + step = flip.

### Beta 1.28 — 2026-10-17

**Beta 1.28** (marker `B1.28`; = SC43.8) = Beta 1.27 + the following. The RCs stay RC0.9 / RC0.9S.

- **The own synth of MIDI 1 / 2 over a power cycle:** the OSC 2 page's values, the Shift knobs of the granular (Shift + K1-K5 and K7) and of the oscillator (Shift + K2 / K3), pads 28 (two oscillators) and 29 (chain order) and the knob page went back to their defaults at every power-up. Now they are saved in the unit with the rest of the engine. The first power-up with Beta 1.28 still shows the defaults: what was saved before did not hold them.

### Beta 1.27 — 2026-10-17

**Beta 1.27** (marker `B1.27`; = SC43.7) = Beta 1.26 + the following. The RCs stay RC0.9 / RC0.9S.

- **Arpeggiator on MIDI 1 / 2:** when the arpeggio of the held notes started, the first note was not stopped: on MIDI 1 / 2 it kept sounding under the whole arpeggio (on the MIDI out and in the own synth, whose gate never closed); on Synth 1 / 2, until the arpeggio came back to it. Now it stops when the arpeggio starts.
- **Step-drummer of Synth 1 / 2:** Play and Record no longer take you out of its view; going back to the synth (its button) shows the step-drummer again if it was open (pad 30 closes it).
- **Rollers:** while playing, the rollers of a drum muted in the Mixer did not sound (the original firmware skips the step of a muted track); now they do.
- **Drum pan:** in Beta 1.26 the chromatic steps went to the pan automation lane and the original firmware also applied them as the pan. Now the pan lane is the pan's alone again (recorded and played as on the original). Chromatic steps recorded with Beta 1.26 will play as pan moves: delete them with Clear + that drum's knob on the Mixer's pan page (to the left) or record them again.

### Beta 1.26 — 2026-10-17

**Beta 1.26** (marker `B1.26`; = SC43.6) = Beta 1.25 + the following. The RCs stay RC0.9 / RC0.9S.

- **One oscillator:** with a note held, another note triggered the gate but did not change the pitch (it went to the second oscillator, which is silent). Now **the last note has priority**; releasing it goes back to the previous one, without a new trigger.
- **Granular:** the first grain of every note played at the previous note's pitch (the second oscillator's note arrived after the trigger); now it arrives first and every note starts at its pitch.

### Beta 1.24 — 2026-10-16

**Beta 1.24** (marker `B1.24`; = SC43.4) = Beta 1.23 + the following. The RCs stay RC0.9 / RC0.9S.

- **Drums' Clear + K8** now puts the bitcrush (the zone left of 0) back to 0 too, not only the distortion.

### Beta 1.22 — 2026-10-16

**Beta 1.22** (marker `B1.22`; = SC43.2) = Beta 1.21 + one fix. The RCs stay RC0.9 / RC0.9S.

- **Recording with the arpeggiator:** a chord's second note (and the later ones) reached the recorder but its note-off never did, so the recorder took it as still held and ignored it when it was played again, until Record was pressed again: in a 32-step pattern the chords of the second page were recorded with their first note only, and the arpeggiator did not arpeggiate them. Now letting go of those notes also gives the recorder their note-off.

### Beta 1.21 — 2026-10-16

**Beta 1.21** (marker `B1.21`; = SC43.1) = Beta 1.20 + one fix. The RCs stay RC0.9 / RC0.9S.

- **Drum rollers and drum arpeggio with the transport stopped:** their hits never got a note-off, so the drum's boxes in the Note view (pads 27-30 for drums 1 and 2) stayed white and the drum's MIDI note hung. Now each hit is released 100 ms later.

### Beta 1.20 — 2026-10-16

**Beta 1.20** (marker `B1.20`; = SC43) = Beta 1.19 + the Pattern Settings features on the drums and three recording fixes. The RCs stay RC0.9 / RC0.9S.

- **Hits recorded by the rollers and by the drums' arpeggio are no longer lost** at the next edit of the pattern (the stock wrote its own copy of the steps back).
- **Drum Nudge** is no longer undone by the next edit, and it moves the new per-step values too.

### Beta 1.16 — 2026-10-16

**Beta 1.16** (marker `B1.16`; = SC42.6) replaces Beta 1.3: it carries everything new since then (Beta 1.4-1.15 were not published). The RCs stay RC0.9 / RC0.9S. In the manual, the beta's features are marked **Beta 1.16 only**.

- **The delay stutter** when moving the MIDI 1 / 2 engine's knobs or modes: the mod saved the device settings to the card on every change and re-read the card every few seconds in the Preset views; now the save waits for the transport to stop, and so does the re-read.
- **Drum samples sound like a stock Circuit** in new or untouched projects (the saved filter mode 0 is the stock EQ).
- **Setup opened from the Synth 1 / 2 view**: that synth can be selected again.
- **The patch flip** goes out only on its MIDI track's channel.
- **Random-mutate with the custom scale** counts the degrees from the root.

### Beta 1.2 — 2026-10-14

**Beta 1.2** (marker `B1.2`; = SC41.2) = Beta 1.1 + one fix found in a review. The RCs stay RC0.8 / RC0.8S.

- **A chain rule asked for a track or a pattern out of range no longer reads outside the memory.** With an unexpected sequencer state, the chains and the fractal / deconstructed orders could read an address that does not exist and freeze the device; now that pattern plays as on the original.

### RC0.8 / RC0.8S and Beta 1.1 — 2026-10-14

RC0.8 = RC0.7 + one fix. RC0.8S = RC0.7S + the same one (**S**). **Beta 1.1** (marker `B1.1` on the device; = SC41.1) replaces Beta 1.0.

#### Fixes (RC0.8, RC0.8S and Beta 1.1)

- **The pitch knobs of the step-drummer keep their value** (**S**). Since RC0 every turn wrote only its own delta into the pair of steps: the knob did not move, its LED stayed almost dark and the pitch jumped to the bottom.

#### Fixes (Beta 1.1 only)

- **The Master FX view no longer overwrites the state of other features.** With the view on the screen and much playing, Synth 2 went silent, the pattern chains and the fractal order restarted and the step frequency miscounted.

### RC0.7 / RC0.7S and Beta 1.0 — 2026-10-14

RC0.7 = RC0.6 + two fixes. RC0.7S = RC0.6S + the same ones (**S**). **Beta 1.0** (marker `B1.0` on the device; = SC40.9) replaces BETA5: it carries the fixes and everything new since then. In the manual, what only the beta has is marked **Beta 1.0 only**.

- **The step-drummer, the FX sequencer and the granular stretch follow the pattern of their own track** (**S**). They read the pattern, the step and the ticks of another track; it went unnoticed while every track had the same length. The armed capture with the transport running waits for the next bar again.
- **Selector knob of the FX sequencer three times slower** (**S**): one slot every ~48 steps of the turn.
- Manual: the FX sequencer fires the slots of the Master FX bottom row; **a slot with no effect assigned does nothing**.

### RC0.6 / RC0.6S — 2026-10-14

RC0.6 = RC0.5 + two fixes. RC0.6S = RC0.5S + the same (**S**). The beta is still **BETA5**, unchanged (it has the second fix; the first one, not yet).

#### Fixed

- **The LFO of the Auto-Filter and of the Phaser starts when the effect comes on** (C5, **S**). The sweep only started from the press when the Gater came on at the same instant; otherwise it went on from an older start and every press began at a different point.
- **A steady dim white on Clear** (**S**). Pad 8 of Master FX with no effect latched, and Clear in the packs view, used a colour code that the device pulses.

#### Manual

- The Master FX knob table corrected from the code: Auto-Filter = rate, depth, resonance, centre frequency; Digitise = sample rate and bits (K3 and K4 do nothing); Vinyl = crackle, hiss, tone, wear.

### BETA5 — 2026-10-12

Beta (= SC39.6): BETA4 + more new features not yet tested on the device. No “S” build. It goes with RC0.5 / RC0.5S, which do not change. The manual marks them **BETA5 only** (the earlier betas’ too).

- The dim white of pad 8 of Master FX (nothing to switch off) and of the unassigned slots pulsed slowly: it is steady now.

### BETA1 — 2026-10-12

Beta (= SC39): BETA0 + more new features not yet tested on the device. No “S” build. The manual marks them **BETA1 only** (BETA0’s too).

- **Advanced Setup:** pads 22 / 23 no longer light up (they did nothing there).

### RC0.4 / RC0.4S — 2026-10-11

RC0.4 = RC0.3 + fixes (SC38.2-SC38.6, without their new features). RC0.4S = RC0.3S + the fixes that do not touch the SD card (marked **S**).

- **Armed capture from stop** (C5, **S**). Shift + pad 32 then Play started recording a bar late and stopped at the end of the second bar; now it starts on Play’s first beat and records that bar.
- **Shift + pad 7 = latched loop** (C5, **S**). Since SC34.1 the Shift + 7 loop only played while the pad was held (like the loop mode); now it goes on, in any mode, until pad 7 (or pad 8) is pressed again. The same with Shift + a slot of the sample. The loop mode (K2) still only plays while held.
- **Duplicate between packs to an empty slot** (A8). Copying a sample or a synth patch to an empty pad did nothing; now it copies. A patch past the end of its bank leaves the slots in between empty, as the original’s save does.
- **Packs view:** Clear blinked when it opened; now it shows steady white (A8).

### RC0.3 / RC0.3S — 2026-10-11

RC0.3 = SC38. RC0.3S = RC0.2S + everything of this version that does not touch the SD card (marked **S**).

- **Clear + knob on the drums:** the LED turned right is the original’s **blue**; a dim red-orange showed before (A4, **S**).
- **Deleting a pack:** Clear stays steady white while it asks (it blinked) and the packs get their colours back when it ends or is cancelled (they could stay dark until leaving the view) (A8).
- **Import memory:** when it was full, a copy between packs could be written over a sample that still played (it sounded wrong until the pack was loaded again; the files were right). Now nothing changes when there is no room (A8).
- **Patches in the source view:** with Duplicate held before the synth source view opened, its pads copied or swapped patches; not any more (A8).

### RC0.2 / RC0.2S — 2026-10-10

RC0.2 = SC37.5. RC0.2S = RC0.1S + the Glitch overload.

- **Deleting a pack:** the Clear LED did not light in the packs view (A8).

### RC0.1 / RC0.1S — 2026-10-10

RC0.1 = SC37.4. RC0.1S = RC0S + what this version adds outside the SD card.

- **Duplicate in the drum and synth Preset views:** it did not light or do anything on the device (A8).
- **Swapping samples inside a pack:** it left a click at the end (the file was rewritten from the DSP memory); the files are now moved as they are (A8).
- **Engine change of pad 27 with a held note:** no click (C1, **S**).
- **Pad 28** of MIDI 1 / 2 hidden while there are no oscillators (C1, **S**).
- **Two Glitch slots at once:** the knobs are no longer copied (C6, **S**).
- **Colours:** Vinyl in peach and the Setup reverb / delay returns in their colours (**S**).
