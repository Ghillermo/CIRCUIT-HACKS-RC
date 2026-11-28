# CIRCUIT-HACKS

Help me pay for tools and mantain this project and CIRCUIT REMIX: https://PayPal.me/ghillermo

Contributors:

Aleš Janda: https://alesjanda.cz, https://github.com/kybl 

No_Grand_9136: https://Reddit.com/user/No_Grand_9136

Lima Sounds: https://www.youtube.com/watch?v=YXhqOaYEHcU

Matthew Belmont 

Theodor

Jens



Code Contributions:

Mefisme (https://github.com/mefisme) Creator of the Pattern Mutate feature, LED clock and several fixes. Testing and design. Check out their custom firmware for Rhythm: https://github.com/mefisme/rhythm-plus

If you want your name or website in this list, add it on your message when you send your contribution or send me a DM.

Novation Circuit Mods Discord: https://discord.gg/TgSeE6VMu A server for everything related to Novation Circuit Firmwares.

> 📢 **RC4.23, la Beta 5.56 y la Alpha 7.52.** RC4.08 = RC4 (todo lo de las betas hasta la 3.43: polifonía y modos de voz del sinte propio, FM, Jankó, pantalla de acordes, granular en estéreo…) + arreglos: los pads cromáticos de los drums graban golpe y tono en su paso, la envolvente de Digitise, el paso marcado de la vista Velocity, que vuelve a los valores del proyecto, el Nudge, que mueve el contenido del tramo, tres formas del LFO que callaban el motor propio, el arpegio en una pista silenciada, las notas comunes de dos acordes, la cuenta atrás con un reloj externo, los LEDs de Sidechain y, como opción (Advanced Setup, pad 22), guardar el proyecto mientras suena esperando a que pares; **RC4.08** arregla el antialias del pulso del sinte propio con un ancho distinto del 50 %; **RC4.10** devuelve a los patches de la vista Preset de Synth 1 / 2 los colores del original (las lecturas de la tarjeta de los colores del modo de voz a veces cargaban el patch inicial); **RC4.11** quita el retraso del reloj al cargar un patch propio del sinte de MIDI 1 / 2 (leía la tarjeta una vez por cada parte del patch); **RC4.16** (reúne las RC4.12-4.15) pone el arpegio a tiempo entre dos micropasos (también con un reloj externo), deja que la captura siga al cargar un proyecto, arregla un reinicio de la vista Note de drums, impide que suene la toma a medio grabar del sample capturado y hace que Clear + escena borre también su modo de cadena y sus repeticiones; hace que Shift + Synth / MIDI con la página de esa pista en pantalla vuelva a su vista Note; **RC4.19** hace que un pack borrado apague su pad al momento y que la pregunta de borrado se olvide a los 5 s (antes volvía cada minuto y Clear borraba entonces ese pack); **RC4.20** arregla un cuelgue del firmware oficial: un CC 27 / NRPN 1:27 por el canal 16, el que manda un Circuit Rhythm al cambiar su recorte de −12 dB; **RC4.21** arregla un cuelgue con cadenas de patrones y escenas (una pista fuera de su cadena pasaba a un patrón que no existe); **RC4.22** pone a tiempo el song pointer de Master FX (cada vuelta de la frase perdía un pulso de reloj); **RC4.23** hace que el firmware en marcha ignore una instalación (solo instala el modo bootloader: una instalación enviada al aparato encendido de forma normal podía dañar su memoria interna) y el instalador solo envía en modo bootloader. La **Beta 5.56** (las betas que amplían RC4 se numeran 5.x) añade, casi todo sin probar en el aparato, la vista de automatización de los drums, un carril de automatización más por drum con bloqueos de estado y rampas, la foto de Record + paso en todas las pistas, Shift + Preset = el sonido del proyecto, el random-mutate rediseñado en notas y drums, el sweep entre dos pasos de automatización, el secuenciador de saltos de MIDI 1 / 2, Jankó rediseñado, el destello de cada nota con Shift, filtro → VCA → efecto como orden de fábrica, knobs de tipos más lentos, el acorde inverso, solo y solo flip en el Mixer (pad 16), las dinámicas del random-mutate rehechas (ghost, accent staccato, longitud; en los drums, más suave con roller o más fuerte) el paso entero de un drum adelantado o atrasado, el accent del random-mutate hasta +64, la velocity global para los sintes (vista Setup, K1 → amplitud, K2 → filtro, para los patches que no usan velocity) el bucle del sample capturado que sigue sonando al cambiar de proyecto o de pack, el **FM de 8 operadores** (envolventes del DX7, 56 algoritmos, 24 instrumentos; probado en el aparato), más voces FM, la fila de motores nueva, el **motor wavetable**, la página OSC 2 con ratio y detune, el latch en la vista Note con el paso que se escribe en turquesa, **la wavetable con escucha y tablas propias** (un ciclo de un sample o el cuadro de otra tabla en cada cuadro), **las páginas de los osciladores reordenadas**, LFO y envolvente → FM, ring y mix, **FM recíproco con centro**, **sync clásico**, menos ruido en FM, sync y bitwise, que un knob sin carril tome uno libre al grabar, **guardar el patch con Duplicate en un hueco vacío**, la fila de páginas reordenada (pad 1 = knobs secuenciables, pad 4 = Filtro / VCA), knobs bipolares en dos tonos, **la ganancia de las entradas externas** (Advanced Setup K3, hasta +24 dB), Jankó con Octave en las filas 1 y 3, **antialias de 4 muestras**, **sub-oscilador y ruido** en el modo de un oscilador, **la vista de flip** (pad 26: patch flip o step flip), **una segunda página de instrumentos FM** (pianos, cuerdas, vientos, sonidos largos), **el morph de patches** (de un patch a otro con un knob, LFO y envolvente, en Synth 1 / 2 y en el sinte propio; probado en el aparato), los patches de Synth 1 / 2 en el color de su **categoría de Components** (elegida con K1 al guardar; Bass en azul acero) y las notas de un teclado externo en el paso mantenido, 81 **patches de ejemplo** del sinte propio (los instrumentos FM ponen los knobs de su familia), el **Pattern Mutate** de Mefisme (listas de patrones mutados por pista, ocho cantidades, la escena sigue al acabar la lista), un oscilador más ligero para el DSP, la **pregunta de firmware** (las apps solo ofrecen lo que el aparato entiende) **el mapa del algoritmo FM** (pad 7: quién modula a quién, la relación armónica de cada ratio en colores y enlaces propios), el morph con hasta cuatro patches, un **morph lento** (K5 elige el destino, K6 lo alarga hasta 32 compases) la **caja negra** (si el panel se cuelga mientras suena, el aparato apunta lo último que pasó y se reinicia; la app de la tarjeta lo lee con **Caja negra…**; probada en el aparato; desde la 5.56 apunta también los fallos y los bloqueos que reinician el aparato), **retener knob** (vista Setup, Preset: un knob que estás girando sigue con lo que hacía aunque cambies de vista, hasta que lo dejas quieto un segundo), **Master FX mantenido** (Mixer mantenido en el Mixer = Master FX hasta soltarlo), un morph a la vez con el ataque de la envolvente al momento y los arreglos del reinicio al abrir la vista Preset de MIDI 1 / 2 y del cuelgue al entrar en el morph (probada en el aparato); además, los programas del DSP van comprimidos en el firmware, lo que deja sitio para funciones futuras. RC4.11S es la misma RC sin escrituras propias en la SD. **Manuales en dos juegos, RC y beta:** [ghillermo.github.io/CIRCUIT-HACKS-RC](https://ghillermo.github.io/CIRCUIT-HACKS-RC/). **[Descarga el instalador](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader.zip)** (`rc_uploader.zip`), descomprímelo y abre `rc_uploader.html` en Chrome o Edge ([cómo](#instalar-sin-compilar-toolsrc_uploaderhtml)). Novedades de cada versión: [`docs/CHANGELOG.md`](docs/CHANGELOG.md) · lista de características: [`docs/CARACTERISTICAS.md`](docs/CARACTERISTICAS.md) · pistas MIDI y modos de voz: [https://ghillermo.github.io/CIRCUIT-HACKS-RC/voces.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/voces.html).

Nota legal: el firmware proporcionado por Novation es propietario, no está permitido instalarlo en cualquier dispositivo que no sea Circuit Tracks. Este instalador lo comprueba y no permite instalar en ningún otro dispositivo.

<!-- LANG-NOTICE -->
> **English:** the English version of this README is [further below](#english). Illustrated colour manual: [English](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html) · [Español](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html).

Parches de firmware para el **Novation Circuit Tracks** (firmware de referencia 1.2.1 build 4486).

**Solo para Circuit Tracks.** Para el **Circuit Rhythm** hay un proyecto aparte: [Circuit Remix](https://github.com/Ghillermo/CIRCUIT-REMIX).

**Chuleta de las pistas MIDI** (Beta 3.17), de u/macmax777 en Reddit: [synthmagazine.com/resources/circuithacks](https://synthmagazine.com/resources/circuithacks/).

Proyecto desarrollado usando Claude (Anthropic).

> ⚠️ **Antes de instalar: copia de seguridad de la tarjeta SD.**
> - Haz una copia completa de la SD (proyectos, packs y samples) antes de enviar cualquier versión del mod.
> - No trabajes con proyectos importantes guardados en el aparato mientras lo pruebas.
> - No se han reportado fallos, pero estas versiones están en prueba y podría haber problemas que dañen proyectos o samples guardados.
> - Si prefieres no arriesgar la tarjeta, usa la **versión más segura, [RC4.23S](firmware/r423s/PRUEBA.md)**: es RC4.23 sin ninguna función que cree, modifique o borre ficheros en la SD por su cuenta.
> - **[B5.56](firmware/b5.56/PRUEBA.md)** es una versión beta: RC4.11 + funciones nuevas aún sin probar en el aparato. Úsala solo con una copia de la SD.
> - **[A7.52](firmware/a7.52/PRUEBA.md)** (Alpha 7.37) es una versión experimental: la Beta 5.56 + todo lo de las Betas 5.57-5.65 (carriles de automatización extra del sinte propio, cadenas de grupos de patrones por escena, arreglos de cuelgues) + la caché de instrucciones del procesador encendida (el tempo ya no se arrastra con 6 voces de FM), overdub del sample capturado, sin fuente externa en Synth 1 / 2, menos trabajo del DSP con 4 voces FM o más, Shift + botón de pista = su página y **un secuenciador de pasos en Master FX** (mantén un pad de efecto y toca un paso; Clear + paso = silencio, Duplicate + paso = aleatorio; sustituye al secuenciador de efectos de MIDI 1 / 2) y la lista de algoritmos del FM en el pad 8 mantenido; liberar un knob de la página 4 borra su automatización; **la vista de macros global** (Mixer mantenido + Patterns: un knob mueve el mismo knob, el nivel y los envíos de reverb y delay de las pistas que elijas con los pads 1-32); Clear + pista = el sonido guardado en el proyecto y Shift + Preset = el estado inicial del preset; sin Easy Start (solo USB MIDI); el song pointer a tiempo; **páginas de sección en Synth 1 / 2** (en la vista de la fuente, los pads 1-8 ponen en los knobs OSC 1, OSC 2, VCA, VCF, FX, las fuentes y la matriz de modulación), **Macros 2** (8 knobs más) y parámetros a las ranuras de los macros con Duplicate + knob; Shift + Mixer = Master FX; usada en el aparato, sin probar del todo. Úsala solo con una copia de la SD. **Es posible que contenga errores. Si Save parpadea en violeta, no apagues el aparato:** conéctalo por USB, abre la [app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) (vista Hacks → **Caja negra…**), pulsa **Guardar…** y mándanos el registro (adjúntalo a tu informe). Tu ayuda es necesaria para mejorar.
> - **[A7PROT](firmware/a7prot/PRUEBA.md)** (prototipo) = la Alpha 7.04 + menos trabajo del DSP con 4 voces FM o más, Shift + botón de pista = su página, más sitio en la flash + **otro solo en el Mixer**: el pad 16 hace el solo de siempre y, tocado solo, el **mute flip** (cada pista que mantienes cambia de mute mientras la mantienes: una silenciada suena, una que suena calla; las demás no cambian); **el pad 15 tocado = un grupo de solo** (la primera pista suena sola, las siguientes entran o salen del grupo; otra vez el pad 15 = los mutes de antes), **el pad 15 mantenido + pistas = el solo flip** (solo suenan las que mantienes, hasta soltar el pad 15). Sin probar en el aparato salvo la instalación. Úsala solo con una copia de la SD.
> - **Instala solo en modo bootloader** (mantén **Scales + Preset + Note** al encender). Una instalación enviada al aparato encendido de forma normal puede escribir sobre su memoria interna y dañar su sistema de ficheros (se pierden el pack 0 y los ajustes). Desde RC4.23 el instalador solo envía en modo bootloader y el firmware en marcha ignora una instalación.
> - El bootloader de Novation no se toca: **Scales + Preset + Note** al encender permite volver al firmware oficial.

## Repositorio público (rama RC, release candidate)

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

Este repositorio contiene **solo el trabajo propio del proyecto**:
- **Herramientas:** builders, ensambladores, emuladores, pruebas, el diagnóstico remoto y el cargador web.
- **Documentación:** manuales, notas técnicas y planes de prueba.
- **Manifiestos** de cada versión.

**No incluye:**
- **Código ni binarios de Novation:** ni el firmware oficial ni los `.syx` / `.bin` parcheados, que contienen el firmware de Novation.
- **Contenido de otros repositorios:** los volcados del aparato y el emulador del DSP se descargan de sus fuentes originales con `tools/setup_dev.py`.
- **Samples ni manuales de terceros.**

### Instalar sin compilar: `tools/rc_uploader.html`

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

1. **Descarga el firmware oficial** Circuit Tracks 1.2.1 (build 4486) de Novation: [circuittracks-firmware-4486.syx](https://components.novationmusic.com/api/v2/firmwares/168/file). Es el enlace de descarga de Novation Components; la lista completa está en `https://components.novationmusic.com/api/v2/firmwares`, producto `circuit-tracks`.
2. **[Descarga el instalador](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader.zip)** (`rc_uploader.zip`), descomprímelo y abre `rc_uploader.html` en Chrome o Edge (es el mismo [`tools/rc_uploader.html`](tools/rc_uploader.html) del repositorio).
3. **Elige el `.syx` oficial y la versión**: RC4.23, la versión más segura RC4.23S (o las anteriores), la beta B5.56, la alfa A7.52, el prototipo A7PROT, u «Oficial» para volver atrás. Las versiones anteriores (la RC anterior y su versión S, RC4.05, RC4.02, RC4, las RC2 y las betas hasta la 5.33) están en el **[instalador antiguo](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader_old.zip)** (`rc_uploader_old.zip`), que se usa igual.
   - La página parchea el firmware en el navegador.
   - Comprueba que el resultado es idéntico al publicado (SHA-256).
4. **Conecta el Circuit Tracks y pulsa Enviar.** Confirma con **Play** en el aparato.

La página no contiene código de Novation: solo los bytes del mod y las instrucciones para copiar el resto del firmware oficial que tú aportas. **Haz antes una copia de la tarjeta SD.**

### La app: `tools/hr_app.html`

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

Una sola página para todo lo que se hace desde el ordenador, con la microSD o con el aparato conectado por USB, para un Circuit Tracks (Hacks) y un Circuit Rhythm (Remix). Funciona también con el firmware oficial. **[Ábrela en el navegador](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html)** (Chrome o Edge, sin instalar nada) o **[descarga la app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)** (`hr_app.zip`), descomprímela y abre `hr_app.html` en Chrome o Edge (es el mismo [`tools/hr_app.html`](tools/hr_app.html) del repositorio, hecho con `python tools/make_hr_app.py`). No necesita instalación ni servidor. Las apps sueltas de cada aparato ya no se mantienen: todo está aquí.

Arriba se elige la vista:

- **Hacks · Circuit Tracks:** la tarjeta y el aparato.
  1. **Elige de dónde leer:** **Abrir carpeta…** (la carpeta `Tracks` de la tarjeta o de una copia en el ordenador) o **Aparato…** (el Circuit Tracks por USB: cierra Components y acepta el permiso de MIDI; el transporte se para y el panel queda bloqueado hasta **Desconectar aparato**).
  2. **Trabaja con las dos columnas:** pestañas **Packs**, **Proyectos**, **Sintes Nova**, **Drums** (con escucha), **Parches custom**, **Patrones** y **Presets CC**. **Copiar** y **Mover** pasan lo elegido a la otra columna.
  3. **Patrones** enseña las ocho pistas con su vista previa; las pistas de notas se abren en piano roll con doble clic.
  4. **Exportar…** guarda lo elegido en el ordenador; con el aparato conectado, **Snapshot…** y **Restaurar…** guardan todos los packs, el pack interno y los presets de CC, y devuelven al aparato solo lo que haya cambiado, tras enseñarte un plan.
- **Remix · Circuit Rhythm:** lo mismo para el Circuit Rhythm.
- **Entre los dos:** samples, patrones y parches FM de 8 operadores entre un Circuit Tracks y un Circuit Rhythm, o en carpetas del ordenador y snapshots. Los patrones pasan del Tracks al Rhythm con la nota más grave de cada paso, y del Rhythm al Tracks con una nota por paso; los carriles de automatización y los sample flips no cruzan de un aparato a otro.
- **Editor de patches:** el sinte propio de MIDI 1 / 2 en vivo por MIDI. **Firmware:** los dos instaladores.

**Antes de escribir:** la app guarda lo que sustituye en una carpeta tuya del ordenador, nunca en la tarjeta: el aparato busca los ficheros por su prefijo `NN_` y una copia dentro de un pack puede ocupar el lugar del original. Por USB, cada escritura borra primero el fichero antiguo. **La escritura por USB ya está probada en un aparato real, pero puede haber fallos aún sin descubrir:** haz antes un snapshot o una copia de la tarjeta. Al escribir en el pack cargado, se recarga al desconectar y se pierde lo no guardado.

### Con Python (`tools/patch_official.py`)

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

1. Consigue el firmware oficial **Circuit Tracks 1.2.1 (build 4486)** desde Novation Components, en `.syx`.
2. `python -m pip install -r tools/requirements.txt`
3. `python tools/patch_official.py RUTA/AL/OFICIAL.syx --version R423`. Para la versión más segura, sin escrituras propias en la SD, usa `--version R423S`. La beta: `--version B5.56`; la alfa: `--version A7.52`.
4. Envía `firmware/r423/circuittracks-4486-R423.syx` con `tools/ct_uploader.html` (Chrome / Edge).

La herramienta comprueba que el firmware oficial es el correcto y que el resultado es idéntico, bit a bit, al publicado (SHA-256 de `firmware/<versión>/manifest.json`). Para seguir desarrollando: [`docs/LOCAL.md`](docs/LOCAL.md).

Circuit Tracks, Components y Novation son marcas de Focusrite Audio Engineering Ltd. Este proyecto no está afiliado a ellos.

- [`LEEME.md`](LEEME.md) — base de trabajo, formato de actualización y reglas de seguridad.
- [`docs/NOTAS.md`](docs/NOTAS.md) — mapa técnico, modelo de seguridad del bootloader y estado de cada parche. **Última versión: RC4.23**; **más segura: RC4.23S** (sin escrituras propias en la SD); **beta: B5.56** (funciones nuevas sin probar); **alfa: A7.52** (experimental). Las anteriores quedan como reserva (ver el historial).
- [`docs/RECURSOS.md`](docs/RECURSOS.md) — límites de recursos (flash, RAM, almacenamiento, programa / datos / CPU de los dos núcleos del DSP, memoria externa): lo libre en el original, lo usado y cómo se ha optimizado.
- `firmware/<parche>/` — `manifest.json` y `PRUEBA.md` (plan de prueba en el aparato); el `.syx` se genera con `tools/patch_official.py`.
- `tools/` — `ct_fw.py`, builders, emuladores (Unicorn/Capstone) y `ct_uploader.html` (Web MIDI).
- [`docs/LOCAL.md`](docs/LOCAL.md) — cómo clonar y trabajar en local (dependencias, `dsptool`, volcados, pruebas). [`CLAUDE.md`](CLAUDE.md) — contexto para Claude Code.

## Compilar

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

**Solo el firmware** (Python 3.10+; no hace falta compilar nada):
```bash
python -m pip install -r tools/requirements.txt
python tools/patch_official.py RUTA/AL/FIRMWARE_OFICIAL.syx --version R423
```
- El firmware oficial es el **Circuit Tracks 1.2.1 (build 4486)** de Novation Components, en `.syx` o `.bin`; la herramienta comprueba su SHA-256.
- Construye la versión en `firmware/<versión>/` y comprueba que el `.syx` es idéntico al publicado.
- `--version R423S` = la versión más segura; `--version B5.56` = la beta; `--version A7.52` = la alfa; `--list` enseña todas; `--all` las construye todas.
- Envía el `.syx` con `tools/ct_uploader.html` (Chrome / Edge). **Haz antes una copia de la SD.**

**Desarrollo y pruebas** (emuladores del ARM y del DSP; los volcados y el emulador del DSP se descargan aparte):
```bash
python tools/setup_dev.py          # dependencias desde sus fuentes originales: PyPI, firmware oficial, volcados, dsp56300, dsptool, re/app.asm
python tools/verify_builds.py      # todas las versiones idénticas a sus manifiestos
bash tools/run_tests.sh            # pruebas en emulación
```
Windows sin WSL, flujo de un parche nuevo y detalles: [`docs/LOCAL.md`](docs/LOCAL.md). Dependencias, fuentes y licencias: [`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md). Manuales: [`docs/MANUAL.md`](docs/MANUAL.md) y [manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html).

<!-- FEATURES:BEGIN -->
## Características (RC4)

Las funciones están en el **manual por vistas**, la [guía por vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html) ([`docs/GUIA.md`](docs/GUIA.md)): cada una en el capítulo de la vista donde se usa. El **glosario** (las funciones con los grupos de la antigua lista de características) está en [`docs/CARACTERISTICAS.md`](docs/CARACTERISTICAS.md) (en color: [index.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/index.html)). [Referencia MIDI](docs/MIDI.md) · [guía en palabras sencillas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/sencilla.html). Novedades y arreglos de cada versión: [`docs/CHANGELOG.md`](docs/CHANGELOG.md).
<!-- FEATURES:END -->

## Licencia

[MIT](LICENSE) © 2026 Ghillermo, para el trabajo propio del proyecto (herramientas, parches, documentación y manuales). No cubre el firmware de Novation (no se incluye; se obtiene de Novation con sus condiciones, igual que las imágenes construidas a partir de él) ni las dependencias de terceros, que conservan sus licencias ([`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md)): los parches de `tools/dsptool/` se aplican a dsp56300 (GPL-3.0) y un `dsptool` enlazado con él es GPL-3.0.

---

<a id="english"></a>
# CIRCUIT-HACKS (English)

> 📢 **RC4.23, Beta 5.56 and Alpha 7.52.** RC4.08 = RC4 (everything from the betas up to 3.43: polyphony and voice modes for the own synth, FM, Jankó, the chord screen, stereo granular…) + fixes: the drums' chromatic pads record hit and pitch on their step, Digitise's envelope, the Velocity view's marked step, which goes back to the project's values, the Nudge, which moves the content of the range, three LFO shapes that silenced the own engine, the arpeggio on a muted track, notes shared by two chords, the count-in with an external clock, the Sidechain LEDs and, as an option (Advanced Setup, pad 22), saving the project while it plays by waiting until you stop; **RC4.08** fixes the own synth's pulse antialiasing at widths other than 50 %; **RC4.10** gives the Synth 1 / 2 Preset view's patches the original's colours back (the voice-mode colours' card reads sometimes loaded the initial patch); **RC4.11** removes the clock lag when loading an own patch of the MIDI 1 / 2 synth (it read the card once for each part of the patch); **RC4.16** (it gathers RC4.12-4.15) puts the arpeggio on time between two micro steps (also with an external clock), lets the capture go on through a project load, fixes a reset of the drum Note view, stops the half-recorded take of the captured sample from playing and makes Clear + scene also clear its chain mode and repeats; makes Shift + Synth / MIDI with that track's page on screen go back to its Note view; **RC4.19** makes a deleted pack's pad go dark at once and the delete question be forgotten after 5 s (before, it came back every minute and Clear then deleted that pack); **RC4.20** fixes a crash of the official firmware: a CC 27 / NRPN 1:27 on channel 16, which a Circuit Rhythm sends when its −12 dB trim is toggled; **RC4.21** fixes a hang with pattern chains and scenes (a track outside its chain went on to a pattern that does not exist); **RC4.22** puts Master FX's song pointer on time (every loop of the phrase lost a clock pulse); **RC4.23** makes the running firmware ignore an install (only bootloader mode installs: an install sent to a unit switched on normally could damage its internal memory) and the installer only sends in bootloader mode. **Beta 5.56** (the betas that extend RC4 are numbered 5.x) adds, mostly untested on the device, the drums' automation view, one more automation lane per drum with state locks and ramps, the Record + step snapshot on every track, Shift + Preset = the project's sound, the random-mutate redesigned on notes and drums, a sweep between two automation steps, the jump sequencer of MIDI 1 / 2, Jankó redesigned, the flash of each note with Shift, filter → VCA → effect as the default order, slower type knobs, the inverse chord, solo and solo flip in the Mixer (pad 16), the random-mutate's dynamics redone (ghost, accent staccato, length; on the drums, softer with a roller or louder) a drum's whole step moved earlier or later, the random-mutate's accent up to +64, global velocity for the synths (Setup view, K1 → amplitude, K2 → filter, for patches that don't use velocity) the captured sample's loop that keeps playing across a project or pack change, the **8-operator FM** (DX7 envelopes, 56 algorithms, 24 instruments; tested on the device), more FM voices, the new engine row, the **wavetable engine**, the OSC 2 page with ratio and detune, the Note view's latch with the step being written in teal, **the wavetable with audition and your own tables** (a sample's cycle or another table's frame in each frame), **the oscillator pages re-laid out**, LFO and envelope → FM, ring and mix, **cross FM with a centre**, **classic sync**, less noise in FM, sync and bitwise, a knob without a lane taking a free one while recording, **saving the patch with Duplicate on an empty slot**, the page row re-laid out (pad 1 = sequenceable knobs, pad 4 = Filter / VCA), two-shade bipolar knobs, **the external inputs' gain** (Advanced Setup K3, up to +24 dB), Jankó with Octave on rows 1 and 3, **4-sample antialiasing**, **sub-oscillator and noise** in one-oscillator mode, **the flip view** (pad 26: patch flip or step flip), **a second page of FM instruments** (pianos, strings, winds, long sounds), **patch morph** (from one patch to another with a knob, LFOs and an envelope, on Synth 1 / 2 and the own synth; tested on the device), Synth 1 / 2 patches in the colour of their **Components category** (picked with K1 when saving; Bass in steel blue) and an external keyboard's notes into the held step, 81 own-synth **example patches** (the FM instruments set their family's knobs), Mefisme's **Pattern Mutate** (lists of mutated patterns per track, eight amounts, the scene moves on when the list ends), a lighter oscillator for the DSP, the **firmware query** (the apps offer only what the device understands) **the FM algorithm map** (pad 7: who modulates whom, each ratio's harmonic relation in colours and your own links), the morph with up to four patches, a **slow morph** (K5 picks the destination, K6 stretches it up to 32 bars) the **black box** (if the panel hangs while playing, the device records what happened last and restarts; the SD app reads it with **Black box…**; tested on the device; since 5.56 it also records the faults and lock-ups that restart the device), **knob hold** (Setup view, Preset: a knob you are turning keeps doing what it did even if you change view, until you leave it still for a second), **Master FX held** (Mixer held in the Mixer = Master FX until you let go), one morph at a time with an instant envelope attack, and the fixes for the restart on opening MIDI 1 / 2's Preset view and the hang on entering the morph (tested on the device); the DSP programs are also stored compressed in the firmware, which leaves room for future features. RC4.11S is the same RC without the mod's own writes to the SD card. **Manuals in two sets, RC and beta:** [ghillermo.github.io/CIRCUIT-HACKS-RC](https://ghillermo.github.io/CIRCUIT-HACKS-RC/). **[Download the installer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader.zip)** (`rc_uploader.zip`), unzip it and open `rc_uploader.html` in Chrome or Edge ([how](#install-without-building-toolsrc_uploaderhtml)). What's new in every version: [`docs/CHANGELOG.md`](docs/CHANGELOG.md#changelog) · feature list: [`docs/FEATURES.md`](docs/FEATURES.md) · MIDI tracks and voice modes: [https://ghillermo.github.io/CIRCUIT-HACKS-RC/voices.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/voices.html).

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

Firmware patches for the **Novation Circuit Tracks** (reference firmware 1.2.1 build 4486). The project was developed using Claude (Anthropic).

**For Circuit Tracks only.** A project for the **Circuit Rhythm** is available: [Circuit Remix](https://github.com/Ghillermo/CIRCUIT-REMIX).

**MIDI tracks cheat sheet** (Beta 3.17) by u/macmax777 on Reddit: [synthmagazine.com/resources/circuithacks](https://synthmagazine.com/resources/circuithacks/).

Legal Notice: Code sourced by Novation is propietary. Don't install it on a device other than Circuit Tracks. This installer checos for a Circuit Tracks specifically, and won't allow you to use it on any other device.

> ⚠️ **Before installing: back up your SD card.**
> - Make a full copy of the SD card (projects, packs and samples) before sending any version of the mod.
> - Do not work on important projects stored on the device while you test it.
> - No failures have been reported, but these versions are being tested and there could be problems that damage saved projects or samples.
> - If you would rather not risk the card, use the **safer build, [RC4.23S](firmware/r423s/PRUEBA.md)**: RC4.23 without any feature that creates, changes or deletes files on the SD card on its own.
> - **[B5.56](firmware/b5.56/PRUEBA.md)** is a beta: RC4.11 + new features not yet tested on the device. Use it only with a backup of the SD card.
> - **[A7.52](firmware/a7.52/PRUEBA.md)** (Alpha 7.37) is experimental: Beta 5.56 + everything from Betas 5.57-5.65 (extra automation lanes for the own synth, pattern-group chains per scene, hang fixes) + the processor's instruction cache on (no more tempo drag with 6 FM voices), overdub on the captured sample, no external source on Synth 1 / 2, less DSP work with 4 FM voices or more, Shift + track button = its page and **a step sequencer on Master FX** (hold an effect pad and touch a step; Clear + step = silence, Duplicate + step = random; it replaces the MIDI 1 / 2 FX sequencer) and the FM algorithm list on pad 8 held; freeing a page-4 knob clears its automation; **the global macro view** (Mixer held + Patterns: one knob moves the same knob, the level and the reverb and delay sends of the tracks you pick with pads 1-32); Clear + track = the sound saved in the project and Shift + Preset = the preset's initial state; no Easy Start (USB MIDI only); the song pointer on time; **section pages on Synth 1 / 2** (in the source view, pads 1-8 put OSC 1, OSC 2, VCA, VCF, FX, the mod sources and the mod matrix on the knobs), **Macros 2** (8 more knobs) and parameters onto the macros' slots with Duplicate + knob; Shift + Mixer = Master FX; used on the device, not fully tested. Use it only with a backup of the SD card. **It may contain bugs. If Save blinks violet, do not switch the device off:** connect it by USB, open the [app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) (Hacks view → **Black box…**), press **Save…** and send us the record (add it to your report). Your help is needed to make it better.
> - **[A7PROT](firmware/a7prot/PRUEBA.md)** (prototype) = Alpha 7.04 + less DSP work with 4 FM voices or more, Shift + track button = its page, more room in the flash + **another solo in the Mixer**: pad 16 does the usual solo and, tapped alone, the **mute flip** (every track you hold flips its mute while held: a muted one plays, a playing one goes quiet; the rest stay); **pad 15 tapped = a solo group** (the first track plays alone, the next ones join or leave the group; pad 15 again = the mutes from before), **pad 15 held + tracks = the solo flip** (only the held ones play, until you let go of pad 15). Untested on the device beyond the install. Use it only with a backup of the SD card.
> - **Install only in bootloader mode** (hold **Scales + Preset + Note** while switching on). An install sent to a unit switched on normally can write over its internal memory and damage its file system (pack 0 and the settings are lost). Since RC4.23 the installer only sends in bootloader mode and the running firmware ignores an install.
> - Novation’s bootloader is never touched: **Scales + Preset + Note** at power-on lets you go back to the official firmware.

**Manual:** [short](docs/MANUAL.en.md) · [illustrated](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html). Public repository: <https://github.com/Ghillermo/CIRCUIT-HACKS-RC>.

### What the public repository contains

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

- **Tools:** builders, assemblers, emulators, tests, remote diagnostics and the web uploaders.
- **Documentation:** manuals (Spanish and English), technical notes and test plans (Spanish).
- **Manifests** of every version.

It does **not** include Novation code or binaries (neither the official firmware nor patched `.syx` / `.bin` files, which contain Novation’s firmware), content of other repositories (the device dumps and the DSP emulator are downloaded from their original sources by `tools/setup_dev.py`), samples or third-party manuals.

### Install without building: `tools/rc_uploader.html`

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

1. **Download the official firmware** Circuit Tracks 1.2.1 (build 4486) from Novation: [circuittracks-firmware-4486.syx](https://components.novationmusic.com/api/v2/firmwares/168/file). It is the Novation Components download link; the full list is at `https://components.novationmusic.com/api/v2/firmwares`, product `circuit-tracks`.
2. **[Download the installer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader.zip)** (`rc_uploader.zip`), unzip it and open `rc_uploader.html` in Chrome or Edge (it is the repository's [`tools/rc_uploader.html`](tools/rc_uploader.html)).
3. **Pick the official `.syx` and the version**: RC4.23, the safer RC4.23S (or the earlier ones), the beta B5.56, the alpha A7.52, the A7PROT prototype, or “Official” to go back. The earlier versions (the previous RC and its S build, RC4.05, RC4.02, RC4, the RC2s and the betas up to 5.33) are in the **[old installer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader_old.zip)** (`rc_uploader_old.zip`), used the same way.
   - The page patches the firmware in the browser.
   - It checks that the result is identical to the published one (SHA-256).
4. **Connect the Circuit Tracks and press Send.** Confirm with **Play** on the device.

The page contains no Novation code: only the bytes of the mod and the instructions to copy the rest from the official firmware you provide. **Back up the SD card first.**

### The app: `tools/hr_app.html`

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

One page for everything done from the computer, with the microSD card or with the device connected over USB, for a Circuit Tracks (Hacks) and a Circuit Rhythm (Remix). It also works with the official firmware. **[Open it in the browser](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html)** (Chrome or Edge, nothing to install) or **[download the app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)** (`hr_app.zip`), unzip it and open `hr_app.html` in Chrome or Edge (it is the repository's [`tools/hr_app.html`](tools/hr_app.html), made with `python tools/make_hr_app.py`). It needs no installation and no server. The separate apps of each device are no longer maintained: everything is here.

Pick the view at the top:

- **Hacks · Circuit Tracks:** the card and the device.
  1. **Choose where to read from:** **Open folder…** (the `Tracks` folder of the card or of a copy on the computer) or **Device…** (the Circuit Tracks over USB: close Components and accept the MIDI permission; the transport stops and the panel stays locked until **Disconnect device**).
  2. **Work with the two columns:** the tabs **Packs**, **Projects**, **Nova synths**, **Drums** (with listening), **Custom patches**, **Patterns** and **CC presets**. **Copy** and **Move** send the selection to the other column.
  3. **Patterns** shows the eight tracks with their preview; note tracks open in a piano roll with a double click.
  4. **Export…** saves the selection on the computer; with the device connected, **Snapshot…** and **Restore…** save all the packs, the internal pack and the CC presets, and send back only what has changed, after showing you a plan.
- **Remix · Circuit Rhythm:** the same for the Circuit Rhythm.
- **Between the two:** samples, patterns and 8-operator FM patches between a Circuit Tracks and a Circuit Rhythm, or into folders on the computer and snapshots. Patterns go from Tracks to Rhythm with each step's lowest note, and from Rhythm to Tracks with one note a step; automation lanes and sample flips do not cross from one device to the other.
- **Patch editor:** MIDI 1 / 2's own synth live over MIDI. **Firmware:** the two installers.

**Before writing:** the app keeps what it replaces in a folder of yours on the computer, never on the card: the device finds files by their `NN_` prefix and a copy inside a pack can take the original's place. Over USB, each write deletes the old file first. **Writing over USB has been tested on a real device, but there may be bugs still undiscovered:** take a snapshot or a copy of the card first. Writing to the loaded pack makes it reload on disconnect, and unsaved edits are lost.

### Build

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

**Firmware only** (Python 3.10+; nothing to compile):
```bash
python -m pip install -r tools/requirements.txt
python tools/patch_official.py PATH/TO/OFFICIAL_FIRMWARE.syx --version R423
```
- The official firmware is the **Circuit Tracks 1.2.1 (build 4486)** from Novation Components, as `.syx` or `.bin`; the tool checks its SHA-256.
- It builds the version into `firmware/<version>/` and checks that the `.syx` is identical to the published one.
- `--version R423S` = the safer build; `--version B5.56` = the beta; `--version A7.52` = the alpha; `--list` shows them all; `--all` builds them all.
- Send the `.syx` with `tools/ct_uploader.html` (Chrome / Edge). **Back up the SD card first.**

**Development and tests** (ARM and DSP emulators; the dumps and the DSP emulator are downloaded separately):
```bash
python tools/setup_dev.py          # dependencies from their original sources: PyPI, official firmware, dumps, dsp56300, dsptool, re/app.asm
python tools/verify_builds.py      # every version identical to its manifest
bash tools/run_tests.sh            # emulation tests
```
Windows without WSL, the workflow of a new patch and details: [`docs/LOCAL.en.md`](docs/LOCAL.en.md). Dependencies, sources and licences: [`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md).

### Files

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

- [`LEEME.md`](LEEME.md) — update format and bootloader safety (Spanish and English).
- [`docs/NOTAS.md`](docs/NOTAS.md) — technical map, bootloader safety model and status of every patch (Spanish). **Latest version: RC4.23**; **safer: RC4.23S**; **beta: B5.56** (new features not yet tested); **alpha: A7.52** (experimental).
- [`docs/RECURSOS.md`](docs/RECURSOS.md#resources) — resource limits (flash, RAM, storage, program / data / CPU of both DSP cores, external memory): what the original left free, what is used and how it was optimised.
- `firmware/<version>/` — `manifest.json` and `PRUEBA.md` (test plan on the device, Spanish).
- `tools/` — `ct_fw.py`, builders, emulators (Unicorn / Capstone), `ct_uploader.html` and `rc_uploader.html` (Web MIDI).
- [`CLAUDE.md`](CLAUDE.md) — context for Claude Code (Spanish).

<!-- FEATURES-EN:BEGIN -->
## Features (RC4)

The features are in the **manual by views**, the [guide by views](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html) ([`docs/GUIA.en.md`](docs/GUIA.en.md)): each one in the chapter of the view where it is used. The **glossary** (the features under the groups of the former feature list) is in [`docs/FEATURES.md`](docs/FEATURES.md) (in colour: [en.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/en.html)). [MIDI reference](docs/MIDI.en.md) · [guide in plain words](https://ghillermo.github.io/CIRCUIT-HACKS-RC/plain.html). New features and fixes of every version: [`docs/CHANGELOG.md`](docs/CHANGELOG.md#changelog).
<!-- FEATURES-EN:END -->

### License

[MIT](LICENSE) © 2026 Ghillermo, for the project's own work (tools, patches, documentation and manuals). It does not cover Novation's firmware (not included; you get it from Novation under its terms, as are the images built from it) nor third-party dependencies, which keep their licences ([`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md)): the patches in `tools/dsptool/` apply to dsp56300 (GPL-3.0) and a `dsptool` linked against it is GPL-3.0.

Circuit Tracks, Components and Novation are trademarks of Focusrite Audio Engineering Ltd. This project is not affiliated with them.
