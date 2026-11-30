# El banco de patches Hacks (sinte propio de MIDI 1 / 2)

64 patches hechos por `tools/make_bank.py`, ordenados como las 4 páginas de huecos de parches custom de un pack (vista Preset de MIDI 1 / 2, pads 9-24, Octave para las páginas): una categoría por fila de 8. Instálalos con la app de la tarjeta ([app.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html), pestaña **Parches** → **Sonidos de partida…** → *Banco Hacks*): en uno, varios o todos los packs de una tarjeta, sustituyendo los huecos ocupados, saltándolos o solo en los huecos libres. Cada patch pone su motor, sus valores, los 8 knobs de la **página 4** (secuenciables) y de **Shift + pad 4**, su modo de voz y una **matriz de modulación** (pad 6) con velocity, deriva por nota, LFO 2, envolvente 2, la posición del patrón o el azar por pasos donde el sonido lo pide. Pensados para la Beta 5.27 / Alpha 7 y posteriores (el ratio del OSC 2 y la FM bipolar); en las RC los patches de dos osciladores leen OSC 2 / FM de otra manera.

Un patch con velocity en la matriz ignora la velocity global de Setup K1 / K2.

Los patches VA-drum (fila 1 de la página 4, el Laser Zap) están afinados para la Alpha 7.55 y posteriores, cuya envolvente de tono del VA-drum llega el doble de lejos: en las anteriores su barrido de tono es la mitad. Los charles y el cencerro usan allí la fuente metálica (el extremo cuadrado de WAVE); antes, una cuadrada.

## Página 1 · fila 1: Bajos

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 01 | [Round Mono](01_Round_Mono.ctm) | 2 osc | velocity → Env > nivel, azar → Fino, envolvente 2 → Env > filtro | Filtro, Resonancia, Env > filtro, Decay, Tono, Efecto, Release, Env > nivel | Una sierra y una cuadrada una octava abajo por un paso bajo de 24 dB que sigue al teclado: redondo, cálido y parejo; la velocity da el nivel y una segunda envolvente corta añade un golpe de filtro. |
| 02 | [Squelch Acid](02_Squelch_Acid.ctm) | oscilador | velocity → Filtro, posición del patrón → Resonancia, azar por pasos → Filtro | Filtro, Resonancia, Env > filtro, Decay, Tono, Efecto, Env > nivel, LFO > filtro | Una sierra, mucha resonancia, decay corto y glide en las ligadas; la velocity acentúa el filtro, un valor al azar cada dos pasos mueve la línea y la posición del patrón sube la resonancia. |
| 03 | [Velvet Sub](03_Velvet_Sub.ctm) | oscilador | velocity → Env > nivel | Filtro, Resonancia, Env > filtro, Decay, Tono, Efecto, Release, Env > nivel | Un triángulo con el sub-oscilador una octava abajo y saturación suave: un sub limpio en el grave que se oye también en altavoces pequeños. |
| 04 | [Growl Reese](04_Growl_Reese.ctm) | 2 osc | velocity → Filtro, LFO 2 → Detune OSC 2 | Filtro, Resonancia, Detune OSC 2, LFO > filtro, Velocidad LFO, Efecto, Env > filtro, Decay | Dos sierras que derivan entre sí, con un segundo LFO lento en el detune y un LFO aleatorio deslizado en el filtro, saturado: el Reese del drum & bass que se mueve. |
| 05 | [Pick Bass](05_Pick_Bass.ctm) | oscilador | velocity → Filtro, azar → Fino | Filtro, Resonancia, Env > filtro, Decay, Tono, Efecto, Release, Env > nivel | Un pulso estrecho con el sub, un pellizco rápido de filtro y nivel y brillo por velocity: el tacto de un bajo tocado para líneas secuenciadas. |
| 06 | [Sync Funk Bass](06_Sync_Funk_Bass.ctm) | 2 osc | velocity → Filtro, envolvente 2 → Sync / bitwise | Sync / bitwise, Filtro, Env > filtro, LFO > tono, Tono, Efecto, Release, Resonancia | El OSC 2 sincronizado con el OSC 1 y la sincronía barrida por una segunda envolvente corta en cada nota: el bajo sync vocal y funky (la velocity lo abre). |
| 07 | [FM Thump](07_FM_Thump.ctm) | 2 osc | velocity → FM, azar → Fino | FM, Filtro, Decay, Env > filtro, Tono, Efecto, Resonancia, Release | Un seno modulado en fase por otro, con el índice que cae con la envolvente y sube con la velocity: un bajo digital apretado y con pegada que cabe bajo el bombo. |
| 08 | [Wob Machine](08_Wob_Machine.ctm) | 2 osc | LFO 2 → Efecto, azar por pasos → Velocidad LFO | Velocidad LFO, LFO > filtro, Filtro, Resonancia, Efecto, Tono, Env > filtro, LFO > nivel | El LFO sincronizado barre un paso bajo resonante; el LFO 2 bombea la saturación en negras y un valor al azar cada 8 pasos cambia la velocidad del wobble. |

