"""English text of the guide by views (tools/make_guide.py): VIEWS[id] = (title, how to get there, detail).  Same ids as the Spanish source."""
from make_guide import BETA, NBETA, XBETA, YBETA, YNAME, ZBETA, RCNOW, VBETA, OFFICIAL_REF, OFFICIAL_DL

B = f"*(since {BETA})*"
NB = f"*(since {NBETA})*"
XB = f"*(since {XBETA})*"
YB = "*(from RC6)*"
ZB = f"*(since {ZBETA})*"
VB = f"*({VBETA} only)*"
PARTS = [("0", "Introduction"), ("1", "Setup"), ("2", "Stock synths (Synth 1 / 2)"), ("3", "MIDI tracks (MIDI 1 / 2)"), ("4", "Pattern Settings"),
         ("5", "Drums"), ("6", "Master FX"), ("7", "FX"), ("8", "Sidechain"), ("9", "Scenes and patterns"), ("10", "Projects and packs"), ("11", "Data: saving, MIDI and modulation"), ("A", "Appendix")]
UI = dict(title="Guide by views — CIRCUIT-HACKS ({v})", cover="Guide by views", how="How to get there:", about="In this view", toc="Views",
          intro="Circuit Tracks running the official firmware 1.2.1 (build 4486), patched. This guide is the mod's manual: it walks through the device's views, explains everything each one can do "
                "and, in every chapter, each feature used in that view. The [glossary](#glossary) lists them all under the groups of the former [feature list](MANUAL.en.md).",
          other='<p class="lang"><a href="guia.html">Versión en español</a> · <a href="#glossary">Glossary</a> · <a href="midi-en.html">MIDI reference</a></p>',
          vindex="Features in this view", also="Also used here", glossary="Glossary", gloss_id="glossary", view="View",
          gloss_intro="Every feature of the mod under the groups of the former feature list (A-E). Each title leads to its section; next to it, its view chapter.",
          md="docs/GUIA.en.md", html="guide.html", lang="en")

