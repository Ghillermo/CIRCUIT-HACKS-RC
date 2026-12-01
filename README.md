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

> 📢 **RC6.01** arregla el sinte propio de MIDI 1 / 2 cuando sonaba en una sola altura aguda (un valor de afinación fuera de rango guardado en los proyectos: carga cada proyecto afectado y guárdalo). **RC6:** todo lo de las Betas 5.x y las Alphas 7.x pasa a la versión candidata: carriles de automatización extra del sinte propio, cadenas de grupos de patrones por escena, un secuenciador de pasos en Master FX, la vista de macros global, páginas de sección y Macros 2 en Synth 1 / 2, el morph de patches, el FM de 8 operadores, deshacer (Clear + Duplicate), recargar de la tarjeta (Clear + Patterns / Mixer / FX / Projects), cuantizar a la fusa, un VA-drum más percusivo, USB → MIDI Out / Thru y **colores de los samples de drums** desde su nombre; arreglos: una nota fijada en poly ya no la suelta la misma nota de la secuencia, y más. **Save mantenido 2 s** guarda en la caja negra el estado de las voces del sinte propio (para el tono agudo que se queda sonando). Lista completa: [CHANGELOG](docs/CHANGELOG.md). **Beta 7.60** (nueva): **128 samples por pack** (antes 64) con el mismo límite de 18 MB; los carriles de Macros 2 pasan a un valor por paso.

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
> - Si prefieres no arriesgar la tarjeta, usa la **versión más segura, [RC6.01S](firmware/r601s/PRUEBA.md)**: es RC6.01 sin ninguna función que cree, modifique o borre ficheros en la SD por su cuenta.
> - **[B7.60](firmware/b7.60/PRUEBA.md)** es una versión beta: RC6.01 + funciones nuevas aún sin probar en el aparato. Úsala solo con una copia de la SD.
> - **RC6.01 reúne todo lo de las Betas 5.x y las Alphas 7.x** (la guía lo marca «desde RC6»): sin probar del todo en el aparato. **Si Save parpadea en violeta, no apagues el aparato:** conéctalo por USB, abre la [app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) (vista Hacks → **Caja negra…**), pulsa **Guardar…** y mándanos el registro. **Si un tono agudo se queda sonando en todas las voces de MIDI 1 / 2**, mantén **Save 2 s** antes de nada (guarda el estado de las voces en la caja negra) y manda ese registro. Tu ayuda es necesaria para mejorar.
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
3. **Elige el `.syx` oficial y la versión**: RC6.01, la versión más segura RC6.01S, la beta B7.60 (o las anteriores), u «Oficial» para volver atrás. Las versiones anteriores (la RC anterior y su versión S, las betas 5.56 y la alfa 7.52, RC4.05, RC4.02, RC4, las RC2 y las betas hasta la 5.33) están en el **[instalador antiguo](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader_old.zip)** (`rc_uploader_old.zip`), que se usa igual.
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
3. `python tools/patch_official.py RUTA/AL/OFICIAL.syx --version R601`. Para la versión más segura, sin escrituras propias en la SD, usa `--version R601S`. La beta: `--version B7.60`.
4. Envía `firmware/r601/circuittracks-4486-R601.syx` con `tools/ct_uploader.html` (Chrome / Edge).

La herramienta comprueba que el firmware oficial es el correcto y que el resultado es idéntico, bit a bit, al publicado (SHA-256 de `firmware/<versión>/manifest.json`). Para seguir desarrollando: [`docs/LOCAL.md`](docs/LOCAL.md).

Circuit Tracks, Components y Novation son marcas de Focusrite Audio Engineering Ltd. Este proyecto no está afiliado a ellos.

- [`LEEME.md`](LEEME.md) — base de trabajo, formato de actualización y reglas de seguridad.
- [`docs/NOTAS.md`](docs/NOTAS.md) — mapa técnico, modelo de seguridad del bootloader y estado de cada parche. **Última versión: RC6.01**; **más segura: RC6.01S** (sin escrituras propias en la SD); **beta: B7.60** (funciones nuevas sin probar). Las anteriores quedan como reserva (ver el historial).
- [`docs/RECURSOS.md`](docs/RECURSOS.md) — límites de recursos (flash, RAM, almacenamiento, programa / datos / CPU de los dos núcleos del DSP, memoria externa): lo libre en el original, lo usado y cómo se ha optimizado.
- `firmware/<parche>/` — `manifest.json` y `PRUEBA.md` (plan de prueba en el aparato); el `.syx` se genera con `tools/patch_official.py`.
- `tools/` — `ct_fw.py`, builders, emuladores (Unicorn/Capstone) y `ct_uploader.html` (Web MIDI).
- [`docs/LOCAL.md`](docs/LOCAL.md) — cómo clonar y trabajar en local (dependencias, `dsptool`, volcados, pruebas). [`CLAUDE.md`](CLAUDE.md) — contexto para Claude Code.