## Página 1 · fila 2: Solos

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 09 | [Glide Solo](09_Glide_Solo.ctm) | 2 osc | velocity → Filtro, azar → Fino, envolvente 2 → LFO > tono | Filtro, Resonancia, Env > filtro, LFO > tono, Tono, Efecto, Release, Velocidad LFO | Dos sierras apenas separadas por un paso bajo cálido con glide; el vibrato entra solo en las notas largas (segunda envolvente con ataque lento) y la velocity da brillo: el solo monofónico clásico. |
| 10 | [Sync Scream](10_Sync_Scream.ctm) | 2 osc | velocity → Sync / bitwise, LFO 2 → LFO > tono, envolvente 2 → Sync / bitwise | Sync / bitwise, Filtro, Env > filtro, LFO > tono, Tono, Efecto, Release, Resonancia | Un OSC 2 sincronizado que barre la segunda envolvente en cada nota, con un vibrato ligero del LFO 2: el solo rasgado que atraviesa cualquier mezcla. |
| 11 | [Hollow Square](11_Hollow_Square.ctm) | oscilador | velocity → Forma, azar → Fino, LFO 2 → LFO > tono | Forma, Filtro, LFO > forma, Velocidad LFO, Resonancia, Efecto, Release, LFO > tono | Una cuadrada con un ancho que respira despacio, chorus y algo de sub: el solo hueco y amaderado; las notas fuertes estrechan el pulso. |
| 12 | [Uplift Saw](12_Uplift_Saw.ctm) | oscilador | velocity → Filtro, posición del patrón → Filtro | Filtro, Resonancia, Env > filtro, LFO > tono, Tono, Efecto, Release, Velocidad LFO | La supersaw de siete sierras con chorus y una cola larga: el solo de trance; el filtro se abre a lo largo del patrón para las subidas. |
| 13 | [Chip Arp Lead](13_Chip_Arp_Lead.ctm) | oscilador | envolvente 2 → Env > tono, azar por pasos → Forma | Forma, Filtro, LFO > tono, Velocidad LFO, Tono, Release, Efecto, Decay | Un pulso del 25 % sin filtro, un ancho al azar en cada paso y un pequeño golpe de tono en cada nota: el solo de consola (va bien con el arpegiador). |
| 14 | [Hoover Rave](14_Hoover_Rave.ctm) | 2 osc | envolvente 2 → Env > tono | Tono, Filtro, Env > tono, Efecto, Detune OSC 2, Release, Resonancia, Velocidad LFO | Supersaws desafinadas en unísono que siempre deslizan, una caída de tono en cada nota y un chorus ancho: el hoover del rave. |
| 15 | [Flute Whistle](15_Flute_Whistle.ctm) | oscilador | azar → Fino, envolvente 2 → LFO > tono | Filtro, Resonancia, Env > filtro, LFO > tono, Tono, Efecto, Release, Velocidad LFO | Un seno con un soplo de ruido al empezar, vibrato retardado y glide: un solo suave de flauta / silbido. |
| 16 | [Fold Solo](16_Fold_Solo.ctm) | oscilador | velocity → Forma, LFO 2 → Forma | Forma, Env > forma, Filtro, LFO > forma, Velocidad LFO, Efecto, Release, Tono | Un seno plegado: el pliegue se cierra con la envolvente, se abre con la velocity y se pasea con un LFO aleatorio deslizado: el solo de la costa oeste. |