VIEWS = {
"convenciones": ("How to read this guide",
    "Each chapter is a view of the device: how to get there, what every pad, knob and button does, and the sub-menus it opens.", f"""
- **Pads 1-32** from top-left to bottom-right: row 1 = 1-8, row 2 = 9-16, row 3 = 17-24, row 4 = 25-32.
- **Knobs K1-K4** on top, **K5-K8** below. «**Shift + X**» = hold Shift while using X; the same with Clear and Duplicate.
- Anything not described here works as on the original device (Novation's official manual).
- {B} = new since RC2 (not in RC0.9 / RC0.9S). The safer build, RC4S (and the earlier S builds), writes nothing of its own to the card: what is marked «writes to the card» does nothing there (the Save LED turns red).
- {NB} = new in RC2.02 (not in RC2.01).
- {XB} = new in **RC4** (not in RC2.11 or earlier).
- {ZB} = a fix of **RC4.05** (in {RCNOW} too; not in RC4.02 or earlier).
- {YB} = new in **RC6** (not in RC4.24 or earlier; it came from the Beta 5.x and Alpha 7.x builds).
- {VB} = only in **Beta 7.60** (not in {RCNOW}).
- **The features are in the chapter of the view where they are used** (before, in the feature list): every chapter starts with the index of its features, goes on with the view and ends with each feature in its own section, with its drawings and animations. The **glossary**, at the end, lists them all under the groups of the former list (A-E).
"""),
"botones": ("Buttons that work in every view",
    "Shift, Clear, Duplicate, Save and Octave gain functions depending on the view; here, the ones valid almost everywhere.", f"""
| Gesture | Where | What it does |
|---|---|---|
| **Clear + knob to the right** | drums, MIDI track engine, Master FX | The knob goes back to its default (both layers, with and without Shift). **Lavender** LED = done, as on the original. |
| **Clear + knob to the left** | drums (stock knobs), MIDI track engine {B} | Deletes that knob's automation in the playing pattern, as on the original (**red** LED). On the MIDI engine, that of the knob's two lanes (with and without Shift) that have automation. |
| **Shift** | all | While Shift is held, the shortcuts available light **yellow**; the chosen option, another colour. {YB} Also, the eight **track buttons** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) flash **white** for 100 ms on every note their track plays, from the sequencer, the pads, the arpeggiator or MIDI. A tied note is one note: one flash. |
| **Save** | all | Saves the project as always; it also writes into the pack the samples replaced by captures (drum Preset), if they fit in the sample memory *(writes to the card)*. |
| **Press the track button again** | Synth 1 / 2 | Opens the synth's source view (2.3). |
| **Clear + Synth 1 / 2** | its view | {B} Its eight macros back to the loaded patch's values. {YB} Since Alpha 7.22, Clear + Synth 1 / 2 or Clear + MIDI 1 / 2 (own synth on) = **the sound saved in the project** (the old behaviour moves to Shift + Preset). |
| **Clear + Duplicate twice** | any view of a track (Preset, Note, expanded Note, Velocity, Gate, Micro Step, Pattern Settings, Probability, the drums' chromatic view), all eight tracks | {YB} **Undo:** if you have just made a destructive change to that track's pattern (Clear + step, pad or knob; Duplicate; recording over it with Record; Shift + Play; Clear + Note), the **first** Clear + Duplicate undoes it at once (the pattern goes back to how it was before that change); the next one, with nothing left to undo, does what follows. Only each track's last change, and not Pattern Settings'. **Puts the pattern back as it is saved on the card**: the pattern that view shows loses its changes since the last Save. The first time it **asks**: Duplicate blinks white for about 5 s; **Clear + Duplicate again** within that time does it (same track, same pattern; later, it asks again). The steps, the automation and the pattern settings come back (first and last step, sync rate, direction, fractal / deconstructed order; on drums, each step's frequency and dynamics); on MIDI 1 / 2 its **extra lanes** too. The pattern's arpeggiator settings do not. **Save red** for a moment = nothing done: a new project not saved yet, a save pending (the delayed save, or one under way) or a file missing from the card. In the other views (Patterns, Mixer, FX…), Clear + Duplicate still ends the pattern mutate lists. |
| **Shift + Preset** | Synth 1 / 2's and MIDI 1 / 2's views (the own synth on) | {YB} That track's sound back to the project's: Synth 1 / 2, the whole patch as the project saved it; MIDI 1 / 2, the own synth saved with the project (without it, its defaults). Since Alpha 7.22, swapped with Clear + track: Shift + Preset = **the preset's initial state** (Synth 1 / 2: its macros as stored in the pack; MIDI 1 / 2: the own synth's defaults). With Shift, Preset lights **yellow** where it works. |
| **Clear + a drum's button** | its view | {B} Deletes the automation of its knobs in the playing pattern and puts its eight knobs back to their defaults. |
| **Two note-track buttons together** | all | Split keyboard {B}: Synth 1 + Synth 2; {NB} any pair of Synth 1, Synth 2, MIDI 1 and MIDI 2. |
| **Shift + Clear** | all | Metronome in four states {B}: no metronome → metronome → count-in only → count-in and metronome. While Shift is held the Clear LED shows the state: red (no metronome) / green (metronome) / magenta (count-in only) / teal (both). The click's volume is the stock's: **Tempo/Swing** and **K5**. {XB} With the Mixer's cue mode, the click in the cue only (right output). |
| **Play** with Record armed and the count-in | stopped | One bar of count-in (4 clicks at the project's tempo or, as a slave, at the external clock's, not aligned to its bar; Record blinks red), then recording starts {B}. {YB} With the click's level at 0 (K5 of Tempo / Swing), Clear flashes orange on each click, with the metronome too. Play during the count cancels it. The count-in is saved with the project. |
| **Clear + Patterns / Mixer / FX / Projects**, twice | all | {YB} **Reload from the card** a part of the project: the first time it **asks** (the button blinks white for about 5 s) and **Clear + the same button again** within that time does it. **Patterns** = the project's 64 patterns as they are on the card (MIDI 1 / 2's extra lanes and the Macros 2 lanes too; it takes a moment). **Mixer** = the eight tracks' levels, pans and mutes. **FX** = the reverb and delay sends and settings, the sidechain, and the Master FX knobs and compressor (not the lower row's assignments). **Projects** = loads the saved project again (unsaved changes are lost). With **Shift**, Clear + those buttons do what they always did. **Save red** = nothing done (a new project never saved, or a save in progress). |
| **Clear + Note**, twice | any view of a track | {YB} **Empties the pattern you are editing** on that track: notes, all its automation (the extra lanes too) and its settings. It asks first like the row above (Note blinks white). **Clear + Duplicate** brings it back (undo). Outside the track views, Clear + Note does what it always did. |
| **Shift + Play** | all | {B} **Quantizes** the pattern the selected track plays: notes and hits recorded off the grid go to the nearest step (micro steps 1-2 → the start of their step; 3-5 → the start of the next; the last step's, to the first). On the drums, a step with several hits (a roll) stays. While Shift is held the Play LED is yellow; green after quantizing. It replaces the original's Shift + Play (another way to start playback). {YB} **One tap = to the 32nd** (1/32: micro step 1 to the step's start, 2 and 4 to its middle, 5 to the next step); **with Shift still held, Play again = to the 16th** from the pattern as it was before the first tap. |
| **Shift + Scales** | all | Custom scale editor {B} (2.2). {XB}: also **Scales twice**. |
| **Velocity twice** {XB} | Velocity view | **Fixed velocity** on / off, like the stock's Shift + Velocity. |
| **Shift + Synth 1 / 2, Shift + MIDI 1 / 2** {XB} | all | The same as pressing the button twice: Synth = the source view (2.3), MIDI = its Preset view. Since RC4.17, with that view already on the screen, **Shift + the same button** goes back to its Note view (Shift + another track button opens that track's). |
| **Mixer twice** | all | Master FX (6.1). {YB} Also **Shift + Mixer**. {YB} In the Mixer, **Mixer held** for ½ s or more = Master FX only until you let go; in Master FX, held = the Mixer until you let go. |
| **Mixer + Patterns** {YB} | all | The [global macro view](#mixer): each knob moves the same knob on the tracks you pick (pads 1-8). |
| **Scales + Preset + Note** at power-up | — | Novation's bootloader recovery mode: lets you install any firmware again. |

- The knob LEDs show the value of the new functions with their **brightness** (brighter = more; bipolar knobs are dark in the middle). {YB} On bipolar knobs, **dim at the centre**, their usual colour to the right and **a lighter shade of the same colour to the left**, brighter further out (the MIDI 1 / 2 engine, drums, Digitise K4, the synced rate of Auto-Filter / Phaser).
- Animated (pulsing) colours are never used for steady states.
- **LFO synced to the tempo** {XB}: the **LFO rate** knobs (K7 of the VCA-VCF page of the MIDI 1 / 2 engine, Shift + K4 of the matrix, Shift + K7 of the drums, K1 of the Auto-Filter and of the Phaser in Master FX) are **bipolar**: at the centre the LED is dim; **to the right, a free LFO** (faster further right); **to the left, synced to the tempo**, from the centre outwards 1/16T, 1/16, 1/8T, 1/8, 1/4T, 1/4, 1/2T, 1/2, 1 bar T, 1 bar, 2T, 2, 4T, 4, 8T and 8 bars (4 clicks each), each cycle starting on the **bar's first beat** (it is put back in place on every sequencer tick; stopped, it keeps the tempo). In the matrix, each shape of Shift + K4 is a stretch with its own centre. What was saved before with another rate may sound different.
"""),
"setup": ("Setup view",
    f"Open it as on the original. MIDI channels and device options as always ({YB} no Easy Start: since Alpha 7.22 the device is always USB MIDI and its pad does nothing, dark), plus:", f"""
| Control | What it does |
|---|---|
| Track buttons + pads 1-15 | Each track's channel; MIDI 1 / 2 may use a channel another track has (what they send reaches it internally: **internal loopback**). Synth 1 / 2 can also be picked when you entered from their view. |
| **Pad 16** | Channel 16 (project and FX): receiving and sending what is not a Program Change. |
| **Pad 22 / 23** | The reverb return goes through mixer strip 3 / the delay return through strip 4 (cream / peach). |
| **Pad 29 (PGM Rx)** {B} | First touch: pads 1-16 show the **listen channel** of the project's Program Changes (white); a pad picks it; again = on / off. |
| **Pad 30 (PGM Tx)** {B} | The same with the **output channel**. Both are 16 by default. What arrives on the listen channel is sent again on the output one. |
| **Record** {B} | Yellow = what a MIDI track sends to a synth over the shared channel is also recorded into that synth (scale or octave changes in real time). Off by default; off again after a restart. {XB}: while yellow, nothing is recorded into a note track muted in the Mixer: its steps sound and are recorded only into the synth on the shared channel (a chord bank). |
| **Note** {XB} | **External keyboard to the arpeggiator**: the notes coming in over MIDI (DIN or USB) on the channel of Synth 1 / 2 or MIDI 1 / 2 go through its arpeggiator (when on in the pattern that plays) like the pads. Green = on, dim red = off (the default); saved in the settings. {YB} When on, with a **step held** in that track's view, the external keyboard's notes **go into that step** like the pads. |
| **K4** {XB} | **General MIDI** mode of the drums: to the right on (green), to the left off (dim): **turning it off closes the number** and the drums go out as on stock again. While on, every hit of Drum 1-4 goes out over MIDI with **its GM note** instead of the stock one (60 / 62 / 64 / 65), on the drums' channel (10 by default, the one you pick here). Inside the device it sounds the same. |
| **K5-K8** {XB} | With the mode on, the GM note of Drum 1-4 (the knobs over the drum tracks; off, they do nothing): 35-81, two clicks a note; by default 36 kick, 38 snare, 42 closed hat, 46 open hat. **Every new note sounds** once on the drums' channel and **its number shows on the pads**, in the drum's colour; **Shift** or leaving Setup confirms it (saved in the settings) and the Setup pads come back. While the number shows, the Setup pads do nothing. LEDs: each drum's colour, brighter for a higher note (dark with the mode off). |
| **Preset** {YB} | **Knob hold**: green = on, dim red = off (the default). On, a knob you are turning **keeps doing what it did** even if you change view, track, page (MIDI 1 / 2's knob pages, the Mixer's level / pan, FX's delay / reverb, Master FX, Sidechain, the step-drummer) or press or release **Shift** mid-turn, until you leave it still for **one second**; then it follows the screen. Each knob on its own: one you were not touching does what the new view says at once. Clear is not held (Clear + knob acts at once). The held knob's light stays as it was before the change (colour and brightness); the others show the new view. Saved in the settings. |
| **K1 / K2** {YB} | **velocity → amplitude / velocity → filter**: from 0 (off, the default: as the original) to 127, for Synth 1 / 2 and the own synth of MIDI 1 / 2. **K1** gives velocity to the volume of patches that have none (amp velocity at 0): to the right, soft notes sound quieter (at the maximum, about 22 dB between velocity 20 and 120). **K2** gives velocity to the filter frequency of patches with no velocity in their matrix: hard notes brighter (on Synth 1 / 2 it takes the matrix's last free slot). On the own synth they work while its velocity source (page 6, K1) is at 0: soft notes quieter and darker. A patch that already uses velocity does not change. Their LEDs white, brighter the higher; saved in the settings. |

- Patch flip always goes out on its MIDI track's channel.
"""),
"advanced-setup": ("Advanced Setup view",
    "Open it as on the original. Besides its stock settings (master compressor, etc.):", f"""
- **Duplicate** = mode of the MIDI Thru jack {B}: Thru (dim red, DIN In by hardware) → Out 2 (green) → **Merge** (yellow: DIN In + the device's MIDI) → **Filter** (blue: DIN In without the channels the device listens to). No SysEx in Merge / Filter. Saved in the settings.
- **K1 = the pads' velocity curve** {XB} (in the RCs; the beta has no curve: K1 / K2 of the [Setup view](#setup) are the global velocity): −8 to +8 (2 clicks a step); the centre (0) is the original response, the default. **To the right, more sensitive** (soft hits sound louder); **to the left, harder** (you have to hit harder). While you turn it, the pads show the number (green to the right, orange to the left, white at the centre) and **Velocity** lights for 1.5 s. It applies to every pad in every view; fixed velocity (Shift + Velocity = 96) does not change. Saved in the settings.
- **Pad 23 = USB merge** {XB}: what comes in on the **DIN In** (a keyboard on a MIDI cable) also goes out over **USB** to the computer, together with the device's own MIDI. Green on, dim off; saved in the settings. With Clock Tx on, the DIN In's clock and transport are not copied (the computer would get two clocks); SysEx is not copied; what comes in over USB is not sent on.
- **K3 = external input gain** {YB}: **0 to +24 dB** (2 clicks per dB); 0 = as the original, the default. Raises the maximum level of what comes in through the audio inputs (MIDI 1 / 2's in the Mixer), also what reaches the own synth and the granular; with a lot of gain it clips. While you turn it, the pads show the dB for 1.5 s and K3's LED is brighter the more gain. Saved in the settings.
- **Pad 24 = USB → MIDI Out / Thru** {YB}: on, what comes in over **USB** (the computer) also goes out of the **MIDI Out / Thru** jack: the computer plays another device through the Tracks. Off (the default), as the original. Green on, dim off; saved in the settings.
- **Pad 22 = delayed save** {ZB}: off (the default), Save saves at once, as the original. On, saving with the sequencer running waits until you stop, so the clock does not stumble ([what happens while it waits](#guardado)). Green on, dim off; saved in the settings.
- The master compressor's attack / release are set in the Sidechain view, K7 / K8.
"""),
"synth-nota": ("Synth 1 / 2 track view (Note, Velocity, Gate)",
    "Press **Synth 1** or **Synth 2**. The pads play the synth as always.", f"""
- **Pressing the same button again** (with its view on screen) opens the synth's **source view** (2.3).
- **Synth 1 + Synth 2 together** (hold one, press the other) opens the **split keyboard** {B}; {NB} **any pair of note tracks** (Synth 1, Synth 2, MIDI 1, MIDI 2: hold one button and press another):
- the top two rows play the track you held first and the bottom two the other one, each with its scale, octave, velocity and colours (in RC2: Synth 1 always on top);
- the knobs and Octave are those of the track you pressed first; a drum button does not open the split keyboard;
- {XB} **hold a track button** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) with the split keyboard open: while you hold it, **the 8 knobs (and their lights) are that track's**; let go and they go back to the first one;
- any track button ({XB} a short tap, no knob turned) or view button closes it (held notes are released); Play, Record, Octave and Shift do not.
- The macro knobs work as always; their destinations can be edited on the device (source view, pad 32).
- **Velocity view, Shift + a step pad** {XB} (Synth 1 / 2 and MIDI 1 / 2): that step **lets go of the automation**: no lane plays there and the parameters the automation had moved go back to **the project's values** *(since RC4.02; before, to their knob's position)*: on Synth 1 / 2, the macros of the patch as the project saved it (or as it was loaded: turning knobs afterwards does not count); on MIDI 1 / 2, the own synth saved with the project (a project without it: its defaults). A knob turned by hand after the automation stays where you left it. Again = off. With Shift, in the Velocity view, the step pads are yellow and the marked ones red; on the 17-32 page, steps 17-32. Saved with the pattern. {YB} With Shift, the steps **keep their colour** and only **the ones with automation are yellow** (the marked ones, red); **Shift + a yellow step** does not mark it: it **puts its automation values on the knobs and into the sound** until Shift is let go, and letting go puts everything back as it was (Shift + any other step marks or unmarks it as always); meanwhile **the knobs it moves light yellow**, as bright as their value. {YB} **Clear + a step** in the Velocity view (with or without Shift; Clear first, since Shift + Clear is the metronome) **erases that step's knob automation** and keeps its notes, its mark and the level / pan / send automation.
- **Sweep between two steps** {YB} (Synth 1 / 2 and MIDI 1 / 2): in the Velocity view with Shift, **hold a yellow step and press another yellow step**, in either order: every lane with a value at both becomes a straight line between them, on the steps in between (one value a step, what the playback reads). The two ends do not change; a lane with a value at only one of them is left alone. With a step without automation as the second one nothing happens. It is the gesture of the drums' ramps.
- **Snapshot of the macros into a step** {YB}: in the track view (Note), **Record held + a step pad** (pads 1-16; with 17-32, steps 17-32) writes into that step the **macros that are not where the loaded patch keeps them** (where Clear + Synth would put them back), each into its lane. The step keeps its notes and Record stays as it was. Mixer and FX are left alone (scenes already keep them). {YB} While you hold the step, it lights **yellow**.
- **Shift + a key = latch** {XB} (Synth 1 / 2 and MIDI 1 / 2, Note and expanded Note view, no step held): the note sounds and **keeps sounding when you let go of the pad**; the **next press of that note** (on any pad that has it, with or without Shift) stops it, and that press does nothing else. **While Shift is held, the keys of the latched notes light bright teal**; the other keys keep their colours (without Shift, a sounding note lights white as always). *(Up to Beta 3.39, with Shift the keys lit yellow and the latched ones green; in Beta 3.40, no colours.)* With the **arpeggiator** on, the latched notes stay in the arpeggio: an **arpeggio latch**. **Clear + the track's button** lets go of all its latched notes (and its latched chords). **Shift + a step** (Note view, pads 1-16) with notes latched on the track: **the latched notes are written into that step** (notes already there are not repeated; up to 6 a step; one step long, velocity 100); while Shift is held with notes latched, the step pads light **yellow** (in {YB}, not: the steps keep their colours and the step being written lights **teal**, the latch colour, while it is held, until you let go); with nothing latched, Shift + step is the stock one. On the chord screen, **Shift + a root** latches the whole chord (below). Not on the sample picker (Shift + pad already does something else there); not saved.
- **Chord screen** {XB} (Synth 1 / 2 and MIDI 1 / 2, only in the **expanded Note view**: Note twice): **Shift + pad 8** turns it on and off (with Shift pad 8 is yellow, green with the screen on).

| Pads | What they do |
|---|---|
| Row 1 | The chord type: major, minor, 7, m7, maj7, sus4, dim, aug. **Shift + pads 1-7**: sus2, 6, m6, add9, 9, 7sus4, fifth (with Shift the row yellow; the chosen one white) |
| Pads 9-12 | The inversion: root position, 1st, 2nd, 3rd (blue; the same again = root position) |
| Pad 13 | Open voicing: the second note an octave up |
| Pad 14 | The root added an octave down |
| Pad 15 | Diatonic: the chord made of thirds of the project's scale (the custom one and Jankó too): 3 notes, 4 when the type has 4 or more |
| Pad 16 | {YB} **Inverse chord**: the chord mirrored downwards from the root, which sounds as the highest note (C major → C A♭ F = F minor; C minor → F major; C7 → Dm7(♭5)). Notes out of the scale fit it as they sound. On the RCs, pad 16 is still the chord latch |
| Rows 3-4 | The roots: the same notes as the Note view's keyboard (scale, root, Octave, Jankó). While you hold the pad its chord sounds, up to 6 notes, with the pad's velocity |

- Pads 13-16 green on, dim off.
- **Two chords at once**: the notes they share sound once and go on until the last chord that has them is let go.
- **With the arpeggiator**: the arpeggio goes on with the track muted in the Mixer (that track's sequence stays silent), and it holds up to **6 notes**: if two chords add up to more, those that do not fit stay out and do not come back when the other is let go.
- **The chord changes at once**: change the type, the inversion or a modifier (pads 13-16) while a chord sounds (held or latched) and the new chord sounds without pressing the root again: the notes that leave stop, the new ones sound and the ones that stay keep sounding. The **arpeggiator** follows the change too (its arpeggio goes on with the new notes).
- **Shift + a root = chord latch**: the whole chord keeps sounding after you let go of the pad, until you **press that root again** (which only stops it), **Clear + the track's button** or the screen goes off; several can be latched at once and they follow the type and modifiers. With Shift, its root lights **bright teal**. In the Note view, **Shift + a step** writes its notes into that step. Pad 16's latch is as before.
- What you play sounds and is recorded with Record as **plain notes of the pattern**: it plays back the same without the chord screen. With the **arpeggiator** on, the chord is arpeggiated from one finger.
- Each track's type and modifiers are **not saved** (lost at power-off).
- On MIDI 1 / 2 in the sample mode, the expanded Note view stays the sample picker.
"""),
"escalas": ("Scales view and custom scale",
    "Press **Scales** as always (root and stock scale); **Shift + Scales** for the custom scale.", f"""
- **Shift + Scales** opens the Scales view with the **custom scale editor** {B}; with Shift held the Scales button shows yellow. Scales again, Shift + Scales or another view close it. {XB}: **Scales twice** = Shift + Scales (with the Scales view on screen, Scales opens and closes the editor).
- **The editor's keyboard** is two octaves of a piano from the **root** (the Scales view's, picked as always out of the editor): row 4 = the white keys of the first octave (root, +2, +4, +5, +7, +9, +11, +12), row 3 = its black keys; rows 2 / 1 = the second octave (+12 … +24).
- **Pressing a key** adds or removes it (up to **7**). The highest one pressed is the **period**: the root of the next iteration (not necessarily the octave); the others are the scale's notes. Colours: root white, notes green, period blue, free keys dim.
- **On the note tracks** (Synth 1 / 2, MIDI 1 / 2) every row of pads is **one iteration**: its notes and the period note at the end, like the octaves of a stock scale. With **4 notes or fewer**, **two iterations a row** (one in each half). Octave ▼ / ▲ move one row.
- The custom scale also drives **which notes of the sequence light up**, the quantising and **random-mutate** (another note of the same iteration).
- **Picking a stock scale** (pads 17-32 out of the editor) switches the custom scale off; the keys are kept: going back to the editor switches it on again. While it is on, no stock scale shows as selected.
- Saved **with the project**; a new project starts without a custom scale.
- **Jankó** {XB}: in the editor, **Shift + pad 8** (top right; yellow with Shift) turns on the **isomorphic Jankó layout** (pad 8 teal while on): on the note tracks every column goes up a **whole tone** and the rows come **in pairs**, as on the stock's chromatic keyboard: the lower one starts on the Scales view's **root** (with root C: C D E F♯ G♯ A♯ C D) and the one above is **a semitone lower** (B C♯ D♯ F G A B C♯). Every chord type has the same shape in any key. The **root** pads show in the stock's root colour. All 12 notes are there: the notes that sound light on their pads and random-mutate picks any of the 12 of its octave. **Octave ▼ / ▲: a tap = a semitone; held for about half a second = an octave** from where it was (Shift + Octave still transposes the pattern an octave). The same pad again, a key of the editor or a stock scale turn it off. Saved with the project. On the RCs, in the expanded Note view the upper pair is the lower one an octave up and **Shift + pad 24** turns on the earlier layout (every row a semitone above the one below). {YB} **One layout, Shift + pad 8:** in the expanded Note view the upper pair **repeats** the lower one and pad 24 does nothing; a project saved with either earlier layout opens with this one. **Each pair moves on its own:** in the expanded Note view, with a key held, Octave moves **only the pair the key does not belong to** by a semitone (held for about half a second, an octave from where it was); the key keeps sounding. With keys held in both pairs nothing moves. With no key held, in the Note view and on the chord screen, Octave moves both. The distance between the pairs is not saved: it goes back to 0 at power-off. {YB} **Keys held in rows 2 and 4** (at least one in each, none in rows 1 / 3): Octave moves **only rows 1 and 3** (the upper row of each pair), a semitone a tap, an octave held; not saved either.
"""),
"synth-fuente": ("Synth source view",
    "With the Synth 1 / 2 view on screen, **press its button again** (*since RC4*: or **Shift + Synth 1 / 2** from any view). Any button closes it.", f"""
### Pads 25-30: the source
| Pad | Source of the synth's noise |
|---|---|
| 25 | Noise (normal) |
| 26 | Audio input 1 |
| 27 | Audio input 2 |
| 28 | Input 1, phase inverted |
| 29 | Input 2, phase inverted |
| 30 | Opens the synth's **step-drummer** (below) |

- The patch needs some noise level (CC 56) for the source to be heard. The source is saved with the project.
- If Setup routes the reverb / delay returns through strips 3 / 4, that signal is what reaches the synth.
- {YB} No external source: pads 25-29 pick no source; the step-drummer is on **pad 32** and the macro editor on **pad 26** (below).

### Pad 32: editor of the macro knob destinations {B}
Every macro knob has 4 slots; every slot, a destination, a span of the travel (start and end) and a depth.
1. **Pad 32** (teal) = editor on; the knobs no longer move the macros.
2. **Turn a knob** to pick its macro (white LED); the first turn changes nothing.
3. The knob changes the current field; **Octave ▼ / ▲** = next / previous field: slot (1-4, yellow) → start (green) → end (amber) → destination (white = CC; light blue, magenta, violet = NRPN of banks 0, 1, 2) → depth (teal positive, red negative). The pads draw the number.
4. Any pad releases the macro; pad 32 turns the editor off.
- The destination walks first the 31 parameters with a CC (by number), then the 39 that only have an NRPN. Changes sound at once; to keep them in the pack, save the patch (Preset view).

### Pad 30: the synth's step-drummer
The step-drummer view is the MIDI tracks' one ([step-drummer view](#step-drummer)): pads 1-16 steps, 17-24 = **macro 1-8** as destination, K1-K8 = the 8 step pairs. Each pair's value is the macro's position, written as automation; an empty pair starts at 0 {B} (it started at the macro's present position).
- {B} Play and Record no longer close the synth's step-drummer; if you go to another view, **pressing Synth 1 / 2** opens it again (until you close it with pad 30).

### Section pages, Macros 2 and macro slots {YB}
**Pads 1-8** pick what the synth's 8 knobs move (the picked one bright, the others dim; the row hides while the step-drummer or the macro editor is open). Pad 1 is in the synth's colour; the others use the page colours of the MIDI 1 / 2 own synth.

| Pad | Page | K1-K8 (with Shift) |
|---|---|---|
| 1 | **Macros** | The 8 macros as always (their LEDs in the synth's colour); Shift + pad 1 = Macros 2. |
| 2 | **OSC 1** | Semitones (pitch bend), cents (portamento), wave (wave interpolate), pulse width, virtual sync, density (density detune), —, osc 1 level (noise level) |
| 3 | **OSC 2** | Semitones (pitch bend), cents, wave (wave interpolate), pulse width, density (density detune), ring mod level, virtual sync, osc 2 level |
| 4 | **VCA-VCF-FX** | Env 1 attack (sustain), Env 1 release (decay), Env 1 velocity (pre-FX level), Env 2 → frequency (key tracking), frequency (filter type), resonance (drive), LFO 1 rate (drive type), distortion level (distortion type) |
| 5 | **Mod sources** | Env 2 attack, decay, sustain, release (Env 3 the same); LFO 1 rate (slew), LFO 1 wave (phase), LFO 2 rate (slew), LFO 2 wave (phase) |
| 6 | **Mod matrix** | K1 = the slot (1-20), K2 source 1, K3 source 2, K4 destination, K5 that slot's depth |
| 7 | **FX** | Chorus level (type), rate (rate sync), feedback (mod depth), delay (distortion compensation); EQ bass frequency (treble frequency), bass level (treble level), mid frequency, mid level |
| 8 | — | Nothing. |

- {YB} **The same layout as MIDI 1 / 2's own synth** (pads 2-6, each page with a Shift layer: hold Shift and the knobs move what is in brackets; a knob with nothing there is dark).
- {YB} **Colours by family**, the same on both synths: envelopes and what they modulate **pink**, LFOs and what they modulate **violet**, VCA **yellow**, VCF **gold**, FX **lemon** (the EQ **lime**); the oscillator knobs in the page's colour. Brighter the higher the value. A type knob (wave, filter type…) moves slowly, one value every few clicks.
- {YB} **Mod matrix:** K1 white; **each source and destination has its own look** on K2-K4: Direct white, mod wheel / aftertouch / expression white in dimmer steps, velocity / keyboard teal, LFO + violet, LFO ± light violet, the envelopes pink in three steps; destinations: pitch in OSC 1's colour, virtual sync in OSC 2's, pulse width white, levels yellow, filter gold, LFO rates violet, envelope decays pink. K5 (depth) in the destination's colour to the right, its light shade to the left, dim at the centre. **Pads 9-24 = the slots** (1-16; while 17-20 is picked, those): in use = its destination's colour, free = dim white, the picked one white; a tap picks it.
- The picked page **stays on the synth's knobs in its other views** (Note, Velocity, Preset…) until you pick Macros again (pad 1). Not while the step-drummer is on screen.
- These knobs change the project's sound (saved with it; to keep it in the pack, save the patch in the [Preset view](#synth-preset)). They are not recorded as automation: only the macros are.
- **Clear + knob**: on Macros, the original's (left clears its automation, right the default value); on the other pages, nothing.
- The **macro editor** moves to **pad 26** and the **step-drummer** to **pad 32**; pad 30 does nothing.

**Macros 2 (Shift + pad 1):** 8 more knobs, each one straight to one synth parameter. An assigned knob lights with its value; a free one is dark. They are saved with the project.

**Two destinations per Macros 2 knob** {YB}: like the macros' slots: turning a Macros 2 knob, for 2 s **pads 1 / 9** show its two destinations (bright = set, dim = free); **pad 9 held + that knob** picks the second (pad 9 white) and **Duplicate + knob** on a section page writes it there. The knob moves both, each to the same place in its range (the first time, the second jumps there). **Clear + pad 9** while the pads show removes the second; pad 1 held + knob, both. Saved with the project.

**Macros 2 automation** {YB}: recording while playing, turning a Macros 2 knob records its movement into the pattern (two values a step: at its start and its middle); with a **step held**, the knob writes that step. **Clear + knob left** = clears its lane; **right** = back to the patch's value. The lanes are saved with the project; copying, clearing and Nudge of a pattern carry them. {VB} **One value a step** (at its start; the middle one is gone): it makes room for the names of the 128 samples. Macros 2 lanes saved with RC6 or Alpha 7.42-7.59 are not read: the project loads without them.

**Assigning a parameter to a macro or to Macros 2:**
1. *(For a macro.)* On Macros, move the macro's knob: for 2 s **pads 1 / 9 / 17 / 25** show its **4 slots** (bright = in use, dim = free). **Hold one of those pads and turn the macro's knob**: that slot is picked (the pad white; the knob moves nothing).
2. Open the parameter's page (pads 2-8) and do **Duplicate + its knob**:
   - with a slot picked, the parameter becomes that slot's destination, over its whole range (whatever the slot held is replaced); that macro's knob blinks **white**;
   - with no slot picked, or when the parameter cannot be a macro destination (an oscillator's wave, for instance), it goes to the first free knob of **Macros 2**, which blinks white;
   - with no room, the knob you turned blinks **orange**.
- **Clear + slot pad** (while the slots show) frees that slot.
- **Pad 1 held + knob**, with Macros 2 on the knobs (or with Shift), frees that Macros 2 knob (it blinks **red**).
- To fine-tune a slot's start, end or depth, use the macro editor (pad 26).
- Duplicate + knob also works in the synth's other views while its section page stays on the knobs.
"""),
"synth-preset": ("Synth 1 / 2 Preset view",
    "Press **Preset** with Synth 1 / 2 selected. The pads pick a patch as always (4 pages, the pack's 128 patches).", f"""
| Gesture | What it does |
|---|---|
| Patch colours | *Since RC4.10*: the original's, the patches in the track colour and the chosen one white (RC2 to RC4.08 used the voice mode's colour: its card reads sometimes loaded the initial patch). |
| {YB} Colours by **category** | Each patch in the colour of its **Components category**: Arp teal, Bass steel blue, Bell light blue, Classic amber, Drum orange, Keyboard pale lime, Lead yellow, Movement violet, Pad blue, Poly green, SFX red, String peach, User sand, Voc lavender; None = the track colour, **empty slot dim white**, the chosen one white. The card is read on entering the view, on a new page or pack and after a save or a copy, never on a patch tap. |
| **Clear + pad**, **Clear + the same pad** within ~5 s {B} | **Saves** the patch as it sounds (knobs, received MIDI, macro destinations) into that slot. The first touch asks (blinks white); another pad moves the question *(writes to the card)*. |
| {YB} **K1** while it asks | Picks the **category** to save (None, Arp, Bass… Voc; 4 clicks each; it starts at the patch's own): K1 and the slot in its colour, the other knobs dark and inactive. Confirming saves it with that category. |
| **Duplicate + pad A + pad B** (same pack) | Swaps the two patches. |
| **Duplicate + pad A**, load another pack, **Duplicate + pad B** | Copies patch A over B in the other pack (A's pack does not change); B may be empty *(writes to the card)*. |

- The original cannot save patches from the device. The saved patch keeps the name of the one that was loaded.
- Not in the internal memory's pack (read-only for the mod): the Save LED turns red.
- **Patch morph** {YB}: in the Preset view, **hold two to four patches** for 0.4 s (or hold them + Duplicate): the **morph view** opens and moves from one held patch to the next, in pad order. Only the knobs work: **K1** = the position along the chain; **K2** = square LFO (depth); **K3** = the rate of both LFOs ({YB} bipolar: right free, up to ≈ 75 % of the old top speed; left synced, 1/16T to 8 bars); **K4** = random-step LFO (depth; a new value every half cycle); **K5** = the **slow morph**'s destination; **K6** = its length (fully left, at once; then ¼ to 32 bars of the project's tempo: further right, longer); **K7 / K8** = envelope (depth / time); **K8** also smooths both LFOs (further right, slower changes). The depths to the right go towards the chain's end. **Slow morph:** turn K5 and leave it for half a second: the sound moves from K1 to K5 over K6's time and, once there, K1 takes K5's value; turning K5 again re-aims from where the sound is; turning K1 stops it there. **K1 and K5 in colour:** patch 1 red, 2 yellow, 3 green, 4 blue, with shades in between. **Clear + knob** = 0 (Clear stays in the view); **Clear + the track button** = every knob to 0. **Pads 1 / 8** = the envelope from the top, **held while you hold them**; K8 sets only the fall (on Synth 1 / 2, since Beta 5.56, the attack reaches the whole patch at once). **Pad 32** (red) = out. **Preset** = the patches, the chain's in white: a tap loads that patch and leaves; holding 0.4 s = a new chain with the knobs as they are. The morph keeps going in the other views; the **track button** brings the morph view back (from it, to the Note view). **One morph at a time:** holding patches for 0.4 s in another track's Preset view opens that track's morph and stops the previous one (its sound stays where it is); a tap on another track only loads that patch. Continuous parameters blend; type parameters (wave, algorithm, mode…) take the nearest patch's. {YB} On Synth 1 / 2 the whole patch moves (oscillators, mixer, filter, envelopes, LFOs, macro destinations) except the keyboard octave, and the oscillators without steps. Nothing is saved.
"""),
"midi-preset": ("MIDI 1 / 2 Preset view",
    "Press **MIDI 1** or **MIDI 2**, then **Preset** (*since RC4*: or **MIDI 1 / MIDI 2 again** with its Note view on the screen, or **Shift + MIDI 1 / 2**). Besides the stock templates, the track's own synth lives here.", f"""
- **External keyboard** *(since RC2.08)*: notes coming in over MIDI (USB or DIN) on the channel of MIDI 1 / 2 **play its own synth** (before, they were only recorded); they are not sent again to the MIDI out.
- **Patch morph** {YB}: as in the [Synth 1 / 2 Preset view](#synth-preset), with the own synth's slots (engine on; its 8-operator FM too). Here the morph view sits over the Preset view: **Preset** switches between the morph and the slots.
### Pads
| Pad | Function |
|---|---|
| 1-5 | Engine knob page: 1 VCA-VCF, 2 OSC 1 (granular in that engine), 3 OSC 2, 4 **sequenceable knobs** ({XB} **Shift + pad 4** = non-sequenceable knobs), 5 modulation. {YB} **Pad 1 = sequenceable knobs** (Shift + pad 1 = non-sequenceable), 2 OSC 1, 3 OSC 2, **pad 4 = Filter / VCA**, 5 modulation (pads 1 and 4 swap places). **Clear + the pad** {B}: that page's values (with and without Shift) back to their defaults. {XB}: a tap keeps the page; **holding the pad ½ s or more** = that page only while you hold it (the previous one comes back on release). |
| 6 | {NB} **Mod matrix** (light blue; see “Mod matrix”). **Clear + pad 6**: every source off. |
| 9-24 | **Own-synth patches** {B}: see below. |
| 25 | **CC editor** of the MIDI macros ([CC editor](#midi-cc)). |
| 26 | **Patch flip**: every note of the track goes out as a Program Change (on the track's channel; if that is a synth's or the drums' channel, also internally). Exclusive with the engine. |
| 27 | Track **engine**: off → amber (line input) → green (oscillator) → orange (VA-drum) → magenta (granular) → teal (sample {B}) → blue (FX sequencer). {XB} With the engine off, the pad shows grey (dim white). {YB} In {YNAME} the FX sequencer is gone: Master FX's step sequencer replaces it ([Master FX](#master-fx)). |
| 28 | One / two oscillators (oscillator and VA-drum). |
| 29 | Chain order: VCA → FX → filter / filter → VCA → FX (in the VCA-VCF page's colour {B}). {YB}: **filter → VCA → FX by default**; on, VCA → FX → filter. A saved project or patch keeps the pad, so its order swaps. |
| **Shift + 29** {B} | **Gate retrigger**: on (green with Shift, the default) = every new note restarts the envelope; off (yellow) = **legato**: with other notes held, a new note only changes the pitch. {XB} It steps through the eight **voice modes** of pad 32 (with Shift, in the mode's colour). |
| 30 | Opens the **step-drummer**; **Shift + pad 30** turns it off. |
| 31 | VA-drum only: velocity scales the pitch and filter envelopes. |
| 32 | {XB} **Voice mode** (a row): see «Voice mode» below. |

### Voice mode (pad 32) {XB}
{YB} Pad 32 (and Shift + pad 29) only show and work with an engine that uses them (oscillator, FM, VA-drum, sample); with no voice, VCA / VCF / FX only, granular or the FX sequencer they go dark. With the engine on, **a touch on pad 32** opens the voice modes on **pads 17-24** (modes with the same name share a colour) (the current one bright, the others dim; pads 9-24 do not load patches meanwhile); touching one picks it; pad 32 again (or leaving the view) closes it. Pad 32 always shows the mode's colour. With the row open, **K1 = the glide's amount** (teal: its time; fully left, no glide; up to about 2 s) and **K2 = the unison's detune** (blue; up to ±50 cents between the outer voices). The mode, the time and the detune are saved with the own-synth patch and with the project.

| Pad | Mode |
|---|---|
| 17 (green) | **Retrigger**: every new note restarts the envelope. |
| 18 (yellow) | **Legato**: with other notes held, a new note only changes the pitch. |
| 19 (teal) | **Glide**: like legato (with other keys held the gate is not restarted), but the pitch **slides** from the held note to the new one (K1 = the amount: the glide's time). A note played with none held starts at its pitch and restarts. In the oscillator (one or two), the VA-drum and FM; the sample mode and the granular do not slide. |
| 20 (green) | **Uni retrig**: the voices (4; in FM 6, or 3 with both tracks in FM) play the same note, spread symmetrically by K2; every new note moves them all and restarts the envelope; they sound until every note is let go. In the oscillator (one or two), the VA-drum and FM; in the sample mode, one voice. |
| 21 (yellow) | **Uni legato**: the unison like legato: with other keys held, the voices only change pitch (without restarting the gate nor, in FM and the VA-drum, their own envelopes). |
| 22 (teal) | **Uni glide**: the unison sliding only from a held note to another (legato); a note played with none held starts at its pitch, with no glide, and restarts the envelope. |
| 23 (violet) | **Uni always-glide**: the unison always sliding from the previous note to the new one, even after every key was let go (then the gate restarts); with other keys held, the voices only change pitch. |
| 24 (magenta) | **Poly**: In the **oscillator** (one or **two oscillators**; the supersaw too), the **VA-drum**, **FM** and the **sample mode** (stereo too), **up to 4 notes at once** (in FM, up to 6), each with its own velocity; the envelope, the filter and the effect are the track's and every new note restarts them; letting go of a note while others are held silences it and the last one rings through the release; one note too many takes the oldest one's voice. **In the VA-drum** every hit has **its own pitch and level envelopes and its own noise**: a new hit does not restart the earlier ones and letting go of the note does not cut the hit (the filter is still the track's). **In FM** every note has its own four operators with their envelopes and its own noise, and rings through its release even if you play others; **6 FM voices between the two tracks**: a track alone has 6; with MIDI 1 and MIDI 2 both in FM poly (or unison), 3 each. In granular, one voice. *Since RC4*: each voice is turned down by how many are sounding (one or two notes, the same; four, at 0.71; six, at 0.58), so chords do not clip; **poly is the mode of a project that never chose another**; and when the DSP is about to run out of time (many FM voices with long releases), **the quietest voice already ringing out is switched off** (or, with none, the oldest held note) before any rattle is heard; then it plays with the voices that fit and tries one more every 2 s (the unison modes too, which follow the same level rule). While two or more voices sound, **Synth 1 and Synth 2 do not lose voices** to the time they take (the device used to drop its own when short of time: they went silent until the chord was let go); when time really runs out, the own synth's voices are the ones switched off. |

How many voices each mode gives, the chord level and the voice limiter when the DSP is short of time: [Own-synth voices](#midi-voces).

### Jump sequencer {YB}
A MIDI track can move another track's pattern: instead of sounding, its notes make that track **jump to the step they indicate**.

- **Pointing (step flip)** {YB}: **pad 26** opens and closes the **flip view** (pad 26 white while open; the mode does not change; it closes by itself when you leave the view and when the engine row opens). On **row 3** you pick the mode, one or the other: **pad 17 = patch flip (PGM seq)**, in pad 26's usual colour; **pad 18 = step flip**, in the target track's colour; the one on bright, the other dim; **tapping the one on turns it off**. With step flip, **row 2** is the eight tracks, in the order of their buttons and in their colours (the track's own dark, the target bright): a tap changes the target. Turning step flip on without picking a target uses **the last target** (Synth 1 from the factory). With the view closed, in step flip **pad 26 blinks** in the target's colour. (Pad 19 is kept for a future morph mode.)
- **Jumps or an engine:** pointing turns the track's engine off, and turning an engine on stops pointing: only one of the two at a time.
- **While pointing, the track plays no notes:** not on its engine, not over MIDI, not on a shared channel. Each of its notes, from the sequencer, the pads or the arpeggiator, is a jump: it lands on the note's own step and the other track goes on from there.
- **Several notes on a step** {YB}: the jump goes to one of their steps **at random**, each with the same chance; every loop picks again. The same with several pads played within one step.
- **Which step:** in its Note view, **pads 17-32 are steps 1-16** and with **Octave ▲ steps 17-32**; in the **expanded Note view the 32 pads are steps 1-32 in order**. When it starts pointing the track goes to steps 1-16, and Octave only moves between 1-16 and 17-32: the Octave that cannot move any further goes dark, both in the expanded view. The scale and the root change nothing: while you see that track, its keyboard is a Jankó layout with a different note on every pad, and the other tracks keep theirs.
- **Everything about a step still applies:** probability, 1 in N, random-mutate. A track muted in the Mixer makes no jump.
- **Pads and other speeds:** a pad while playing jumps on the other track's next step; a slower track waits for its next step. **Stopped, a pad sounds that step of the other track** while you hold it, with no jump (on the drums, its hit with the step's sample flip or, without one, the chosen sample; an empty step is silent). With Record, pads are recorded and jump when played back.
- **Same length:** if the other track and the MIDI track have the same length, a jump is only noticeable the first time: on the next passes the other track is already on that step. To hear it on every pass, use different lengths or two jumps in the pattern: one to move it and one to bring it back.
- A step outside the pattern's first / last plays once and the pattern ends as usual. MIDI 1 and MIDI 2 can point at the same time. **Saved with the project.**

### Own-synth patches (pads 9-24) {B}
- 16 slots per page; **Octave ▼ / ▲** = 4 pages (64 slots per pack, shared by MIDI 1 and MIDI 2); {XB} **8 pages, 128 slots**.
- **Touch** = load (the tonic sounds while you hold the pad; {XB}: **Shift + pad** = load without the sound). **Clear + pad** twice = save. {YB} **Duplicate + an empty slot** = save there at once. **Duplicate + A + B** = swap; **Duplicate + A**, another pack, **Duplicate + B** = copy to another pack (Duplicate yellow while one is waiting).
- Colours: dim peach = has a patch, bright = the last used, violet = empty. {YB}: each patch in **its engine's colour** (the pad 27 row's; FM violet; {YB} wavetable sand), bright = the last used; **empty = dim white**.
- A patch stores the whole engine: chosen engine, oscillators, order, every value and the step-drummer setting *(writes to the card)*.
- **Clear + the track button** {B} puts every engine value back to its default (the chosen engine stays; {XB}: the FM's too, and the matrix keeps its destinations with the amounts at zero).

### The engines (pad 27)
- **Choosing the engine** {XB}: a tap on **pad 27** opens the **engine row** on **pads 17-23**: off (white), line input, oscillator, VA-drum, granular, sample and FX sequencer, in their colours; the current one bright, the others dim. {YB}: **pads 17-24** = no voice (white), VCA / VCF / FX only (the line input), oscillator, oscillator VA-drum, oscillator wavetable (sand), sample, granular and FM; **the FX sequencer leaves the row: it is pad 31** with «no voice» (dim blue; a tap turns it on, bright, and the row keeps showing «no voice»; another tap turns it off). Tapping one picks it and the row stays open; **pad 27 again** closes it and the patch list comes back (pads 9-24, which load nothing meanwhile). Shift + pad 27 still steps to the next engine (before RC4, every tap of pad 27). {YB} In {YNAME} the FX sequencer is gone: Master FX's step sequencer replaces it ([Master FX](#master-fx)).
- **Wavetable** {YB} (sand, pad 21): the oscillator reading a table of up to 9 frames, for both oscillators; **K3** of OSC 1 / OSC 2 = the position (in Beta 5.24-5.26, K7), K7 of OSC 1 = LFO → position, Shift + K3 = envelope → position, SHAPE (K4) = warp. While it plays (with the engine row open too), **pad 7 held** = the stock's 16 wavetables (a tap fills the table; **Shift** + a table = only the frame the position (K3) points at, with the same frame of that table) and **pad 8 held** = the pack's samples (Octave = page; a tap puts a cycle of the sample **in the frame the position points at**). Every tap on a list sounds the tonic until the pad is let go. Pad 27 shows sand. {YB} **Clear + pad 7** = the frame the position (K3) points at goes back to its table's (the stock table it had, or the starting one), with the tonic. **Warp** (SHAPE away from the centre): far less aliasing on high notes; in exchange, at the ends it sounds a little duller.
- **Line input** (yellow): the track's audio input (line 1 on MIDI 1, line 2 on MIDI 2) goes through the VCA-VCF; the track's notes trigger it.
- **Oscillator** (green): morph sine → triangle → saw → square, SHAPE, second oscillator (pad 28) with FM, ring, sync and bitwise modes; two notes = paraphony (with one oscillator, {B}: the last note has priority and releasing it goes back to the previous one).
- **VA-drum** (orange) {YB} **more percussive:** the pitch envelope reaches about 4 octaves (kicks and toms with a drop), each hit has a **click** that grows with the velocity, and **WAVE towards its square end** gives a **metallic** source (six detuned squares: hats, cowbells, cymbals); the Hacks bank and the VA-drum example patches are tuned to it. As before: one-shot VCA, decay envelopes for pitch (Sustain knob) and filter (Release knob), white noise (LFO speed) and random values instead of the LFO.
- **Granular** (magenta): up to 16 grains from a pack sample or the capture (page 2, next section).
- **FX sequencer** (blue): the track's step-drummer triggers the slots of Master FX's bottom row (6.1). {YB} In {YNAME} the FX sequencer is gone: Master FX's step sequencer replaces it ([Master FX](#master-fx)).
- **FM** (violet) {XB}: **pad 24** of the row: a 4-operator FM synth, a variant of the oscillator, with 16 algorithms (classic, percussive, bells and strings) and its knobs on **page 7** (chapter «4-operator FM»).
- The track keeps sending its MIDI with any engine.
"""),
"midi-voces": ("Own-synth voices: polyphony and the voice limiter",
    "With the MIDI 1 / 2 own synth on, **pad 32** of its [Preset view](#midi-preset) picks the voice mode {XB}. With diagrams and every table of engines, knobs, saving and MIDI: [MIDI tracks and voice modes](https://ghillermo.github.io/CIRCUIT-HACKS-RC/voices.html). Here: how many voices each mode and engine gives, how chords sound and what the device does when the DSP is short of time.", f"""
### How many voices
| Voice mode | Engine | The track's voices |
|---|---|---|
| Retrigger, legato, glide | all | 1 |
| Poly | oscillator (one or two, the supersaw too), VA-drum, sample | **4** |
| Poly | FM | **6**; with MIDI 1 and MIDI 2 both in FM poly (or FM unison), **3 each** |
| Uni retrig, uni legato, uni glide, uni always-glide | oscillator, VA-drum, FM | the poly ones (4; in FM 6 or 3), all on the same note, spread by K2 (with pad 32's row open) |
| Unison | sample | 1 |
| All | granular | 1 |

- That is **each track's maximum**: MIDI 1 and MIDI 2 have their own; only the FM voices are shared between the two.
- **One note too many** (every voice busy) takes the voice of the track's oldest note, with a 2 ms fade.
- **A released note keeps its voice** while its release rings: with long releases the voices fill up even when you play single notes, and the next note takes the oldest.
- In poly the envelope, filter and effect are the track's: every new note restarts them. In the VA-drum and FM every voice also has its own envelopes and noise, and rings through its whole release.

### Chord level
Each voice is turned down by how many are sounding, so the sum does not clip: **1 or 2 notes, full level; 3, at 0.82; 4, at 0.71; 5, at 0.63; 6, at 0.58**. The unison modes follow the same rule. A chord sounds louder than a single note, but not twice as loud.

### When the DSP is short of time: the voice limiter
The DSP computes the audio in blocks, and everything sounding shares its time: the own synth, Synth 1 / 2, the drums, the effects and Master FX. Every own-synth voice takes time; **FM takes the most**, and long releases keep many voices sounding at once. A block that is not ready in time is heard as a **rattle**. To prevent it:
- With **two or more own voices** sounding, the device checks every 2 ms how much time the DSP has left. When it is about to run out, it **switches off one own-synth voice**: the quietest one already ringing out (FM ones before the other engines'); with none ringing out, **the oldest held note**, cut as in a voice steal. At most one voice every 12 ms (every 4 ms when very short).
- Then the track plays **with the voices that fit** (2 at least): a new note first switches off the quietest one ringing out, and the unison uses at most that many. **Every 2 s with no trouble it tries one more voice**, back up to the table's maximum.
- **What you hear:** a long release ending early, or the oldest note of a chord going away when a lot is sounding. How many voices fit depends on the whole project: with Master FX, many drums or Synth 1 / 2 with heavy patches, fewer fit.
- **Synth 1 and Synth 2 do not lose voices to the own synth.** The device has its own limiter for them (when the DSP is short, it switches Synth 1 / 2 voices off); while two or more own voices sound it is not used, and when time runs out it is the own synth's voices that go. With the DSP very short, a new Synth 1 / 2 note may use a voice of its own synth instead of a free one (what the device does under load): a Synth 1 / 2 chord may sound with fewer notes, but it does not go silent.
- With **a single own voice** (the mono modes, or poly with one note) the limiter does not act: the device shares the DSP as always.

### Tips
- For more voices at once: shorter releases, fewer loud operators in FM, or just one track in FM poly (6 voices instead of 3 + 3). {YB} The FM voices are computed by the DSP's **other core**: 6 a track even with MIDI 1 and MIDI 2 both in FM poly (12 in all), and they take no time from the rest; when that core cannot keep up (about 10 FM voices, about 8 with the granular playing), the limiter switches an FM voice off as above. FM sounds 1.3 ms later than the rest, as the granular does.
- If a long chord loses notes, try the patch with a shorter release or a lighter engine (one oscillator, VA-drum, sample).
- The mono modes (retrigger, legato, glide) use one voice: they never reach the limiter.
"""),
"midi-knobs": ("Knob pages of the MIDI 1 / 2 engine",
    "With the engine on, pads 1-5 of the Preset view pick what the 8 knobs do; Shift gives a second layer.", f"""
{YB} **Colours by family** on the knob LEDs (also on Synth 1 / 2): the envelope and what it modulates **pink**, the LFO and what it modulates **violet**, the VCA **yellow**, the VCF **gold**, the effect **lemon**; the oscillator knobs in the track's colour; the type knobs (filter / FX type, waves) keep their per-type colours. In the matrix (pad 6), each destination in its family's colour.

### Page 1 — VCA-VCF
| Knob | Alone | With Shift |
|---|---|---|
| K1 | Attack | Sustain |
| K2 | Release | Decay |
| K3 | Envelope → level | LFO → level |
| K4 | Envelope → filter | LFO → filter |
| K5 | Filter | Filter type (DJ, LP 12, HP 12, BP, notch, LP 24, HP 24) |
| K6 | Resonance | VCA gain (up to +18 dB with saturation) |
| K7 | LFO speed (bipolar {XB}: right free, left synced; 0.2) | — |
| K8 | Effect amount | Effect type (soft, hard, fold, wavefold, ring, comb, chorus) |

### Page 2 — OSC 1 (oscillator and VA-drum)
| Knob | Alone | With Shift |
|---|---|---|
| K1 | TUNE | FINE |
| K2 | SHAPE | MIX OSC 1 ↔ OSC 2 |
| K3 | Envelope → pitch | BITSYNC |
| K4 | Envelope → shape | — |
| K5 | LFO → pitch | — |
| K6 | LFO → shape | — |
| K7 | WAVE (morph); {XB} in the sample mode, the stereo width | — |
| K8 | LFO → morph | Envelope → morph |

{YB} With the oscillator, the VA-drum and the wavetable the page is another (your parameters are kept, only their knobs change):

| Knob | Alone | With Shift |
|---|---|---|
| K1 | TUNE | Envelope → pitch |
| K2 | FINE | LFO → pitch |
| K3 | WAVE (morph); on the wavetable, the position (the frame); in the sample mode, the stereo width | Envelope → morph |
| K4 | SHAPE (on the wavetable, warp) | Envelope → shape |
| K5 | **LFO → FM** | **Envelope → FM** |
| K6 | **LFO → ring** | **Envelope → ring** |
| K7 | LFO → morph | LFO → shape |
| K8 | **LFO → mix** | **Envelope → mix** |

K5, K6 and K8 are new: how much the engine's LFO and envelope move page 3's FM, ring and mix (centre = none, each side one way; Clear + knob = 0). Saved with the patch and with the project.

{YB} **With a single oscillator** (the oscillator or wavetable engine, two oscillators off) K5, K6 and K8 have their own functions, with their own values (turning two oscillators on brings back the ones above with theirs):

| Knob | Alone | With Shift |
|---|---|---|
| K5 | **Sub-oscillator level** (a square one octave below) | Envelope → sub |
| K6 | **Noise level** | Envelope → noise |
| K8 | LFO → sub | LFO → noise |

The levels go from off (fully left; Clear + knob) to the oscillator's; their LED is brighter the higher the level. The depths are bipolar (centre = none). The sub and the noise go through the filter and the VCA, and in poly every voice has its own. Saved with the patch and with the project.

**What SHAPE does on each waveform** (K2; {YB} K4; SHAPE 2 on OSC 2, the same). The knob's centre is the pure wave (on the saw *(since RC4)*, fully left); the envelope (K4) and the LFO (K6) move SHAPE from the knob's position. With WAVE between two waves, SHAPE acts on both at once, each in its own way:

| Wave (WAVE) | SHAPE left of centre | Centre | SHAPE right of centre |
|---|---|---|---|
| Sine (0) | Nothing: the pure wave | Pure | **Wavefold**: the wave is amplified (up to about 8 times fully right) and folds back on itself: more harmonics the further right. *(since RC4)* On high notes the maximum gain drops so as not to alias: about 6.7 times at note 72, 3.9 an octave higher, 2.4 two octaves higher |
| Triangle (42) | *(since RC4)* **Exponential ramps**: sharp peaks and wide valleys, more harmonics the further left (before RC4, nothing) | Pure | **Wavefold**, as the sine |
| Saw (84) | *(since RC4)* The whole travel: fully left a plain saw; towards the right, a **supersaw** of 7 saws (the centre one and 6 detuned ones that get louder and spread apart; fully right, the full supersaw) | Half a supersaw | The full supersaw fully right |
| Saw before RC4 | The ramp bends upwards (rises fast at first, then flattens) | Straight ramp | The ramp bends downwards (starts flat, rises at the end) |
| Square (126) | An ever narrower pulse (down to about 3 %) | Square (50 %) | An ever narrower pulse the other way (up to about 97 %; it sounds like the left one) |

**Less aliasing** *(since RC4)*: the saw, the supersaw's seven saws and the square / pulse are made with PolyBLEP: on high notes the metallic tones that do not belong to the note are gone (about 40 dB less); low notes sound the same. The sine and the triangle without folding do not change. *(Fix in RC4.08 and Beta 5.28)* The pulse at a width other than 50 % (SHAPE off its centre, or the envelope / LFO moving it) had only one edge corrected: now both (note 96: from −22 to −73 dB of aliasing below 8 kHz). {YB} The antialiasing is a **4-sample BLEP** (it was 2): below 8 kHz, at notes 72 and 96, saw and pulse go from about −60 to about −87 dB and the supersaw from −65 to −95; the top end is a little duller (about −2.5 dB at 10 kHz).

### Page 2 — granular
| Knob | Alone | With Shift |
|---|---|---|
| K1 | Pitch ±24 st | Fine ±1 st |
| K2 | Position in the sample | Position spread |
| K3 | Scan (centre frozen) | {XB} **Bipolar**: to the left, the chance of a reversed grain (up to 100 %); to the right, the pitch spread (up to ±24 st). Before RC4: reverse grain probability |
| K4 | Grain size 5-500 ms | {XB} **Stereo spread** (see below). Before RC4: pitch spread |
| K5 | Density 1-16 grains | Window |
| K6 | Scan zone | Note mode: pitch / slicer / stretch {B} |
| K7 | LFO → position | LFO → size |
| K8 | Envelope → position | Source: the capture or a drum's sample {B} |

- **Note mode (Shift + K6):** **pitch** = the notes change the grains' pitch; **slicer** = the sample is cut into 16 slices and each note plays one (note 36 the first one, each note up the next one; it starts again every 16 notes); **stretch** {B} = the notes change the pitch and the stretch from the position (K2) to the end lasts **K3 steps** (1-64) at any tempo, without changing the pitch, aligned with the start of the transport; stopped, the position stays frozen.

- **Stereo granular** {XB}: with **Shift + K4** above 0, each grain goes to one side at random, further apart the higher it is; the **track's pan** (Mixer) sets the proportion: centred, half and half; to the right, more grains on the right. The stereo part (what differs between the sides) follows the track's VCA, level, pan, mute and sidechain; the engine's filter and effect and the sends act on the centre only.

### Pages 3-5
- **Page 3 (OSC 2):** {B}: the eight values without Shift, following the printed labels: K1 Oscillator TUNE 2, K2 Osc mod SHAPE 2, K3 Amp envelope MIX OSC 1 ↔ OSC 2, K4 Filter envelope FM, K5 Filter frequency FINE 2, K6 Resonance BITSYNC, K7 Modulation WAVE 2, K8 FX RING (in RC0.9: K1 TUNE 2 / FINE 2, K2 SHAPE 2 / FM, Shift + K3 RING, K7 WAVE 2). {YB} With the oscillator, the VA-drum and the wavetable: **K1 = OSC 2's ratio to its note** (centre = 1; to the left ½ and ¼; to the right 2, 3, 4 … 31, about two clicks a ratio), **K2 = detune** (±50 cents, centre = in tune), K3 WAVE 2, K4 SHAPE 2, **K5 FM**, **K6 RING**, **K7 sync + bitwise**, **K8 MIX OSC 1 ↔ OSC 2** (in Beta 5.25 / 5.26: K3 SHAPE 2, K4 MIX, K5 FM, K6 BITSYNC, K7 WAVE 2, K8 RING). With the granular, page 3 stays as before. With two notes held, OSC 2 plays the second note × its ratio.
  - **K5 FM with a centre** {YB}: its LED: dim at the centre, the track's colour to the right and its lighter shade to the left; past the maximum (the reciprocal, towards 50 / 50), **violet**. At the centre, no FM; to the right **OSC 2 modulates OSC 1** (finer at first: the first half of the travel reaches the maximum); past the maximum, OSC 2 → OSC 1 goes down while **OSC 1 → OSC 2** goes up, to 50 / 50 fully right. To the left, the same with the roles swapped. Older patches and projects load with the same amount of FM in its new place.
  - **K7 sync** {YB}: the sync zone is now the **classic sync**: OSC 2 starts again on every cycle of OSC 1; inside the zone, the knob raises OSC 2 by up to about 32 semitones (the usual sync sweep; the timbre also follows K1 / K2's ratio / detune). The old one (OSC 2 reversed every 1-8 cycles) made subharmonics off the note: it sounded like noise. The bitwise zones (xor, or, nor, and, nand) stay, with a **soft low-pass** on what they add (less white noise).
  - **Less noise in the interactions** {YB}: OSC 1's antialiasing takes FM into account (it used to correct in the wrong place and crackled). Measured in emulation (note 84, noise below 8 kHz): FM saw ← sine from −37 to −63 dB, FM at its maximum from −18 to −57 dB, sync from −5 to −36 dB. **Fix:** in poly (the factory mode) with two oscillators, OSC 2's ratio (K1) other than 1 sent it to the top of the pitch range.
- **Page 4 — sequenceable knobs:** the 8 sequenceable values: with Record + Play their moves are recorded into the pattern (TUNE, Release, Env → level, Env → filter, Filter, Resonance, LFO speed, Effect). {YB} **While recording** (Record armed and playing), turning a knob of the engine that is **not one of these 8** records it into its **extra lane** (below). {XB}: **Shift + knob** = that knob's **destination**: the engine's 33 parameters in the modulation matrix's order and colours (the LED in its page's colour; 4 clicks a parameter); with **Clear held before Shift**, the factory one. While you pick, **pads 9-24 show where the destination lives**, as when a matrix knob turns: its page's pad bright and that page's knobs (K1-K8 above, Shift + K1-K8 below; the destination bright). The lane records and plays the new destination (what it already held now moves that parameter). They are saved with the own-synth patches (MIDI 1 / 2's Preset view); a patch without them loads the factory ones. {YB} In Beta 5.58 the destination is picked with **Duplicate**: **Duplicate + a knob of another page** of the engine sends its parameter to the first free slot of these 8 (then to the non-sequenceable ones; with all 16 taken, nothing); **Duplicate + a knob here** frees that slot (the knob does nothing, its LED off); {YB} since Alpha 7.10 it also clears its automation in the track's 8 patterns. With Duplicate held here, each knob in its destination's page colour. Shift + knob no longer changes the destination. {YB} In Alpha 7.37 a slot is freed with **pad 1 held + its knob** (it blinks red; with Shift, or with the non-sequenceable knobs on, that page's) and Duplicate + a knob here does nothing any more; on an assignment the slot that takes the parameter blinks white (no room: the turned knob, orange).
- **Non-sequenceable knobs** {XB} (**Shift + pad 4**; pad 4 pink while they are on the knobs, dim pink with Shift): 8 knobs with an **assignable destination** like the sequenceable ones (**Shift + knob** = the destination among the 33 parameters, in its page's colour; **Clear held, then Shift + knob** = the factory one; while you pick, pads 9-24 show where it lives). By default: Attack, Decay, Sustain, SHAPE, LFO → filter, Env → pitch, MIX OSC 1 / 2, VCA gain. They move that parameter's value **without recording it** (a destination that is also on the sequenceable knobs is recorded, as from any page). Their destinations are saved with the own patches. {YB} Beta 5.58: **Duplicate + knob**, as the sequenceable ones.
- **Snapshot of the values into a step** {XB}: in MIDI 1 / 2's track view (engine on), **Record held + a step pad** (pads 1-16; with 17-32, steps 17-32) writes into that step's lanes the parameters that are **not at their initial value** (the one of Clear + knob to the right), and only those. A parameter without a lane takes one whose parameter is at its initial value (in lane order), and that lane is cleared in the pattern first; when they do not fit, the first ones in the matrix's order. The step keeps its notes and Record stays as it was. {YB} Also on **Synth 1 / 2** (their macros) and the **drums** (pitch, decay, distortion, EQ): [Synth 1 / 2 track view](#synth-nota), [a drum's track view](#drum-pista). {YB} While you hold the step, it lights **yellow**.
- **Extra lanes** {YB}: every parameter of the engine that is **not on the sequenceable knobs** has a lane of its own (up to 25 a pattern, on MIDI 1 / 2 × 8 patterns): with Record + Play, turning its knob records it, **two values a step** (at its start and halfway; the sequenceable knobs keep their 6 a step). **Clear + knob to the left** (erases its own, in the pattern shown), the Record + step **snapshot** (parameters without a sequenceable lane go into their extra lane, the destinations unchanged), **Nudge** and the steps that **release the automation** all work. They are saved **in the project's file**, after its 160 780 bytes (about 25 KB more): saving to another slot, the device's project copy, Duplicate and Clear of patterns (between MIDI 1 and MIDI 2), the SD card app and any copy of the pack folder keep them; Components, when the same project is sent back. A Components backup does not carry them, and a project of the internal pack does not save them. On the official firmware or an RC the project loads the same, without them (shown dim in the Projects view).
- **Page 5:** ADSR on top, LFO below. {B}: **Shift + K8 = the LFO's shape**: reverse saw (blue, the usual one), saw (magenta), triangle (green), square (red), sine (teal), sample & hold (white: a random value each cycle); {NB}: **slewed sample & hold** (violet: it glides from one random value to the next during each cycle), and **with no shape saved (a new or older project) the triangle** (in RC2: the reverse saw; an own-synth patch from before the shapes still loads the reverse saw). {ZB}: sine, sample & hold and slewed sample & hold sound (they used to silence the engine). A step every 4 clicks ({YB}: every 16), K8's LED with Shift in its colour. Saved with the project and in the own-synth patch; with the VA-drum the LFO stays its noise.
- **Page 6** {NB}: the mod matrix (next section).
- **Page 7** {XB}: with the FM engine, its operators and its algorithm (chapter «4-operator FM»).
- Type knobs show colour (type) and brightness (position within the type). Everything goes out and comes in over CC / NRPN (MIDI reference).
"""),
"midi-fm": ("4-operator FM",
    f"{XB} MIDI 1 / 2: Preset view, a tap on **pad 27** and **pad 24** of the engine row (violet). **Pad 7** opens its knob page (bright violet on it).", """
| Knob | Alone | With Shift |
|---|---|---|
| K1-K4 | Ratio of operators 1-4: 0.5 … 16 (green = whole, light blue = and a half, teal = inharmonic: 0.71, 1.41, 4.24). Each ratio spans 5-6 clicks: the first is exact and each further one **detunes** +2.5 cents (up to about +12; LED half bright) | Centre = attack 0. **To the right:** the operator's attack (0 … about 3 s; light blue). **To the left:** the operator is **percussive** with its own decay, shorter the further left (3 ms … 8 s; red) |
| K5 | Level of operator 1 (blue) | Algorithm (16, 8 clicks each, {YB}: 16; its family's colour) |
| K6 | Level of operator 2 | Feedback (magenta) |
| K7 | Level of operator 3 | Noise (white) |
| K8 | Level of operator 4 | Release (amber) |

- **Choosing the algorithm with the pads:** on the FM page, **hold pad 7**: pads 9-24 show the 16 algorithms (their family's colour; the current one bright). **Press one**: it is chosen and the tonic sounds while you hold it (**Shift + pad**: no sound). Letting go of pad 7 brings the patches back.
- **Starter sounds** {XB}: with FM on, **a tap on pad 8** opens the FM page (like pad 7) and **holding pad 8** shows **16 ready-to-play instruments** on pads 9-24, in their family's colour: **row 2** piano, electric piano, organ (keys, white), pluck, harp, marimba (plucked, violet), bass (amber), bell (teal); **row 3** strings, pad (green), flute, clarinet, brass (winds, light blue), kick, snare, hi-hat (drums, orange). **Press one**: it loads whole (algorithm, ratios, levels, envelopes, feedback, noise and release) and the tonic sounds while you hold it (**Shift + pad**: no sound); the one matching what plays shows bright. They are starting points: tweak them with the knobs and save them like any patch. Pad 8 shows dim white with FM on and bright while held.
- **While a ratio turns** (K1-K4) pads 9-32 show the 24 ratios for 1.5 s (the current one bright, white when detuned); while the algorithm turns (Shift + K5), pads 9-24 show the algorithms. Meanwhile those pads load no patch.
- **It is a variant of the oscillator:** the note, TUNE / FINE, the pitch envelope and the vibrato of page 2 still apply; after it, the filter, the effect and the matrix as with the oscillator. One note at a time (the last one wins); with the retrigger off (Shift + pad 29) a legato note does not restart the attacks.
- **The loudness comes from the operators' envelopes**: the engine's VCA stays open (velocity still sets the level) and page 1's ADSR moves the filter, the pitch and the brightness.
- **Brightness:** SHAPE (K2 of the OSC 1 page; {YB} K4), Env → shape (K4; {YB} Shift + K4) and LFO → shape (K6; {YB} Shift + K7) change how much the modulators modulate (× 0.27 … × 3.7; SHAPE 50 = no change), and the feedback too. So the engine's ADSR, its LFO, the matrix, the page 4 lanes and the step-drummer move the FM's timbre.
- **Velocity** also sets the brightness (how much, by algorithm) and how far the kick drops. **High notes** modulate less and decay sooner (by algorithm, as on a DX7). At very high notes and ratios the engine limits the modulation so it does not alias (except in the percussive ones, where it is part of the sound).
- **The level** of a carrier is its loudness; of a modulator, how much it modulates.
- **A/R envelopes with a fixed sustain:** while the note is held, a **sustained** operator stays up after its attack; a **percussive** one (the algorithm says so, or its Shift + knob to the left) falls even while the note is held. On release, all fall with the release (one made percussive by its knob, with the shorter of its decay and the release). **The release is one for all and longer the harder the note**; the algorithm shortens or lengthens it per operator.
- **The feedback** is the DX7's (the average of the last two outputs): a clean saw over more of the range; the knob is finer at the bottom.
- The percussive and bell algorithms start every hit with the phases at zero: every hit sounds the same.
- **Noise:** white, with the envelope of the operator the algorithm names (1, except the snare's), added after the FM, in any algorithm.
- **Clear + pad 7** = a **playable voice of the chosen algorithm** (the table's «Voice» column); **Clear + knob** = its value in that voice (Clear + Shift + K5: the stack). **Clear + MIDI 1 / 2** = the whole engine to its defaults (the FM to the stack).
- **Saved with the own-synth patches** (with the engine on FM). A patch from Beta 3.22 or before is adapted when it loads (the attacks to the right half of their knob, the same feedback, the ratios exact); an earlier beta loads a new one with FM off. No CC / NRPN. Another engine of the row (or Shift + pad 27) turns it off.

| # | Algorithm | Family | Voice (Clear + pad 7) |
|---|---|---|---|
| 1 | 4 → 3 → 2 → 1 (stack) | classic (white) | the initial one |
| 2 | 3 and 4 → 2 → 1 | | brass |
| 3 | 4 → 1 and 3 → 2 → 1 | | electric piano |
| 4 | 4 → 3 → 1 and 2 → 1 | | bass |
| 5 | two stacks: 4 → 3 and 2 → 1 (carriers 1 and 3) | | electric piano 2 |
| 6 | 4 → 1, 2 and 3 (three carriers) | | pad |
| 7 | 4 → 3; 2 and 1 alone (three carriers) | | harpsichord |
| 8 | organ: all four carriers | | organ (16', 8', 4', 2 2/3' stops) |
| 9 | kick: 2 → 1; operator 4 is the pitch drop (its level = how far, up to 3 octaves; its release = how long) | percussive (red) | kick (about 3 octaves of fast drop) |
| 10 | snare: 2 → 1 + noise with operator 3's envelope; pitch drop from 4 | | snare |
| 11 | metal / hi-hat: 2, 3 and 4 → 1 with inharmonic ratios (× 1.41, 2.71, 3.49) | | hi-hat |
| 12 | tom / zap: 3 → 2 → 1; pitch drop from 4 | | tom |
| 13 | bell: 2 → 1 and 4 → 3, inharmonic ratios (× 3.5, × 2.76) | bells (teal) | bell |
| 14 | tubular bell: 2 and 3 → 1 (× 2.76, × 5.4), 4 a carrier | | tubular bell |
| 15 | strings: two stacks (2 → 1, 4 → 3) detuned against each other | strings (green) | strings (slow attack) |
| 16 | ensemble: 4 → 1, 2 and 3, three detuned carriers | | ensemble |

{YB} This 4-operator FM is replaced by the **8-operator FM** (next chapter); its patches load into it with the same sound.
"""),
"midi-fm8": ("8-operator FM",
    f"{YB} MIDI 1 / 2: Preset view, a tap on **pad 27** and **pad 24** of the engine row (violet); close the row (pad 27) and **pad 7** opens its page.", """
It replaces the 4-operator FM: **up to 8 operators**, each with a **DX7-style envelope** (4 rates and 4 levels). **56 algorithms**: the 4-operator FM's 16, the DX7's 32 and 8 with eight operators (two 4-stacks, four pairs, an 8-stack, seven modulators on one carrier, eight carriers, three stacks 3-3-2, two pairs and a 4-stack, the DX7's algorithm 1 plus a pair). The engine works out only the operators the algorithm uses: with 4, about 10 voices; with 6 (the DX7's), about 6-7; with 8, about 5.

**Pads of the FM page** (with the engine row closed):

| Pad | What it does |
|---|---|
| 9-16 | Picks **operator 1-8**: the ones the algorithm uses lit (carriers green, modulators light blue; the picked one bright), the others off |
| 3 | The **pitch envelope** (violet, FM's colour; bright while you edit it), like a ninth operator. From any knob page it opens the FM page with it picked |
| 17-24 | **The engine row**: no voice, VCA / VCF / FX only, oscillator, VA-drum, wavetable (sand), sample, granular and FM (bright); a tap changes the engine (no patches load) |
| 7 | {YB} A tap: the **algorithm map** (below); held ½ s: the map while held |
| Shift + 7 held | {YB} Since Alpha 7.09, **pad 8 held** (the row below); Shift + 7 no longer does anything. (Bright only while held; {YB} before, pad 7 held.) **The 56 algorithms** on pads 9-32, in three pages: **Octave ▼ / ▲** while you hold it (lit = there is another page). Page 1: the 16 four-operator ones (teal) and the 8 eight-operator ones (amber); page 2: the DX7's 1-24 (white); page 3: the DX7's 25-32. The current one bright; press one: chosen, and it sounds |
| 8 held | {YB} Alpha 7.09: **the 56 algorithms' list** (the one in the row above, with Octave ▼ / ▲; pad 8 bright while held); a tap still opens the FM page. Beta 5.58: **no instruments** (pad 8 opens the FM page, the operators); the same sounds are patches for the card: the app's **Demo patches**. Before: **24 instruments** on pads 9-32, in their type's colour: keys orange (E.Piano, Bright EP, Clav, Organ, Marimba, Vibes), basses blue (FM Bass, Synth Bass, Deep Bass), leads and brass red (Brass, Sync Lead, Flute), pads and strings green (Strings, Warm Pad, Choir, Glass Pad), plucks yellow (Harp, Koto, Nylon), percussion white (Kick, Snare, Hi-Hat), bells and fx violet (Tubular Bell, Space Sweep); the loaded one bright. Press one: loaded, and it sounds. {YB} **Second page: Octave ▼ with pad 8 held** (Octave ▲ goes back; the Octave that leads to the other page is lit): pianos orange (Grand Piano, Mellow Piano, Honky-Tonk, Tine Piano, Toy Piano), strings green (Slow Strings, Ensemble, Cello, Violin, String Swell; Pizzicato yellow), **winds teal** (Clarinet, Oboe, Bassoon, Alto Sax, French Horn, Trumpet, Pan Flute, Recorder, Harmonica) and long sounds (Cathedral, Bowed Glass, Evolving Pad, Long Bell). Page 1's have longer releases (electric pianos, strings, pads, choir, flute, brass, harp, nylon, bell, basses). {YB} **Loading one also sets page 4 (sequenceable knobs) and Shift + pad 4 to the knobs that suit its family** (keys: Filter, Resonance, Env > filter, FX, LFO > pitch, LFO speed, Tune, VCA gain; pads and winds: the LFO and the filter; percussion: Tune and Decay first…); the values do not change. |

With the FM page showing, pads 9-24 load no patches: load them from another knob page. With FM, **pad 28** (two oscillators) goes dark and does nothing (the setting stays for when FM is off), and **pad 3** leaves the OSC 2 page and becomes the pitch envelope. The pad 7 / 8 lists also show with the engine row open or a flip mode on.

**The algorithm map** {YB}: on the FM page, **a tap on pad 7** pins the map (another tap removes it; pad 7 bright while it shows) and **holding it ½ s** shows it only while held; from another page, a tap opens the FM page. The map uses pads 9-32:

- **Each row reads left to right: the wave on the left modulates the one on its right**, and the last on the right is a **carrier** (the one you hear). **A dark gap = no interaction**. An operator that modulates several shows in each chain (copies). Longer chains come first.
- **The colour tells the ratio's harmonic relation**: **green** = integer (harmonic: 1, 2, 3…), **teal** = x.5 (half-way: 0.5, 1.5…), **orange** = anything else (inharmonic, bell-like), **red** = fixed frequency; the **feedback** operator, **violet**. **Bright** = output level half or more (the feedback, half or more); **dim** = less.
- **A tap on an operator picks it** (the knobs edit it, as pads 9-16): **all its copies pulse**.
- **Shift + operator** = silenced while you look at the map (dark; to hear what it adds). Not saved: closing the map brings it back.
- **Hold an operator**: it pulses, the ones it modulates show **white**, the ones modulating it normal and the rest dim. **Hold one and tap another** (any copy) = **the first modulates the second, or stops doing so**: a patch's **own algorithm** (the map redraws when you let go). An operator that modulates none becomes a carrier; a link that would close a loop is refused. The own algorithm is saved with the patch and the project; **Shift + K1** (or the list) goes back to one of the 56 (the own one is lost).

**Knobs with an operator picked:**

| Knob | Alone | With Shift |
|---|---|---|
| K1 | **Ratio**: 0.5, 1 … 31, then fixed 1 / 10 / 100 / 1000 Hz (red); 3 clicks a step | **Algorithm** (56, for the whole engine; 16 clicks a step). Turning it shows the algorithms on the pads for 1.5 s (the old 16 on pads 9-24, the DX7's 32 on all 32 pads, the 8 eight-operator ones on pads 1-8) |
| K2 | **Fine** (0-99) | **Feedback** (0-127, for the whole engine) |
| K3 | **Output level** (0-99) | **Rate scaling** (0-7: higher notes faster) |
| K4 | **Velocity sensitivity** (0-7, 4 clicks) | **Level scaling** (centre = none; right = higher notes softer, left = lower notes softer) |
| K5-K8 | **Rates R1-R4** of its envelope (0-99) | **Levels L1-L4** (0-99) |

**Knobs with the pitch envelope (pad 3):** K1 transpose (0-48, 24 = none), K3 noise (0-127), K4 the noise's operator (1-8, 16 clicks), K5-K8 R1-R4; with Shift K1 / K2 as above and K5-K8 L1-L4 (50 = no shift).

- **The envelope** rises at R1 to L1, R2 to L2, R3 to L3 and stays at L3 while the note is held; on release it goes at R4 to L4. As on the DX7: rate 99 = instant.
- **Clear + knob** = the initial value; **Clear + pad 7** = a playable voice of the chosen algorithm; **Clear + MIDI 1 / 2** = the whole engine to its defaults.
- **Patches from Beta 5.19 or earlier** (4-operator FM) load converted: same algorithms, ratios, levels and envelopes, the same sound.
- **Saved with the own-synth patches**: each patch's FM goes in an extra slot of the same bank on the card (`Patches/NN_PATCHBANK.cpb`), after the 8 stock patches; the bank grows up to 8 KB. Swapping patches (Duplicate + A + B) or copying them from another pack takes the FM along.
- **Saved with the project**: MIDI 1 / 2's FM goes in the settings of Synth 1 / 2's patterns (changing nothing of theirs); loading a project brings its sound back.
- **Example patches**: [81 ready-made own-synth patches](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches) (33 classic sounds and the 48 FM instruments), each with page 4's and Shift + pad 4's destinations chosen for its sound; upload them with the card app (**Custom patches → Upload .ctm**) and load them here.
- **Components**: reading the pack and sending one patch leave the FM alone. **«Send patches» / «Send pack»** change the stock patches as always and **the device puts the own-synth patches and the FM back** in each bank (they used to be lost); if Components deletes a bank that holds own-synth patches, it stays with its 8 stock patches empty. Not on the internal pack. A copy saved by Components (its zip) has no own-synth patches: the card app's copy (Snapshot) has them.
- Polyphony, unison and glide as with the 4-operator FM (chapter «Voices»). No CC / NRPN.
"""),
"midi-matriz": ("Mod matrix",
    f"{NB} MIDI 1 / 2 with the engine on: Preset view, **pad 6**. The 8 knobs become 8 modulation sources.", """
| Knob | Source | With Shift |
|---|---|---|
| K1 | The note's velocity | — |
| K2 | The note (C3 = 0; one octave = a quarter of the travel) | — |
| K3 | Random: a new value at each note | — |
| K4 | LFO 2 | Shape × rate: triangle (green, the initial one), saw (magenta), square (red), sample & hold (white: steps), slewed sample & hold (violet: gliding); the engine LFO's colours; in each shape, 0.05 to 20 Hz ; {XB}: in each shape, the left half of its stretch synced and the right half free (0.2) |
| K5 | Envelope 2: attack and decay from each note | Attack × decay: attack 0 (white), short (light blue), medium (teal), long (blue); in each, the decay from 20 ms to 4 s |
| K6 | A drum hit: a decay from each hit | Drum 1-4 (orange, yellow, violet, teal) × its decay |
| K7 | The pattern position: from 0 on the first step to full on the last | — |
| K8 | Stepped random: a new value every N sequencer steps | N = 1, 2, 4, 8 or 16 steps |

- **The knob's position is the destination and the amount.** Fully left = off. Turning right goes through **every parameter of the knob pages** (33: page 1's, then page 2's, page 3's and the page 5 ones not seen before), one stretch each: inside a stretch the amount grows from 1/16 to full ({XB}: from 0 to full: the stretch's first step is the destination with no amount, its LED dim); into the next stretch the destination changes and the amount starts again.
- **Slow knobs:** two clicks a step, 16 steps a destination.
- **The LED's colour is the destination page's** (the colours of pads 1-5: amber VCA-VCF, green OSC 1, teal OSC 2), its **brightness** the amount; dark = no destination.
- **While you turn a source** (and 1.5 s after), the pads show where its destination lives: its page pad lights up and pads 9-16 / 17-24 are that page's K1-K8 / Shift + K1-K8 (dim the ones with a parameter, bright the destination). While they show, pads 9-24 do not load patches.
- **Full amount** = the whole source sweeps the parameter's whole range. The bipolar sources (note, random, LFO 2, stepped random) go up and down; the others only up. The parameter's stored value does not change: the matrix is added when it is sent.
- Several sources can share a destination (they add up). TUNE moves in semitones and FINE in fractions; with the granular engine, its ranges; in sample mode the sample parameter picks the sample (from the capture to 64) and only TUNE changes the pitch.
- **Clear + knob** = that source off; **Clear + Shift + knob** = its parameter back to the default; **Clear + pad 6** = all off.
- **Saved with the own-synth patches** (pads 9-24: Clear + pad twice, also when swapping them or copying them between packs); a patch saved before loads it off. {XB} also **saved with the project** (with the rest of the own synth); before, it was not saved with the project nor across a power-down. No CC / NRPN.
- The modulations reach the engine some 100-250 times a second, shared by everything that moves on the track: several fast sources at once update more slowly.
"""),
"midi-cc": ("CC editor of the MIDI macros (pad 25)",
    "MIDI 1 / 2 Preset view, **pad 25**: change on the device which CC / NRPN each macro knob of the template sends.", """
1. **Pad 25** (lights). 2. **Move a knob**: it is picked and its number is drawn on the pads.
3. **Octave ▼ / ▲**: next / previous field. 4. **Turn the knob** to change the value.
5. **Save:** pad 26, or Octave ▼ up to the save step (pad 26 and Save blink) and Octave ▼ again. Saving leaves the editor, back to the Preset view.
6. **Discard:** any view button, pad 25 or a template pad.

| Number in the first field | Type | Fields |
|---|---|---|
| any other | CC | number, start, end |
| 99, 98 or 6 | 7-bit NRPN | number, MSB, LSB, start, end |
| 38 | 14-bit NRPN | number, MSB, LSB, start (MSB, LSB), end (MSB, LSB) |
"""),
"step-drummer": ("Step-drummer view",
    "MIDI 1 / 2: Preset view with the engine on, **pad 30** (*since RC4*: with the step-drummer on, **Note** goes Note → expanded Note → step-drummer). Synth 1 / 2: source view, **pad 30**. Sequencing by step pairs over the pattern.", f"""
| Control | Function |
|---|---|
| Pads 1-16 | The 16 steps of the half shown: bright = has a note, white = playing. Touch = listen; **Shift + touch** = set / clear the note. |
| Pads 17-24 | Pitch page: destination of the pitch row (MIDI: pitch, OSC 2, WAVE, FM, MIX, env → filter, SHAPE, decay) / macro 1-8 (synths). Velocity page: **page 2's destination** {B} (the same pad again = none). |
| Pad 32 | **Pitch-vel toggle** {B} (bright green = on): on top of their destinations, the pitch page transposes the notes and the velocity page sets the velocity. |
| K1-K8 | The 8 step pairs (the playing one, white). |
| Octave ▲ / ▼ | Pitch / velocity page. |
| 1-16 / 17-32 | The other half of the pattern. |

- The pair's value offsets the destination from the centre (64 = no change): it adds to or takes from the value the parameter has on the engine's page. {B} **The knob LED shows the amount**: dim at the centre, brighter the further it goes, up or down.
- Every step keeps the pitch of its first note.
- {B} **Velocity page with a destination:** the knobs write their value into the pair (MIDI: from the centre, 64; synths: from 0), without touching the velocity while the toggle is off. With no destination and no toggle the velocity page does nothing. On MIDI, page 2 uses REL's automation lane: with the step-drummer on, REL is neither played nor recorded.
- {B} **Pitch-vel toggle:** every note of the track moves up / down **one degree of the project's scale** (stock or custom) **every 8 knob steps**: MIDI from the centre (−8 … +8 degrees), synths from 0 (0 … +16), within notes 0-127; auditioning a step too. With the toggle, the pitch page's pitch destinations (pitch of both oscillators / of OSC 2) no longer move the own synth: the note does. The velocity follows the velocity page.
- {B} On MIDI, pad 30 shows **dim** with the step-drummer off and **bright** when it is on (it was dark / dim).
- With **Record**, touching a step records it on the playing step (real time).
- With the engine on **FX sequencer** (blue), each knob picks a slot of Master FX's bottom row: 0 none, 1-5 pads 26-30, 6 pad 31, and at the end **random** {B} (white LED: one at random among the slots with an effect). It moves slowly (one slot every ~48 steps of turning). A slot with no effect assigned does nothing; *since RC4*: it plays **the effect at the top of its column** (pad 26 = Master FX pad 1 … pad 30 = pad 5), with its knobs, and its LED shows that colour. {YB} One more value, at the very end: **mute** (red LED): the whole master silent for the length of the step (a 2 ms fade in and out; the Master FX capture and the metronome click are not muted). {YB} In {YNAME} the FX sequencer is gone: Master FX's step sequencer replaces it ([Master FX](#master-fx)).
"""),
"pattern-settings": ("Pattern Settings view",
    "The **Pattern Settings** button with a track selected: first / last step, sync rate and direction as always, plus pads 25-28 and the arpeggiator (Shift).", f"""
| Pad | Function |
|---|---|
| 1-16 | First / last step (stock). |
| 17-24 | Sync rate (stock). |
| 25 | Opens the probability view in **mode 2** (dynamics and random-mutate; on the drums too {B}). **Clear + pad 25** (note tracks): clears the dynamics and the random-mutate of every step of the pattern; the frequency stays {B}. |
| 26 | **Nudge** (blue): the chosen first step becomes step 1; what was in front goes to the end (steps and automation, over 16 or 32). {XB}: a tap = the range one step back, Shift + pad 26 forward, with the first and last steps. {ZB} **A tap = the content of the selected range (first to last step) one step back**, **Shift + pad 26 = one step forward**: what leaves at one end of the range comes in at the other and **the first and last steps do not move**. |
| 27 | **Fractal** order: 1 · 1 2 · 1 2 3 · … up to the last step. |
| 28 | **Deconstructed** order: the grid's diagonals (1 6 11 16 · 2 7 12 13 · 3 8 9 14 · 4 5 10 15). |
| 29-32 | Stock direction; exclusive with 27 / 28. |

- Nudge and orders also on the drums. The order is saved with the pattern; Clear on the pattern removes it. {B}

### Arpeggiator (note tracks) {B}
While **Shift** is held, the arpeggiator's pads keep their Pattern Settings colours and the chosen ones show green:

| Gesture | Function |
|---|---|
| **Shift + pad 25** | The arpeggiator of the pattern the track plays: on / off. Without Shift, pad 25 shows green while it is on (and still opens mode 2). |
| **Shift + pads 27-32** | The arpeggio's order, independent of the pattern's direction: fractal, deconstructed, up, down, ping-pong, random. |
| **Shift + pads 17-24** | The arpeggio's **resolution**, apart from the track's sync rate, in the same order as the sync rate pads (slower to the left): 1/4, 1/4T, 1/8, 1/8T, 1/16, 1/16T, 1/32, 1/32T. The same pad again = the track's (no pad green). |

- **Sequence:** when two or more notes start on a step, they play one at a time (at the arpeggio's resolution), in the chosen order over the notes sorted by pitch, for as long as the chord's longest note. Each note lasts **its own gate, at most one arpeggio step** (and what is left of the chord) and keeps its velocity: a chord recorded by holding its notes plays arpeggiated, one entered with short notes, staccato.
- **Input:** the first note sounds as always; holding another one with it starts the arpeggio of the held notes, one an arpeggio step (with the transport stopped, at the project's tempo; since RC2.10: stopped, it always ran at about 120 BPM before), until all are let go; each note lasts an arpeggio step. **With Record the chord is recorded**, not the single notes: the sequence plays the arpeggio afterwards.
- **Held step** {XB}: with the transport stopped, **holding a step** with several notes arpeggiates them, as if you held their pads (they sounded at once before), until you let it go; if you start the transport with the step held, the arpeggio stops when you let it go.
- **External keyboard** {XB}: with the **Note button of the Setup view** on, the notes coming in over MIDI on the channel of a note track whose arpeggiator is on are arpeggiated like the pads (the first sounds as always; with Record the chord is recorded). **Off by default**, so it does not clash with a keyboard that has its own arpeggiator.
- **Pressed order** {XB}: the notes are arpeggiated in the order they were pressed (a recorded chord, in the order of its notes in the step), not by pitch; up, down, ping-pong, random, fractal and deconstructed walk that order. A note let go leaves its place empty and skipped; the next note you press takes the first empty place before going to the end.
- **Random-mutate** {XB}: when the chord's step has a random-mutate level, each note of the arpeggio goes through it (another degree of the scale, an octave up or down) as normal notes do; nothing is written into the step. The live arpeggio (the notes held) uses the level of the step the track is on (playing, the one that plays; stopped, where it stopped).
- **Long notes when recording** (since RC2.04): the stock's recorder cuts notes at 16 steps; now a note or chord held longer goes on, tied, 16 steps later (in patterns longer than 16 steps), so the arpeggio of a held chord does not stop at step 16. For every note of Synth 1 / 2 and MIDI 1 / 2, with or without the arpeggiator.
- Saved with the project, per track and pattern.

#### Arpeggio modifiers {XB}
With the pattern's arpeggiator **on**, **Shift + pads 1-16** pick four modifiers (with the arpeggiator off, Shift + pad is still the stock's first step). Each group has its colour; the chosen option bright, the others dim:

| Pads | Group (colour) | Options |
|---|---|---|
| 1-4 | **Octaves** (sand) | no spread · +1 octave · +1 up and 1 down · +2 up and 1 down (with the down order, high to low; with the others, low to high) |
| 5-8 | **When the octave moves** (sky blue) | after each pass · every note · every 3 notes · every 4 notes |
| 9-12 | **Groove** (amber) | none · note / dotted note (1 and 1.5 steps) · swing (2:1) · every note twice |
| 13-16 | **Reset** (pink) | no reset · after a whole pass, 1 / 3 / 5 more notes and back to the start (then a whole pass again) |

- The octaves count what comes out of the groove and the reset (with "twice", each repeat counts as a note).
- They apply to a step's arpeggio, to the held notes and to the external keyboard, stopped or playing. Saved with the project, per track and pattern.

### The drums' arpeggiator {B}
The same gestures (**Shift + pad 25 / 27-32 / 17-24**) in a drum's Pattern Settings turn its arpeggiator on for the pattern it plays, with its order and resolution. In the **drum's Preset view** the first sample held is the usual one; **holding another one with it starts the arpeggio of the samples held**: the drum jumps from sample to sample (in the chosen order, over the samples sorted by number), with its pad's velocity. Playing, it follows the drum's grid; stopped, the project's tempo. It goes on while any is held; when all are let go, the drum goes back to its chosen sample. **With Record** (playing) every hit is recorded into the pattern: its micro step, its sample as the step's sample flip (one a step: the last one stays) and, on an empty step, its velocity.
"""),
"micropasos": ("Micro Step view (note tracks)",
    "Press **Gate twice** with a note track selected (Synth 1 / 2, MIDI 1 / 2).", f"""
- **The stock part:** pads 17-22 = the 6 micro steps of the chosen step; **pad 24 = Tie** (a toggle: ties the chosen notes to the next step); pads 25-30 = the step's notes: touching one chooses it (the micro step and the Tie apply to it) and plays it.
- **One micro step per note (stock):** each note stores a single position, so touching another micro step moves the chosen note; two cannot be lit at once. For several in the same step, enter several notes. Drums can light several micro steps (repeats).
- **Gate once** is the Gate view (pads 17-32 = the length): there pads 31 / 32 are the stock's.
- **Pad 32 = gate by holding** {B} for the track (green = on, dim = off; saved with the project): when **entering notes by hand** (a step held + a note pad, or a note held + a step pad), **how long you hold the pad is the note's gate**, at the project's tempo and the track's sync rate (1 micro step to 16 steps). It ends when the first of the two pads is let go. Off: the stock's gate.
- **Pad 31 = fixed length** {B} for the track (blue = on): with both off, it opens the **selector** (pads 17-32 = 1 … 16 steps, like the Gate view) and **picking a length turns it on** (and closes the selector). With it, every note entered by hand (not one recorded live) gets that gate, all of a chord's notes too, whichever pad you let go first (since RC2.08: before, only when the note pad was let go first).
- **The two toggles** {B}: with one on, **pressing it again turns it off** (nothing opens); **pressing the other one** turns the first off and the new one on (pad 31 by opening its selector).
- The arpeggiator uses those gates too: each note of the chord lasts its own.
"""),
"probabilidad": ("Probability view (note tracks and drums)",
    "**Pattern Settings twice** or **Shift + Pattern Settings** (mode 1), or **pad 25** of Pattern Settings (mode 2). Hold a step with notes and touch a pad of rows 3-4.", f"""
| Mode | Row 3 | Row 4 |
|---|---|---|
| Mode 1 | Step probability | **Frequency**: the step plays on the last of every n passes (1-8), yellow {B} |
| Mode 2 (pad 25) | Random **dynamics** {B} | Random-mutate {B} |

### Mode 2 {YB}
The two rows are one set of pads, per step:

| Pad | What it does |
|---|---|
| 17 | No note or octave changes (white) |
| 18 / 19 / 20 | **Another note of the scale**, in the same octave: chance ×1 / ×2 / ×4 (peach) |
| 21 / 22 | **An octave up**: low / high chance, ×1 / ×2 (sand) |
| 23 / 24 | **An octave up or down**, at random: low / high chance, ×1 / ×2 (sand) |
| 25 | **No dynamics** (white) |
| 26 | **Dynamics lo (ghost)**: velocity −32 to 0; the length is kept {YB} |
| 27 | **Dynamics hi + length (accent staccato)**: velocity 0 to +64 and the note shorter in proportion (+64 = a half) {YB} |
| 28 | **Length**: the gate a half to double, at random; the velocity is kept {YB} |
| 29-31 | No function (dark) |
| 32 | **Micro steps** on / off (teal): the note moves 0, 1 or 2 micro steps earlier or later, staying inside its step |

- **Octave ▼ / ▲ with this view open = the track's factor**: ×0, ×1, ×2, ×4 or ×8 (×1 from the factory; Octave doubles or halves it) {YB}, which multiplies all its chances. The pads show the number for 0.6 s; the Octave that cannot move any further goes dark. Saved with the project.
- **Chances at factor ×1:** note and octave, 6 % for each ×1 of the pad; dynamics and micro steps, 25 %. At ×4: 25 % and 100 %. At ×0 nothing changes.
- **At ×8, pad 24 changes every note:** the step's own note never sounds and only an octave up and an octave down are left. The draw is half and half, but without the original note as a reference the ear takes the lower one as the base and it seems that nearly all go up. With pad 22 all of them go up.
- Note, dynamics and micro steps are drawn apart, each note of a chord apart; the micro steps once a step. A note on the first micro step cannot go earlier, nor one on the last later. Without Record it changes only that time; with Record and this view on screen it is written into that track's pattern (the sequence drifts). Tied notes keep their note, length and micro step.
- A project from an earlier version keeps the values of its steps, which now mean what this table says; a saved factor of ×3 plays as ×2, and ×5-×7 as ×4.

### Mode 2 on the drums {YB}
The same pads on the chosen step (pads 1-16) and the same Octave (the drum's factor):

- **Pads 18-20:** another sample of its row of 8 (±1). **Pads 21 / 22:** the next row (+8), low / high chance. **Pads 23 / 24:** a row up or down (±8), low / high chance. It starts from the step's sample flip, or the chosen sample; it is not recorded.
- **Pads 25-27:** {YB} one of the three at a time on each step (the same again removes it), at a chance of 25 % × the factor. **Pad 25 = no dynamics.** **Pad 26 = dynamics lo**: the hit lowers its velocity by 0 to 32 and repeats with a roller, one of the two at random: on micro step 4, or on 3 and 6. **Pad 27 = dynamics hi**: the velocity goes up by 0 to 64, no roller. The repeats carry the hit's velocity and sample, and only the ones that fit in the step sound. Pad 28 is dark.
- **Pad 32:** micro steps for the **whole drum**, not the step (the step has no free bits): {YB} at the same chance, the whole step moves 1 or 2 micro steps earlier or later without leaving it (a hit on the first micro step only moves later, one on the last only earlier; a step with hits on both the first and the last does not move). It also works on a step with nothing chosen.

### Random-mutate in the RCs (row 4)
| Pad | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|
| Octave | — | 6 % | — | 6 % | — | 12 % | — | 25 % |
| Scale | — | — | 6 % | 6 % | 12 % | — | 25 % | 50 % |

- Scale = another note of the scale in the same octave; octave = one up or down. Each note of a chord is drawn separately. Without Record it changes only that time; with Record it is written (the sequence drifts). Tied notes do not change.

### Dynamics in the RCs (row 3, mode 2)
| Pad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Micro steps | — | ±2 | ±2 | — | −1 to +3 | −1 to +3 | — | — |
| Velocity | — | — | 0 to +32 | 0 to +32 | 0 to +32 | — | ±32 | −32 to +64 |

- With Record and mode 2 on screen, what plays (mutated note, dynamics) is written into that track's pattern {ZB} *(before, into the other note tracks too)*. Everything is saved with the step.

### On the drums {B}
The same view for a drum: **Pattern Settings twice** (mode 1) or **pad 25** of its Pattern Settings (mode 2, peach; green when its arpeggiator is on). Pick a step with a hit (pads 1-16) and touch a pad of rows 3-4.

| Mode | Row 3 | Row 4 |
|---|---|---|
| Mode 1 | Step probability (stock) | **Frequency** (1-8), yellow |
| Mode 2, in the RCs | **Dynamics** (the same 8 levels) | Pads 25-28: **random-mutate of the sample** |

| Pad | 25 | 26 | 27 | 28 |
|---|---|---|---|---|
| Random-mutate in the RCs | — | 25 % ±1 (the next sample in its row of 8) | 25 % ±8 (the same column in another row) | 12 % of each |

- The dynamics only delay the hit inside its step (a drum cannot play earlier). The mutate starts from the step's sample flip, or the chosen sample; it is not recorded.
- The values live in bytes of the pattern the stock does not use (they travel when it is duplicated and with Nudge); the first one set clears those bytes in the project's 32 drum patterns (a factory pack keeps garbage there).
"""),
"midi-muestra": ("Sample mode and sample picker",
    f"{B} MIDI 1 / 2 with the engine on **sample** (pad 27 teal, after the granular): **Note twice** (expanded Note view). The track plays a pack sample one-shot, at the pitch of each note.", """
| Control | Function |
|---|---|
| Pads 17-32 | 16 samples of the pack: touch = the track's sample (teal) and it sounds; the others dim. {XB} **Shift + sample** = pick it silently; **Shift + the one already chosen** = pick the second sample (stereo; see below). |
| Octave ▼ / ▲ | Next / previous page of samples (4 pages = the pack's 64; lit when there are more that way). |
| Pads 1-16 | The 16 steps of the half shown: peach = with a sample flip, dim teal (the background) = without, white = the one playing. **Hold a step + touch a sample** = its flip (the step green, its sample yellow); also **hold a sample + touch steps** (since RC2.04); **Clear + step** = remove it. {XB}: a flip on a step **without a note** adds **the last note you played** on the track there (60 if none yet; one step long, velocity 100), so it sounds; the steps show **peach** = a note with a flip, **teal** = a note without a flip, **violet** = a flip without a note, dim teal = nothing. {XB} In the **Note view** the added note shows at once and steps with a note and a flip show **peach** (a flip without a note only shows here). |
| 1-16 / 17-32 | The other half of the pattern. |

- **The pitch:** C3 (note 60) = the sample as recorded; an octave up = twice as fast. The notes come from the normal Note view, the step-drummer or incoming MIDI.
- **One-shot:** the VCA stays open and the sample plays to its end; every new note restarts it (one voice per track). The filter, effect and LFO of the engine pages still work.
- **Stereo** {XB}: **K7 of the OSC 1 page** ({YB} K3; WAVE, which did nothing in this mode) = the **stereo width**. Fully left, mono as always; turned up, every note plays the chosen sample on the **left** and the **second** one on the **right** (at first the next one, N + 1; 64 is followed by 1): a stereo sample is two slots of the pack (the device's samples are mono). **The second is picked in the picker:** **Shift + the sample already chosen** switches to picking the second (it blinks teal; the first shows violet): touching a sample = the second, and it sounds; **Shift + the second** goes back to the first. The **distance** between them is kept: when the first changes (or with a step's flip) the second follows. With the width up, the second shows violet. The note lasts as long as the **longer** one: the shorter falls silent at its end. Both at the same pitch. The centre goes the track's way (filter, effect, level, pan, sends); the stereo part goes through the same filter and follows the track's VCA, level, pan, mute and sidechain, but not the effect or the sends. It is set at each note: turning K7 up from 0 during a note applies from the next one. The capture always plays in mono.
- **Live:** with **Record + Play**, touching a sample records a note 60 on the step playing, with its flip.
- **Erasing the note of a step with a flip** {XB} (in the Note view: Clear + step, or the step held + its note's key) erases the note and **keeps the flip**, which only shows here (violet); Clear + step in this picker removes the flip.
- The track's sample is the same source as the granular's (Shift + K8 on its page; the capture is picked there).
- The flips live in the track's level automation lane (Mixer): a flip replaces the level recorded on its step; recording the level over it erases those flips.
"""),
"drum-pista": ("Drum track view (knobs)",
    "Press **Drum 1-4**. Every knob does what its label says, with a second layer on Shift.", f"""
| Knob | Alone | With Shift |
|---|---|---|
| K1 Oscillator | Pitch ({B}: the stock one, continuous as on the original; the chromatic view's pads transpose on top) | Pitch envelope amount |
| K2 Osc mod | Ring mod frequency | Ring mod amount |
| K3 Amp envelope | **Left: decay** (the stock one). Past its maximum, **right: attack** (fade-in, up to 1 s). Neutral in the middle. {B} | **Left: sample start**; **right: cut** from the end (up to 120/128 each; *since RC2.10* the start covers the whole sample: before, it reached the end at a quarter of the travel and beyond that the hit was silent). Middle = the whole sample. {B} |
| K4 Filter envelope | Envelope → cutoff | Envelope shape |
| K5 Filter frequency | Filter / EQ (by default the stock tilt EQ) | **Filter mode**: stock tilt EQ, band-pass, notch, comb (not in {YBETA}: the tilt EQ plays instead), DJ |
| K6 Resonance | Resonance | — |
| K7 Modulation | LFO amount: right = tremolo; left = vibrato ({XB}: left = **start scan**: each hit starts where the LFO is, from the Shift + K3 start up to a 64th of the sample further for every step of the knob (fully left, the whole sample), never past the cut; the LFO no longer restarts with each hit) | LFO speed (bipolar {XB}: right free, left synced; 0.2; synced, the scan is at the start on the first beat) |
| K8 FX | Distortion; left of 0, **bitcrush** | **Distortion type**: stock, soft, hard, fold |

- **Shift + K5, the LED's colour = the filter mode:** **green** = stock EQ tilt, **yellow** = band pass, **magenta** = notch, **teal** = comb, **white** = DJ. {YB} The comb is gone: Shift + K5 skips it.
- **K3:** turning left, the attack goes back to 0 before the decay goes down; with Shift, one of the two (start or cut) goes back to 0 before the other moves. LED: attack in white; with Shift, start in the drum's colour, cut in white.
- **Clear + K3 to the right** puts attack, start and cut to 0; **Clear + K8 to the right** removes the bitcrush too {B}. Clear + knob resets both layers on the others.
- **Clear + the drum's button** {B} (with one of its views on screen): the drum's eight knobs, with their Shift layer, back to their defaults.
- **Snapshot of the knobs into a step** {YB}: in the drum's track view (Note), **Record held + a step pad** (pads 1-16; with 17-32, steps 17-32) writes into that step the **pitch, decay, distortion and EQ** that are not at their default (the one of Clear + knob to the right), each into its lane. The mod's new knobs have no lane and are left out. The step's hit stays and Record stays as it was. {YB} Also the **extra lane**'s value when it is not at its default. {YB} While you hold the step, it lights **yellow**.
- **Extra lane** {YB}: each drum has **one more automation lane**, kept in the pattern itself (it travels with Duplicate, Nudge and Shift + Play). From the factory it carries the **chromatic pitch**: the chromatic view's pads record there and the pitch lane stays K1's. **Record held + a knob** assigns that parameter to it: K2 (ring mod frequency), K4 (filter envelope), K6 (resonance), K7 (LFO amount), Shift + K1 (pitch envelope), Shift + K2 (ring mod amount), Shift + K4 (envelope shape) or Shift + K7 (LFO speed); **Record held + a chromatic view pad** = the chromatic pitch again. Record stays as it was. While Record is held, the assigned knob lights **white** (with the chromatic pitch, **Preset blinks** white). While recording, turning that knob writes the step that plays (one value per step); **Clear + that knob to the left** erases the lane in the pattern that plays (the chromatic pitch: Clear + K1). The assignment is saved with the project; the values, with the pattern.
- **State locks** {YB}: **Record held + 1-16/17-32** in any of a drum's views switches its extra lane between the **lane** (above) and **state locks**; switching erases the lane in the drum's 8 patterns (back to the lane, it carries the chromatic pitch). In state locks, each step can hold a **state**, the drum's **14 new knob values** at once (the eight the lane can carry, the filter mode, the bitcrush, the distortion type and K3's attack, start and cut) at 16 levels each (0, 64 and 127 exact), or sit **inside a ramp**: the values move little by little from the state before to the state after, micro step by micro step (the filter mode and the distortion type switch on arrival). While recording, turning one of those knobs stores a state in the step that plays; when three in a row lie on a straight line, the middle one and the steps between them become a ramp: a sweep keeps its start, its stops and its turns. **Record held + a step** = a state of the values now; **Clear + a lane knob to the left** erases the lane of the pattern that plays. While Record is held, the **8 knobs light white**. Up to 80 states per project (saved with it; the ones no step uses any more are reused).
- **Automation view** {YB}: a **drum's Velocity view with Shift** held, or latched by pressing **Velocity again** there (again = off; leaving the view too). Steps with **automation** light **yellow**: something in the pitch, decay, distortion or EQ lanes, or in the extra lane; in state locks, ramp steps **dim yellow**; the **marked ones red**; the others keep their colour. On the drums, fixed velocity stays on **Shift + Velocity** (Velocity twice latches this view).
  - **Shift + a yellow step** = its values on the knobs and in the sound (the stock lanes through the same route as playback; the chromatic pitch; the extra lane's parameter; a state, the 14 values), and **the knobs it moves yellow**, until Shift is let go: then everything goes back exactly as it was. Pressing another yellow step meanwhile previews that one.
  - **Shift + a step without automation** = **marks** it (red; again = unmarks): when that step plays, the **pitch, decay, distortion, EQ** and the extra lane's parameter (if it carries a knob) **go back to the values saved in the project**. The mark sits in the step's extra lane (its values now go up to 124 of 126).
  - **Clear + a step** (with the view latched, or Clear before Shift, since Shift + Clear is the metronome) = **erases its automation** (the four lanes and the extra one, the mark too) and **keeps the hit**.
  - In **state locks**: **holding a step** previews it (with Shift or the view latched) and **tapping another** meanwhile = a **ramp** between them (the preview is put back first, so an end without a state takes the knobs' values); Shift + a step without a state marks it and stays held.
- All neutral, a sample sounds as on the original. Everything is saved with the project and has an NRPN.
- **Sidechain between drums:** Shift + FX and Octave ▼ (8.1).

### Stereo pair {XB}
**Hold Drum 1 and press Drum 2** (or the other way round; Drum 3 + Drum 4 the same): the two drums become a **stereo pair**; the same gesture undoes it. Not with Shift, Clear or Duplicate held, nor in Setup.
- **Drum 1 / 3** sounds on the left and **Drum 2 / 4** on the right with the pack's **next sample** (a stereo sample = two slots in a row; after 64, 1).
- **Everything of Drum 1 / 3 drives both:** its knobs (the Shift layer too), its pattern (steps, sample flips, micro steps, automation, arpeggio, rollers), its level, sends and side-chain. Its pan is the centre of the pair.
- **Drum 2 / 4's pattern does not play** while the pair lasts (it stays saved). Its pads and MIDI notes play it alone, on the right.
- **Picking another sample on Drum 2 / 4** (its Preset view) sets the distance between the two; then it follows Drum 1 / 3's sample changes.
- **Drum 2 / 4's knobs** are deviations from Drum 1 / 3 (its own values do not change and come back when the pair is undone):

| Knob | Alone | With Shift |
|---|---|---|
| K1 | Detune (± 100 cents) | Pitch envelope amount |
| K2 | **Stereo width** (by default fully: left / right; fully left, both centred) | Ring mod amount |
| K3 | Decay | Sample start |
| K4 | Envelope → cutoff | Envelope shape |
| K5 | Filter / EQ | — (Drum 1 / 3's mode) |
| K6 | Resonance | Ring mod frequency |
| K7 | LFO amount | — (Drum 1 / 3's speed) |
| K8 | — (Drum 1 / 3's distortion) | — |

- LEDs: the deviations in Drum 1 / 3's colour (brighter = more deviation), the width in white. **Clear + knob** = no deviation (the width, full).
- Drum 2 / 4's button pulses in Drum 1 / 3's colour while the pair lasts.
- **Saved with the project** (on, distance, width and deviations).
"""),
"drum-preset": ("Drum Preset view",
    "Press **Preset** with a drum selected. The pads pick the sample as always (Shift + pad = pick without sound).", f"""
| Gesture | What it does |
|---|---|
| **Clear + pad**, **Clear + the same pad** | **Replaces** that sample with Master FX's capture. Volatile until you save: then it is written into the pack if it fits in the sample memory. |
| **Duplicate + pad A + pad B** (same pack) | Swaps the two samples (files and table); sounds at once. |
| **Preset again** {B} | The drum's chromatic / scale view on / off (the same as Shift + Preset). |
| **Several pads held** {B} | With the drum's arpeggiator on (Pattern Settings, Shift + pad 25): the arpeggio of the samples held (Pattern Settings chapter). |
| **Sample colours** {YB} | A sample whose name carries a **colour tag** (two characters before «.wav»: `03_Deep Kick~K.wav`) shows in its **category's dim colour** and, chosen, in **white**; without a tag, as always. **K** kick (red), **S** snare (yellow), **C** clap (orange), **H** closed hat (teal), **O** open hat (light blue), **T** tom (magenta), **P** perc (green), **Y** cymbal (blue), **X** FX (violet), **M** bass / melodic (pink), **V** vocal (lime). Sample-flip steps to a tagged sample, in the drum's step views, show its colour (bright) instead of rose. Tags are set with the app (**Colours…**) or by renaming the file; the device does not read the card for this. While the device works on another pack (a copy between packs, the app reading another pack over USB) the samples show no colour. |
| **128 samples per pack** {VB} | Up to **128 samples** per pack (before 64), within the same sample memory (18 MB). **Octave ▼ / ▲** go through **4 pages** of 32 (page 3 = samples 65-96, page 4 = 97-128); Octave ▼ goes dark on the last page and ▲ on the first. In the pack's PCM folder, `NN_Name.wav` with NN from 00 to 127 (with the app or over USB; the number is what counts). Novation Components still sees only the first 64 and leaves the others alone. Still at 64: MIDI 1 / 2's sample mode and sample picker, the granular's source, the stereo pair and copying samples between packs. |
| **Duplicate + pad A**, load another pack, **Duplicate + pad B** | Copies sample A over B (B may be empty). It goes into B's place if it fits; otherwise into the free import memory. It never overwrites a sample that plays. |
| **Shift + Preset** | Chromatic / scale view (5.3). |

- Duplicate lights in this view. Writes to the card: not in the «S» versions nor in the internal memory's pack.
"""),
"drum-cromatica": ("Chromatic and scale view of the drums",
    "**Shift + Preset** with a drum selected. The pads play the sample transposed along the scale.", f"""
- Three rows of notes in the scale and root of the Scales view.
- **K1** = pitch offset in semitones; **Shift + K1** = fine tuning in cents.
- While recording, each pitch is recorded on its own step only. {B}: the pads transpose in semitones on top of K1's pitch and, while recording, stay on their step inside the drum's pitch lane (a step holds a K1 turn or a chromatic note); Clear + K1 to the left (held) deletes both. {YB} With the **extra lane** on the chromatic pitch (factory), the recorded steps go to that lane and the pitch lane stays K1's ([drum track view](#drum-pista)). *(since RC4.02)* While recording (Record + Play), **each pad records a hit with its pitch** on its own step, as a pad of the Note view does: the press's micro step and velocity (on an empty step, probability 7); on a step that already has a hit, the micro step is added and the pitch becomes this one. Steps without a recorded pitch play K1's pitch. **Shift + Play** (quantize) moves the pitch with its hit. (Before, only the pitch was stored, at the step that played: it landed on another step's hit or on a step without one.)
- **The drums' Note view:** pads 25-28 repeat the boxes of drums 4 … 1.
- {VB} **The drums' Note view (the steps):** the sample choice, 16 at a time, has **8 pages** with Octave ▼ / ▲ (before 4): the 128 samples. The two Octave LEDs show the position two pages at a time.
- **Micro-step rollers** {B} on rows 1-3 of the drums' Note view: each column is the drum of its box below (columns 1-4 = drums 4-1, columns 5-8 = drums 1-4), dim in its colour. A drum's left column is its micro steps 1-3 (rows 1-3) and the right one 4-6: drum 1 = pads 4, 12, 20 and 5, 13, 21. **While held** (one or several, of one or several drums), the drum plays on **every step** at those micro steps (with the step's velocity, or 100 on an empty step); they light up while held. **With the transport stopped** {B} too: at the project's tempo, starting when the first one is pressed (velocity 100). **With Record** their hits are recorded into the pattern too (the micro step, and velocity 100 on an empty step).
"""),
"master-fx": ("Master FX",
    "**Mixer**, then **Mixer** again. Effects on the master output, the song pointer, the captured sample and the row of assignable effects. Any other view button leaves.", f"""
### Pads
| Pad | Function | K1-K4 when pressed |
|---|---|---|
| 1 | Gater | division, depth, width, smoothing |
| 2 / 3 | Auto-Filter low / high pass | speed (bipolar {XB}: right free, left synced), depth, resonance, centre |
| 4 | Digitise | sample rate, bits; **K3 = momentary delay throw** while you hold the pad, **K4 = envelope of the amount** {B} (*since RC4.02* fixed: in RC4 and before it never started) |
| 5 | Phaser | speed (bipolar {XB}: right free, left synced), depth, feedback, mix |
| 6 | **Glitch** {B} (in RC0.9, the Vinyl) | Glitch: speed, repeat, delay, chaos / overload |
| 7 | **Captured sample**: play | pitch, mode (one-shot / gate / loop), start, end |
| 8 | Release everything latched (effects, song pointer, sample) and bypass | — |
| 9-24 | **Song pointer**: steps 1-16 | — |
| 25 | (stock) | — |
| 26-30 | **Assignable slots** | the assigned effect's |
| 31 | **Mechanical gesture** {B} (in RC0.9, the Glitch) | gesture: moves, kind, stop time, start time |
| 32 | **Record** the capture | — |

### Effects (pads 1-6)
- **Hold** = on; **Shift + pad** = latched; touching it again releases it. The knob LEDs show the value with their brightness.
- **Clear + knob to the right** = default; while Clear is held the knobs at their default show lavender (Master FX has no automation: no red).
- **Per session** {B}: the effects' 20 knobs, the slot assignments and the compressor are saved with each project.

### Song pointer (pads 9-24)
- **One step held** = retrigger; **two** = momentary phrase between them.
- **Phrase mode** (a latched phrase; pad 9 white): Shift + step = start (end 16); a touch = the end, so the phrase loops between the two; Shift + another = new start; Shift + the start or pad 9 = leave.
- **Step sequencer** {YB} *(Alpha 7.08, untested)*: **hold an effect pad and touch a step** (pads 9-24): that effect plays on that step every cycle. The top effects (pads 1-6), the sample (pad 7) and the bottom slots (pads 26-31) all count; several pads held at once, or one after another on the same step, add up. **Clear + an empty step** = that step silent (the whole master; red LED); **Clear + a step with effects or silent** = back to normal. **Duplicate + a step** = random (violet): each cycle one of its effects plays, picked at random (an empty random step: one of the six top effects); Duplicate again removes it. Steps with effects show the first one's colour; the playing one, white. The sample starts at the beginning of its step. Saved with the project. **It replaces the MIDI 1 / 2 FX sequencer** (pad 31 of the engine row no longer switches it on).

### Captured sample (pads 7 and 32)
- **Pad 32:** hold = records while held (up to 3.46 s); short tap = until the next; **Shift + pad 32** = armed (records the next bar; stopped, from Play). The capture records the output without Master FX's effects; the playing sample goes through them. **Since RC2.01** the capture and the sample sit before the master filter: the filter acts on the sample as it plays and the capture does not hold it.
- **Pad 7:** play; **Shift + pad 7** = latched loop until pressed again. Loop mode (K2 blue) sounds only while held.
- **The loop goes on through a project or pack change** {YB}: with the latched loop playing, load another project or pack (with the transport stopped, as always): the loop keeps playing, with its pitch and points. **Play** does not start at once: it blinks green and the new project starts right when the loop comes round, in time with it; **the loop keeps playing** (with its knobs) and stops as always (pad 7, pad 8). **Play again** while it blinks = start now. The captured sample is not erased. Without a latched loop, loading works as always. The captured samples a pack saved (drums replaced by a capture) load as drums and do not touch the loop.
- It can be assigned to a slot (pad 7 + a pad below) and replace a drum (drum Preset view). When the project is saved it goes into the pack if it fits.

### Bottom row (pads 26-31)
- **Assign:** hold an effect on top (1-6), pad 7 or pad 31 and touch a slot: it stores the effect with a copy of its parameters.
- **Touch the slot** = on while held; **Shift + slot** = latched. The FX sequencer triggers these slots.

### Glitch and mechanical gesture
- **Glitch:** the output becomes a tape head over the recent audio: K1 speed (top normal, middle stopped, bottom backwards), K2 repeat, K3 delay (up to 2.6 s), K4 chaos (lower half) or overload (upper half).
- **Mechanical gesture** {B}: pressing it slows the audio to a stop; releasing restarts it. K1 moves (1-8), K2 continuous kind in colours (tape stop → baby scratch → tear → back spin → rattle), K3 stop time, K4 start time. It uses the Glitch's engine: while it plays, the Glitch waits.
"""),
"vista-fx": ("FX view",
    "The **FX** button: reverb and delay sends per track, as always, plus:", """
| Gesture | What it does |
|---|---|
| **Octave ▲ / ▼** | The knobs = delay / reverb sends. |
| **Shift + knob** | Global parameters: reverb K1 type, K2 decay, K3 damping; delay K1 time, K2 sync, K3 feedback, K4 width, K5 ratio, K6 slew. Saved with the project. |
| **Duplicate** | Reset: sends to 0, master filter centred, Master FX off. |
| **Shift + Octave ▲ / ▼** *(since RC4)* | Master filter resonance +16 / −16; stops at 127 / 0 (with Shift, Octave lights yellow). {YB} With Shift, Octave shows the value the way the original shows octaves: Octave ▼ bright in the upper half, dim in the lower and off at 0; Octave ▲ the other way round, off at 127. Before RC4: **1-16 / 17-32** (green LED). |
| **Shift + pad 25** *(since RC4)* | Master filter off / on: while off, it sounds as with the filter at the centre even if you move its knob (the knob still changes its position); again, the filter comes back at the knob's current position. While off, the filter knob's LED is red; with Shift, pad 25 lights yellow (red while off). Without Shift, pad 25 is the stock one. |
| Bottom row | The same as in Master FX: slots (26-30), mechanical gesture (31), record (32). |

- If Setup routes the returns through strips 3 / 4, their sends are capped at half.
"""),
"sidechain": ("Sidechain view",
    "**Shift + FX**. Each track's sidechain presets as always, plus the knobs:", f"""
| Control | What it does |
|---|---|
| **K1-K4** {B} | Attack, hold, decay and depth of the sidechain of the track of the last preset touched (Synth 1 if none); LEDs in the track's colour. Since RC4.07 their brightness rises in a curve, so the presets can be told apart by eye. |
| **K7 / K8** {B} | Attack / release of the master compressor (switched on in Advanced Setup), white. Saved with the project. |
| **Row 1 pads 1-4** {B} | **Synth 1, Synth 2, MIDI 1, MIDI 2 as the source** of the chosen track's side-chain (the last preset touched), next to drums 1-4 on pads 5-8: every **pattern** note of that track fires the envelope, as a drum hit does (notes played live do not). The chosen one in the track's colour, the others dim. A pad 5-8 goes back to a drum. Saved with the project. |
| **Octave ▼** with the drums | **Sidechain between drums**: ducking pages per drum (rows 3-4) and which drum triggers (row 1, pads 5-8). |
| **Row 1 pads 1-4** on a drum page {B} | **Synth 1, Synth 2, MIDI 1, MIDI 2 as the trigger** of the drum whose preset was touched last: every **pattern** note of that track opens its envelope (notes played live do not). The chosen one in the drum's colour; the others dim. A pad 5-8 goes back to a drum. Like the presets of the side-chain between drums, it is not saved. |
| **K1-K4** on a drum page {B} | Attack, hold, decay and depth of the sidechain of the drum of the last preset touched (starting from its preset's; touching a preset brings them back to it); LEDs in the drum's colour. Saved with the project. |
"""),
"patterns": ("Patterns view and pattern chains",
    f"The **Patterns** button. Columns = tracks, rows = patterns. With the **chain mode** {B}, each pattern can carry a rule «play n times, jump to B; next time, to C».", """
| Gesture | What it does |
|---|---|
| **Shift + Octave ▲** | Turns the whole project's chain mode on (Octave ▲ green). With Shift, the useful Octave lights yellow. |
| **Shift + Octave ▼** | Turns it off (the rules stay saved but are not applied). |
| In the mode: **a pattern** | **A** (yellow); A again = one more repeat (up to 8, the knob LEDs count them). |
| In the mode: **another pattern of the track** | **B** (green); the next one = **C** (red). |
| **Clear + pattern** | In the mode: removes the rule (without a rule, clears the pattern). Outside: clears the pattern, its rule and its order. |
| **Shift + tap Duplicate** {YB} | **Pattern mutate** (from [mefisme's Rhythm Plus](https://github.com/mefisme/rhythm-plus)): each selected track loops a short list of patterns from its chain in another order; the patterns themselves don't change. In its column, the patterns not in the list go dark (the playing one keeps its colour). Another tap = another list. Also in the Mixer. With Shift, Duplicate lights yellow. |
| **Shift + Duplicate held** {YB} | **Mutate settings** (peach: the chosen value bright): column 1 Length 1-4, 2 Length 5-8, 3 length type (as the chain / exact / random up to Length), 4 and 5 Amount in eight steps (column 4 top to bottom all, 7/8, 6/8, 5/8; column 5 half, 3/8, 2/8, 1/8 of the chain's slots change), 6 Repeats (on / off: two neighbours never the same), 7 Keep slot 1 (off / on). Track buttons: bright = selected. Duplicate closes. A new setting is heard at once; going back to a value brings the same list back. |
| **Clear + Duplicate** {YB} | In any view but a track's (there it puts the pattern back as the card has it: [buttons](#botones)): the lists end and the tracks go back to their chains. A pattern pad also ends its track's list. |

- Examples: n = 3 → A A A B A A A C; no C → A A A B; n = 1 → A B A C. B and C play once and the track goes back to A (unless they have a rule).
- Rules travel with the pattern (when duplicated); the mode, with the project and with each scene (9.2).
- **Chains of pattern groups** {YB}: in Beta 5.59 the per-pattern rules (A n times, B, C) give way to **groups**: each track plays **A × i → B × j → C × k** and back to A, where A, B and C are runs of consecutive patterns (for example A = 1-4, B = 3-5, C = 5-8) and i, j, k go from 1 to 16. No B = A × i only; no C = A × i, B × j. With the **chain mode** on (Shift + Octave ▲): **Shift + a start pad + an end pad** of a track = its next group (A, then B, then C; the start in yellow, green, red; a start waiting for its end, white); **a start pad** = **K1** sets that group's repeats (the knob LEDs count them: from 9 to 16 all eight lit and the first n − 8 blue); **Clear + the yellow pad** = the track's chain gone (Clear + green / red = that group only; copies stay); **Duplicate + a start pad**, then a pad of another track = the chain copied there. A scene ends when its longest chain ends (after the last group's last pass), as before. **Scenes:** saving a scene (Shift + a scene pad in the Mixer) saves each track's chain; when the scene starts (or is picked stopped) they come back, and a track with no chain in the scene plays its stock chain. Older projects' per-pattern rules are not used. Everything is kept in the project's file, after the extra lanes; a Components backup does not carry it.
- **Mutate and scenes** {YB}: saving a scene saves which tracks mutate, the seed and the settings; going back to the scene (playing, or stopped from the Mixer) brings the same list back. A mutating track doesn't follow the chain rules; the others do. Changing a track's chain while playing remakes its list with the same seed. **For a mutating track the chain ends with the last pattern of its list**: with chained scenes, the scene moves on when the whole list is over.
"""),
"mixer": ("Mixer view and scenes",
    "The **Mixer** button: levels (Octave ▲) and pan (Octave ▼) as always; **Mixer again** = Master FX.", f"""
| Gesture | What it does |
|---|---|
| **Shift + knob to the right / left** | That track's level to 100 / to 0 (levels page; on the pan page, {B}: the cue mode). Goes out over MIDI and is recorded like a turn. |
| **Pan page: Shift + knob to the right / left** {B} | **Cue mode** on / off (Octave ▼ pink / white; stored in the unit). |
| **Cue mode: a pan knob** {B} | That track's send to the **cue** (right output), from the centre to the right (to the left nothing); Clear + knob = no cue. The knobs pink, brighter with more send. |
| **Scene pads** | As always; a scene saved in **chain mode** shows **peach** and loading it brings the mode back; a normal one turns it off. {B} {YB} **Clear + a scene pad** (the usual scene clear) clears its group chains too. |
| **A tap on pad 16** {YB} | **Solo**: pad 16 **white** (the Mixer's mutes are saved, nothing changes yet). Each **track pad** you tap goes in or out of the **solo group**, which sounds alone (an empty group = the saved mutes). **Another tap on pad 16** brings back the mutes from before. |
| **Pad 16 held + pads 1-8** {YB} | **A new group**: the tracks you tap while holding it sound alone and all the others are muted; the solo stays on when you let go. |
| **A tap on pad 15** {YB} | **Flip** on / off (pad 15 **orange**): while you hold a track pad, that track switches from muted to sounding (or the other way); let go, it goes back. It works **on top of a solo**: the flip starts from what the solo plays. Turning flip on or off leaves the solo alone, and the solo leaves flip alone. Loading another project turns both off without touching its mutes. |
| **Shift + pads 1-8** {B} | **Mute / unmute that track on the next bar**: the pad blinks while it waits; again cancels it. Stopped, at once. |
| **Shift + pads 9-16** | **Repeats** of the current scene (1-8; with Shift the row is yellow, the chosen one green). {B} While playing, with Shift, **the repeat now playing is white** (pad 9 = the first time; on the last one the green pad blinks white / green). {XB} |
| Blinking tracks | They are following a chain rule. {B} |
| **Mixer** again | Master FX. {YB} Held for ½ s or more: Master FX only while you hold it, the Mixer back when you let go (and the other way round from Master FX). |

- A scene ends when its longest chain ends. Saving a scene again does not change its repeats.
- **Cue mode** {B}: the **left output** carries the mix in mono as always and the **right** one only the cued tracks, each at its send. A muted track in the cue plays only on the right, at the step its pattern is on; its pad stays dim and its pad (or Shift + pad, on the next bar) takes it into or out of the mix. The pans are not touched and come back when the mode goes off; saving the project saves the mix's mutes. Reverb, delay and Master FX are the mix's: the cue hears them too.
- **Cue preview** {XB}: with the cue mode on, choosing a Synth 1 / 2 patch in its Preset view (a normal or a Shift press) and **Shift + sample** in a drum's Preset view (on the original, the silent selection) are heard **only in the cue** (right): while you hold the pad and 0.8 s after, that track goes to the cue only (its pattern too, for that moment). A normal drum press still sounds in the mix, and any live hit of that drum (its pads, MIDI, the pattern) brings it back to the mix before it sounds.
- **Metronome in the cue** {XB}: with the cue mode on, the metronome's click (Shift + Clear) and the count-in's sound **only in the cue** (right output): the mix on the left goes out without the click. Without the cue mode, on both outputs as always.

### Global macro view {YB}
**Mixer held + Patterns** (or Patterns held + Mixer) opens and closes it; while it is open, Mixer and Patterns show white and the first button's view stays underneath. Each **knob Kn moves knob n of every track linked to it**, just as if you turned it in that track's view: Synth 1 / 2's macros, the drums' knobs and, on MIDI 1 / 2, the own synth's **page 4** (pad 1, the sequenceable knobs).

| Gesture | What it does |
|---|---|
| **A knob** | Picks it and moves that knob on its linked tracks (with no tracks it moves nothing; its LED dim white). |
| **Pads 1-8** | Synth 1, Synth 2, MIDI 1, MIDI 2, Drum 1-4 for the picked knob: **bright = linked**, dim = not; a tap toggles. |
| **Pads 9-16 / 17-24 / 25-32** | The **Mixer level**, the **reverb send** and the **delay send** of the same tracks (same order) for the picked knob, the same way: the knob moves them as their knob in the Mixer (levels page) or in the FX view. |
| **Octave ▲ / ▼** {YB} | **Page 2** / page 1 (the lit Octave is the way to the other). Opening the view = page 1. |
| **Page 2: the pads** {YB} | A **grid**: **column n is knob Kn and track n** (K1 Synth 1 … K8 Drum 4); **row 1 = the track's K5 (cutoff), row 2 = its pan, row 3 = its K3 (envelope), row 4 = its K8 (FX)**. Lit (the track's colour) = that knob moves it; dim = it doesn't; a tap toggles. |
| **Page 2: a knob** {YB} | Moves everything lit in its column at once (MIDI 1 / 2: their page 4, as on page 1). The grid is saved with the project. |
| **Mixer or Patterns alone**, or any button but Record, Play, Clear and Duplicate | Closes the view (and does what it always does). |

- At first no track is linked; each knob has its own tracks, saved with the project.
- A linked knob's LED shows the colour of its first linked track in any row: bright for the picked one, dim for the others; with no links, off.
- {YB} Since Alpha 7.47 the links of a project saved with Alpha 7.16 are no longer loaded.
- The master filter knob is the same as always.
"""),
"projects": ("Projects view",
    "The **Projects** button: loading and saving projects as always, plus copying.", f"""
- **Duplicate + pad A** (a project) = the source (yellow, blinks); Duplicate + A again forgets it.
- **Duplicate + pad B** = copy. B empty: written at once; B in use: it blinks white and Duplicate + B must be repeated within ~5 s. Never the loaded project. {B}
- **To another pack:** pick the source, load the other pack, go back to Projects and Duplicate + B.
- The project saved on the card is copied; while copying the device does not respond for a moment. In another pack it plays with that pack's patches and samples *(writes to the card)*.
"""),
"packs": ("Packs view",
    "**Shift + Projects**. Loading packs as always, plus deleting.", """
1. Touch **Clear** (no Shift): for ~5 s the packs that can be deleted blink (never the loaded one). Clear lights steady white in this view.
2. Touch the pack: only that one blinks; it is not loaded.
3. **Clear** again within 5 s: deleted. The slot can be reused after a restart. Since RC4.19 its pad goes dark at once and the slot takes a **Duplicate** without a restart (before, it stayed lit and taken until a restart).
4. If you do not delete: since RC4.19 the question is forgotten after 5 s (before, the pads blinked again every minute and Clear then deleted the pack asked).

- **The internal memory's pack** (the first one) is read-only for the mod: it cannot be deleted and nothing of the mod is written into it (copies, patches, captures); the Save LED turns red for 1.5 s. It can be read and copied from to a pack on the card *(writes to the card)*.
"""),
"datos-patron": ("What a pattern holds and how to make sure it is saved",
    "Every track has 8 patterns per project. What is in a pattern travels with it (Duplicate, chains, scenes) and reaches the card when you **save the project**.", f"""
### What each pattern carries
| What | Tracks | How it gets there |
|---|---|---|
| Notes, velocity, gate, micro steps and probability of every step | all | As on the original |
| Knob automation: the macros of Synth 1 / 2, the MIDI template knobs, the drums' stock knobs, Mixer level and pan, reverb / delay sends | all | As on the original: **Record** and turn, or hold a step and turn |
| Sample flips | drums | As on the original |
| First and last step, sync rate and direction | all | Pattern Settings, as on the original |
| **Random-mutate, frequency and dynamics** of every step {B} | all | [Probability view](#probabilidad) |
| **Fractal / deconstructed order** and **chain rule** (n passes, jump to B / C) {B} | all | [Pattern Settings](#pattern-settings), [Patterns](#patterns) |
| **Step that releases the automation** {XB} | Synth 1 / 2, MIDI 1 / 2 | Velocity view, Shift + step pad ([track view](#synth-nota)) |
| **Own-synth lanes** (the 8 sequenceable knobs) {B}; {XB} the **snapshot** of Record + step | MIDI 1 / 2 | Record and turn ([knob pages](#midi-knobs)) |
| **Step-drummer notes**: in automation lanes (MIDI 1 / 2: the pitch one and, for its page 2, the Release one; Synth 1 / 2: its macro's) | Synth, MIDI | [Step-drummer](#step-drummer) |
| **FX sequencer values** | MIDI 1 / 2 | [Step-drummer](#step-drummer) |
| **Sample-mode sample flips** (in the track's level lane) {B} | MIDI 1 / 2 | [Sample picker](#midi-muestra) |
| **Drum chromatic steps** (in the drum's pitch lane) {B} | drums | [Chromatic view](#drum-cromatica) with Record |
| {YB} **The drums' extra lane** (the chromatic pitch or the assigned knob; in each step's spare bits; code 126 = the automation view's **mark**) | drums | [Drum track view](#drum-pista) with Record; the automation view |
| {YB} **The own synth's extra lanes** (up to 25 a pattern, two values a step; in the project's file, after its 160 780 bytes) | MIDI 1 / 2 | Record and turn a knob that is not a sequenceable one; the Record + step snapshot |
| {YB} **The drums' states and ramps** (state locks: in the same bits, the state's number or «ramp»; the states, in the project) | drums | [Drum track view](#drum-pista) with Record; the automation view |
| Hits of the **rollers** and of the **drum arpeggio** | drums | With Record, as normal hits |
| {XB} The **copy of the own synth** of MIDI 1 / 2 (in the settings of patterns 1-5, without changing what they play) | MIDI 1 / 2 | On its own, when the project is saved |

- **Not in the pattern**, although chosen with it on screen: the **arpeggiator** (on, order and resolution; {XB} its **modifiers**) and the **gate by holding** are saved in the **project** per track (the arpeggiator per track and pattern number: **duplicating the pattern does not copy it**).
- **Duplicating a pattern** copies everything in the table. **Clear + pattern** in the Patterns view (outside chain mode) deletes it with its rule and its order.

### How to make sure it is saved
1. **A knob turned without Record** changes the sound of the whole project (the patch, the drum knobs, the Mixer…), not the pattern. To make it change **at a step or along the pattern**, record it: **Record** with the sequencer running, or **hold a step and turn** (as on the original).
2. **Save the project: Save twice** (the first press flashes white; the second, fast green). It goes to the last slot used; for another slot, in the Projects view: **Save + the slot's pad** (as on the original). Everything marked «project» or «pattern» in this guide only reaches the card this way.
3. **Loading another project or switching off without saving** loses the changes since the last Save (as on the original). At power-up the last project used is loaded, as it was saved.
4. **Save always off** = **Save Lock** is on (Shift + Save at power-up, an original feature): repeat the gesture to remove it.
5. **The MIDI 1 / 2 own synth** keeps its values **in the device settings** (the same for every project): {XB} also **with the project** when it is saved. To keep a sound across projects or packs, **save it as a patch** ([MIDI 1 / 2 Preset view](#midi-preset), Clear + pad twice). To make it change inside the pattern, use page 4 (the lanes) or the step-drummer.
6. **A Synth 1 / 2 patch** as it sounds (knobs, edited macro destinations, MIDI received) goes with the project; to have it in the pack and use it in other projects, **save it** in the [Preset view](#synth-preset) (Clear + pad twice) {B}.
7. **Before switching off:** stop the sequencer and wait **2 s** without touching the MIDI 1 / 2 engine (its settings are written to the card only with the transport stopped, so as not to break up the audio), and switch off with the **power button**.
8. **Without a card (the internal memory's pack)** and with the **S** versions, the mod writes nothing of its own: patches, samples and copies are not saved (the Save LED turns red). Projects are, as on the original.
9. {YB} **Back to the saved pattern:** Clear + Duplicate twice in a view of the track puts the pattern it shows back as the card has it (as of the last Save); see [buttons](#botones).
9. {ZB} **Saving while it plays:** by default the project saves at once, as on the original, though the clock can stumble for a moment. With the **delayed save** ([Advanced Setup](#advanced-setup), pad 22) on, Save twice with the sequencer running leaves the save **pending** (Save blinks yellow) and writes it **when you stop**; if you ask the project for something else first (loading one, saving into another slot) or turn pad 22 off, it is saved right then. If you change pack before stopping, that save is dropped. With a save pending, stop the transport before switching off.
"""),
"guardado": ("What comes back after a restart and where it is saved",
    "Five places: the **pattern**, the **project** (both when the project is saved), the **pack** (at once, on the card), the **device settings** (on their own, for every project) and none (lost at power-off).", f"""
### The project (Save twice)
| What | Where it is used |
|---|---|
| As on the original: the Synth 1 / 2 patches as they sound, the drums' chosen samples and knobs, Mixer, sends and reverb / delay parameters, side-chain, scenes and chains, tempo, swing, scale and root | — |
| **New drum knobs**: envelope, ring mod, LFO, filter and its mode, start, cut, attack, bitcrush, distortion type; the chromatic view's semitone | [Drums](#drum-pista) |
| **Noise source** of Synth 1 / 2 (audio inputs) | [Source view](#synth-fuente) |
| **Master FX**: the 20 knobs, the effects assigned to the slots, compressor attack / release | [Master FX](#master-fx), [Side-chain](#sidechain) |
| **Side-chain**: Synth 1 / 2 and MIDI 1 / 2 as a source; K1-K4 of the drum pages | [Side-chain](#sidechain) |
| **Chain mode** (and in each scene), **scene repeats**, the **cue mode** sends | [Patterns](#patterns), [Mixer](#mixer) |
| {YB} **Pattern mutate**: which tracks mutate, the seed and the settings (and in each scene) | [Patterns](#patterns) |
| {YB} **Global macro view**: what each knob moves (each track's knobs, its level, its reverb and delay sends) and the page-2 grid | [Mixer](#mixer) |
| {YB} **Macros 2 automation** of Synth 1 / 2 | [Synth source](#synth-fuente) |
| {YB} Synth 1 / 2's **Macros 2**: which parameter each knob moves | [Synth source](#synth-fuente) |
| {YB} **Chains of groups**: each track's and each scene's (in the project's file, after the extra lanes) | [Patterns](#patterns) |
| **Count-in** (the click, as on the original, is not saved) | [Buttons](#botones) |
| **Arpeggiator** of notes and of drums (per track and pattern; {XB} with its modifiers), **gate by holding**, **fixed length** | [Pattern Settings](#pattern-settings), [Micro Step](#micropasos) |
| **Custom scale** and {XB} **Jankó** | [Scales](#escalas) |
| MIDI 1 / 2 own synth: **gate retrigger**, **LFO shape**, the step-drummer's pitch-vel toggle and page 2 destination | [Knob pages](#midi-knobs), [Step-drummer](#step-drummer) |
| {XB} **Stereo drum pairs**: on, distance, width and deviations | [Drums](#drum-pista) |
| {YB} **The random-mutate factor** of each track and each drum's **micro steps** (mode 2) | [Probability view](#probabilidad) |
| {YB} **Jump sequencer** of MIDI 1 / 2: which track each one points at | [MIDI Preset view](#midi-preset) |
| {YB} **What each drum's extra lane carries** (lane or state locks) | [Drums](#drum-pista) |
| {YB} **The drums' states** (up to 80, with their 14 values; saved with the project and its scenes) | [Drums](#drum-pista) |
| {XB} **The whole own synth** of MIDI 1 / 2: engine, values, matrix, destinations of the sequenceable and {XB} non-sequenceable knobs, FM, voice mode, stereo (loading a project that carries it, the project's wins; an older one leaves the sound as it was); {YB} the 8-operator FM, in the settings of Synth 1 / 2's patterns | [MIDI Preset view](#midi-preset), [8-operator FM](#midi-fm8) |

### The pack (written to the card when you do the gesture)
| What | Where it is used |
|---|---|
| **Saved Synth 1 / 2 patches** {B} (Clear + pad twice); swaps and copies between packs | [Synth Preset view](#synth-preset) |
| **Own-synth patches** of MIDI 1 / 2 (64 per pack, {XB} 128; shared by both tracks: engine, values, step-drummer, {NB} matrix, {XB} FM, destinations of the sequenceable and {XB} non-sequenceable knobs, voice mode; {YB} the one-oscillator mode's sub-oscillator and noise; the 8-operator FM in an extra slot of the same bank, after its 8 patches; Components' «Send patches» no longer erases them) | [MIDI Preset view](#midi-preset), [8-operator FM](#midi-fm8) |
| **Samples**: swaps, copies between packs and the **capture** replacing a drum (this one when the project is saved, if it fits) | [Drum Preset view](#drum-preset) |
| **Projects copied** to another slot or pack; **deleted packs** | [Projects](#projects), [Packs](#packs) |

### The device settings (on their own, for every project)
| What | Where it is used |
|---|---|
| As on the original: channels, CC / note / Program Change filters, clock, master compressor on, brightness, Save Lock | [Setup](#setup), [Advanced Setup](#advanced-setup) |
| **MIDI 1 / 2 engine**: the engine chosen, all its values, oscillators and order (pads 28 / 29), step-drummer on and its destination, FX sequencer, patch flip | [MIDI Preset view](#midi-preset) |
| **MIDI Thru jack mode** (Thru, Out 2, Merge, Filter), the project's **Program Change channels**, **cue mode** | [Advanced Setup](#advanced-setup), [Setup](#setup), [Mixer](#mixer) |
| {XB} The drums' **General MIDI mode** and its notes; **USB merge**; **external keyboard to the arpeggiator**; the pads' **velocity curve**; {YB} **velocity → amplitude / filter** (Setup K1 / K2), **input gain** (Advanced Setup K3) | [Setup](#setup), [Advanced Setup](#advanced-setup) |
| {ZB} **Delayed save** | [Advanced Setup](#advanced-setup) |
| {YB} **Knob hold** | [Setup](#setup) |
"""),
"datos-perdido": ("What is lost at a restart",
    "Whatever is in none of the tables above lives only in memory and is gone at power-off (or when another version is installed).", f"""
| What | At power-up |
|---|---|
| **Everything changed since the project's last Save** (as on the original) | The project comes back as it was saved |
| **Master filter** and its **resonance** (as on the original); {XB} the master filter switched off with Shift + pad 25 | At their initial values; the filter, on |
| **Click** on / off and **View Lock** (as on the original) | Off |
| **Latched effects**, **song pointer** and latched sample of Master FX | Off; the song pointer at 0 |
| **Record in the Setup view** (record the internal routings) | Off |
| {YB} **Knob hold** (Setup's Preset) | Off |
| In the Side-chain view, the **triggers of a drum** by another drum or by a pattern (pads of the drum pages) | Those of the drum's preset |
| Pending **mutes on the next bar** (Mixer, Shift + pad) | — |
| {YB} Synth 1 / 2's **section page** and the picked **macro slot** | Macros; none |
| **Latched notes and chords** (Shift + key, Shift + root), the **chord screen** (type and modifiers) and the half-step of **Octave with Jankó** {XB} | No latch; the defaults; Octave at 0 |
| **Split keyboard** and open views (step-drummer, macro editor, picker, {YB} the flip view); {YB} the step flip's **last target** | Closed; the target, Synth 1 |
| A **sample or patch waiting** to be copied into another pack (Duplicate + A) | Nothing waiting |
| The Master FX **capture** unused, or used in a drum without saving the project | Empty; the drum with its pack sample |
| The own synth's **mod matrix** not saved in a patch {NB} ({XB}: also saved with the project) | Off |
| The pass counters of **frequency** and of the **fractal** order (they restart when stopped) | From the first pass |

- **Installing another version** restarts the device: what was not saved is lost; the project, the pack and the settings stay.
- {YB} **The own synth's extra lanes:** they live in the project's file; a Components backup does not carry them (sending the same project back to its slot keeps them).
- {YB} **Chains of groups:** also in the project's file; Components does not carry them (sent back, the tracks go back to their stock chains).
- **Going back to the official firmware:** projects and packs saved with the mod open on the original; the mod's own data sits in parts of the files the original does not use, and the original does not read it.
"""),
"midi": ("MIDI: own behaviours, new CCs and NRPNs",
    "Everything new goes out and comes in over CC / NRPN, following the Setup's CC Tx / CC Rx filters. The original device's parameters keep the numbers of Novation's guide (see the next section).", f"""
### Channels (as on the original, changeable in Setup)
Synth 1 = channel 1, Synth 2 = channel 2, drums = channel 10, project and Master FX = channel 16 (those of Novation's guide); MIDI 1 / 2 = the channels chosen for them in Setup.

### Own behaviours
| What | How |
|---|---|
| **External keyboard on MIDI 1 / 2** {B} | Notes coming in on the channel of MIDI 1 / 2 (USB or DIN) play its own synth and are recorded; they are not sent on to the output. |
| **External keyboard to the arpeggiator** {XB} | Setup, Note button: notes coming in on the channel of Synth 1 / 2 or MIDI 1 / 2 go through its arpeggiator. |
| **Patch flip** | MIDI 1 / 2 Preset view, pad 26: every note of the track goes out as a Program Change on the track's channel. |
| **Jump sequencer** {YB} | MIDI 1 / 2 Preset view, pads 9-16 of the engine row: while pointing at another track, the MIDI track sends no notes; its notes make that track jump. Pad 27 blinks. Pointing turns the engine off and turning an engine on stops pointing. |
| **The project's Program Change** {B} | Setup, pads 29 / 30: listen channel and output channel (16 by default); what arrives on the listen one is sent again on the output one. |
| **MIDI Thru: Merge and Filter** | Advanced Setup, Duplicate: Thru (hardware), Out 2, Merge (DIN In + the device's MIDI), Filter (DIN In without the device's channels). No SysEx. |
| **USB merge** {XB} | Advanced Setup, pad 23: what comes in on the DIN In also goes out over USB (without the clock with Clock Tx, without SysEx). |
| **Delayed save** {ZB} | Advanced Setup, pad 22: saving the project while it plays waits until you stop (Save blinks yellow). Off by default: as the original. |
| **General MIDI mode of the drums** {XB} | Setup, K4 / K5-K8: the hits of Drum 1-4 go out as the GM note chosen instead of 60 / 62 / 64 / 65. Inside, the sound is the same. |
| **Stereo drum pair** {XB} | Drum 2 / 4's notes play it alone, on the right; its pattern neither sounds nor goes out over MIDI while the pair lasts. |
| **Record the internal routings** {B} | Setup, Record: what a MIDI track sends to a synth on the same channel is also recorded in the synth; {XB} nothing is recorded in a track muted in the Mixer. |
| **New knobs** | Turning them (also with Clear) sends their CC / NRPN; receiving it moves the knob. The Mixer's level to 100 / 0 (Shift + knob) goes out as a turn. |
| **No MIDI** | The own synth's mod matrix, the FM, the voice mode and the destinations of the sequenceable and {XB} non-sequenceable knobs have no CC / NRPN: they are saved in the own patches. |
| **Selecting an NRPN** | CC 99 (MSB), CC 98 (LSB), CC 6 (value), in that order; the device remembers the chosen NRPN until the next CC 99 / 98. |
"""),
"destinos": ("Mod matrix and macro destinations",
    "The stock synths (Synth 1 / 2) have Novation's matrix and macros; the MIDI 1 / 2 own synth has its matrix and its lanes.", f"""
The official reference is Novation's **Programmer's Reference Guide**, version 3 ([PDF]({OFFICIAL_REF}), on the [Circuit Tracks downloads page]({OFFICIAL_DL})). For every macro slot it gives: «macro knob 1 destination A NRPN 3:0 0 – 70 0» (Novation, *Circuit Tracks Programmer's Reference Guide* v3, «Macro Knobs»).

### Synth 1 / 2 mod matrix (stock, unchanged)
- Edited from Components or over MIDI (the synth's channel); the device has no view for it. Every slot: source 1, source 2, depth (−64..63) and destination. The official guide lists 12 slots from **NRPN 1:83** (source 1, source 2, —, depth, destination: 5 numbers per slot); the firmware has 20, with the same pattern.
- **Sources (0-12):** 0 direct, 4 velocity, 5 keyboard (note), 6 / 7 LFO 1 (unipolar / bipolar), 8 / 9 LFO 2 (unipolar / bipolar), 10 amp envelope, 11 filter envelope, 12 envelope 3.
- **Destinations (0-17):** 0 pitch of both oscillators, 1 / 2 pitch of oscillator 1 / 2, 3 / 4 v-sync 1 / 2, 5 / 6 pulse width / index 1 / 2, 7 / 8 level of oscillator 1 / 2, 9 noise level, 10 ring mod level, 11 filter drive, 12 filter frequency, 13 resonance, 14 / 15 LFO 1 / 2 rate, 16 amp envelope decay, 17 filter envelope decay.

### Synth 1 / 2 macros (stock) and their editor {B}
- 8 macros per patch, position = **CC 80-87**; every macro, 4 slots A-D. Slot r (0-3) of macro k (1-8): **NRPN 3:(16 (k − 1) + 4 r)** = destination, + 1 start, + 2 end (the stretch of the knob's travel, 0 / 127 by default), + 3 depth (64 = 0).
- The official guide gives the destination as «0 – 70» without naming them: the list below names each one (70 destinations, 0-69).
- **On the device:** [source view](#synth-fuente), pad 32 = editor (slot, start, end, destination, depth). The edits go into the project's patch; Clear + pad twice in the [Preset view](#synth-preset) saves it to the pack. {YB} The editor is on pad 26; **Duplicate + knob** on the section pages also puts a parameter into a slot.
- The editor's knob walks the destinations with a CC first (by CC number), then the NRPN-only ones; on the pads, white = CC, light blue / magenta / violet = NRPN of banks 0 / 1 / 2.

### The MIDI 1 / 2 own synth's matrix (own) {NB}
- [MIDI Preset view](#midi-preset) with the engine on, **pad 6**: the 8 knobs are 8 **sources**: K1 velocity, K2 note, K3 random per note, K4 LFO 2, K5 envelope 2, K6 a drum's hit, K7 position in the pattern, K8 stepped random ({XB} LFO 2 also synced to tempo).
- **The knob's position is the destination and the amount:** left = off; turning right walks every parameter of the knob pages (page 1's, then page 2, page 3 and those of page 5 not met before), 16 steps per destination, the amount growing inside each stretch. LED = the colour of the destination's page; brightness = amount.
- Several sources on the same destination add up; the parameter's stored value does not change. Details: [Mod matrix](#midi-matriz).

### The own synth's sequenceable (page 4) and non-sequenceable knob destinations {XB}
- The 8 sequenceable knobs (page 4) are the automation lanes (by default: TUNE, Release, Env → level, Env → filter, Filter, Resonance, LFO speed, Effect). **Shift + knob** = its destination, among the same parameters and colours as the matrix; **Clear held, then Shift + knob** = the default one. Saved with the own patch and with the project. Details: [Knob pages](#midi-knobs).
- **Non-sequenceable knobs** (Shift + pad 4): the same choice of destination, on 8 knobs that are not lanes; by default Attack, Decay, Sustain, SHAPE, LFO → filter, Env → pitch, MIX OSC 1 / 2, VCA gain; saved with the own patches.

### Step-drummer destinations
- MIDI 1 / 2: pads 17-24 of its view = the engine parameter every step moves; Synth 1 / 2: macros 1-8. Details: [Step-drummer](#step-drummer).
"""),
"instalar": ("Installing and going back",
    "`tools/rc_uploader.html` patches the official firmware in the browser and sends it over Web MIDI.", """
1. Download Novation's official firmware 1.2.1, open `tools/rc_uploader.html` in Chrome and connect the Circuit Tracks over USB **in bootloader mode: hold Scales + Preset + Note while switching it on**. **Never install with the unit switched on normally**: with the firmware running, the install can write over the internal memory (pack 0 and the settings are lost). The installer only sends after **Identify** finds the unit in bootloader mode; since RC4.23 / Alpha 7.48 the running firmware ignores an install.
2. Pick the version (RC4, the safer RC4S, or an earlier one) and send. Novation's bootloader is not touched.
3. **Back up the card first.** With the versions that do not end in «S», do not use the internal memory for projects.
- **Going back:** send another version or the official firmware. If it does not boot: **Scales + Preset + Note** at power-up.
- **New builds:** in step 2, **Check for new builds** looks up the published ones (it needs the internet) and adds to the list those your installer does not carry; you pick and send them like the others.
"""),
"app-sd": ("Card and device app",
    "[Open it in the browser](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) (Chrome or Edge, nothing to install) or [download `hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip), unzip it and open `hr_app.html` in Chrome or Edge. It needs no installation and no server. It is the one app: at the top, the **Hacks · Circuit Tracks** view is the card and device app described here, whole; **Between the two** moves samples, patterns and FM patches between a Circuit Tracks and a Circuit Rhythm; **Remix · Circuit Rhythm**, the Rhythm's; **Patch editor** and **Firmware** (the installers). The separate apps of each device are no longer maintained.", """
It organises, from the computer, what is on the microSD card or on the device connected by USB. It also works with the official firmware; only the custom patches belong to the mod.

### Opening
- **Open folder…**: choose the `Tracks` folder of the card or of a copy on the computer.
- **Device…**: the Circuit Tracks over USB. Close Components and accept the MIDI permission. Save the project first. The transport stops and the panel stays locked until **Disconnect device**; closing the page without disconnecting releases it too.
- **↻** reads what is open again. **Backups:** choose the folder on the computer where the app keeps what it replaces or deletes.
- **Firmware** (top) {YB}: **automatic** = with the device connected, the app asks it which firmware it runs. Beta 5.47 and later answer with their name (shown in the notice at the top) and the app offers everything. With no answer (the official firmware or an older build), only what the official firmware understands is left: no **Custom patches** (nor **Import DX7…**), no own synth in **Project sounds…** and, when editing a pattern, no order, random-mutate, frequency, dynamics or automation-release mark. With a folder (no device) everything is there. **Stock only** / **Hacks** set it by hand: choose **Hacks** if the device runs a Hacks build older than Beta 5.47. The **Patch editor** of the Hacks + Remix app asks the same question: with no answer it sends nothing to the device (button **Es Hacks: enviar igualmente**).
- **Old version** {YB}: with an internet connection, the app looks at the published versions. If the device does not answer, or runs a Beta or an RC older than the newest published one of its series, the notice at the top links the **installer**; the Patch editor shows the same link next to its status.
- **Black box…** {YB}: if the panel hangs while playing (the music goes on, but no pad or button answers and the lights do not change), after 15 s the device records what happened last and restarts by itself; when it comes back, **Save blinks violet** for 30 s. Then connect the device, press **Black box…**, **Save…** and send the `.json` file (it holds the last presses, the view and where the stuck program was). Then **Clear**: while it holds a record it records nothing more. **Capture now** saves the present moment without a restart. No session is opened: the panel is not locked. With the music stopped it never restarts. Beta 5.51 and later. **From Beta 5.53 it also records restarts**: a **processor fault** (where the program was and what failed), a **lock-up** (the main loop not running for more than 1.5 s, until the device restarts by itself) and a **watchdog** restart (the last presses before it); when it comes back, Save violet. What it records stays while you keep using the device: **it is only lost if the power goes** before you read it. **From RC6, Save held for 2 s** stores the state of MIDI 1 / 2's own-synth voices in the black box (for the high pitch that gets stuck on every voice): when it happens, hold Save for 2 s (Save blinks violet; if a save starts, cancel it), connect the device and send the **Black box…** file.

### The two columns
Each column opens a folder, a card or the device, with its own pack. A click chooses a row; Ctrl adds and Shift chooses a range.
- **Copy** and **Move** send the selection to the other column: to the slot chosen there or, with none chosen, to the first free one. If it is in use, the app asks: overwrite or, when moving, swap.
- **Delete** removes the selection, after asking. **Edit** opens the selection in **Custom patches**, **Patterns** and **CC presets**; so does a double click.
- **Rename / order…** changes the name or the number of one chosen row in **Packs**, **Nova synths**, **Drums** and **Custom patches** (in **CC presets**, the name only: the projects of every pack choose presets by their number). **An occupied number = the two swap.** A new name changes only the name. **A new number for a sample or a Nova synth that projects of the pack use asks what to do with them: «Move their references»** rewrites those projects so each one still sounds the same; **«Leave them»** keeps them on the old number, which now holds something else. What gets rewritten: each drum's sample and its sample flips, the MIDI 1 / 2 own synth's sample and its flips, and the Synth 1 / 2 patch (the log says which projects were updated). Custom patches are found by their sound and no project names a pack: they just move. The app only takes names the device and the card accept: ASCII letters, digits, spaces and signs (no accents); for packs and samples, no `\\ / : * ? " < > |` and no space or dot at the end, and at most 27 characters for a pack and 23 for a sample (30 with the number and the extension); patches 16; CC presets 32. Over USB the pack the device has loaded is not renamed or moved (it would reload the project); in the loaded pack the app warns before rewriting its projects.
- **Colours…** {YB} (Hacks · Circuit Tracks view, **Drums** tab, or «Between the two», **Samples** tab): each sample's colour on the device, as a tag in its name (`~K` kick…, [drum Preset view](#drum-preset)). With **samples chosen**: their colour (or none) in one step. **By words…**: in one or several packs, the app gathers the words that repeat in the names (kick, snare, HH…) and offers a category for each; change any you like and **Set the colours** renames the files (the numbers stay: so do the projects). It can keep the colours already there, change them or remove them. Each sample in the list shows its colour.
- **Device…** in «Between the two» {YB}: each column can be a device connected over USB, a **Circuit Tracks** or a **Circuit Rhythm**, to move samples, patterns and patches from one to the other. It uses its view's connection (Hacks or Remix): if it is not connected, the app opens that view to connect it and comes back by itself.
- **Progress bar** {YB}: every long task (copies, colours, banks…) shows its bar, «done / total», the current file and, over USB, the bytes and the time left; from the Hacks and Remix views too.
- **Bank and starter sounds…** (the master app, «Between the two» view, Patches tab, with a card open): the **Hacks bank** (64 own-synth patches of MIDI 1 / 2 laid out as a pack's 4 pages, a category per row of 8: basses, leads, pads, keys and organs, plucks and sequences, brass / strings / bells, VA-drum drums, effects and textures; each with its page-4 and Shift + pad 4 knobs, its voice mode and its mod matrix; list in [docs/bank](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/bank)) or the app's demo patches (the 48 FM instruments the firmware no longer carries since Beta 5.58; the 33 classics; or all 81) into the custom-patch slots of **one, several or all the packs** (the *All the packs* box), from the slot you choose; **Slots in use**: *replace*, *do not overwrite: skip them* (that patch is not written there) or *do not overwrite: only into free slots, in order*. **To several packs…** (next to Copy, in Patches and Samples): the chosen rows into the same slots of several or all the packs of the other side's card, with the same three modes.

### The tabs
| Tab | What is there | What you do |
|---|---|---|
| **Packs** | The packs of the card or the device | Copy, move, delete and export whole packs. The internal pack is not shown |
| **Nova synths** | The Synth 1 / 2 patches of each pack, each in its category's colour (the colour key on top) | Copy, move, delete, export |
| **Drums** | The pack's samples and the sample memory they take | Listen with ▶ or a double click, copy, move, delete, export |
| **Custom patches** | The patches of the MIDI 1 / 2 own synth | Edit the engine, its parameters and the name; copy, move, delete, export; **Import DX7…** |
| **Patterns** | The 64 patterns of a session: 8 per track | See, copy, move, clear, export; edit the note tracks |
| **CC presets** | The MIDI tracks' 8 CC templates | **Read from device**, change, **Send to device**; **Open…** and **Save…** as `.ctcc`; **Factory** |

### Which projects use what
In **Nova synths**, **Drums** and **Custom patches**, before the name: **● n** = n projects of the pack use it; **○** = none. Hovering, or choosing a single row, shows the list: project and track. Deleting something in use, the app warns.
- **Nova synths:** the patch Synth 1 / 2 points at in each project. The project carries its own copy, which is what a load plays; when it is no longer named like the slot, the list gives its name.
- **Drums:** each drum's sample, the sample flips of its steps and, with the MIDI 1 / 2 own synth, the sample of the granular or sample engine and its flips.
- **Custom patches:** a project keeps no patch number. It counts when the own synth saved with the project sounds the same: same engine and same values, even with another name.
- With the device connected the list is not read by itself: press **See which projects use them** (it reads every session of the pack over USB).

### Importing DX7 voices
In **Custom patches**, **Import DX7…** opens a DX7 `.syx`: a 32-voice bank (4104 bytes), a single voice (163 bytes), several messages in one file or a 4096-byte bank without a header. The list shows each voice with the slot it goes to: **From slot** picks the first (by default the chosen row or the first free slot), **Skip the slots in use** overwrites no patch (unticked, the ones replaced carry ⚠), **All** / **None** and the boxes choose the voices.
- Each voice becomes a custom patch: the oscillator with the **8-operator FM** on (the DX7's 6 operators; 7 and 8 silent), poly voice mode and the voice's name. Envelopes, levels, ratios, scaling, velocity, algorithm, feedback and transpose, in the DX7's units. The DX7's LFO is kept in the patch but does not play yet.
- It needs Beta 5.20 or later on the device: the 8-operator FM is stored in an own record at the end of the patch bank. Copy, move, delete and export carry that record with the patch; in the **Editor**, such a patch shows its algorithm and its operators are edited on the device.
- A wrong check byte does not stop the import: the app says so.

### Patterns
- At the top you choose the pack and the session. The third selector filters: **With content**, **All** or one track.
- Each row gives the track and pattern (`Synth 1·3`), what it holds and its steps, with a grid of its notes. With the device connected, also the track's **channel**; the channel is kept on the device, not in the session.
- Choosing a row shows the pattern large below: a piano roll for note tracks, velocity bars for drums, with sample flips in amber and rollers split.
- A double click edits a note track: first and last step, sync rate, direction, order, notes and automation lanes. **Drum patterns can be seen, copied and exported, but not edited yet.**
- **Project sounds…** (at the top, with the chosen session): what that project loads. **Synth 1 / 2** = the Nova slot it points at and the copy a load plays (its initial state: **Take the slot's** replaces it with that slot's patch); **MIDI 1 / 2** = the project's own synth (from a custom patch, with its 8-operator FM and its wavetable; **Edit its initial state…** opens the patch editor on the project's copy); **Drum 1-4** = each one's sample. **Save to the project** writes that session only; the pack's slots do not change.
- A drum pattern only goes to another drum track. A copy leaves in the destination the chain rules and the project data kept in the pattern's settings; on drums, also the per-step frequency and random-mutate.

### Export
**Export…** saves the selection on the computer, with no card folder and no full dump. With nothing chosen, it exports everything in the list (in **Packs** you have to choose). One item asks for a file name; several, for a folder.

| Tab | File |
|---|---|
| **Nova synths** | A 350 B `.syx`, the format of a patch in Components' packs |
| **Custom patches** | `.ctm` (172 bytes; 396 with the 8-operator FM) |
| **Drums** | `.wav` |
| **Patterns** | `.mid` and `.ctpat` (the exact data); with just one, you choose which |
| **CC presets** | One `.ctcc` with all 8; with the device connected, read from it first |
| **Packs** | One folder per pack, with all its files |

- The `.mid` is one loop of the pattern, forward from its first step to its last, on the track's channel. It has no direction, sample flips or automation, and a long note stops at the end.
- Exported files cannot be loaded back from the app yet, except `.ctcc`.

### Snapshot and Restore
With the device connected:
- **Snapshot…** makes a `Circuit_<date>` folder with all the packs, the internal pack and the CC presets. That folder also opens with **Open folder…**, like a card.
- **Restore…** asks for that folder, compares each file by size and CRC and shows a plan: what it writes, what it deletes and what is already equal. It only changes what differs, and what it replaces goes to your backups folder first.
- The internal pack is not written back, and packs that are not in the snapshot stay.
- **Left out:** the device's settings, which cannot be written, and whatever is unsaved in the project.

The bar at the bottom shows the progress: percentage, MB, speed, time left and file. With patches and patterns it moves by items.

### Precautions
- **Take a snapshot or a copy of the card first.** Writing over USB has been tested on a real device, but there may be bugs still undiscovered.
- **Over USB, each write deletes the old file first.** That is why the backups folder is compulsory with the device.
- **Never leave copies inside a pack:** the device finds files by their `NN_` prefix and a copy can take the original's place. If the app warns about files that can hide the pack's own, remove them from the computer.
- **The loaded pack:** if you write to it, it reloads on disconnect and unsaved edits are lost.
- Connecting overwrites about 1.7 s of an unsaved captured sample. Do not use Components at the same time.
"""),
}


