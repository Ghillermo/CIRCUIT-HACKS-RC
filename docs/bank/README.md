# The Hacks patch bank (own synth of MIDI 1 / 2)

64 patches made by `tools/make_bank.py`, laid out as the 4 pages of a pack's custom-patch slots (MIDI 1 / 2 Preset view, pads 9-24, Octave for the pages): one category per row of 8. Install them with the card app ([app.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html), **Patches** tab → **Starter sounds…** → *Hacks bank*): into one, several or all the packs of a card, replacing the slots in use, skipping them or only into free slots. Each patch sets its engine, its values, the 8 knobs of **page 4** (sequenceable) and of **Shift + pad 4**, its voice mode and a **mod matrix** (pad 6) with velocity, per-note drift, LFO 2, envelope 2, the pattern position or the step random where the sound wants them. Made for Beta 5.27 / Alpha 7 and later (the OSC 2 ratio and the bipolar FM); on RC builds the two-oscillator patches read OSC 2 / FM differently.

A patch with velocity in its matrix ignores the global velocity of Setup K1 / K2.

The VA-drum patches (row 1 of page 4, the Laser Zap) are tuned for Alpha 7.55 and later, whose VA-drum pitch envelope reaches twice as far: on earlier builds their pitch sweep is half as deep. The hats and the cowbell use the metallic source there (WAVE's square end); before, a plain square.

## Page 1 · row 1: Basses

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 01 | [Round Mono](01_Round_Mono.ctm) | 2 osc | velocity → Env > level, random → Fine, envelope 2 → Env > filter | Filter, Resonance, Env > filter, Decay, Tune, FX amount, Release, Env > level | A saw and a square an octave down into a key-following 24 dB low-pass: round, warm and even across the keyboard; velocity sets the level, a short second envelope adds a click of filter. |
| 02 | [Squelch Acid](02_Squelch_Acid.ctm) | oscillator | velocity → Filter, pattern position → Resonance, step random → Filter | Filter, Resonance, Env > filter, Decay, Tune, FX amount, Env > level, LFO > filter | One saw, high resonance, short decay and glide on tied notes; velocity accents the filter, a random step value keeps the line moving and the pattern position winds the resonance up. |
| 03 | [Velvet Sub](03_Velvet_Sub.ctm) | oscillator | velocity → Env > level | Filter, Resonance, Env > filter, Decay, Tune, FX amount, Release, Env > level | A triangle with the sub-oscillator an octave below, soft saturation: a sub that stays clean in the low end and is still heard on small speakers. |
| 04 | [Growl Reese](04_Growl_Reese.ctm) | 2 osc | velocity → Filter, LFO 2 → OSC 2 detune | Filter, Resonance, OSC 2 detune, LFO > filter, LFO speed, FX amount, Env > filter, Decay | Two saws drifting against each other with a slow second LFO on the detune and a gliding random LFO on the filter, hard-clipped: the moving drum & bass Reese. |
| 05 | [Pick Bass](05_Pick_Bass.ctm) | oscillator | velocity → Filter, random → Fine | Filter, Resonance, Env > filter, Decay, Tune, FX amount, Release, Env > level | A narrow pulse with the sub, a fast filter pluck and the level and brightness on velocity: a played bass guitar feel for sequenced lines. |
| 06 | [Sync Funk Bass](06_Sync_Funk_Bass.ctm) | 2 osc | velocity → Filter, envelope 2 → Sync / bitwise | Sync / bitwise, Filter, Env > filter, LFO > pitch, Tune, FX amount, Release, Resonance | OSC 2 hard-synced to OSC 1, the sync swept down by a short second envelope on each note: the vocal, funky sync bass (velocity opens it). |
| 07 | [FM Thump](07_FM_Thump.ctm) | 2 osc | velocity → FM, random → Fine | FM, Filter, Decay, Env > filter, Tune, FX amount, Resonance, Release | A sine phase-modulated by a sine, the index falling with the envelope and rising with velocity: a tight, punchy digital bass that sits under a kick. |
| 08 | [Wob Machine](08_Wob_Machine.ctm) | 2 osc | LFO 2 → FX amount, step random → LFO speed | LFO speed, LFO > filter, Filter, Resonance, FX amount, Tune, Env > filter, LFO > level | The tempo-synced LFO sweeps a resonant low-pass; LFO 2 pumps the drive in quarters and a random value every 8 steps changes the wobble's speed. |

## Page 1 · row 2: Leads

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 09 | [Glide Solo](09_Glide_Solo.ctm) | 2 osc | velocity → Filter, random → Fine, envelope 2 → LFO > pitch | Filter, Resonance, Env > filter, LFO > pitch, Tune, FX amount, Release, LFO speed | Two saws a hair apart into a warm low-pass with glide; the vibrato fades in on held notes (second envelope with a slow attack) and velocity brightens: the classic monophonic solo. |
| 10 | [Sync Scream](10_Sync_Scream.ctm) | 2 osc | velocity → Sync / bitwise, LFO 2 → LFO > pitch, envelope 2 → Sync / bitwise | Sync / bitwise, Filter, Env > filter, LFO > pitch, Tune, FX amount, Release, Resonance | A hard-synced OSC 2 swept by the second envelope on every note, a light vibrato from LFO 2: the tearing lead that cuts through any mix. |
| 11 | [Hollow Square](11_Hollow_Square.ctm) | oscillator | velocity → Shape, random → Fine, LFO 2 → LFO > pitch | Shape, Filter, LFO > shape, LFO speed, Resonance, FX amount, Release, LFO > pitch | A square with a slowly breathing width, chorus and a touch of sub: the hollow, woody lead; harder notes narrow the pulse. |
| 12 | [Uplift Saw](12_Uplift_Saw.ctm) | oscillator | velocity → Filter, pattern position → Filter | Filter, Resonance, Env > filter, LFO > pitch, Tune, FX amount, Release, LFO speed | The seven-saw supersaw, chorus and a long tail: the trance lead; the filter opens over the pattern for builds. |
| 13 | [Chip Arp Lead](13_Chip_Arp_Lead.ctm) | oscillator | envelope 2 → Env > pitch, step random → Shape | Shape, Filter, LFO > pitch, LFO speed, Tune, Release, FX amount, Decay | A 25 % pulse with no filter, a random width on every step and a tiny pitch blip on each note: the game console lead (good with the arpeggiator). |
| 14 | [Hoover Rave](14_Hoover_Rave.ctm) | 2 osc | envelope 2 → Env > pitch | Tune, Filter, Env > pitch, FX amount, OSC 2 detune, Release, Resonance, LFO speed | Detuned supersaws in unison that always slide, a dip of pitch on each note and a wide chorus: the rave hoover. |
| 15 | [Flute Whistle](15_Flute_Whistle.ctm) | oscillator | random → Fine, envelope 2 → LFO > pitch | Filter, Resonance, Env > filter, LFO > pitch, Tune, FX amount, Release, LFO speed | A sine with a breath of noise at the start, delayed vibrato and glide: a soft flute / whistle lead. |
| 16 | [Fold Solo](16_Fold_Solo.ctm) | oscillator | velocity → Shape, LFO 2 → Shape | Shape, Env > shape, Filter, LFO > shape, LFO speed, FX amount, Release, Tune | A wavefolded sine: the fold closes with the envelope, opens with velocity and wanders with a gliding random LFO: the west-coast lead. |

## Page 2 · row 1: Pads

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 17 | [Warm Analog Pad](17_Warm_Analog_Pad.ctm) | 2 osc | random → Fine, LFO 2 → Filter | Filter, Attack, Release, LFO > filter, LFO speed, FX amount, Shape, Resonance | Two detuned saws, a dark low-pass breathing with two slow LFOs, a slow swell and a long release: the warm polysynth pad. |
| 18 | [Velvet Strings](18_Velvet_Strings.ctm) | oscillator | random → Fine, envelope 2 → Filter | Filter, Attack, Release, FX amount, LFO > pitch, LFO speed, Shape, Resonance | A half-wide supersaw with a slow attack through a deep chorus, its filter blooming slowly on each chord: the string machine ensemble. |
| 19 | [Pulse Dream](19_Pulse_Dream.ctm) | oscillator | random → Fine, LFO 2 → LFO > shape | Filter, Shape, LFO > shape, LFO speed, Attack, Release, FX amount, Resonance | A square whose width two LFOs move at different speeds, with chorus: the lush pulse-width pad that never repeats itself. |
| 20 | [Glass Choir](20_Glass_Choir.ctm) | 2 osc | note → Filter, LFO 2 → Ring | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A triangle and a sine an octave up through a resonant band-pass, with a slowly swaying ring modulation: an airy, vocal, glassy pad. |
| 21 | [Sweep Horizon](21_Sweep_Horizon.ctm) | 2 osc | random → Fine, pattern position → Filter | Filter, Env > filter, Attack, Decay, Resonance, Release, FX amount, LFO > filter | A slow envelope sweeps a resonant low-pass open and shut on each chord, and the whole pattern lifts it further: the filter-sweep pad. |
| 22 | [Dark Drone](22_Dark_Drone.ctm) | 2 osc | random → OSC 2 detune, LFO 2 → Resonance | Filter, Resonance, LFO > filter, LFO speed, FX amount, OSC 2 detune, Ring, Release | Saws an octave apart, a little ring modulation and a comb effect, the filter and resonance drifting with random slewed LFOs: a dark, evolving drone. |
| 23 | [Wide Supersaw](23_Wide_Supersaw.ctm) | oscillator | velocity → Filter, pattern position → Filter | Filter, Attack, Release, LFO > filter, LFO speed, FX amount, Shape, Resonance | The widest supersaw with a slow attack, long release and chorus: the euphoric pad; the filter opens over the pattern. |
| 24 | [Shimmer Bed](24_Shimmer_Bed.ctm) | 2 osc | random → Fine, LFO 2 → FM | Filter, Attack, Release, LFO > filter, LFO speed, FX amount, Shape, Resonance | A sine with a gentle FM from a triangle two octaves up, high-passed and chorused, the FM breathing slowly: a shimmering bed for ambient tracks. |

## Page 2 · row 2: Keys and organs

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 25 | [Soft E-Piano](25_Soft_E-Piano.ctm) | 2 osc | velocity → FM, random → Fine | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | Two sines in FM, the bell of the attack fading with the envelope, harder notes brighter and louder, a soft tremolo and chorus: the electric piano. |
| 26 | [Tine Keys](26_Tine_Keys.ctm) | 2 osc | velocity → FM | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A sine struck by a high ratio-14 modulator that decays fast: the metallic tine of an electric piano, harder with velocity. |
| 27 | [Drawbar Club](27_Drawbar_Club.ctm) | 2 osc | LFO 2 → LFO > level | Mix 1 / 2, LFO > pitch, LFO speed, Filter, FX amount, OSC 2 ratio, LFO > level, Release | Fundamental and octave sines, a fast vibrato and a little tremolo into overdrive: the club organ (Mix = the drawbars, OSC 2 ratio = the footage). |
| 28 | [Perc Organ](28_Perc_Organ.ctm) | 2 osc | velocity → Mix 1 / 2 | Mix 1 / 2, LFO > pitch, LFO speed, Filter, FX amount, OSC 2 ratio, LFO > level, Release | A sine and its twelfth, the twelfth decaying after each note: the percussive organ click; velocity brings more of it. |
| 29 | [Funky Clav](29_Funky_Clav.ctm) | oscillator | velocity → Filter | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A very narrow pulse through a resonant high-pass with a short decay, level and bite on velocity: the funky clavinet. |
| 30 | [Toy Piano](30_Toy_Piano.ctm) | 2 osc | velocity → Env > level, random → Fine | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A triangle with a ring-modulated sine two octaves up and a short decay: the small, slightly out-of-tune toy piano. |
| 31 | [Mellow Keys](31_Mellow_Keys.ctm) | oscillator | velocity → Env > filter, random → Fine | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A rounded triangle with a soft filter pluck, tremolo and chorus, its brightness and level on velocity: mellow, Rhodes-like keys. |
| 32 | [Harpsichord](32_Harpsichord.ctm) | 2 osc | velocity → Env > level | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A narrow pulse and a saw an octave up through a high-pass with a plucked decay: the bright, jangling harpsichord. |

## Page 3 · row 1: Plucks and sequences

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 33 | [House Pluck](33_House_Pluck.ctm) | oscillator | velocity → Filter, step random → Decay | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A slightly wide supersaw whose filter snaps shut, a random decay on every step: the house / pop pluck that grooves by itself. |
| 34 | [Arp Blip](34_Arp_Blip.ctm) | oscillator | velocity → Filter, pattern position → Filter | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A short square with a resonant filter blip and the sub: made for the arpeggiator; the filter opens as the pattern runs. |
| 35 | [Berlin Seq](35_Berlin_Seq.ctm) | 2 osc | LFO 2 → Filter, step random → Env > filter | Filter, Resonance, Env > filter, Decay, Tune, FX amount, Env > level, LFO > filter | A saw and a square an octave down, resonant and plucky; a slow 4-bar LFO sweeps the cutoff: the Berlin-school sequence. |
| 36 | [Glass Pluck](36_Glass_Pluck.ctm) | 2 osc | velocity → FM, random → FM | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A sine struck by a ratio-5 FM that decays at once: a glassy, marimba-like pluck that changes a little on every note. |
| 37 | [Kalimba](37_Kalimba.ctm) | 2 osc | velocity → Env > level, random → Fine | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A sine with a fast-decaying high FM click and a medium tail: the thumb piano. |
| 38 | [Dub Chord](38_Dub_Chord.ctm) | oscillator | LFO 2 → Filter, drum hit → Filter | Filter, Decay, Resonance, Env > filter, FX amount, Shape, Release, Tune | A supersaw stab through a resonant band-pass and a comb: the dub-techno chord (play it as a chord); Drum 1's hits open it. |
| 39 | [Ping Pong](39_Ping_Pong.ctm) | oscillator | step random → Filter | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A short triangle blip whose brightness changes at random on every step: a bouncy sequence sound. |
| 40 | [Pluck Harp](40_Pluck_Harp.ctm) | 2 osc | velocity → Env > filter | Filter, Decay, Release, Env > filter, Resonance, FX amount, Shape, Tune | A saw and a triangle an octave up with a long, soft plucked decay: a synth harp for arpeggiated chords. |

## Page 3 · row 2: Brass, strings, bells

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 41 | [Synth Brass](41_Synth_Brass.ctm) | 2 osc | velocity → Env > filter, random → Fine, envelope 2 → LFO > pitch | Filter, Env > filter, Attack, Decay, Resonance, FX amount, Release, LFO > pitch | Two saws, the low-pass swelling with the attack, velocity on the swell and a late vibrato: the eighties synth brass. |
| 42 | [Brass Stab](42_Brass_Stab.ctm) | oscillator | velocity → Filter, envelope 2 → Env > pitch | Filter, Decay, Resonance, Env > filter, FX amount, Shape, Release, Tune | A short, bright supersaw chord with a little pitch scoop: the brass / rave stab. |
| 43 | [Solo Cello](43_Solo_Cello.ctm) | oscillator | velocity → Filter, random → Fine, envelope 2 → LFO > pitch | Filter, Attack, Release, FX amount, LFO > pitch, LFO speed, Shape, Resonance | A single saw with a bowed attack, a vibrato that grows on held notes and legato: a solo cello / viola line. |
| 44 | [Ensemble](44_Ensemble.ctm) | 2 osc | random → Fine, LFO 2 → OSC 2 detune | Filter, Attack, Release, FX amount, LFO > pitch, LFO speed, Shape, Resonance | Two wide supersaws with a moving detune and the deepest chorus: the full string ensemble. |
| 45 | [Tubular Bell](45_Tubular_Bell.ctm) | 2 osc | velocity → Ring | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | Two sines a ratio of 3 apart through the ring modulator with a long decay: a tubular / church bell. |
| 46 | [Crystal Bell](46_Crystal_Bell.ctm) | 2 osc | velocity → FM | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A sine modulated by a ratio-7 sine, the inharmonic shimmer fading slowly: a crystal / glockenspiel bell. |
| 47 | [Gamelan](47_Gamelan.ctm) | 2 osc | velocity → Ring, random → Fine | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A triangle with a ratio-5 sine in ring and FM and a comb resonance: the gong-like metallophone of a gamelan. |
| 48 | [Music Box](48_Music_Box.ctm) | oscillator | velocity → Env > level, random → Fine | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | A pure sine an octave up, high-passed, with a short tine-like decay and chorus: the music box (play it high). |

## Page 4 · row 1: Drums (VA-drum)

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 49 | [Deep Kick](49_Deep_Kick.ctm) | VA-drum | velocity → Env > pitch | Tune, Decay, Env > pitch, Sustain, Filter, Release, LFO speed, FX amount | A sine with a falling pitch envelope, a long decay and saturation: the deep drum-machine kick (velocity = more punch). |
| 50 | [Punch Kick](50_Punch_Kick.ctm) | VA-drum | velocity → Filter | Tune, Decay, Env > pitch, Sustain, Filter, Release, LFO speed, FX amount | A triangle with a fast, steep pitch drop, a short body and a hard clip: a tight, punchy kick for techno. |
| 51 | [Snare Crack](51_Snare_Crack.ctm) | VA-drum | velocity → LFO speed, random → Fine | LFO speed, Decay, Tune, Env > pitch, Filter, Release, Env > filter, FX amount | A short triangle body and noise through a high-pass, more noise with velocity: an analogue snare (LFO speed = the noise level). |
| 52 | [Clap Room](52_Clap_Room.ctm) | VA-drum | random → Filter | LFO speed, Decay, Filter, Resonance, Release, FX amount, Tune, Env > filter | Noise through a resonant band-pass with a comb for the room: a hand clap (Release = the room's size). |
| 53 | [Closed Hat](53_Closed_Hat.ctm) | VA-drum | velocity → Decay, step random → Filter | Decay, Filter, LFO speed, Resonance, Release, Tune, FX amount, Env > filter | Noise and the metallic bank (six squares at inharmonic ratios) through a 24 dB high-pass with a very short decay: a closed hi-hat, a little different on each step. |
| 54 | [Open Hat](54_Open_Hat.ctm) | VA-drum | velocity → Decay | Decay, Filter, LFO speed, Resonance, Release, Tune, FX amount, Env > filter | The hat with a longer decay and release: an open hi-hat (velocity opens it more). |
| 55 | [Electro Tom](55_Electro_Tom.ctm) | VA-drum | velocity → Env > pitch | Tune, Decay, Env > pitch, Sustain, Filter, Release, LFO speed, FX amount | A tuned sine drum with a pitch drop: the electronic tom (play it on several notes for fills). |
| 56 | [Rim Cowbell](56_Rim_Cowbell.ctm) | VA-drum | velocity → Filter | Tune, Decay, Env > pitch, Sustain, Filter, Release, LFO speed, FX amount | The metallic bank through a resonant band-pass with a short decay: a cowbell / rimshot. |

## Page 4 · row 2: Effects and textures

| Slot | Patch | Engine | Matrix | Page 4 (K1-K8) | Sound |
|---|---|---|---|---|---|
| 57 | [Laser Zap](57_Laser_Zap.ctm) | VA-drum | random → Env > pitch | Env > pitch, Tune, Decay, Filter, Resonance, LFO speed, FX amount, LFO > pitch | A saw that falls several octaves in an instant, a different depth on each hit: the laser zap. |
| 58 | [Riser](58_Riser.ctm) | oscillator | envelope 2 → Tune, pattern position → Filter | Filter, LFO > filter, LFO speed, Resonance, Attack, Release, FX amount, Env > filter | Noise and a supersaw through a resonant band-pass that rises with the pattern position: hold a note over a build-up. |
| 59 | [Wind Sweep](59_Wind_Sweep.ctm) | oscillator | LFO 2 → Resonance | Filter, LFO > filter, LFO speed, Resonance, Attack, Release, FX amount, Env > filter | Noise through a resonant band-pass swept by a slow LFO, the resonance gusting at random: wind. |
| 60 | [Sci-Fi Burble](60_Sci-Fi_Burble.ctm) | 2 osc | LFO 2 → FM | LFO speed, LFO > pitch, FM, Filter, Resonance, FX amount, Ring, Tune | FM and ring between a sine and a square, the pitch and the FM jumping at random in 16ths: the computer-bank burble of old sci-fi. |
| 61 | [Metal Hit](61_Metal_Hit.ctm) | 2 osc | velocity → Filter, random → OSC 2 detune | Ring, Decay, Release, Filter, OSC 2 ratio, FX amount, FM, Tune | Two squares far apart through the ring modulator and a comb: a clanging metal hit / industrial percussion. |
| 62 | [Bit Crunch](62_Bit_Crunch.ctm) | 2 osc | step random → Sync / bitwise | Sync / bitwise, Filter, Env > filter, FX amount, Tune, Resonance, Decay, Release | The two oscillators combined bitwise and hard-clipped, the bitwise mode changing every two steps: a crunchy, digital lead / FX. |
| 63 | [Drum Ducked Pad](63_Drum_Ducked_Pad.ctm) | 2 osc | drum hit → Filter | Filter, Attack, Release, LFO > filter, LFO speed, FX amount, Shape, Resonance | A dark supersaw pad whose filter opens on every hit of Drum 1 and closes again: the pumping, kick-driven pad. |
| 64 | [Tape Wobble](64_Tape_Wobble.ctm) | oscillator | random → Fine, LFO 2 → Fine | Filter, Attack, Release, LFO > filter, LFO speed, FX amount, Shape, Resonance | A soft triangle with slow and random pitch wow and flutter and tape-like saturation: the worn, lo-fi keys of a cassette. |