## Página 2 · fila 1: Pads

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 17 | [Warm Analog Pad](17_Warm_Analog_Pad.ctm) | 2 osc | azar → Fino, LFO 2 → Filtro | Filtro, Ataque, Release, LFO > filtro, Velocidad LFO, Efecto, Forma, Resonancia | Dos sierras desafinadas, paso bajo oscuro que respira con dos LFO lentos, entrada lenta y release largo: el pad cálido de polifónico. |
| 18 | [Velvet Strings](18_Velvet_Strings.ctm) | oscilador | azar → Fino, envolvente 2 → Filtro | Filtro, Ataque, Release, Efecto, LFO > tono, Velocidad LFO, Forma, Resonancia | Una supersaw a media anchura con ataque lento por un chorus profundo y el filtro que florece despacio en cada acorde: el conjunto de cuerdas. |
| 19 | [Pulse Dream](19_Pulse_Dream.ctm) | oscilador | azar → Fino, LFO 2 → LFO > forma | Filtro, Forma, LFO > forma, Velocidad LFO, Ataque, Release, Efecto, Resonancia | Una cuadrada cuyo ancho mueven dos LFO a distinta velocidad, con chorus: el pad de pulso modulado que nunca se repite. |
| 20 | [Glass Choir](20_Glass_Choir.ctm) | 2 osc | nota → Filtro, LFO 2 → Ring | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un triángulo y un seno a la octava por un paso banda resonante, con un ring que se mece despacio: un pad aireado, vocal y cristalino. |
| 21 | [Sweep Horizon](21_Sweep_Horizon.ctm) | 2 osc | azar → Fino, posición del patrón → Filtro | Filtro, Env > filtro, Ataque, Decay, Resonancia, Release, Efecto, LFO > filtro | Una envolvente lenta abre y cierra un paso bajo resonante en cada acorde y el patrón entero lo sube más: el pad de barrido de filtro. |
| 22 | [Dark Drone](22_Dark_Drone.ctm) | 2 osc | azar → Detune OSC 2, LFO 2 → Resonancia | Filtro, Resonancia, LFO > filtro, Velocidad LFO, Efecto, Detune OSC 2, Ring, Release | Sierras a una octava, algo de ring y un efecto comb, con filtro y resonancia que derivan con LFO aleatorios deslizados: un drone oscuro que evoluciona. |
| 23 | [Wide Supersaw](23_Wide_Supersaw.ctm) | oscilador | velocity → Filtro, posición del patrón → Filtro | Filtro, Ataque, Release, LFO > filtro, Velocidad LFO, Efecto, Forma, Resonancia | La supersaw más ancha con ataque lento, release largo y chorus: el pad eufórico; el filtro se abre a lo largo del patrón. |
| 24 | [Shimmer Bed](24_Shimmer_Bed.ctm) | 2 osc | azar → Fino, LFO 2 → FM | Filtro, Ataque, Release, LFO > filtro, Velocidad LFO, Efecto, Forma, Resonancia | Un seno con una FM suave de un triángulo dos octavas arriba, con paso alto y chorus, la FM respirando despacio: un fondo brillante para temas ambient. |