# what each view offers, in user terms (make_guide.ABOUT in English)
ABOUT = {
    "botones": f"""
- **Put a knob back or delete what was recorded** — Clear + knob, without hunting for the value or clearing the whole pattern.
- **Metronome and count-in** {B} — a bar of clicks before recording, to come in on time.
- **Split keyboard** {B} — both synths at once, one per hand.
- **Custom scale** {B} — scales the unit does not have, even with periods other than the octave.
- **Shortcuts in yellow** — while Shift is held, the view shows what it offers.
""",
    "synth-nota": f"""
- **Source view** — the synth can process an audio input instead of its noise.
- **Split keyboard** {B} — one synth on top and the other below, each with its scale, octave and velocity; {NB} with any pair of note tracks.
""",
    "escalas": f"""
- **Custom scale** {B} — up to 7 notes over the root and a free period (for example, a scale that repeats every 7 semitones). The note tracks' pads, the quantising and random-mutate use it; saved with the project.
""",
    "synth-fuente": f"""
- **Noise source** — replaces the patch's noise with audio input 1 or 2 (normal or inverted): the synth's filter, envelopes and effects process your outside signal in time with the notes.
- **Macro destinations** {B} — decide what each macro knob moves (up to 4 destinations a macro, with their range and depth) without Components.
- **The synth's step-drummer** — sequences the macros by pairs of steps: each knob sets a macro's position on two steps of the pattern.
""",
    "synth-preset": f"""
- **Patches by category** {YB} — each patch in the colour of its Components category; the category is picked when saving.
- **Patch morph** {YB} — hold several patches and move between them with a knob, LFOs and an envelope.
- **Save the patch** {B} — stores the sound as you left it into the pack (the original only saves patches from Components).
- **Swap and copy** — reorder the pack's patches or take one to another pack.
""",
    "midi-preset": f"""
- **A synth on each MIDI track** — MIDI 1 and 2 sound on the unit itself with their engine (processed line input, oscillator, two oscillators, VA-drum, granular, sample mode; {XB} FM) and still send MIDI.
- **FX sequencer** — an engine with no sound: it triggers Master FX effects on the steps you choose.
- **Own-synth patches** {B} — 64 sounds a pack for those engines, one touch away.
- **Mod matrix** {NB} — eight sources (velocity, note, random, LFO 2, envelope 2, a drum hit, the pattern position, stepped random) that move any parameter of the engine.
- **Patch flip** — every note sends a program change: the outside gear changes sound step by step.
- **Jump sequencer** {YB} — the track's notes make another track's pattern jump to the step they indicate.
- **CC editor** — changes which CC each knob of the template sends, without Components.
""",
    "midi-knobs": """
- **VCA-VCF** — level and filter with their envelope and LFO; with Shift, the filter type and the effect type.
- **Oscillators** — a waveform that morphs from sine to square, and a second oscillator with FM, ring and sync.
- **Granular** — turns a sample into textures: grains that read it at another place, speed or direction, to freeze, stretch or slice it.
- **Page 4, sequenceable knobs** — the 8 parameters that can be recorded as automation ({XB}: with Shift + knob, any of the 33; Record + step = a snapshot of the values).
- {XB} **Shift + pad 4, non-sequenceable knobs** — 8 knobs with an assignable destination that are not recorded.
""",
    "midi-cc": """
- **Control other gear** — pick the CC (or NRPN) number and the range of each knob of the template, and save it there.
""",
    "step-drummer": f"""
- **Parameters by pairs of steps** — the 8 knobs are 8 pairs of steps of the pattern: each one moves a destination (pitch, shape, FM, filter…) on those steps only, for melodies, accents or timbre changes without drawing automation.
- **The LED tells how much** {B} — dim with no modulation, brighter the further it goes.
- **A second page with its own destination** {B} — the velocity page moves another destination at the same time.
- **Pitch-vel toggle** {B} — page 1 transposes the notes in degrees of the scale and page 2 sets their velocity: a melody from a single pattern of notes.
- **In real time** — with Record, touching a step records it.
- **FX sequencer** — with that engine, each pair picks which Master FX slot sounds.
""",
    "midi-muestra": f"""
- **Pitched drums on a MIDI track** — any pack sample plays at the pitch of each note, like a drum machine with tunable samples.
- **A different sample per step** — the sample flip changes sample step by step with no other track; it can be recorded live too.
""",
    "drum-pista": f"""
- **Shape each drum** — exact pitch, ring mod, attack and decay, sample start and cut, a filter with several modes, LFO and several kinds of distortion: many sounds from one sample.
- **All neutral = the original** — with the new knobs at their neutral point, the sample sounds as on the original Circuit.
- **Start over** {B} — Clear + the drum's button puts all its knobs back to their defaults.
- **Stereo pair** {XB} — Drum 1 + Drum 2 (or 3 + 4) play a stereo sample: the left one drives both, the right one only fine-tunes.
""",
    "drum-preset": f"""
- **The capture as a drum** — record what is playing (Master FX) and use it as a drum's sample; saving the project puts it in the pack.
- **Swap and copy samples** — reorder the samples or bring one from another pack.
- **Sample arpeggio** {B} — holding several samples makes the drum jump from one to the next.
""",
    "drum-cromatica": f"""
- **A drum as a keyboard** — the sample transposed in the project's scale.
- **Rollers** {B} — repeat the drum on the micro steps you hold: rolls and ratchets live, stopped too, and recorded with Record.
""",
    "pattern-settings": f"""
- **Nudge** — moves the content of the selected steps one step back or forward.
- **Fractal and deconstructed orders** — walk through the pattern another way without changing its notes.
- **Arpeggiator** {B} — the pattern's chords (and the ones you play) sound note by note, in their order and resolution; on the drums, jumping from sample to sample.
- **Dynamics and random-mutate** (pad 25) — variations so that the pattern does not always sound the same.
""",
    "micropasos": f"""
- **Micro steps and Tie (stock)** — place each note off the grid and tie it to the next step.
- **Gate by holding** {B} — when entering notes by hand, how long you hold is how long the note lasts.
- **Fixed length** {B} — every note you enter by hand gets the same length.
""",
    "probabilidad": f"""
- **Probability (stock)** — a step that only plays sometimes.
- **Frequency** {B} — a step that plays once every n passes: variations that come back every 2, 4 or 8 passes.
- **Dynamics** {B} — small changes of velocity and position: a more human pattern.
- **Random-mutate** {B} — notes that jump an octave or to another note of the scale; on the drums, to another sample.
""",
    "patterns": f"""
- **Pattern chains** {B} — a pattern plays n times and jumps to another, and the next time to a third: A A A B structures without chaining by hand.
- **Pattern mutate** {YB} — Shift + Duplicate: each track plays its patterns in another order, and the scene brings the same list back.
""",
    "mixer": f"""
- **Level to 100 or 0** — Shift + knob puts a track at its nominal level or silent in one move.
- **Scenes with chains and repeats** {B} — a scene can repeat n times and remember chain mode.
- **Drop-ins on the bar** {B} — Shift + a track pad mutes or unmutes the track right as the next bar starts.
- **Cue mode** {B} — the mix in mono on the left and, on the right, the tracks you want to hear before bringing them in.
- **Global macro view** {YB} — Mixer + Patterns: each knob moves the same knob, the level and the sends of the tracks you pick.
""",
    "master-fx": f"""
- **Live effects on the whole master** — Gater, Auto-Filter, Digitise, Phaser, Glitch and the mechanical gesture {B}: while held or latched.
- **Song pointer** — repeats or loops parts of the pattern live.
- **Capture** — records up to 3.5 s of what is playing, to play it, put it in a slot or use it as a drum.
- **Slots** — an effect with its settings one touch away; the FX sequencer triggers them.
- **Per project** {B} — each project remembers its Master FX settings.
""",
    "vista-fx": """
- **The reverb and delay from the unit** — type, decay, time, feedback…, saved with the project.
- **Quick reset** — Duplicate puts the sends and the effects back to zero.
- **Master filter resonance** — on Shift + Octave ▲ / ▼, in steps of 16 *(since RC4; before, 1-16 / 17-32)*.
- **Master filter off / on** — Shift + pad 25, keeping its position *(since RC4)*.
""",
    "sidechain": f"""
- **Sidechain with knobs** {B} — attack, hold, decay and depth of each track's ducking, beyond the presets.
- **Master compressor** {B} — its attack and release.
- **Sidechain between drums** — one drum ducks another (the kick ducking the bass, for example).
- **Triggered by patterns** {B} — Synth 1 / 2 or MIDI 1 / 2 as the source: their pattern notes duck another track, not only the drums.
""",
    "projects": f"""
- **Copy projects** {B} — duplicates a project into another slot or another pack.
""",
    "packs": """
- **Delete packs** — frees pack slots from the unit.
- **Protected internal memory** — the mod never writes to the internal pack.
""",
    "setup": f"""
- **Shared channels (internal loopback)** — a MIDI track plays a synth or the drums of the unit itself.
- **Returns through strips 3 / 4** — the reverb and the delay as mixer channels.
- **Program Change channels** {B} — listens to and sends program changes on channels of their own.
- **Record the internal routings** {B} — what the MIDI track plays on a synth is recorded into it too.
- **Knob hold** {YB} — a knob you are turning keeps doing what it did when you change view or press Shift, until you leave it still for a second.
""",
    "advanced-setup": f"""
- **MIDI Thru, Merge and Filter** {B} — the Thru jack can merge the incoming MIDI with the unit's own, or filter it.
- **Velocity curve** {XB} — K1 makes the pads more sensitive or harder.
""",
}