## Compilar

📖 [Manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html)

**Solo el firmware** (Python 3.10+; no hace falta compilar nada):
```bash
python -m pip install -r tools/requirements.txt
python tools/patch_official.py RUTA/AL/FIRMWARE_OFICIAL.syx --version R601
```
- El firmware oficial es el **Circuit Tracks 1.2.1 (build 4486)** de Novation Components, en `.syx` o `.bin`; la herramienta comprueba su SHA-256.
- Construye la versión en `firmware/<versión>/` y comprueba que el `.syx` es idéntico al publicado.
- `--version R601S` = la versión más segura; `--version B7.60` = la beta; `--list` enseña todas; `--all` las construye todas.
- Envía el `.syx` con `tools/ct_uploader.html` (Chrome / Edge). **Haz antes una copia de la SD.**

**Desarrollo y pruebas** (emuladores del ARM y del DSP; los volcados y el emulador del DSP se descargan aparte):
```bash
python tools/setup_dev.py          # dependencias desde sus fuentes originales: PyPI, firmware oficial, volcados, dsp56300, dsptool, re/app.asm
python tools/verify_builds.py      # todas las versiones idénticas a sus manifiestos
bash tools/run_tests.sh            # pruebas en emulación
```
Windows sin WSL, flujo de un parche nuevo y detalles: [`docs/LOCAL.md`](docs/LOCAL.md). Dependencias, fuentes y licencias: [`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md). Manuales: [`docs/MANUAL.md`](docs/MANUAL.md) y [manual ilustrado en color](https://ghillermo.github.io/CIRCUIT-HACKS-RC/index.html).

<!-- FEATURES:BEGIN -->
## Características (RC6)

Las funciones están en el **manual por vistas**, la [guía por vistas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guia.html) ([`docs/GUIA.md`](docs/GUIA.md)): cada una en el capítulo de la vista donde se usa. El **glosario** (las funciones con los grupos de la antigua lista de características) está en [`docs/CARACTERISTICAS.md`](docs/CARACTERISTICAS.md) (en color: [index.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/index.html)). [Referencia MIDI](docs/MIDI.md) · [guía en palabras sencillas](https://ghillermo.github.io/CIRCUIT-HACKS-RC/sencilla.html). Novedades y arreglos de cada versión: [`docs/CHANGELOG.md`](docs/CHANGELOG.md).
<!-- FEATURES:END -->

## Licencia

[MIT](LICENSE) © 2026 Ghillermo, para el trabajo propio del proyecto (herramientas, parches, documentación y manuales). No cubre el firmware de Novation (no se incluye; se obtiene de Novation con sus condiciones, igual que las imágenes construidas a partir de él) ni las dependencias de terceros, que conservan sus licencias ([`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md)): los parches de `tools/dsptool/` se aplican a dsp56300 (GPL-3.0) y un `dsptool` enlazado con él es GPL-3.0.

---

<a id="english"></a>
# CIRCUIT-HACKS (English)

> 📢 **RC6.01** fixes MIDI 1 / 2's own synth when it played one fixed high pitch (an out-of-range tuning value saved in projects: load each affected project and save it). **RC6:** everything from the Beta 5.x and Alpha 7.x builds goes into the release candidate: extra automation lanes for the own synth, pattern-group chains per scene, a step sequencer on Master FX, the global macro view, section pages and Macros 2 on Synth 1 / 2, patch morph, the 8-operator FM, undo (Clear + Duplicate), reload from the card (Clear + Patterns / Mixer / FX / Projects), quantize to the 32nd, a more percussive VA-drum, USB → MIDI Out / Thru and **drum sample colours** from their names; fixes: a latched note in poly is no longer let go by the sequence's same note, and more. **Save held for 2 s** stores the own synth's voice state in the black box (for the high pitch that gets stuck). Full list: [CHANGELOG](docs/CHANGELOG.md). **Beta 7.60** (new): **128 samples per pack** (before 64) within the same 18 MB; Macros 2 lanes become one value a step.