## Página 2 · fila 2: Teclas y órganos

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 25 | [Soft E-Piano](25_Soft_E-Piano.ctm) | 2 osc | velocity → FM, azar → Fino | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Dos senos en FM, con la campana del ataque que se apaga con la envolvente, las notas fuertes más brillantes y altas, trémolo suave y chorus: el piano eléctrico. |
| 26 | [Tine Keys](26_Tine_Keys.ctm) | 2 osc | velocity → FM | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Un seno golpeado por un modulador agudo de ratio 14 que cae rápido: la lengüeta metálica de un piano eléctrico, más dura con la velocity. |
| 27 | [Drawbar Club](27_Drawbar_Club.ctm) | 2 osc | LFO 2 → LFO > nivel | Mezcla 1 / 2, LFO > tono, Velocidad LFO, Filtro, Efecto, Ratio OSC 2, LFO > nivel, Release | Senos de fundamental y octava, vibrato rápido y algo de trémolo con saturación: el órgano de club (Mezcla = los registros, Ratio OSC 2 = el pie). |
| 28 | [Perc Organ](28_Perc_Organ.ctm) | 2 osc | velocity → Mezcla 1 / 2 | Mezcla 1 / 2, LFO > tono, Velocidad LFO, Filtro, Efecto, Ratio OSC 2, LFO > nivel, Release | Un seno y su duodécima, que cae tras cada nota: el clic de percusión del órgano; la velocity trae más. |
| 29 | [Funky Clav](29_Funky_Clav.ctm) | oscilador | velocity → Filtro | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Un pulso muy estrecho por un paso alto resonante con decay corto, nivel y mordida por velocity: el clavinet funky. |
| 30 | [Toy Piano](30_Toy_Piano.ctm) | 2 osc | velocity → Env > nivel, azar → Fino | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un triángulo con un seno en anillo dos octavas arriba y decay corto: el pequeño piano de juguete algo desafinado. |
| 31 | [Mellow Keys](31_Mellow_Keys.ctm) | oscilador | velocity → Env > filtro, azar → Fino | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Un triángulo redondeado con un pellizco suave de filtro, trémolo y chorus, brillo y nivel por velocity: teclas suaves al estilo Rhodes. |
| 32 | [Harpsichord](32_Harpsichord.ctm) | 2 osc | velocity → Env > nivel | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Un pulso estrecho y una sierra a la octava por un paso alto con decay pellizcado: el clave brillante. |

## Página 3 · fila 1: Plucks y secuencias

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 33 | [House Pluck](33_House_Pluck.ctm) | oscilador | velocity → Filtro, azar por pasos → Decay | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Una supersaw algo abierta cuyo filtro se cierra de golpe, con un decay al azar en cada paso: el pluck de house / pop que se mueve solo. |
| 34 | [Arp Blip](34_Arp_Blip.ctm) | oscilador | velocity → Filtro, posición del patrón → Filtro | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Una cuadrada corta con un golpe de filtro resonante y el sub: hecha para el arpegiador; el filtro se abre mientras avanza el patrón. |
| 35 | [Berlin Seq](35_Berlin_Seq.ctm) | 2 osc | LFO 2 → Filtro, azar por pasos → Env > filtro | Filtro, Resonancia, Env > filtro, Decay, Tono, Efecto, Env > nivel, LFO > filtro | Una sierra y una cuadrada a la octava inferior, resonante y pellizcado; un LFO lento de 4 compases barre el corte: la secuencia de la escuela de Berlín. |
| 36 | [Glass Pluck](36_Glass_Pluck.ctm) | 2 osc | velocity → FM, azar → FM | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un seno golpeado por una FM de ratio 5 que cae al instante: un pluck cristalino, como de marimba, que cambia un poco en cada nota. |
| 37 | [Kalimba](37_Kalimba.ctm) | 2 osc | velocity → Env > nivel, azar → Fino | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un seno con un clic de FM agudo que cae rápido y una cola media: la kalimba. |
| 38 | [Dub Chord](38_Dub_Chord.ctm) | oscilador | LFO 2 → Filtro, golpe de drum → Filtro | Filtro, Decay, Resonancia, Env > filtro, Efecto, Forma, Release, Tono | Un golpe de supersaw por un paso banda resonante y un comb: el acorde del dub techno (tócalo como acorde); los golpes del Drum 1 lo abren. |
| 39 | [Ping Pong](39_Ping_Pong.ctm) | oscilador | azar por pasos → Filtro | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Un golpe corto de triángulo cuyo brillo cambia al azar en cada paso: un sonido de secuencia saltarín. |
| 40 | [Pluck Harp](40_Pluck_Harp.ctm) | 2 osc | velocity → Env > filtro | Filtro, Decay, Release, Env > filtro, Resonancia, Efecto, Forma, Tono | Una sierra y un triángulo a la octava con un decay pellizcado largo y suave: un arpa sintética para acordes arpegiados. |

## Página 3 · fila 2: Metales, cuerdas, campanas

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 41 | [Synth Brass](41_Synth_Brass.ctm) | 2 osc | velocity → Env > filtro, azar → Fino, envolvente 2 → LFO > tono | Filtro, Env > filtro, Ataque, Decay, Resonancia, Efecto, Release, LFO > tono | Dos sierras con el paso bajo que se abre con el ataque, la velocity en la apertura y un vibrato tardío: los metales sintéticos de los ochenta. |
| 42 | [Brass Stab](42_Brass_Stab.ctm) | oscilador | velocity → Filtro, envolvente 2 → Env > tono | Filtro, Decay, Resonancia, Env > filtro, Efecto, Forma, Release, Tono | Un acorde corto y brillante de supersaw con una pequeña caída de tono: el stab de metales / rave. |
| 43 | [Solo Cello](43_Solo_Cello.ctm) | oscilador | velocity → Filtro, azar → Fino, envolvente 2 → LFO > tono | Filtro, Ataque, Release, Efecto, LFO > tono, Velocidad LFO, Forma, Resonancia | Una sola sierra con un ataque de arco, un vibrato que crece en las notas largas y legato: una línea de violonchelo / viola. |
| 44 | [Ensemble](44_Ensemble.ctm) | 2 osc | azar → Fino, LFO 2 → Detune OSC 2 | Filtro, Ataque, Release, Efecto, LFO > tono, Velocidad LFO, Forma, Resonancia | Dos supersaws anchas con un detune que se mueve y el chorus más profundo: el conjunto de cuerdas completo. |
| 45 | [Tubular Bell](45_Tubular_Bell.ctm) | 2 osc | velocity → Ring | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Dos senos a ratio 3 por el modulador en anillo con un decay largo: una campana tubular / de iglesia. |
| 46 | [Crystal Bell](46_Crystal_Bell.ctm) | 2 osc | velocity → FM | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un seno modulado por otro de ratio 7, con el brillo inarmónico que se apaga despacio: una campana de cristal / glockenspiel. |
| 47 | [Gamelan](47_Gamelan.ctm) | 2 osc | velocity → Ring, azar → Fino | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un triángulo con un seno de ratio 5 en anillo y FM y una resonancia comb: el metalófono con aire de gong del gamelán. |
| 48 | [Music Box](48_Music_Box.ctm) | oscilador | velocity → Env > nivel, azar → Fino | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Un seno puro una octava arriba, con paso alto, decay corto como una lengüeta y chorus: la caja de música (tócala aguda). |

## Página 4 · fila 1: Percusión (VA-drum)

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 49 | [Deep Kick](49_Deep_Kick.ctm) | VA-drum | velocity → Env > tono | Tono, Decay, Env > tono, Sustain, Filtro, Release, Velocidad LFO, Efecto | Un seno con envolvente de tono descendente, decay largo y saturación: el bombo profundo de caja de ritmos (velocity = más pegada). |
| 50 | [Punch Kick](50_Punch_Kick.ctm) | VA-drum | velocity → Filtro | Tono, Decay, Env > tono, Sustain, Filtro, Release, Velocidad LFO, Efecto | Un triángulo con una caída de tono rápida e intensa, cuerpo corto y saturación dura: un bombo apretado y con pegada para techno. |
| 51 | [Snare Crack](51_Snare_Crack.ctm) | VA-drum | velocity → Velocidad LFO, azar → Fino | Velocidad LFO, Decay, Tono, Env > tono, Filtro, Release, Env > filtro, Efecto | Un cuerpo corto de triángulo y ruido por un paso alto, más ruido con la velocity: una caja analógica (Velocidad LFO = el nivel del ruido). |
| 52 | [Clap Room](52_Clap_Room.ctm) | VA-drum | azar → Filtro | Velocidad LFO, Decay, Filtro, Resonancia, Release, Efecto, Tono, Env > filtro | Ruido por un paso banda resonante con un comb para la sala: una palmada (Release = el tamaño de la sala). |
| 53 | [Closed Hat](53_Closed_Hat.ctm) | VA-drum | velocity → Decay, azar por pasos → Filtro | Decay, Filtro, Velocidad LFO, Resonancia, Release, Tono, Efecto, Env > filtro | Ruido y el banco metálico (seis cuadradas a razones no armónicas) por un paso alto de 24 dB con un decay muy corto: un charles cerrado, algo distinto en cada paso. |
| 54 | [Open Hat](54_Open_Hat.ctm) | VA-drum | velocity → Decay | Decay, Filtro, Velocidad LFO, Resonancia, Release, Tono, Efecto, Env > filtro | El charles con decay y release más largos: un charles abierto (la velocity lo abre más). |
| 55 | [Electro Tom](55_Electro_Tom.ctm) | VA-drum | velocity → Env > tono | Tono, Decay, Env > tono, Sustain, Filtro, Release, Velocidad LFO, Efecto | Un tambor de seno afinado con caída de tono: el tom electrónico (tócalo en varias notas para los redobles). |
| 56 | [Rim Cowbell](56_Rim_Cowbell.ctm) | VA-drum | velocity → Filtro | Tono, Decay, Env > tono, Sustain, Filtro, Release, Velocidad LFO, Efecto | El banco metálico por un paso banda resonante con decay corto: un cencerro / rimshot. |