📖 [Illustrated colour manual](https://ghillermo.github.io/CIRCUIT-HACKS-RC/en.html)

Firmware patches for the **Novation Circuit Tracks** (reference firmware 1.2.1 build 4486). The project was developed using Claude (Anthropic).

**For Circuit Tracks only.** A project for the **Circuit Rhythm** is available: [Circuit Remix](https://github.com/Ghillermo/CIRCUIT-REMIX).

**MIDI tracks cheat sheet** (Beta 3.17) by u/macmax777 on Reddit: [synthmagazine.com/resources/circuithacks](https://synthmagazine.com/resources/circuithacks/).

Legal Notice: Code sourced by Novation is propietary. Don't install it on a device other than Circuit Tracks. This installer checos for a Circuit Tracks specifically, and won't allow you to use it on any other device.

> ⚠️ **Before installing: back up your SD card.**
> - Make a full copy of the SD card (projects, packs and samples) before sending any version of the mod.
> - Do not work on important projects stored on the device while you test it.
> - No failures have been reported, but these versions are being tested and there could be problems that damage saved projects or samples.
> - If you would rather not risk the card, use the **safer build, [RC6.01S](firmware/r601s/PRUEBA.md)**: RC6.01 without any feature that creates, changes or deletes files on the SD card on its own.
> - **[B7.60](firmware/b7.60/PRUEBA.md)** is a beta: RC6.01 + new features not yet tested on the device. Use it only with a backup of the SD card.
> - **RC6.01 holds everything from the Beta 5.x and Alpha 7.x builds** (marked «from RC6» in the guide): not fully tested on the device. **If Save blinks violet, do not switch the device off:** connect it by USB, open the [app](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) (Hacks view → **Black box…**), press **Save…** and send us the record. **If a high pitch gets stuck on every voice of MIDI 1 / 2**, hold **Save for 2 s** first (it stores the voices' state in the black box) and send that record. Your help is needed to make it better.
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
3. **Pick the official `.syx` and the version**: RC6.01, the safer RC6.01S, the beta B7.60 (or the earlier ones), or “Official” to go back. The earlier versions (the previous RC and its S build, Beta 5.56 and Alpha 7.52, RC4.05, RC4.02, RC4, the RC2s and the betas up to 5.33) are in the **[old installer](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc_uploader_old.zip)** (`rc_uploader_old.zip`), used the same way.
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
python tools/patch_official.py PATH/TO/OFFICIAL_FIRMWARE.syx --version R601
```
- The official firmware is the **Circuit Tracks 1.2.1 (build 4486)** from Novation Components, as `.syx` or `.bin`; the tool checks its SHA-256.
- It builds the version into `firmware/<version>/` and checks that the `.syx` is identical to the published one.
- `--version R601S` = the safer build; `--version B7.60` = the beta; `--list` shows them all; `--all` builds them all.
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
- [`docs/NOTAS.md`](docs/NOTAS.md) — technical map, bootloader safety model and status of every patch (Spanish). **Latest version: RC6.01**; **safer: RC6.01S**; **beta: B7.60** (new features not yet tested).
- [`docs/RECURSOS.md`](docs/RECURSOS.md#resources) — resource limits (flash, RAM, storage, program / data / CPU of both DSP cores, external memory): what the original left free, what is used and how it was optimised.
- `firmware/<version>/` — `manifest.json` and `PRUEBA.md` (test plan on the device, Spanish).
- `tools/` — `ct_fw.py`, builders, emulators (Unicorn / Capstone), `ct_uploader.html` and `rc_uploader.html` (Web MIDI).
- [`CLAUDE.md`](CLAUDE.md) — context for Claude Code (Spanish).

<!-- FEATURES-EN:BEGIN -->
## Features (RC6)

The features are in the **manual by views**, the [guide by views](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html) ([`docs/GUIA.en.md`](docs/GUIA.en.md)): each one in the chapter of the view where it is used. The **glossary** (the features under the groups of the former feature list) is in [`docs/FEATURES.md`](docs/FEATURES.md) (in colour: [en.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/en.html)). [MIDI reference](docs/MIDI.en.md) · [guide in plain words](https://ghillermo.github.io/CIRCUIT-HACKS-RC/plain.html). New features and fixes of every version: [`docs/CHANGELOG.md`](docs/CHANGELOG.md#changelog).
<!-- FEATURES-EN:END -->

### License

[MIT](LICENSE) © 2026 Ghillermo, for the project's own work (tools, patches, documentation and manuals). It does not cover Novation's firmware (not included; you get it from Novation under its terms, as are the images built from it) nor third-party dependencies, which keep their licences ([`docs/DEPENDENCIAS.md`](docs/DEPENDENCIAS.md)): the patches in `tools/dsptool/` apply to dsp56300 (GPL-3.0) and a `dsptool` linked against it is GPL-3.0.

Circuit Tracks, Components and Novation are trademarks of Focusrite Audio Engineering Ltd. This project is not affiliated with them.