## Página 4 · fila 2: Efectos y texturas

| Hueco | Patch | Motor | Matriz | Página 4 (K1-K8) | Sonido |
|---|---|---|---|---|---|
| 57 | [Laser Zap](57_Laser_Zap.ctm) | VA-drum | azar → Env > tono | Env > tono, Tono, Decay, Filtro, Resonancia, Velocidad LFO, Efecto, LFO > tono | Una sierra que cae varias octavas en un instante, con una profundidad distinta en cada golpe: el disparo láser. |
| 58 | [Riser](58_Riser.ctm) | oscilador | envolvente 2 → Tono, posición del patrón → Filtro | Filtro, LFO > filtro, Velocidad LFO, Resonancia, Ataque, Release, Efecto, Env > filtro | Ruido y una supersaw por un paso banda resonante que sube con la posición del patrón: mantén una nota durante una subida. |
| 59 | [Wind Sweep](59_Wind_Sweep.ctm) | oscilador | LFO 2 → Resonancia | Filtro, LFO > filtro, Velocidad LFO, Resonancia, Ataque, Release, Efecto, Env > filtro | Ruido por un paso banda resonante barrido por un LFO lento, con la resonancia en ráfagas al azar: viento. |
| 60 | [Sci-Fi Burble](60_Sci-Fi_Burble.ctm) | 2 osc | LFO 2 → FM | Velocidad LFO, LFO > tono, FM, Filtro, Resonancia, Efecto, Ring, Tono | FM y ring entre un seno y una cuadrada, con el tono y la FM saltando al azar en semicorcheas: el borboteo de ordenador de la ciencia ficción antigua. |
| 61 | [Metal Hit](61_Metal_Hit.ctm) | 2 osc | velocity → Filtro, azar → Detune OSC 2 | Ring, Decay, Release, Filtro, Ratio OSC 2, Efecto, FM, Tono | Dos cuadradas muy separadas por el modulador en anillo y un comb: un golpe metálico / percusión industrial. |
| 62 | [Bit Crunch](62_Bit_Crunch.ctm) | 2 osc | azar por pasos → Sync / bitwise | Sync / bitwise, Filtro, Env > filtro, Efecto, Tono, Resonancia, Decay, Release | Los dos osciladores combinados bit a bit y saturados, con el modo bit a bit que cambia cada dos pasos: un sonido digital y crujiente. |
| 63 | [Drum Ducked Pad](63_Drum_Ducked_Pad.ctm) | 2 osc | golpe de drum → Filtro | Filtro, Ataque, Release, LFO > filtro, Velocidad LFO, Efecto, Forma, Resonancia | Un pad oscuro de supersaw cuyo filtro se abre en cada golpe del Drum 1 y se vuelve a cerrar: el pad que bombea con el bombo. |
| 64 | [Tape Wobble](64_Tape_Wobble.ctm) | oscilador | azar → Fino, LFO 2 → Fino | Filtro, Ataque, Release, LFO > filtro, Velocidad LFO, Efecto, Forma, Resonancia | Un triángulo suave con el lloro y el trémolo de tono de una cinta, lentos y al azar, y saturación de cinta: las teclas gastadas lo-fi de un casete. |
