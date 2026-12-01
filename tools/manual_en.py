"""English text of the user manual (tools/make_manual.py writes docs/MANUAL.en.md, docs/manual/en.html and the English feature list of README.md).
SEC[id] = (title, summary bullets, detail, figure captions in order); LABEL = the words drawn on the panel figures; UI = the fixed strings of the pages.
Keep the same section ids, order and figures as the Spanish source in make_manual.py."""

GROUPS = {"A": "Shortcuts and usability", "B": "Exposed controls", "C": "New control modes", "D": "DSP", "E": "Miscellaneous"}

UI = dict(
    md_title="Glossary of features — CIRCUIT-HACKS ({v})",
    md_intro="Circuit Tracks running the official firmware 1.2.1 (build 4486), patched. Anything not described here works as on the original device. "
             "**The features now live in the manual by views, the [guide by views](GUIA.en.md)** (in colour: [guide.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html)): each one is a section of the chapter of the view where it is used. This is the **glossary**: every feature under the groups of the former feature list, each linked to its section. The CCs / NRPNs, in the [MIDI reference](MIDI.en.md). Versión en español: [`docs/MANUAL.md`](MANUAL.md).",
    conventions="**Conventions:** pads 1-32 from top left to bottom right (row 1 = 1-8 … row 4 = 25-32); knobs K1-K4 top, K5-K8 bottom; “Shift + X” = hold Shift.",
    index="Index",
    html_title="Glossary of features — CIRCUIT-HACKS",
    cover="Glossary of the features of the Circuit Tracks mod",
    cover_fw="Official firmware 1.2.1 (build 4486) + {v}",
    html_conv="<strong>Conventions.</strong> Pads 1-32 from top left to bottom right (row 1 = 1-8 … row 4 = 25-32). Knobs K1-K4 on top and K5-K8 at the bottom. "
              "“Shift + X” = hold Shift while using X. The colours of the diagrams are approximate; a dim pad is drawn translucent. Anything not described here works as on "
              "the original device (see Novation’s official user guide).",
    toc="Glossary",
    other='<p class="lang"><a href="index.html">Versión en español</a> · <a href="guide.html"><strong>Guide by views (the manual)</strong></a> · <a href="midi-en.html">MIDI reference</a></p>',
    moved="**The features now live in the manual by views.** Each one is a section of the chapter of the [guide by views](guide.html) where it is used, with its drawings and its animations. This page is the glossary: the features under the groups of the former feature list; each title leads to its section of the guide and names its chapter.",
    footer="CIRCUIT-HACKS {v} · This mod is not affiliated with Novation. Circuit Tracks is a trademark of Focusrite Audio Engineering Ltd.",
    features="Features ({v})",
    features_manual="**The features now live in the manual by views**: each one is a section of the chapter of the view where it is used. This list is the **glossary**, under the groups of the former feature list; each title leads to its section. User manual: [guide by views](https://ghillermo.github.io/CIRCUIT-HACKS-RC/guide.html) ([`docs/GUIA.en.md`](docs/GUIA.en.md)) · [MIDI reference](docs/MIDI.en.md) · this glossary: [in colour](https://ghillermo.github.io/CIRCUIT-HACKS-RC/rc/en.html) · [as text](docs/MANUAL.en.md) · **guide in plain words, illustrated** ([web](https://ghillermo.github.io/CIRCUIT-HACKS-RC/plain.html), [PDF](https://ghillermo.github.io/CIRCUIT-HACKS-RC/plain.pdf); first draft by [reddit.com/u/luxurysoft1337](https://www.reddit.com/user/luxurysoft1337/), [the original guide](https://files.catbox.moe/xgogqy.pdf)). New features and fixes of every version: [`docs/CHANGELOG.md`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/blob/main/docs/CHANGELOG.md#changelog). What is marked **since RC2** is new in RC2 / RC2S (not in RC0.9).",
)

LABEL = {"Ninguna": "None", 
    "Apagar": "All off", "Atajos": "Shortcuts", "Ataque": "Attack", "Caos": "Chaos", "Densidad": "Density", "Filtro": "Filter", "Fuente del sinte": "Synth source",
    "Grabar": "Record", "Granular": "Granular", "Gran.": "Gran.", "Modo": "Mode", "Motor": "Engine", "Orden": "Order", "Posición": "Position",
    "Preset de MIDI 1": "MIDI 1 Preset", "Preset de drums": "Drum Preset", "Repet.": "Repeat", "Retraso": "Delay", "Ruido": "Noise", "Sec.": "Seq.",
    "Secuenciador FX": "FX sequencer", "Tamaño": "Size", "Tocar": "Play", "Tono": "Pitch", "Veloc.": "Speed", "Zona": "Zone", "envío": "send",
    "Preset de sinte": "Synth Preset", "fin": "end", "hueco": "slot", "inicio": "start", "nada": "none", "salir": "exit", "Env F": "Env F",
    "paso": "step", "esc\n6": "scale\n6", "esc\n12": "scale\n12", "esc\n25": "scale\n25", "oct 6\nesc 6": "oct 6\nscale 6", "oct 25\nesc 50": "oct 25\nscale 50",
    "Probabilidad": "Probability", "Preset de Synth 1": "Synth 1 Preset", "último": "last",
    **{f"par {k}": f"pair {k}" for k in range(1, 9)}, **{f"paso\n{k}": f"step\n{k}" for k in range(1, 17)},
}

SEC = {}


def sec(sid, title, summary, detail, figs=()):
    SEC[sid] = (title, summary, detail, list(figs))


# ===== A. Shortcuts and usability
sec("atajos", "Shortcut map",
    ["Every shortcut of the mod on a drawing of the device: double presses, Shift + button, Clear + knob and the special pads of each view."],
    """
| No. | Shortcut | Function |
|---|---|---|
| 1 | **Mixer**, **Mixer** | Master FX (A2); **From RC6:** held ½ s, only until you let go |
| 2 | **Synth 1 / 2** with its view on screen, again | Synth source view and its step-drummer (A6) |
| 3 | **Shift + Preset** with a drum | Chromatic / scale view (A7) |
| 4 | **Clear + knob** | Default value of the knob, also in Master FX; on the drums, turned left it deletes the automation (A4) |
| 5 | **Octave ▲ / ▼** in the FX view | Delay / reverb sends; **Shift + knob** = their parameters (A3, B2) |
| 6 | **Duplicate** / **Shift + Octave ▲ / ▼** (since RC4; before, **1-16 / 17-32**) in the FX view | Reset of sends and Master FX / master filter resonance (A3) |
| 7 | **Shift + FX**, then **Octave ▼**, with the drums | Sidechain between drums (D7) |
| 8 | **MIDI 1 / 2**, **Preset** | Pad 27 engine, 25 CC editor, 26 patch flip, 30 step-drummer (C1) |
| 9 | Master FX: **pad 8** | Switch off everything latched (A5) |
| 10 | Master FX: **pad 7** / **pad 32** / **pad 6** | Play / record the sample (C5), Glitch (C6) |
| 11 | Drum / synth Preset: **Clear + pad twice** / **Duplicate + pad + pad** | Replace with the capture / swap or copy samples and patches between packs (A9, A8) |
| 12 | Packs view: **Clear**, the pack, **Clear** | Delete a pack (A8) |
| 13 | **Save** | Also saves the captures used as samples (A8) |
| 14 | **Scales + Preset + Note** at power-on | Bootloader recovery mode (E2) |
| 15 | Mixer: **Shift + knob** | Track level to 100 (right) / 0 (left) (A11) |
| 16 | Master FX: **Shift + pad 7** | Sample in a latched loop until pad 7 is pressed again (C5). **From RC6:** it keeps playing through a project or pack load; Play starts the new project when the loop comes round, and the loop keeps playing |
| 17 | MIDI 1 / 2 Preset: **Clear + a page pad (1-5)** | The values of that knob page back to their initial values (C1, **since RC2**) |
| 18 | Advanced Setup: **Duplicate** | MIDI Thru: Thru → Out 2 → Merge → Filter (B7, **since RC2**) |
| 19 | **Synth 1 + Synth 2** together | Split keyboard: Synth 1 on top, Synth 2 below (A12, **since RC2**); **Since RC2.02**: any pair of Synth 1, Synth 2, MIDI 1 and MIDI 2, the track you held first on top |
| 20 | Pattern Settings: **pad 25**, a step, **row 4** | Random-mutate of the step: random octave / scale changes (C8, **since RC2**; **From RC6:** rows 3-4 redesigned, with a factor on Octave) |
| 21 | MIDI 1 / 2 Preset: **pads 9-24**, **Clear + pad** twice, **Duplicate + A + B**, **Octave ▼ / ▲** | Patches of the own synth: load, save, exchange, page (A14, **since RC2**) |
| 22 | MIDI 1 / 2: **Clear + the track button** | The track engine back to its initial values (A14, **since RC2**) |
| 23 | Synth 1 / 2 Preset: **Clear + pad** twice | Saves the synth’s patch into that slot of the pack (A15, **since RC2**) |
| 24 | Synth source view: **pad 32** | Editor of the macro knob destinations (A16, **since RC2**) |
| 25 | Projects: **Duplicate + pad A**, **Duplicate + pad B** | Copies project A into slot B, in another pack too (A17, **since RC2**) |
| 26 | MIDI 1 / 2 Preset: **Duplicate + slot A**, another pack, **Duplicate + slot B** | Copies an own-synth patch into another pack (**since RC2**) |
| 27 | Sidechain (**Shift + FX**): **K1-K4**, **K7 / K8** | Side-chain of the chosen track; attack / release of the master compressor (**since RC2**) |
| 28 | Setup: **Record** | Record into the synth what the MIDI track sends it: yellow = yes (**since RC2**) |
| 29 | **Pattern Settings** twice, **row 4** | Step frequency: it plays every n plays of the pattern (**since RC2**) |
| 30 | Pattern Settings: **pad 25** | Dynamics (row 3) and random-mutate (row 4); **Clear + pad 25** clears them from the pattern (**since RC2**; **From RC6:** the step's micro steps too) |
| 31 | Pattern Settings: **pads 26 / 27 / 28** | Nudge, fractal order, deconstructed order (**since RC2**; **since RC4.05**: Nudge = the content of the range one step back, Shift + pad 26 forward, without moving the first and last steps; **since RC4**: Shift + pads 1-16 with the arpeggiator on = its modifiers) |
| 32 | Patterns: **Shift + Octave ▲ / ▼** | Pattern chain mode on / off (**since RC2**) |
| 33 | Mixer: **Shift + pads 9-16** | Repeats of the current scene (**since RC2**) |
| 34 | Setup: **pad 29 / pad 30**, then a channel pad | Listen / output channel of the project’s Program Changes (B7, **since RC2**) |
| 35 | **Shift + Clear** | Metronome / count-in in four states; with the count-in, Record + Play = one bar before recording (**since RC2**) |
| 36 | Pattern Settings: **Shift + pad 25**, **Shift + pads 27-32** | The pattern's arpeggiator on / off and its order; chords of the sequence and notes held together, one a step (**since RC2**) |
| 37 | **Shift + Scales** | Custom scale editor: up to 7 notes and a period; one iteration a row (**since RC2**; **since RC4**: also Scales twice; Velocity twice = fixed velocity (on the drums, from RC6: the automation view); Shift + Synth / MIDI = pressing them twice; MIDI 1 / 2 again with its Note view on the screen = its Preset; a MIDI 1 / 2 knob page held ½ s = only while held) |
| 38 | Step-drummer: **pad 32**; velocity page: **pads 17-24** | Pitch-vel toggle (transpose in the scale / velocity) and page 2's own destination (**since RC2**) |
| 39 | **Shift + Play** | Quantize the pattern the selected track plays (**since RC2**) |
| 40 | MIDI 1 / 2 in the sample mode: **Note twice**; **a held step + a sample** | Picker of the pack's 64 samples (Octave ▼ / ▲) and a sample flip per step, also live with Record (**since RC2**) |
| 41 | MIDI 1 / 2 Preset: **pad 6**; **K1-K8**, **Shift + K4 / K5 / K6 / K8**, **Clear + pad 6** | Mod matrix of the own synth: each knob a source, its position = destination and amount (C16, **Since RC2.02**) |
| 42 | Setup: **K4**, **K5-K8**, **Shift** | General MIDI mode of the drums: on / off and the GM note of Drum 1-4 (35-81; it sounds and its number shows; Shift confirms) (**since RC4**) |
| 43 | Custom scale editor: **Shift + pad 8** / **Shift + pad 24** | The isomorphic **Jankó** layout of the note tracks' keyboard: the row above a semitone lower (pad 8) or the earlier one, every row a semitone higher (pad 24); Octave = a semitone, held = an octave (**since RC4**). **From RC6:** pad 8 alone; the upper pair repeats the lower one and, with a key held in the expanded Note view, Octave moves only the other pair |
| 44 | Expanded Note view: **Shift + pad 8** | **Chord screen**: type, inversion and modifiers; the roots play the chord; a change of type or modifier changes the sounding chord (and the arpeggio) at once; Shift + a root = latch of the whole chord (**since RC4**) |
| 45 | Advanced Setup: **pad 23** | USB merge: what comes in on the DIN In also goes out over USB (**since RC4**) |
| 45 | Advanced Setup: **pad 22** | Delayed save: saving the project while it plays waits until you stop; off by default (**since RC4.05**) |
| 46 | Note view: **Shift + a key** | Latch: the note keeps sounding until the next press of that note; with the arpeggiator, an arpeggio latch; with Shift, the latched notes in teal; Shift + a step = the latched notes written into that step (**since RC4**; **From RC6:** no yellow steps with Shift; the step being written lights teal while held) |
| 48 | MIDI 1 / 2 Preset: **pad 32** | The own synth's voice mode: retrigger, legato, **glide**, **uni retrig / uni legato / uni glide / uni always-glide**, poly (**since RC4**) |
| 47 | Setup: **Note** | External keyboard to the arpeggiator: notes coming in over MIDI are arpeggiated like the pads (off by default) (**since RC4**) |
| 49 | Advanced Setup: **K1** | The pads' velocity curve: −8 … +8, the centre = the original; more sensitive to the right, harder to the left (**since RC4**). **From RC6:** the curve goes; K1 / K2 of the Setup view = velocity → amplitude / filter for patches without velocity (Synth 1 / 2 and the own synth) |
| 51 | MIDI 1 / 2 with the step-drummer: **Note** | Note → expanded Note → step-drummer (**since RC4**) |
| 52 | Cue mode: choosing a synth patch / drum **Shift + sample** | The preview in the cue only (right); a live hit goes back to the mix (**since RC4**) |
| 53 | Cue mode + metronome (**Shift + Clear**) | The metronome's and the count-in's click in the cue only (right); the mix without the click (**since RC4**) |
| 50 | FM page: **pad 8** held | 16 starter sounds (piano, pluck, strings, winds, drums…) on pads 9-24 (**since RC4**) |
| 54 | MIDI 1 / 2 Preset: **Duplicate + empty slot** | Saves the own-synth patch there at once (**From RC6**) |
| 55 | MIDI 1 / 2 Preset: **pads 1 / 4** | Pad 1 = sequenceable knobs (Shift + pad 1 = non-sequenceable), pad 4 = Filter / VCA (**From RC6**) |
| 56 | Advanced Setup: **K3** | External input gain: 0 … +24 dB, the number on the pads (**From RC6**) |
| 57 | Expanded Note with Jankó: keys in **rows 2 and 4** + **Octave** | Only rows 1 and 3 move (a semitone; held, an octave) (**From RC6**) |
| 58 | Bipolar knobs | Left in a lighter shade of the same colour, dim centre; K5 FM past the maximum in violet (**From RC6**) |
| 59 | OSC 1 with one oscillator: **K5 / K6 / K8** | K5 = sub-oscillator level, K6 = noise level, Shift = envelope → them; K8 = LFO → sub, Shift + K8 = LFO → noise (**From RC6**) |
| 60 | MIDI 1 / 2 Preset: **pad 26** | Flip view: row 3 = patch flip (PGM seq, pad 17) or step flip (pad 18); row 2 = the step flip's target (**From RC6**) |
| 61 | Patterns / Mixer: **Shift + Duplicate** | Pattern mutate: each selected track plays a list of patterns from its chain in another order; held in Patterns = its settings; Clear + Duplicate ends it (**From RC6**) |
| 62 | Setup: **Preset** | Knob hold: a knob being turned keeps its view, track, page and Shift until it rests 1 s; its light stays as it was (**From RC6**) |
| 63 | A track view: **Clear + Duplicate** | Undoes the track pattern's last destructive change; again = the card's pattern (**from RC6**) |
| 64 | **Clear + Patterns / Mixer / FX / Projects**, twice | Reloads the patterns / the Mixer / the effects / the project from the card; the first time it asks (the button blinks) (**from RC6**) |
| 65 | A track view: **Clear + Note**, twice | Empties the pattern you edit (notes, automation, settings); Clear + Duplicate brings it back (**from RC6**) |
| 66 | **Shift + Play**, and **Play again** with Shift | To the 32nd; again, to the 16th from the pattern before (**from RC6**) |
| 67 | Advanced Setup: **pad 24** | What comes in over USB also goes out of MIDI Out / Thru (**from RC6**) |
| 68 | Drum Preset view | Sample colours from a tag in their names (`~K` kick…); on the flip steps too (**from RC6**) |
| 69 | Drum Preset view: **Octave ▼ / ▲** | 4 pages of 32: up to 128 samples per pack (**Beta 7.60 only**) |
""", ["Shortcut map: the numbers refer to the table."])

sec("master-fx-acceso", "Master FX on the Mixer button",
    ["From the Mixer, **Mixer again** opens Master FX; any other view button leaves it."],
    """
Master FX is a performance view with effects on the master output, a song pointer and a row of assignable effects (sections C4, C5, C6, C7 and D1).

1. Press **Mixer**.
2. Press **Mixer** again: Master FX opens.
3. Any other view button goes back to the normal view.
""", ["Master FX: pads 1-6 effects, 7 sample, 8 all off, 9-24 song pointer, assignable bottom row, 31 mechanical gesture, 32 record."])

sec("vista-fx", "Keys of the FX view",
    ["**Octave ▲ / ▼** = delay / reverb sends; **Shift + knob** = reverb and delay parameters.",
     "**Duplicate** = reset (sends to 0, master filter centred, Master FX off); **Shift + Octave ▲ / ▼** = master filter resonance ±16 (since RC4; before, **1-16 / 17-32**); **Shift + pad 25** = master filter off / on (since RC4)."],
    """
| Control | Function |
|---|---|
| **Octave ▲** | The knobs control the **delay sends** (colour of pad 1) |
| **Octave ▼** | The knobs control the **reverb sends** (colour of pad 17) |
| **Shift + knob** | **Effect parameters**. Reverb: type, decay, damping. Delay: time, sync, feedback, width, ratio, slew. Saved with the project |
| **Duplicate** | Reset: sends to 0, master filter centred (resonance untouched), Master FX off |
| **Shift + Octave ▲ / ▼** | **Since RC4.** Master filter resonance +16 / −16; stops at 127 / 0 (with Shift, Octave lights yellow). **From RC6:** the brightness of Octave shows the value, as the original's octaves |
| **Shift + pad 25** | **Since RC4.** Master filter off (it sounds centred even if the knob moves) / on (at the knob's current position). While off: the filter knob's LED red; with Shift, pad 25 yellow / red |
| **1-16 / 17-32** | Since RC4 it does what it always did (before, it raised the master filter resonance, with the green LED) |

- The bottom row (pads 25-32) is the same as in Master FX: assignable slots, the mechanical gesture (31) and record (32).
- If Setup routes the reverb / delay return to strip 3 / 4, the sends of those strips stop at half range and move at half speed.
""", ["FX view: Octave picks delay / reverb; the bottom row is the Master FX one."])

sec("clear-knob", "Clear + knob = default value",
    ["Hold **Clear** and turn a knob right: it goes back to its default. The LED turns **lavender** (the original's blue). On the drums, turned left it deletes the automation of the stock knobs (red LED), as on the original. Also on the MIDI track engine and in **Master FX**."],
    """
| Where | Clear + knob right | Clear + knob left |
|---|---|---|
| Drums (stock and new knobs) | Default value; **lavender** LED (the original's blue) | Stock knobs: deletes their automation; **red** LED (as on the original) |
| MIDI track engine and oscillator | Default value; **lavender** LED | **Since RC2:** deletes the knob's automation (the lanes with and without Shift); **red** LED |
| **Master FX** (from RC0.3) | The knob of the selected effect goes back to its default | Nothing (Master FX has no automation) |

- On the drums and the MIDI engine it resets **both layers** of the knob: the plain one and the Shift one.
- **Master FX:** while Clear is held, the knobs of the selected effect that are at their default show **lavender** (no red: there is no automation; in RC0.9, blue / red). It works for the effects of pads 1-6, the Glitch (normal speed, no repeat, no delay or chaos) and the sample (no transposition, one-shot, start 0, end at maximum).
- RC0.3: the drum blue is the original’s (before, a dim red-orange showed).
""")

sec("pad8", "Switch off latched effects (Master FX pad 8)",
    ["**Pad 8** switches off everything latched with Shift (effects and song pointer) and bypasses the FX; touching a latched effect releases it."],
    """
- **Shift + effect pad** latches the effect. Touching it again (without Shift) releases it.
- **Pad 8** (white) releases every latched effect, also those of the bottom row, switches the song pointer off and stops the sample.
""")

sec("fuente-sinte", "Synth source view",
    ["With Synth 1 / 2 on screen, **press its button again**: pads 25-29 pick the source (noise, inputs, inverted inputs), pad 30 = step-drummer."],
    """
1. With the Synth 1 or Synth 2 view on screen, press its button again.
2. Pick the source:

| Pad | Source |
|---|---|
| 25 | Noise (normal) |
| 26 | Input 1 |
| 27 | Input 2 |
| 28 | Input 1, phase inverted |
| 29 | Input 2, phase inverted |
| 30 | Step-drummer of the synth (C2) |

3. Any button closes the view.

- The patch needs some noise level (CC 56) for the source to be heard.
- If Setup routes the reverb / delay return to strip 3 / 4, that is the signal the synth receives.
- **From RC6:** no external source on Synth 1 / 2: pads 25-29 are dark and do nothing (the patch's noise sounds as always); pad 30 (step-drummer) and pad 32 (macro destinations) stay.
- The source is saved with the project.
""", ["Synth source view (Synth 1 / 2 pressed twice)."])

sec("cromatica", "Chromatic and scale view of the drums",
    ["**Shift + Preset** with a drum: the pads play the sample in the scale; K1 = pitch offset, Shift + K1 = cents; Note view: pads 25-28 = drums 4-1."],
    """
- **Shift + Preset** with a drum selected: the pads play the sample transposed by the scale and root of the Scales view (three rows).
- **K1** = pitch offset in semitones; **Shift + K1** = fine tuning in cents.
- While recording, each pitch is recorded on its own step only.
- **Note** view of the drums: pads 25-28 repeat the tiles of drums 4 … 1.
- **since RC2:** in a drum's Preset view, **Preset again** turns the chromatic view on / off (as Shift + Preset).
""")

sec("pack", "Pack management on the device",
    ["**Save** also writes the samples replaced by captures to the card.",
     "**Duplicate + pad A + pad B** (Drum Preset) swaps two samples; between packs it **copies** samples and synth patches; **Clear**, the pack, **Clear** (packs view) deletes a pack."],
    """
Not in the safer builds (RC0.3S, RC0.2S, RC0.1S, RC0S). New: RC0.1, Duplicate lights and works in the drum and synth Preset views, copying samples and patches between packs and deleting packs by presses; RC0.2, the Clear LED during a delete; RC0.3, copies go into the replaced sample’s place when they fit, the import memory never overwrites a sample that plays and the delete is easier to follow (Clear steady white, the packs get their colours back); RC0.4, copies to empty slots and Clear steady white as soon as the packs view opens.

### Saving the captures into the pack
When the project is saved, every drum sample replaced by a capture (A9) is written into the pack as `PCM/NN_PCM.wav`, if it fits in the sample memory.

### Swapping two samples
Drum Preset view: hold **Duplicate** (it lights in this view), touch pad **A** (it blinks blue), then pad **B**. Both files and the sample table are swapped: you hear it at once.

### Copying samples between packs
1. In the sample’s pack: Drum Preset view, **Duplicate + pad A**. It stays copied (blinks blue while Duplicate is held), even after you release Duplicate.
2. Load the other pack. While Duplicate is held, the pad with A’s number blinks yellow.
3. **Duplicate + pad B**: sample A is copied over B in this pack and sounds at once. **A’s pack is left untouched.**
4. Duplicate + A again (in its pack) cancels.
5. Inside one pack, Duplicate + A + B still **swaps** the two samples.
6. **Where the copy goes** (from RC0.3): if the sample fits in B’s place it goes there and uses no memory. Otherwise it goes into the free import memory (≈ 44 s), which starts again once no sample uses it (for instance after loading the pack again). If there is no room, nothing changes: a copy never overwrites a sample that plays.
7. **Empty B** (from RC0.4): a pad without a sample can be the target; its file is created in the pack.

### Copying synth patches between packs
1. Synth 1 or 2 Preset view, in the patch’s pack: **Duplicate + pad A** (Duplicate lights in this view). It stays copied (blue while Duplicate is held).
2. Load the other pack: while Duplicate is held, A’s pad (on its page) blinks yellow.
3. **Duplicate + pad B**: patch A is copied over B in this pack and B is chosen again, so it sounds at once. A’s pack is left untouched. Inside one pack the two patches are **swapped**; Duplicate + A again cancels.
4. The 128 patches of a pack are shared by both synths. Not in the source or step-drummer views (from RC0.3, not even with Duplicate held before they open).
5. **Empty slot** (from RC0.4): B can be an unlit pad. If it lies past the last patch of its bank, the empty slots in between stay empty, as when the original saves a patch.

### Deleting a pack
1. Packs view (**Shift + Projects**): tap **Clear** (no Shift). For ~5 s the packs that can be deleted blink (never the loaded one).
2. Touch the pack: only that one blinks; it is not loaded.
3. Tap **Clear** again within 5 s: the pack is deleted. The slot can be reused after a restart.
4. This is how it works from RC0.1; in RC0 (Clear held + pack) it did not work on the device. Clear shows **steady white** as soon as the packs view opens (from RC0.4; dim before) and while the delete waits for confirmation; when it ends or is cancelled the packs get their colours back (from RC0.3; in RC0.2 Clear blinked and the packs could stay dark; in RC0.1 Clear did not light).
""", ["Drum Preset view: Duplicate + A + B swaps the samples.",
      "Synth 1 Preset view: Duplicate + A copies the patch (blue); in another pack A’s pad blinks yellow and Duplicate + B copies it there."])

sec("sustituir", "Replace a drum with the capture",
    ["Drum Preset view: **Clear + pad twice** = that sample becomes the capture (until you save or reload)."],
    """
- **Clear + pad**: asks (the pad blinks). **Clear + the same pad** again: confirmed; the sample plays the Master FX capture (C5).
- Any pad without Clear cancels the question; Clear + another pad moves it to that pad.
- It is volatile until you save the project: then it is written into the pack (A8). In the safer builds it lasts until the pack is loaded again.
- Up to RC0.2 it was **Shift + pad**; from RC0.3 Shift + pad is the original’s silent selection again (picking a sample without playing it).
""")

sec("editor-cc", "CC editor of the MIDI macros",
    ["MIDI 1 / 2 Preset view, **pad 25**: move a knob and change its CC / NRPN on the device; pad 26 = save."],
    """
1. MIDI 1 / 2 Preset view, **pad 25** (it lights).
2. **Move a knob**: it is selected and its CC number is drawn with the 32 pads.
3. **Octave ▼ / ▲**: next / previous field.
4. **Turn the knob** to change the value.
5. **Save:** pad **26** (Save), or step with Octave ▼ to the save step (pad 26 and the Save button blink) and press Octave ▼ again.
6. **Discard:** any view button, pad 25 or a template pad.

| Number of the first field | Type | Fields |
|---|---|---|
| Anything else | CC | number, start, end |
| 99, 98 or 6 | 7-bit NRPN | number, MSB, LSB, start, end |
| 38 | 14-bit NRPN | number, MSB, LSB, start (MSB, LSB), end (MSB, LSB) |
""")

sec("mixer-shift", "Mixer: Shift + knob = level to 100 / 0",
    ["Mixer view: **Shift + a knob turned right** sets that track’s level to **100**; **turned left**, to **0**."],
    """
- On the levels page of the Mixer (the normal one, Octave ▲). On the pan page (Octave ▼), Shift + knob moves the pan as always (**since RC2**: it turns the cue mode on / off, see the guide by views).
- The jump works like a turn of the knob: it goes out over MIDI and, while recording, it is written into the automation.
- On the original, Shift + knob did the same as the plain knob: no function is lost. Clear + knob (delete the automation) and Master FX (Mixer twice) do not change.
- From RC0.3 (also in RC0.3S).
""", ["Mixer: Shift + knob right = level 100, left = 0."])

sec("mixer-cue", "Cue mode, mutes on the bar and quantize (since RC2)",
    ["**Since RC2.** Mixer, pan page: **Shift + knob** = cue mode (the right output listens to the tracks you choose). **Shift + pads 1-8** of the Mixer = mute / unmute on the next bar. **Shift + Play** = quantize the pattern of the selected track."],
    """
- **Cue mode:** on the pan page (Octave ▼), Shift + knob to the right turns it on and to the left off (Octave ▼ pink). With the mode, the pan knobs are each track's send to the cue: the left output carries the mix in mono and the right one only the tracks in cue. Saved in the device; the pans come back when it is turned off.
- **Solo and solo flip (from RC6):** pad 16 of the Mixer held + pads 1-8 = solo of those tracks (pad 16 white); a tap on pad 16 brings back the mutes from before. With no solo, a tap on pad 16 = flip (orange): while you hold tracks only they sound, and when you let go the Mixer goes back to how it was.
- **Mutes on the bar:** Shift + a track pad (row 1 of the Mixer) = that track mutes or unmutes when the next bar starts; the pad blinks while it waits, again cancels it; stopped, at once.
- **Quantize:** Shift + Play moves the notes and hits recorded off the grid to the nearest step (micro steps 1-2 → their step, 3-5 → the next one), in the playing pattern of the selected track. It replaces the original's Shift + Play.
- Details in the guide by views (Mixer and buttons of every view).
""")

sec("lfo-sync", "LFO synced to the tempo (since RC4)",
    ["**Since RC4.** The LFO rate knobs are bipolar: right = a free LFO, left = synced to the tempo with the cycle on the bar's first beat."],
    """
- **Where:** K7 of the VCA-VCF page of the MIDI 1 / 2 engine, Shift + K4 of the modulation matrix (in each shape, the left half of its stretch), Shift + K7 of the drums, K1 of the Auto-Filter and of the Phaser (Master FX).
- **At the centre** the LED is dim; brighter towards both sides.
- **To the left**, from the centre outwards: 1/16T, 1/16, 1/8T, 1/8, 1/4T, 1/4, 1/2T, 1/2, 1 bar T, 1 bar, 2T, 2, 4T, 4, 8T and 8 bars (4 clicks each). The cycle is put back in place on every sequencer tick to start on the bar's first beat; stopped, it keeps the tempo.
- **To the right**, the free LFO as always (faster further right).
- What was saved before with another rate may sound different.
""")

sec("teclado-partido", "Split keyboard Synth 1 + Synth 2",
    ["**Since RC2.** Hold **Synth 1** and press **Synth 2** (or the other way round): the two top rows play the synth you held first and the two bottom rows the other one; **since RC2.02**, any pair of Synth 1, Synth 2, MIDI 1 and MIDI 2."],
    """
- Each half is its synth’s keyboard: its scale, octave and velocity (the same keys as the lower half of its Note view), in its colours.
- The knobs and Octave belong to the synth you pressed first.
- **Leaving:** any track or view button (Note, Preset, Mixer, FX, a single Synth…). Held notes are released. Play, Record, Octave and Shift do not close it.
- Synth 1 or Synth 2 alone work as always (twice = the source view, A6).
- **Since RC2.02: any pair of note tracks** (Synth 1, Synth 2, MIDI 1, MIDI 2): hold one button and press another; the top rows play the one you held first (in RC2, Synth 1 always on top). The drum buttons do not open it.
- **since RC4 — another track's knobs:** with the split keyboard open, **hold a track button** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4): while you hold it, the 8 knobs (and their lights) are that track's; let go and they go back to the first one. A short tap (no knob turned) closes it as always.
""", ["Split keyboard: rows 1-2 = Synth 1, rows 3-4 = Synth 2."])

sec("colores-patch", "Synth patch colours",
    ["**From RC2 to RC4.08** every patch of the Synth 1 / 2 Preset view was drawn by its voice mode. **Since RC4.10** the colours are the original's: those card reads sometimes loaded the initial patch. **From RC6:** each patch in the colour of its **Components category**."],
    """
- **Since RC4.10:** the patches in the track colour and the chosen one white, as on the original.
- **From RC6:** the colour of the patch's category (Arp teal, Bass steel blue, Bell light blue, Classic amber, Drum orange, Keyboard pale lime, Lead yellow, Movement violet, Pad blue, Poly green, SFX red, String peach, User sand, Voc lavender); None = the track colour; **empty slot = dim white**; the chosen one white. The card is read on entering the view, on a new page or pack and after a save or a copy, never on a patch tap. When saving (Clear + pad), **K1** picks the category.
- RC2 to RC4.08: mono = dark blue; mono with glide (Mono AG) = lavender; poly = the track colour.
- In Advanced Setup pads 22 / 23 no longer light up (they never did anything there).
""", ["Preset view of Synth 1 from RC2 to RC4.08: mono dark blue, glide lavender, poly the track colour.",
      "from RC6: Synth 1's Preset view with one patch of each Components category; pad 1 = None (the track's colour), pad 16 = an empty slot (dim white)."])

sec("morph", "Patch morph (from RC6)",
    ["**From RC6.** In the Preset view of Synth 1 / 2 or MIDI 1 / 2 (own synth, with its 8-operator FM): **hold two to four patches** for 0.4 s and a knob moves from one to the next, with LFOs, an envelope and a slow morph."],
    """
- **K1** = the position along the chain (up to 4 patches, in pad order; in colour: red, yellow, green, blue); **K2** square LFO; **K3** the LFOs' rate; **K4** random-step LFO; **K5 / K6** slow morph: destination (in colour) and length (at once … 32 bars); **K7 / K8** envelope (depth / time; K8 also smooths the LFOs).
- **Slow morph:** K5 left for half a second = the sound moves from K1 to K5 over K6's time; once there, K1 = K5.
- **Pads 1 / 8** = the envelope (at once, held while held; K8 = the fall); **pad 32** = out; **Clear + knob** = 0; **Clear + the track button** = all to 0.
- **Preset** = the patches with the chain's in white: a tap loads one and leaves; holding 0.4 s = a new chain.
- Synth 1 / 2: the morph view is their alternative view (Synth or Preset twice). MIDI 1 / 2: Preset switches between the morph and the slots. The track button brings the morph view back.
- One morph at a time: holding patches for 0.4 s on another track opens its morph and stops the previous one.
- Continuous parameters blend; type parameters take the nearest patch's. Nothing is saved.
""")

sec("patches-midi", "Patches of the own synth (MIDI 1 / 2)",
    ["**Since RC2.** In the Preset view of MIDI 1 / 2, rows 2 and 3 are 16 patch slots of the track engine: touch = load (the root note sounds), **Clear + pad** twice = save, **Duplicate + A + B** = exchange; **Octave ▼ / ▲** = the pages (**since RC4**: 8 pages, 128 slots per pack; before, 4 pages, 64 slots)."],
    """
- A patch holds the whole track engine: the engine chosen (line, oscillator, VA-drum, granular, FX sequencer), two oscillators, the chain order, every value of every page and the step-drummer setting (enabled and destination). The steps of the step-drummer and of the FX sequencer belong to the pattern: they travel with the project.
- The 64 slots (**since RC4**: 128, 8 pages) belong to the pack and are shared by MIDI 1 and MIDI 2: a patch saved from one track can be loaded into the other.
- **Load:** touch a slot. While you hold the pad, the root of the scale sounds on that track with the patch just loaded.
- **Save:** **Clear + pad** = the slot blinks white (a question); **Clear + the same pad again** within ~5 s = saved, replacing what was there. Clear + another pad moves the question.
- **Exchange:** hold **Duplicate**, touch slot A (it blinks) and then slot B: they change places. Onto an empty slot, the patch moves. No gesture empties a slot: overwrite it or move it.
- **Initial values:** **Clear + the track button** (MIDI 1 or MIDI 2, with a view of that track on screen and the CC editor closed) puts every value of the engine back to its initial value; the chosen engine stays.
- Colours: dim peach = a slot with a patch; bright peach = the last one loaded or saved; **violet = empty** (touching it does nothing).
- **On the PC:** `tools/patchtool.py` (on the PC, with the card in a reader) treats each patch as a `.ctm` file: `list` shows the 64 slots with their index, name and engine; `copy` uploads a file into a slot, downloads it or copies it between slots and packs; `show` reads the engine and every parameter and `set` changes them (`set bass.ctm filt=90 engine=granular`); `new` makes a patch with the initial values; `name` names it and `clear` empties a slot. The device has no screen: the name is for the tool; Duplicate + A + B moves it with the patch, saving over the slot removes it.
- **Example patches:** [81 `.ctm` files](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches) (the list with their destinations in `README.md`): 33 classic sounds (ladder, acid, Reese, sub and wobble basses; sync, supersaw and hoover leads; string, PWM and sweep pads; brass, plucks, organ, bell; the VA-drum's kick, snare, hi-hat and effects) and the 48 instruments of the 8-operator FM; each with page 4's and Shift + pad 4's destinations chosen for its sound. Upload them with the card app (**Custom patches → Upload .ctm**). The FM ones and the one-oscillator sub / noise need the beta; what a build does not know is ignored.
- BETA2 / BETA3 had other gestures: Duplicate + pad saved, Clear + pad emptied and the empty slots were dark.
- **Octave ▼** = next page, **Octave ▲** = previous page (lit when there is a page that way). Coming back from Master FX or a synth’s Preset view starts at page 1.
- Where they are kept: in the free space behind each of the pack’s first 64 synth patches (`Patches/`). If that synth patch does not exist yet, it is created from the Initial Patch (with the missing ones before it in the bank).
- They are not shown while the CC editor or the step-drummer is open (those use the pads and Octave).
- In the safer build (RC2S) it does not write to the SD card: the Save LED turns red.
""", ["Preset view of MIDI 1: rows 2-3 = patches of the own synth."])

sec("guardar-patch", "Saving the synth’s patch into the pack",
    ["**Since RC2.** In the Preset view of Synth 1 / 2: **Clear + pad** asks (it blinks white) and **Clear + the same pad again** saves the patch as it sounds into that slot."],
    """
- The original device cannot save patches (only Components can). What is saved is the patch in use with every change: the knobs, what came in over MIDI and the macro destinations (A16).
- **Clear + pad** = a question, nothing is written. **Clear + the same pad** within ~5 s = saved: it replaces the patch that was there and the slot becomes the chosen one. Clear + another pad moves the question; a touch without Clear, or the time, drops it.
- Any of the 4 pages (128 slots). A slot past the end of the bank too: the slots in between stay empty.
- The saved patch keeps the name of the one that was loaded. Synth patches are managed with Components; `tools/patchtool.py slist / sname` lists and renames them on the card.
- The own-synth patch that shares the slot (A14) is not touched.
- Duplicate + A + B still copies / exchanges patches (A8).
- **From RC6:** while it asks, **K1** picks the category to save (the other knobs dark); the slot blinks in its colour.
- In the safer build (RC2S) it does not write to the SD card: the Save LED turns red.
""", ["Preset view of Synth 1: Clear + pad asks (it blinks), Clear + the same pad saves."])

sec("destinos-macro", "Macro knob destinations",
    ["**Since RC2.** In the synth source view (A6), **pad 32** opens the editor: a knob picks its macro, **Octave ▼ / ▲** steps the field and the pads draw the number."],
    """
Each of the 8 macro knobs of a patch has 4 slots, and each slot a destination, a stretch of the knob’s travel (start and end) and a depth. On the original they can only be edited with Components.

1. Source view: with Synth 1 / 2 on screen, press its button again. **Pad 32** (teal) = editor on; the knobs no longer move the macros.
2. **Turn a knob** = you pick its macro (its LED white). The first turn changes nothing.
3. The knob changes the current field; **Octave ▼** = next field, **Octave ▲** = previous:

| Field | Value | Colour of the number |
|---|---|---|
| Slot | 1-4 | yellow |
| Start | 0-127 | green |
| End | 0-127 | amber |
| Destination | its CC or NRPN number | white = CC; light blue, magenta, violet = NRPN of banks 0, 1, 2 |
| Depth | 0-63 | teal = positive, red = negative |

4. **Any pad** drops the macro (the pads of the source view come back); pad 32 turns the editor off; any view button closes it.

- **Destination:** the knob first walks the 31 parameters that have a CC, by CC number (5, 20, 21 … 91, 93), then the 39 that only have an NRPN (envelopes 2 and 3, LFOs, chorus, depths of the modulation matrix). The numbers are those of Novation’s *Programmer’s Reference Guide*: e.g. 74 = filter cutoff, 71 = resonance.
- The changes are heard at once and live in the project’s patch. To keep them in the pack, save the patch (A15).
""", ["Source view with the macro editor: pad 32 lit, the picked knob white."])

sec("copiar-proyectos", "Copying projects to another slot or another pack",
    ["**Since RC2.** In the Projects view: **Duplicate + pad A** picks the project (it blinks yellow) and **Duplicate + pad B** copies it into that slot, of the same pack or of another one."],
    """
- **Duplicate + pad A** (a slot with a project) = the source. Duplicate + A again forgets it.
- **Duplicate + pad B** = the copy. An empty B is written at once and turns yellow; a B that holds a project blinks white and **Duplicate + B** must be repeated within ~5 s to replace it. The slot of the loaded project is never written.
- **To another pack:** pick the source, load the other pack, open Projects and Duplicate + pad B. The source serves several copies; it is lost at power-off or when Master FX is opened.
- What is copied is the project as saved on the card (save first if you changed it). While it copies (a few moments) the device does not respond.
- A project stores patch and sample numbers, not the sounds: in another pack it plays with that pack’s patches and samples.
- In the safer build (RC2S) it does not write to the SD card: the Save LED turns red.
""", ["Projects view: Duplicate + A = the source (yellow, blinking), Duplicate + B = the copy."])

# ===== B. Exposed controls
sec("patches-entre-packs", "Own-synth patches to another pack",
    ["**Since RC2.** In the Preset view of MIDI 1 / 2: **Duplicate + slot A**, load another pack and **Duplicate + slot B** copies the patch (engine, parameters and name)."],
    """
- **Duplicate + slot A** with the source pack loaded: the patch is remembered.
- Load the other pack and go back to the Preset view of MIDI 1 / 2: **Duplicate lights yellow** (a patch is waiting).
- **Duplicate + slot B** writes it there. It serves several slots.
- Inside one pack, Duplicate + A + B still exchanges the two patches.
- Nothing is copied when A is empty or when the destination pack lacks that patch bank.
- In the safer build (RC2S) it does not write to the SD card: the Save LED turns red.
""", [])

sec("luces-disparo", "Shift = a flash on every note (from RC6)",
    ["With Shift held, each track's button flashes white on every note it plays."],
    """
- **From RC6.** With **Shift** held, in every view, the eight **track buttons** (Synth 1 / 2, MIDI 1 / 2, Drum 1-4) flash **white** for 100 ms on every note their track plays, from the sequencer, the pads, the arpeggiator or MIDI (with Shift the original leaves them dark).
- A note tied to the next one is one note: one flash.
""", [])

sec("proyecto-init", "Shift + Preset = the project's sound (from RC6)",
    ["Shift + Preset brings the track's sound back to the one saved in the project."],
    """
- **From RC6.** In Synth 1 / 2's views, **Shift + Preset** = the synth's whole patch back to how the project saved it (or how it was loaded: what was turned since is lost).
- In MIDI 1 / 2's views with the own synth on: the own synth back to the one saved with the project; a project without it, to its defaults (as Clear + MIDI 1 / 2).
- With Shift, Preset lights yellow where it works (in the original, Shift + Preset did nothing).
""", [])

sec("knobs-drums", "Drum knobs as printed on the panel",
    ["Every knob does what its label says, with a second layer on Shift: ring mod, envelopes, filters (DJ, BP, notch, comb (gone from RC6 on), tilt), LFO, start point, bitcrush and distortion."],
    """
| Knob | Alone | With Shift |
|---|---|---|
| K1 Oscillator | Pitch (exact semitones; **since RC2**: the stock one, continuous, with the chromatic view on top) | Pitch envelope amount |
| K2 Osc mod | Ring mod frequency | Ring mod amount |
| K3 Amp envelope | Left: decay; past its maximum, **attack** (centre neutral) | Left: sample **start**; right: **cut** (centre = whole) |
| K4 Filter envelope | Envelope → cutoff | Envelope shape |
| K5 Filter frequency | Filter / EQ (by default the stock EQ tilt) | **Filter mode**: stock EQ tilt (default), band pass, notch, comb (gone from RC6 on: the EQ tilt plays instead), DJ |
| K6 Resonance | Resonance | — |
| K7 Modulation | LFO amount (right tremolo; left vibrato; since RC4: left = start scan) | LFO speed |
| K8 FX | Distortion; left of 0, **bitcrush** | **Distortion type**: stock, soft, hard, folded |

- **Shift + K5, the LED's colour = the filter mode:** green = stock EQ tilt, yellow = band pass, magenta = notch, teal = comb, white = DJ. **From RC6:** the comb is gone; Shift + K5 skips it.
- The LED brightness shows the value; Clear + knob resets both layers.
- Everything is saved with the project and has NRPN (E4).
""", ["Knobs of a drum."])

sec("rev-delay", "Reverb and delay parameters",
    ["FX view, **Shift + knob**: reverb (type, decay, damping) and delay (time, sync, feedback, width, ratio, slew); saved with the project."],
    """
- In the FX view, with Octave ▲ (delay) or Octave ▼ (reverb), **Shift + knob** sets the global effect.
- Reverb: K1 type, K2 decay, K3 damping. Delay: K1 time, K2 sync, K3 feedback, K4 width, K5 ratio, K6 slew.
- The LED shows the value with its brightness.
""")

sec("sidechain-comp", "Side-chain and master compressor on the knobs",
    ["**Since RC2.** In the Sidechain view (**Shift + FX**): **K1-K4** = attack, hold, decay and depth of the side-chain of the chosen track; **K7 / K8** = attack and release of the master compressor."],
    """
- **K1-K4** act on the track of the last side-chain preset you touched (Synth 1 until you touch one); their LEDs take that track’s colour. A preset pad still writes its four values.
- **K7** = attack and **K8** = release of the master compressor (the one switched on in Advanced Setup), white with their value. Threshold and ratio are fixed.
- The compressor’s attack and release are saved with the project (see “Master FX since RC2”).
- **since RC2:** on the drum pages (Octave ▼), **K1-K4** = attack, hold, decay and depth of the side-chain of the drum of the last preset touched, in the drum's colour; saved with the project, and a preset brings them back to its own.
""", [])

sec("grabar-interno", "Recording the internal MIDI routes",
    ["**Since RC2.** In the Setup view, **Record** decides whether what a MIDI track sends to an internal synth over a shared channel is also recorded into that synth: **yellow = yes**, dark = no (the default)."],
    """
- When MIDI 1 / 2 shares a channel with Synth 1 / 2, what you play or turn on the MIDI track sounds on the synth without a cable. By default that is **not** recorded into the synth’s pattern, only into the MIDI track’s.
- With **Record yellow** (Setup view, not Advanced Setup) it is recorded into the synth too, as if it came from external MIDI: useful to record scale or octave changes made from the MIDI track in real time.
- It switches off at power-off. With the toggle on, the auditions of the step-drummer of Synth 1 / 2 are recorded as well.
- **since RC4 — chord bank:** with Record yellow, **nothing is recorded into a note track muted in the Mixer** (its track pad off). The steps you play on it sound and go out on its channel, and are recorded only into the synth sharing the channel: the muted track stays a chord bank that nothing writes into.
""", [])

sec("midi-io", "MIDI for everything new",
    ["The new values go out and come in over MIDI: CC / NRPN of the MIDI track engine, NRPN of the drums (MSB 5-8) and of Master FX (MSB 9, channel 16)."],
    """
- MIDI track engine: stock CCs where the function matches and NRPN 4:code for the rest, on the track channel.
- Drums: NRPN MSB 5-8 = Drum 1-4, LSB 1-14, on the drum channel.
- Master FX: NRPN MSB 9, LSB = 4 × set + knob, channel 16.
- They follow the CC Tx / Rx filters of Setup. Full tables in E4.
""")

sec("automatizacion", "Automation of the MIDI engine",
    ["With Record + Play, the 8 values of page 4 of the MIDI engine are recorded into the macro lanes of the pattern."],
    """
- Engine page 4, **sequenceable knobs** (pad 4 of the page row): TUNE, Release, Env → level, Env → filter, Filter, Resonance, LFO speed, Effect amount.
- While recording, moving those knobs records the movement; on playback the pattern moves them.
- With the step-drummer on, the TUNE lane is used by the pitch row.
- **since RC4 — letting go of the automation:** Velocity view, Shift + a step pad (Synth 1 / 2 and MIDI 1 / 2) = no lane plays at that step and what the automation had moved goes back to the project's values (*since RC4.02*; before, to its knob's position): Synth 1 / 2, the macros of the patch saved in the project; MIDI 1 / 2, the own synth saved with the project or, without it, its defaults; saved with the pattern.
- **From RC6 — seeing and hearing a step's automation:** in that view, with Shift, only the steps with automation are yellow (the others keep their colour; the marked ones, red); Shift + a yellow step puts its values on the knobs and into the sound until Shift is let go (it does not mark it).
- **From RC6 — yellow knobs and erasing a step's automation:** with Shift + a yellow step, the knobs it moves light yellow (brightness = their value); Clear + a step in the Velocity view (with or without Shift) erases that step's knob automation and keeps its notes.
- **since RC4 — destinations:** Shift + a knob of page 4 = that lane's destination (the 33 parameters, the matrix's order and colours, 4 clicks each); Clear held before Shift = the factory one; while you pick, pads 9-24 show where the destination lives (as the matrix's); saved with the own-synth patches.
- **since RC4 — non-sequenceable knobs:** **Shift + pad 4** opens a page of 8 knobs with an assignable destination (Shift + knob, as on the sequenceable ones; pad 4 pink while it is open) that are **not recorded**; by default Attack, Decay, Sustain, SHAPE, LFO → filter, Env → pitch, MIX OSC 1 / 2, VCA gain; the destinations are saved with the own patches.
- **From RC6 — destinations with Duplicate:** **Duplicate + a knob of another page** of the engine sends its parameter to the first free slot of the sequenceable knobs, then of the non-sequenceable ones (with all 16 taken, nothing); **Duplicate + a knob** of those pages frees its slot. Shift + knob no longer picks the destination.
- **From RC6 — extra lanes:** every parameter of the engine that is not on the sequenceable knobs has an automation lane of its own (up to 25 a pattern, two values a step: at its start and halfway). They record with Record + Play; Clear + knob, the Record + step snapshot, Nudge and the steps that release the automation work on them. They live in the project's file, after its 160 780 bytes: saving to another slot, the project copy, Duplicate / Clear of patterns, the SD card app, any copy of the folder and Components sending the same project back keep them (not a Components backup).
- **since RC4 — snapshot into a step:** Record held + a step pad (track view) = the parameters not at their initial value, written into that step's lanes; those without a lane take one whose parameter is at its initial value (cleared first); Record stays as it was.
- **From RC6 — a sweep between two steps:** in that view, with Shift, **hold a yellow step and press another yellow step** (in either order): every lane with a value at both becomes a straight line between them, on the steps in between. The ends do not change; a lane with a value at only one is left alone.
- **From RC6 — the snapshot on Synth 1 / 2 and the drums too:** Record held + a step pad in Synth 1 / 2's track view = their macros that are not where the loaded patch keeps them, each into its lane; in a drum's = pitch, decay, distortion and EQ that are not at their default (the mod's new knobs have no lane). Mixer and FX are left alone.
""")

sec("setup", "Setup and device MIDI",
    ["Channel 16 Rx / Tx (pad 16), shared channels, **internal loopback** without a cable and **reverb / delay returns through strips 3 / 4** (pads 22 / 23, cream / peach like the reverb and delay of the FX view).",
     "**since RC2:** MIDI Thru with four modes (Duplicate in Advanced Setup): Thru, Out 2, **Merge** (DIN In + the device’s MIDI) and **Filter** (DIN In without the channels the device listens to).",
     "**since RC2:** own **Program Change** channels: pads 29 / 30 show and pick the listen / output channel (16 by default); what is received is forwarded on the output one.",
     "**since RC2:** **metronome with count-in**: Shift + Clear walks no metronome, metronome, count-in only and both; the count-in is one bar before recording.",
     "**since RC4:** **General MIDI mode of the drums**: in Setup, K4 turns it on; K5-K8 = the GM note of Drum 1-4 (35-81), sent on the drums' channel instead of 60 / 62 / 64 / 65."],
    """
| Where | Function |
|---|---|
| Setup, pad 16 | Channel 16 (project and FX): receive and send |
| Setup, pad 22 | The reverb return goes through mixer strip 3 |
| Setup, pad 23 | The delay return goes through strip 4 |
| Setup, channels | MIDI 1 / 2 may use a channel already used by another track |
| Advanced Setup, Duplicate | MIDI Thru: Thru → Out 2 → **Merge** → **Filter** (**since RC2**) |
| Advanced Setup, pad 23 | **USB merge**: the DIN In also to the USB out, without the DIN In's clock with Clock Tx (**since RC4**) |
| Advanced Setup, pad 22 | **Delayed save**: saving the project while it plays waits until you stop; off by default, as the original (**since RC4.05**) |
| Setup, Note | **External keyboard to the arpeggiator** (green on / dim red off, the default) (**since RC4**) |
| Advanced Setup, K1 | The pads' **velocity curve** (−8 … +8; the centre = the original; the number on the pads and Velocity lit while turning) (**since RC4**) |
| Setup, pad 29 / 30 | Listen / output channel of the project’s Program Changes (**since RC2**) |
| Any view, Shift + Clear | Metronome: off / on / count-in only / count-in and metronome (**since RC2**) |
| Setup, K4 / K5-K8 | General MIDI mode of the drums and the GM note of Drum 1-4 (**since RC4**) |

- **Internal loopback:** if a MIDI track shares its channel with a synth or the drums, what it sends reaches them internally.
- Pads 22 / 23 light cream (reverb) and peach (delay), the colours of the FX view; dim = off.

### Metronome and count-in (since RC2)
**Shift + Clear**, in any view, walks four states (the original only turned the metronome on and off):

| State | Clear LED while Shift is held |
|---|---|
| No metronome | red |
| Metronome | green |
| Count-in only | magenta |
| Count-in and metronome | teal |

- With the count-in, **Record armed and Play from stopped**: one bar of count-in plays (4 clicks, the stock metronome's sound, at the project's tempo) with Record blinking red; then recording starts. **Play** during the count cancels it.
- Without Record armed, Play starts at once, as always.
- The metronome is the stock setting; the count-in is saved with the project.
- **Click volume:** the stock's, pressing **Tempo/Swing** and turning **K5**. At 0 (**From RC6**), Clear flashes orange on each click.
- As the slave of a MIDI clock, the count-in runs at the clock's tempo (**since RC4.07**), not aligned to its bar.

### MIDI Thru: Merge and Filter (since RC2)
The original only lets the Thru jack be **Thru** (a hardware copy of DIN In, Duplicate dim red) or **Out 2** (a second MIDI output, green). Duplicate in the Advanced Setup view now steps through four modes:

| Mode | Duplicate LED | Out of the Thru jack |
|---|---|---|
| Thru | dim red | DIN In, by hardware |
| Out 2 | green | The device’s MIDI |
| **Merge** | yellow | DIN In and the device’s MIDI |
| **Filter** | blue | DIN In except the messages on the channels the device listens to |

- DIN In SysEx is not copied in Merge / Filter. In Merge, if the device follows the DIN In clock and has Clock Tx on, the Thru jack carries two clocks: switch Clock Tx off.
- It is saved in the settings. With the original firmware, Merge / Filter go back to Out 2.

### Program Change channels (since RC2)
In the Setup view (not Advanced Setup):

1. **Pad 29 (PGM Rx)**: pads 1-16 show the **listen channel** (white = the chosen one, dim white = the rest). This first touch does not change PGM Rx.
2. Touch a channel pad to pick it.
3. **Pad 29 again** = PGM Rx on / off, as always.
4. **Pad 30 (PGM Tx)**: the same with the **output channel**.
5. A track button or another pad: pads 1-16 show the tracks’ channels again.

- Both are **16** by default, as on the original. They are saved in the settings; with the original firmware they go back to 16.
- **Receive** (PGM Rx): a Program Change on the listen channel picks the project. If the listen channel is not 16, channel 16 no longer picks projects. If it is the channel of Synth 1, Synth 2 or the drums, it goes to that track.
- **Forward**: with PGM Tx, what arrives on the listen channel goes out again on the output channel.
- **Send** (PGM Tx): a project picked on the panel sends its Program Change on the output channel. The project’s CCs stay on 16.
- In Setup, Synth 1 / 2 pick their track also when you entered Setup from their view (before, they arrived as Preset).
- Patch flip (B8) still goes out on its MIDI track’s channel, never on the general output channel.

### General MIDI mode of the drums (since RC4)
To play a General MIDI drum module or plugin with the device's drums. In the Setup view (not in Advanced Setup):

| Knob | What it does |
|---|---|
| **K4** | GM mode: to the right on (green), to the left off (dim; it closes the number and the drums go out as on stock). Saved at once |
| **K5-K8** (over the drum tracks) | With the mode on, the GM note of Drum 1-4: 35-81, two clicks a note; by default 36 / 38 / 42 / 46 (kick, snare, closed hat, open hat) |

- While on, every hit of Drum 1-4 (from the sequencer or the pads) goes out over MIDI with its GM note instead of 60 / 62 / 64 / 65, on the Setup's **drums channel** (10 by default). The internal sound does not change.
- **Heard and seen:** every new note sounds once on the drums' channel, and its number is drawn on the 32 pads in the drum's colour. **Shift** or leaving Setup confirms it (saved in the settings) and the Setup pads come back; while the number shows, the Setup pads do nothing.
- LEDs: K4 green / dim; K5-K8 in each drum's colour, brighter for a higher note (dark with the mode off).
- A note already sounding ends with the note it started with, even if you change the GM note or turn the mode off meanwhile.
- Saved in the device settings (bytes nobody uses); the original firmware ignores it.
""", ["Setup: pad 22 = reverb return through strip 3 (cream), pad 23 = delay return through strip 4 (peach)."])

sec("patch-flip", "Patch flip on MIDI 1 / 2",
    ["Pad 26 of the MIDI Preset view: every note is sent as a Program Change (exclusive with the track engine)."],
    """
- MIDI 1 / 2 Preset view, **pad 26**: the notes of the track send Program Change.
- It switches off when the track engine is switched on (pad 27), and the other way round.
""")

# ===== C. New control modes
sec("motor-midi", "Engine of the MIDI tracks (pad 27)",
    ["**Since RC2.08:** an external keyboard on the channel of MIDI 1 / 2 (USB or DIN) plays its own synth; its notes are not sent again to the MIDI out.", "Pad 27 of the MIDI 1 / 2 Preset view picks the engine: off, **line**, **oscillator**, **VA-drum**, **granular**, **sample** (since RC2), **FX sequencer** and, **since RC4**, **FM**. **Since RC4** a tap opens them as a row on pads 17-24 (tap one to pick it; before, each tap stepped to the next) and Shift + pad 27 steps to the next.",
     "Pads 1-5 pick the knob page; 28 = two oscillators, 29 = chain order, 30 = step-drummer, 31 = velocity (VA-drum). **since RC2:** Clear + a page pad = the values of that page back to their initial values; rows 2-3 hold patches (A14)."],
    """
Each MIDI track gets its own “synth”: the track’s **audio input** (line 1 for MIDI 1, line 2 for MIDI 2) or an **internal engine** goes through VCA, effect and filter, with envelope and LFO, before mixer strip 3 / 4. The notes of the track trigger it. The track still sends its MIDI.

**Since RC4:** a tap on pad 27 opens the engines on pads 17-23 (in their colours, the current one bright); tapping one picks it; pad 27 again brings the patch list back. Shift + pad 27 steps to the next.

### States of pad 27

| Colour | Engine |
|---|---|
| off | the knobs are the normal MIDI macros |
| amber | **line input** through the VCA-VCF |
| green | **oscillator** (D3) |
| orange | **VA-drum** (D4) |
| magenta | **granular** (D5) |
| teal | **sample**: a pack sample one-shot, at the note's pitch (C15, since RC2) |
| blue | **FX sequencer** (C3) |

### Pads of the Preset view

| Pad | Function |
|---|---|
| 1-5 | Knob page: 1 VCA-VCF, 2 OSC 1 (granular with that engine), 3 OSC 2, 4 sequenceable knobs (**since RC4**: Shift + pad 4 = non-sequenceable), 5 modulation |
| 25 | CC editor (A10) |
| 26 | Patch flip (B8) |
| 27 | Engine |
| 1-5 | Knob page. **Clear + the pad** (since RC2): the values of that page (with and without Shift) go back to their initial values; the engine stays |
| 28 | One / two oscillators (only with the oscillators or VA-drum; dark with the other engines) |
| 29 | Chain order: VCA → FX → filter / filter → VCA → FX (**since RC2**: Shift + 29 = gate retrigger; off = legato; **since RC4**: it steps through the eight voice modes of pad 32) |
| 30 | Step-drummer (C2) |
| 31 | VA-drum only: velocity scales the pitch and filter envelopes |
| 32 | **Since RC4:** voice mode, a row on pads 17-24: retrigger, legato, glide (legato sliding; K1 = its time with the row open), uni retrig, uni legato, uni glide and uni always-glide (unison; K2 = the detune), poly (4 voices in the oscillator (one or two), the VA-drum (envelopes per hit) and the sample mode; in FM 6 between MIDI 1 and MIDI 2; poly is the mode of a project that never chose another); saved with the patch |

### Page 1 — VCA-VCF

| Knob | Alone | With Shift |
|---|---|---|
| K1 | Attack | Sustain |
| K2 | Release | Decay |
| K3 | Envelope → level | LFO → level |
| K4 | Envelope → filter | LFO → filter |
| K5 | Filter | Filter type (DJ, LP 12, HP 12, BP, notch, LP 24, HP 24) |
| K6 | Resonance | VCA gain (up to +18 dB with saturation) |
| K7 | LFO speed | — |
| K8 | Effect amount | Effect type (soft, hard, folded, wavefold, ring, comb, chorus) |

Type knobs: colour = type, brightness = position inside the type.

### Page 2 — OSC 1 (with the oscillator / VA-drum)

| Knob | Alone | With Shift |
|---|---|---|
| K1 | TUNE | FINE |
| K2 | SHAPE | MIX OSC 1 ↔ OSC 2 |
| K3 | Envelope → pitch | BITSYNC |
| K4 | Envelope → shape | — |
| K5 | LFO → pitch | — |
| K6 | LFO → shape | — |
| K7 | WAVE (morph sine → triangle → saw → square) | — |
| K8 | LFO → morph | Envelope → morph |

**From RC6** (oscillator, VA-drum and wavetable): K1 TUNE / Shift env → pitch, K2 FINE / Shift LFO → pitch, K3 WAVE (on the wavetable, the position) / Shift env → morph, K4 SHAPE (warp) / Shift env → shape, **K5 LFO → FM / Shift env → FM**, **K6 LFO → ring / Shift env → ring**, K7 LFO → morph / Shift LFO → shape, **K8 LFO → mix / Shift env → mix**. Page 3: K1 ratio, K2 detune, K3 WAVE 2, K4 SHAPE 2, **K5 FM with a centre** (right OSC 2 → OSC 1, left OSC 1 → OSC 2, the ends 50 / 50), K6 RING, **K7 classic sync + bitwise**, K8 MIX.

Page 3 (OSC 2): K1 TUNE 2 / FINE 2, K2 SHAPE 2 / FM, Shift + K3 RING, K7 WAVE 2 (**since RC2**: all eight without Shift, K1 TUNE 2, K2 SHAPE 2, K3 MIX, K4 FM, K5 FINE 2, K6 BITSYNC, K7 WAVE 2, K8 RING; **From RC6**, except with the granular: K1 OSC 2's ratio (¼, ½, 1, 2 … 31), K2 detune ±50 cents, K3 SHAPE 2, K4 MIX, K5 FM, K6-K8 the same). Page 4 (sequenceable knobs): the 8 sequenceable values (B6). Page 5: ADSR on top, LFO at the bottom (**since RC2**: Shift + K8 = the LFO's shape, six shapes; **Since RC2.02**: seven, with the slewed sample & hold, and the triangle when the project saves none).

- **since RC4:** the whole MIDI 1 / 2 own synth (engine, values, matrix, knob destinations, FM) is saved **with the project** and comes back when it is loaded (in the free bytes of MIDI 1 / 2's patterns 1-5; an older project does not carry it and the sound stays).
- The engine values are saved in the device (not with the project); the OSC 2 ones, the Shift knobs of the granular and the oscillator and pads 28 / 29 too since Beta 1.28 (before, they went back to their defaults at power-up).
""", ["MIDI 1 Preset view with the oscillator (pad 27 green): page row and engine pads; pad 28 shows only with the oscillator or VA-drum."])

sec("step-drummer", "Step-drummer",
    ["Sequencing by **pairs of steps** on top of the pattern: pads 1-16 steps, 17-24 destination / macro, the 8 knobs = the 8 pairs (pitch or velocity).",
     "MIDI: Preset view, pad 30. Synths: source view, pad 30. While recording, the steps you play are recorded in real time."],
    """
### Opening and closing

| Track | How to open it |
|---|---|
| MIDI 1 / 2 | Preset view with the engine on, **pad 30** |
| Synth 1 / 2 | Source view (synth button twice), **pad 30** |

- Pad 30 bright = view open; dim = closed. On MIDI, **Shift + pad 30** disables the step-drummer. **since RC2:** on MIDI, dim = off, bright = on.

### Controls

| Control | Function |
|---|---|
| Pads 1-16 | The 16 steps of the half shown; bright = has a note, white = playing. Touch = listen; **Shift + touch** = add / remove the note |
| Pads 17-24 | Destination of the pitch row (MIDI) / macro 1-8 (synths) |
| K1-K8 | The 8 pairs of steps (the playing one is white) |
| Octave ▲ / ▼ | Pitch / velocity page |
| 1-16 / 17-32 | The other half of the pattern |

- **Pitch on MIDI:** the pair value offsets the destination: pitch of both oscillators, OSC 2 pitch, WAVE, FM, MIX, env → filter, SHAPE, decay (64 = no change: it adds to or takes from the value on the engine's page; **since RC2**: the knob LED dim at the centre and brighter the further it goes).
- **Pitch on the synths:** the value is the macro position, written as automation.
- Each step keeps the pitch of its first note; a new note takes the pair’s or the previous one.
- **Real-time recording:** with Record on, playing a step also records it on the step that plays, with its microstep.

### Page 2 and the pitch-vel toggle (since RC2)

- **Velocity page, pads 17-24** = page 2's own destination (the same pad again = none). With a destination the knobs write the pair's value (MIDI: from 64, in REL's lane, which is neither played nor recorded while the step-drummer is on; synths: that macro's automation, from 0). With no destination and no toggle, page 2 does nothing.
- **Pad 32** = the **pitch-vel** toggle (green): on top of their destinations, the pitch page transposes every note of the track by one degree of the project's scale (stock or custom) every 8 knob steps (MIDI −8 … +8 from the centre, synths 0 … +16 from 0) and the velocity page also sets the velocity, as before. With the toggle, the pitch page's pitch destinations do not move the own synth. Saved with the project.
- On the synths an empty pair starts at 0.
""", ["Step-drummer view (MIDI 1)."])

sec("fx-seq", "FX sequencer",
    ["**Blue** state of pad 27: the step-drummer of the track picks, for each pair of steps, **a slot of the Master FX bottom row** (0 = none); it plays on the steps with a note.",
     "The knob moves slowly (**one slot every ~48 steps of the turn**) and lights in the **colour of the chosen effect**. **A slot with no effect assigned** plays, **since RC4**, the effect at the top of its column (pad 26 = Master FX pad 1 … pad 30 = pad 5), with its knobs; before, it did nothing: assign the effects to the Master FX bottom row (see “Assignable bottom row”). **since RC2:** at the end of the travel there is the **random** value (white LED): on every step with a note one of the list plays at random (the slots with an effect assigned and the mechanical gesture of pad 31)."],
    """
1. On MIDI 1 / 2, set **pad 27** to **blue**. The step-drummer of the track switches on.
2. Open its view with **pad 30**. Put notes on the steps with **Shift + pad**.
3. Each **knob** (a pair of steps) picks a slot of the Master FX bottom row:

| Value | Slot |
|---|---|
| 0 | none |
| 1 | pad 26 |
| 2 | pad 27 |
| 3 | pad 28 |
| 4 | pad 29 |
| 5 | pad 30 |
| 6 | pad 31 (the mechanical gesture; in RC0.9, the Glitch) |
| 7 | **random** (**since RC2**): one of the slots with an effect, on each step |
| 8 | **mute** (**from RC6**): the whole master silent for the length of the step (2 ms fades); red LED |

4. While the sequencer runs, every step with a note switches on what that slot holds: an effect (with its copy of the parameters) or the Glitch. The knob LED takes the colour of that effect; off = none.

- Assign the effects to the bottom row in Master FX first (C7).
- The track makes no sound in the DSP; its notes still go out over MIDI.
- Leaving the blue state switches the step-drummer of the track off.
""", ["FX sequencer: each knob = the Master FX bottom-row slot of its pair of steps."])

sec("song-pointer", "Song pointer (Master FX)",
    ["Pads 9-24 = steps 1-16: one held step = retrigger; two steps = momentary phrase.",
     "**Phrase mode** (a latched phrase): Shift + step = start (end 16); a touch = the end; Shift + another step = new start; Shift + the start or the white pad 9 = exit."],
    """
- **One held step:** retrigger, the step repeats while you hold it.
- **Two held steps:** the pattern loops between them while you hold them.
- **Phrase mode** (a latched phrase): Shift + a step enters the mode with that step as start and 16 as end; pad 9 turns white. In the mode, touching a step moves the end, so the phrase loops between the two (no retrigger); Shift + another step moves the start; Shift + the start or the white pad 9 exits.
- The playhead is white while the sequencer runs. When a project loads it starts off.
""", ["Song pointer: phrase between steps 3 and 10."])

sec("sample", "Captured sample",
    ["**Pad 32** (red) records the output; **pad 7** (yellow) plays it: K1 pitch, K2 mode (one-shot / gate / loop by colour), K3 start, K4 end.",
     "The sample can be assigned to the bottom row (pad 7 + a bottom pad) and can replace a drum (A8)."],
    """
### Recording (pad 32, Master FX and FX view)
- **Hold:** records while held (up to 3.46 s).
- **Short press:** records until the next press.
- **Master FX effects (from RC0.5):** the sample that plays goes through the Master FX effects; the capture records the output without them (in RC0-RC0.4 it was the other way round: the capture held the effects and the sample played without them).
- **Master filter (since RC2.01):** the capture and the sample that plays sit before the master filter: the filter acts on the sample as it plays and the capture records the mix without the filter (up to RC2 the other way round: the capture held the filter and the sample played without it).
- **Recording while the sample plays (since RC4.16):** while pad 32 records, nothing starts the sample (pad 7, a latched loop, a Master FX slot or the FX sequencer); it could play the half-written take before. **From RC6:** **overdub**: recording no longer stops the sample on pad 7, which keeps playing as it is set (pitch, reverse, loop region, gate) with the old take's length; the new take = what sounds + the sample at 0.7. One buffer: a loop playing over what is being recorded repeats its echoes, each pass at 0.7.
- **Shift + pad 32:** armed: with the transport running it records the next bar; stopped, it starts when you press **Play**, from the first beat, and records that bar (from RC0.4; it used to start a bar late).

### Playing (pad 7)
- Press **pad 7**: it plays and its knobs move to K1-K4: **K1** pitch (±24 semitones), **K2** mode (yellow one-shot, green gate, blue loop), **K3** start, **K4** end (end < start = reversed).
- **Shift + pad 7:** a **latched** loop, in any mode, until you press pad 7 again (or pad 8); the same with Shift + a slot of the sample (from RC0.4; in RC0-RC0.3 it only played while held).
- **From RC6 — the loop goes on through a project or pack change:** with the latched loop playing, loading another project or pack does not stop it. Play blinks green and the new project starts when the loop comes round, in time with it; the loop keeps playing with its knobs and the captured sample is not erased. Play again = start now.
- The **loop** mode (K2 blue) is a different thing: it only plays while you hold the pad and stops when you release it.

### Assigning
Hold pad 7 and touch a pad of the bottom row: that slot plays the sample with a copy of its knobs.
""", ["Captured sample."])

sec("glitch-pad", "Glitch (pad 6) and its assignment",
    ["**Hold pad 6** of Master FX: the output breaks up and lags like a tape. K1 speed, K2 repeat, K3 delay, K4 chaos (lower half) or overload (upper half).",
     "**Pad 6 held + a bottom-row pad** = that slot is a Glitch too, with its copy of K1-K4."],
    """
- **Holding pad 6:** the master output is replaced by a tape head reading the recent audio (D6). On release the normal audio comes back.
- When pressed in Master FX, K1-K4 are its parameters:

| Knob | Function |
|---|---|
| K1 | Speed: fully up = normal; lower brakes like a tape; centre, stopped; below, backwards |
| K2 | Repeat size; at maximum, no repeat (continuous delay) |
| K3 | Delay, up to about 2.6 s |
| K4 | Lower half: **chaos** (random jumps back, cuts and reversals). Upper half: **overload** — late blocks (32 samples played again, then caught up: clicks at the normal pitch); from ~3/4 of the travel it also brakes: everything lower and slower, like an overloaded DSP (from RC0.2) |

- **Assign:** hold pad 6 and touch a bottom-row pad (without Shift): that slot stores a Glitch with the current copy of K1-K4 and lights turquoise. Touching that slot plays it with its values.
- **Two Glitch slots at once:** the last one you press plays; release it and the other one comes back with its values. Neither copies the other’s values (in RC0, pressing one while another played copied its knobs).
- Pad 6 lights while the Glitch plays.
""", ["Glitch: pad 6; also assigned to pad 28."])

sec("fila-inferior", "Assignable bottom row (Master FX / FX)",
    ["Hold an effect of the top rows (or pad 7, or pad 31) and touch a bottom pad: that slot stores the effect with a copy of its parameters. Saved with the project."],
    """
- **Pads 26-30**: assignable slots (31 is the mechanical gesture). An unassigned slot is the stock performance effect of the FX view.
- **Assign:** hold the effect on top (pads 1-6), pad 7 (sample) or pad 31 (mechanical gesture) and touch the slot.
- **Touching the slot:** loads its copy of the parameters and enables the effect while held. **Shift + slot** latches it.
- The assignments travel with the project and come back at power-on; when switching sessions the ones in RAM stay.
- The FX sequencer (C3) triggers these slots.
""")

sec("random-mutate", "Random-mutate per step",
    ["**Since RC2.** In the probability view, in mode 2 (**pad 25** of Pattern Settings), row 4 gives each step a chance of its notes jumping an octave or moving to another note of the scale when they play."],
    """
1. On Synth 1 / 2 or MIDI 1 / 2, open Pattern Settings and touch **pad 25**: the probability view in mode 2.
2. Hold a step that has notes and touch a pad of **row 4** (peach):

| Pad | Octave | Scale |
|---|---|---|
| 25 | — (off) | — |
| 26 | 6 % | — |
| 27 | — | 6 % |
| 28 | 6 % | 6 % |
| 29 | — | 12 % |
| 30 | 12 % | — |
| 31 | — | 25 % |
| 32 | 25 % | 50 % |

- **Scale:** the note changes to another note of the project’s scale, within the same octave. **Octave:** it goes one octave up or down (at random). Every note of a chord is drawn separately, each time the step plays.
- **Without Record** the changed note plays that once and the step does not change. **With Record** the changed note is written into the step (the sequence drifts).
- Tied notes are not changed.
- The value is stored in the step, with the pattern and the project. The drums have their own (see «Frequency and dynamics per step»).
- **From RC6 — rows 3-4 redesigned (on the drums too):** pad 17 off; pads 18-20 another note of the scale (chance ×1, ×2, ×4); pads 21 / 22 octave up, low / high chance (×1, ×2); pads 23 / 24 octave up or down, low / high (×1, ×2); pad 25 no dynamics; pad 26 dynamics lo (ghost: velocity −32 to 0); pad 27 dynamics hi + length (accent staccato: velocity 0 to +64 and the note shorter in proportion, down to a half); pad 28 length (the gate a half to double); pad 32 micro steps on / off (−2 to +2, inside the step). **Octave ▼ / ▲ in that view = the track's factor** (×0, ×1, ×2, ×4 or ×8, ×1 from the factory; saved with the project), which multiplies all the chances: at ×1, note and octave 6 % for each ×1 of the pad; dynamics and micro steps 25 %. On a drum: the sample instead of the note (±1 inside its row, ±8 to another row), pad 25 no dynamics, pad 26 dynamics lo (velocity −32 to 0 and a roller at random: on micro step 4, or on 3 and 6), pad 27 dynamics hi (velocity 0 to +64, no roller), pad 28 dark, and pad 32 works for the whole drum and moves the whole step earlier or later.
""", ["Probability view: row 3 = the step’s probability (original), row 4 = random-mutate."])

# ===== D. DSP
sec("frecuencia-dinamicas", "Step frequency and dynamics",
    ["**Since RC2.** In the probability view of the note tracks: **row 4 = every how many plays of the pattern the step sounds** (1-8). With **pad 25 of Pattern Settings**: row 3 = random **dynamics** (velocity, position and length), row 4 = random-mutate."],
    """
- **Mode 1** (press **Pattern Settings** twice): row 3 = the usual probability; **row 4 = frequency**, in yellow: with n the step sounds on the last of every n plays of the pattern. Each pattern counts its plays from Play.
- **Mode 2** (**pad 25** of the Pattern Settings view): row 3 = dynamics, row 4 = random-mutate.
- **Clear + pad 25** (since RC2): clears the dynamics and the random-mutate of every step of the pattern; the frequency stays.

| Pad (row 3) | Micro steps (position and length) | Velocity | |
|---|---|---|---|
| 1 | — | — | no change |
| 2 | −2 to +2 | — | drunk |
| 3 | −2 to +2 | 0 to +32 | drunk and accents |
| 4 | — | 0 to +32 | accents |
| 5 | −1 to +3 | 0 to +32 | dragging and accents |
| 6 | −1 to +3 | — | dragging |
| 7 | — | −32 to +32 | balanced dynamics |
| 8 | — | −32 to +64 | accent dynamics |

- Everything is saved with the step. With **Record** and mode 2 on the screen, what sounds (the mutated note, the dynamics) is written into that track's pattern (since RC4.05; before, into the other note tracks too).

### On the drums (since RC2)

- The same view for a drum (Pattern Settings twice = mode 1; pad 25 of its Pattern Settings = mode 2): mode 1 row 4 = frequency; mode 2: row 3 = dynamics (they only delay the hit inside its step), pads 25-28 = **random-mutate of the sample**: none, 25 % of ±1 (the next one in its row of 8), 25 % of ±8 (another row), 12 % of each.
- They live in bytes of the pattern the stock does not use: they travel when duplicated and with Nudge; the first time they are cleared in the project's 32 drum patterns.
""", [])

sec("cadenas", "Pattern chains and scenes",
    ["**Since RC2.** Every pattern can carry a rule “play n times, then jump to B; the next time, to C”. **Shift + Octave ▲ / ▼** in the Patterns view switches the **chain mode** of the whole project on / off; every scene remembers the mode it was saved in."],
    """
- **Chain mode:** in the Patterns view, **Shift + Octave ▲** switches it on (Octave ▲ green) and **Shift + Octave ▼** off. While Shift is held, the Octave button that does something is yellow. The mode stays on when you leave the view.
- **Editing a rule** (with the mode on): press a pattern = **A** (yellow; it is selected as usual). **A again** = one more play (up to 8; the knob LEDs count them). **Another pattern of the track** = **B** (green) and the next one = **C** (red). Examples: n = 3 → A A A B A A A C; no C → A A A B; n = 1 → A B A C.
- B and C play once and the track returns to A (unless they carry a rule of their own).
- **Clear + pattern** in the mode: removes the rule; with no rule it clears the pattern as usual. Out of the mode, Clear clears the pattern, its rule and its play order.
- **With the mode off** the rules stay stored but are not followed: patterns play as on the original device.
- **Scenes** (Mixer view): a scene saved with the chain mode on remembers it and shows in **peach**; loading it brings the mode back, and loading a normal scene switches it off. That is how chained and normal scenes mix. Tracks that are following a rule **blink** in the Mixer.
- A scene ends when its longest chain ends (on the return from C, or from B when there is no C).
- **Scene repeats:** in the Mixer, **Shift + pads 9-16** set 1-8 repeats of the current scene (with Shift the row is yellow and the chosen one green). **Since RC4:** while playing, with Shift, the repeat now playing is white (pad 9 = the first time; on the last one the green pad blinks white / green). During the repeats the mutes are the ones you left and the chains go on where they were.
- The rules are saved with the pattern (they travel when it is duplicated); the mode and the scene data, with the project.
- **From RC6 — chains of pattern groups:** instead of the per-pattern rules, each track plays A × i → B × j → C × k (runs of consecutive patterns, repeats 1-16). In the chain mode: Shift + a start pad + an end pad = the next group (yellow, green, red on the start); a start pad = K1 sets its repeats (9-16: all eight LEDs, the first n − 8 blue); Clear + yellow = the chain gone; Duplicate + a start, then another track = a copy. Each scene keeps each track's chain (none = the stock one). In the project's file, after the extra lanes.
- **From RC6 — back to the saved pattern:** in any view of a track (Preset, Note, Velocity, Gate, Micro Step, Pattern Settings, Probability, the drums' chromatic view), **Clear + Duplicate** asks (Duplicate blinks white for about 5 s) and **Clear + Duplicate again** puts the pattern it shows back as it is saved on the card: steps, automation and pattern settings (on MIDI 1 / 2, its extra lanes too). Save red = not done (a new project not saved, a save pending, no file). In the other views, Clear + Duplicate still ends the pattern mutate.
""", [])

sec("mutate-patrones", "Pattern mutate (from RC6)",
    ["**From RC6.** Ported from the Pattern Mutate in [mefisme's Rhythm Plus](https://github.com/mefisme/rhythm-plus) (MIT licence). In the Patterns view or the Mixer, **Shift + a tap on Duplicate** gives each selected track a short list of patterns from its chain, in another order, that loops in place of the chain. The patterns themselves don't change."],
    """
- **The list** comes from the seed, the track, the settings and the track's chain: a new setting is heard at once and going back to a value brings the same list back; changing the chain while playing remakes the list with the same seed. **Another tap = another seed.**
- **Settings:** **Shift + Duplicate held** in the Patterns view opens the page (peach; the chosen value bright, the others dim): column 1 **Length** 1-4 and column 2 Length 5-8; column 3 **length type** (as the chain / exact / random between 1 and Length); columns 4 and 5 **Amount** in eight steps (how many of the chain's slots change: column 4 top to bottom all, 7/8, 6/8, 5/8; column 5 half, 3/8, 2/8, 1/8); column 6 **Repeats** (on / off: two neighbours never the same); column 7 **Keep slot 1** (off / on: the first slot is the chain's). Bright **track buttons** = the selected tracks; with lists playing, switching one on gives it its list and switching it off sends it back to its chain. **Duplicate** (or another view button) closes the page.
- **Ending it:** **Clear + Duplicate**, in any view, ends every list; a pattern pad ends its track's list (and does its usual job). In the track views, Shift + Duplicate is still the original's.
- **The Patterns view** darkens, in the column of each mutating track, the patterns that are not in its list; the playing one keeps its colour. With Shift, Duplicate lights yellow (Patterns and Mixer).
- **With pattern chains:** a mutating track plays its list; the others follow their rules. For a mutating track **the chain ends with the last pattern of its list** (not the chain's last): with chained scenes, the scene moves on when the lists are over.
- **Saved:** with the project, and **in each scene** (which tracks mutate, the seed and the settings): going back to a scene, playing or stopped from the Mixer, brings the same list back; a scene saved without lists ends them.
""", [])

sec("nudge-ordenes", "Nudge and play orders",
    ["**Since RC2.** In the Pattern Settings view: **pad 26 = Nudge** (moves the content of the selected steps), **pad 27 = fractal order**, **pad 28 = deconstructed order**. On every track, drums included."],
    """
- **Nudge (pad 26, blue), since RC4.05:** the content of the selected range (first to last step) moves one step back; **Shift + pad 26**, one step forward. What leaves at one end of the range comes in at the other and **the first and last steps do not move**. It moves whole steps with their automation, and on the drums their own values. The view shows it at once. On the RCs it also moves the first and last steps, and the view did not show the moved content until the next Play.
- **Fractal (pad 27):** 1 · 1 2 · 1 2 3 · 1 2 3 4 … up to the last step, then again.
- **Deconstructed (pad 28):** the diagonals of the grid: 1 6 11 16 · 2 7 12 13 · 3 8 9 14 · 4 5 10 15 (and the same with 17-32). Steps outside the pattern are skipped: with 8 steps, 1 6 2 7 3 8 4 5.
- Pads 27 / 28 and the four direction pads (29-32) exclude each other and share colours.
- The pattern “ends” (for chains, scenes and the frequency) when the whole run ends.
- The order is saved with the pattern. Clearing the pattern removes it.
""", [])

sec("arpegiador", "Arpeggiator (since RC2)",
    ["**Since RC2.** In the Pattern Settings view of a note track: **Shift + pad 25** = the pattern's arpeggiator on / off, **Shift + pads 27-32** = its order (fractal, deconstructed, up, down, ping-pong, random), independent of the pattern's direction."],
    """
- With Shift, pad 25 and pads 27-32 show yellow and the chosen ones green; without Shift, pad 25 shows green while the arpeggiator is on.
- **Sequence:** when two or more notes start on a step, they play one a step (at the pattern's sync rate) in the chosen order, over the notes sorted by pitch, for as long as the chord's longest note. Each note lasts a step and keeps its velocity. The step's random-mutate and dynamics do not apply to them.
- **Input:** the first note sounds as always; holding another one with it starts the arpeggio of the held notes, one a step (stopped: at the project's tempo and the track's sync rate; **since RC2.10**: stopped, it always ran at about 120 BPM before), until all are let go. **With Record the chord is recorded**: the sequence plays the arpeggio afterwards.
- **since RC4 — held step and external keyboard:** with the transport stopped, holding a step with several notes arpeggiates them (they sounded at once before); with the **Note button of the Setup view** on (off by default), the notes coming in over MIDI on the track's channel too. **Shift + a key** in the Note view = latch: the note goes on until the next press of that note, and with the arpeggiator it keeps being arpeggiated.
- **since RC4 — pressed order:** the notes go in the order they were pressed, not by pitch (the orders walk that order); a note let go leaves its place empty (skipped) and the next one takes the first free place. **Random-mutate:** the level of the chord's step applies to each note of the arpeggio; live, that of the step the track is on.
- **Since RC2.04:** a note or chord held longer than 16 steps while recording goes on, tied, 16 steps later (the stock cut it at step 16).
- Saved with the project, per track and pattern.
- **Shift + pads 17-24** = the arpeggio's own resolution (1/4 … 1/32T, in the sync rate's order; the same pad again = the track's). Each note of the chord lasts its own gate.
- **Drums** (since RC2): the same gestures in a drum's Pattern Settings; in its Preset view, holding several samples = the arpeggio of the samples (the drum jumps from one to another), on the drum's grid while playing and at the tempo when stopped; with Record it is recorded (micro step and sample flip).
- **Gate by holding** (Micro Step view = Gate twice, pad 32, per track): when entering notes by hand, how long you hold the pad is the gate. **Pad 31** = fixed length (with both off it opens the selector; picking a length turns it on). A toggle that is on turns off when pressed again; pressing the other one switches.
""", [])

sec("rollers", "Drums micro-step rollers (since RC2)",
    ["**Since RC2.** Rows 1-3 of the drums' Note view: holding a roller plays its drum on every step at that micro step (two columns per drum, micro steps 1-3 and 4-6), live; with the transport stopped, at the project's tempo."],
    """
- Each column is the drum of its box below (with the mirrored copy: columns 1-4 = drums 4-1, 5-8 = drums 1-4); dim in the drum's colour, lit while held.
- Several at once combine; with the step's velocity (100 on an empty step); with Record they are recorded into the pattern.
""", [])

sec("escala-propia", "Custom scale (since RC2)",
    ["**Since RC2.** **Shift + Scales** = an editor of a custom scale for the note tracks: up to 7 notes over the root and any **period** (up to 24 semitones) that is the root of the next iteration; every row of pads is one iteration (two with 4 notes or fewer). Saved with the project."],
    """
- The editor's keyboard: two octaves of a piano from the root (rows 4 / 3 the first octave, white / black; rows 2 / 1 the second). The highest key pressed is the period (blue), the others the notes (green).
- It drives playing, the lit notes of the sequence, quantising and random-mutate. A stock scale switches it off; the editor switches it on again.
- **since RC4 — Jankó:** in the editor, **Shift + pad 8** turns on the isomorphic Jankó layout: every column a whole tone up; the rows come in pairs as on the stock's chromatic keyboard: the lower one starts on the root and the one above is a semitone lower (C D E F♯… / B C♯ D♯ F…); in the expanded Note view the upper pair is an octave up. **Shift + pad 24** = the earlier layout (every row a semitone above the one below). Every chord type has the same shape in any key; the root pads in the root colour. All 12 notes are in the scale (they all light, random-mutate picks any of its octave). Octave: a tap = a semitone, held = an octave; Shift + Octave still transposes the pattern. Saved with the project. **From RC6:** one layout (Shift + pad 8): in the expanded Note view the upper pair repeats the lower one; with a key held, Octave moves only the pair the key does not belong to; pad 24 does nothing.
""", [])

sec("acordes", "Chord screen (since RC4)",
    ["**Since RC4.** In the **expanded Note view** of Synth 1 / 2 and MIDI 1 / 2, **Shift + pad 8** opens the chord screen: row 1 the type, row 2 the inversion and the modifiers, rows 3-4 the roots; each root plays its chord while it is held."],
    """
- **Row 1:** major, minor, 7, m7, maj7, sus4, dim, aug; **Shift + pads 1-7**: sus2, 6, m6, add9, 9, 7sus4, fifth (yellow with Shift, the chosen one white; Shift + pad 8 = on / off).
- **Row 2:** pads 9-12 the inversion (root position, 1st, 2nd, 3rd; blue), pad 13 open voicing, pad 14 the root an octave down, pad 15 diatonic (thirds of the project's scale, the custom one and Jankó too), pad 16 latch.
- **Rows 3-4:** the roots, the same notes as the Note view's keyboard (scale, root, Octave, Jankó); up to 6 notes, with the pad's velocity.
- It sounds and is recorded with Record as plain notes of the pattern (it plays back the same without the screen); the arpeggiator arpeggiates the chord. The type and the modifiers are not saved.
""", [])

sec("pareja-estereo", "Stereo drum pairs (since RC4)",
    ["**Since RC4.** **Hold Drum 1 and press Drum 2** (or Drum 3 + Drum 4): Drum 1 / 3 sounds on the left and Drum 2 / 4 on the right with the next sample, both driven by Drum 1 / 3's controls and pattern; Drum 2 / 4's knobs = stereo width (K2), detune (K1) and deviations. Saved with the project."],
    """
- The same gesture undoes the pair; not with Shift, Clear or Duplicate held, nor in Setup.
- Drum 2 / 4's pattern does not play while the pair lasts; its pads and MIDI notes play it alone, on the right. Picking another sample on Drum 2 / 4 sets the distance between the two.
- The knob table is in the guide by views («Drum track view»).
""", [])

sec("carril-extra", "The drums' extra lane (from RC6)",
    ["**From RC6.** Each drum has **one more automation lane**, kept in the spare bits of each step of its pattern (it travels with Duplicate, Nudge and Shift + Play). From the factory it carries the **chromatic pitch** (the chromatic view's pads record there; the pitch lane stays K1's); **Record held + a knob** assigns another parameter and **Record held + a chromatic pad** brings back the chromatic pitch."],
    """
- Assignable knobs: K2, K4, K6, K7 and Shift + K1, K2, K4, K7 (the mod's new knobs without a lane of their own). While Record is held, the assigned knob lights white (the chromatic pitch: Preset blinks).
- While recording, turning the assigned knob writes the step that plays (one value per step); Clear + that knob to the left erases the lane; Record held + a step (the snapshot) includes its value.
- The assignment is saved with the project; the values, with the pattern.
- **State locks:** Record held + 1-16/17-32 in a drum's views switches between the lane and state locks (the lane is erased in the 8 patterns). Each step holds a state with the drum's 14 new knob values (16 levels each) or sits inside a ramp between two states (micro step by micro step). While recording, states that lie on a straight line become a ramp. Up to 80 states per project.
- **Automation view:** the drum's Velocity view with Shift, or latched by pressing Velocity again (on the drums, fixed velocity stays on Shift + Velocity): steps with automation (pitch, decay, distortion, EQ, extra lane, state) yellow, ramps dim yellow, marked ones red; Shift + a yellow step = its values on the knobs and in the sound until Shift is let go (the knobs it moves, yellow); Shift + another step = a mark (the project's values come back there); Clear + a step = its automation erased, the hit kept; in state locks, hold a step to preview it and tap another = a ramp.
- **Since RC4.02 — recording with the chromatic pads:** with Record + Play, each pad records a hit with its pitch on its own step (its micro step and velocity); Shift + Play moves the pitch with its hit.
""", [])

sec("modo-muestra", "Sample mode of the MIDI tracks (since RC2)",
    ["**Since RC2.** A new state of pad 27 (teal, after the granular): the MIDI track plays **a pack sample one-shot**, at the note's pitch (**C3 = note 60 = as recorded**), through the engine's filter, effect and LFO; the VCA stays open and the sample plays to its end.",
     "The **expanded Note view** (Note twice) is the picker: rows 3-4 = 16 samples × 4 pages (Octave ▼ / ▲: all 64 of the pack), rows 1-2 = the steps; **a held step + a sample** = that step's sample flip, also live with Record."],
    """
- **Picking the sample:** in the expanded Note view, rows 3-4 = 16 samples of the pack; **Octave ▼** = next page, **▲** = previous (4 pages, the 64 samples; the button lights when there are more pages that way). Touching a sample = the track's sample (teal), and it sounds (note 60). It is the same value as the granular's source (Shift + K8 on its page): changing one changes the other; the capture is picked there.
- **Sample flip:** rows 1-2 = the 16 steps of the half shown (**1-16 / 17-32** = the other half). **Hold a step and touch a sample** = that step plays that sample (peach; the held step green, its sample yellow); since RC2.04 also **hold a sample and touch steps**; **Clear + step** = no flip (dim teal, the background of rows 1-2). The step playing, white. A flip on a step with no note does nothing. **Since RC4:** a flip on a step with no note adds the last note played on the track there (60 if none), and the steps show peach = a note with a flip, teal = a note without a flip, violet = a flip without a note; erasing a step's note in the Note view (Clear + step, or the step held + its key) keeps the flip.
- **Live:** with **Record + Play**, touching a sample records a note 60 on the step playing, and its flip.
- **The pitch** comes from the track's notes (the normal Note view, the step-drummer, incoming MIDI): C3 = as recorded, an octave up = twice as fast. One voice per track, like a drum: every note restarts the sample; the note-off does not cut it, it plays to its end.
- **The VCA open:** in this mode the envelope does not close the VCA (gain, velocity and LFO → level still work); the other engines as before.
- **Stereo** (since RC4): **K7 of the OSC 1 page** (WAVE) = the width: the chosen sample on the left and the second on the right (at first the pack's next one; **Shift + the chosen sample** in the picker = pick the second, the distance is kept); the note lasts as long as the longer one; the stereo part goes through the engine's filter and follows the track's VCA, level, pan, mute and sidechain. **Shift + sample** = pick it silently.
- **Saved:** the track's sample with the engine values (device settings); the flips in the pattern: they travel with the pattern and the project. They live in the track's **level** automation lane (Mixer): a flip replaces the level automation of its step (the other steps' still plays) and recording the level over it erases the flips of those steps.
- Without the sample mode, the expanded Note view is the usual one.
""", ["Expanded Note view of MIDI 1 in the sample mode: steps on top, samples below."])

sec("matriz-mod", "Mod matrix of the own synth (since RC2.02)",
    ["**Since RC2.02.** With the MIDI 1 / 2 engine on, **pad 6** of its Preset view is a new knob page: **K1-K8 = eight sources** (velocity, note, random per note, LFO 2, envelope 2, a drum hit, the pattern position, stepped random).",
     "Each knob's **position** is the **destination** (every parameter of the knob pages, 33, one stretch each, in its page's colour) and, inside the stretch, the **amount**. Slow knobs: two clicks a step, 16 steps a destination."],
    """
- **Sources:** K1 velocity, K2 the note (C3 = 0), K3 a random value at each note, K4 LFO 2, K5 envelope 2 (attack / decay from each note), K6 a decay from each hit of a drum, K7 the pattern position (first to last step), K8 a random value every N steps.
- **With Shift:** K4 = shape (triangle, saw, square, sample & hold, slewed sample & hold) × rate (0.05-20 Hz); K5 = attack (0 / short / medium / long) × decay (20 ms-4 s); K6 = drum 1-4 × decay; K8 = N (1, 2, 4, 8, 16). Their LED in the zone's colour.
- **LEDs:** the knob in the colour of the destination's page and the brightness of the amount. While you turn (and 1.5 s after) the pads show the destination: its page (pads 1-5) and its knob on that page (pads 9-16 = K1-K8, 17-24 = Shift + K1-K8).
- **Full amount** = the source sweeps the parameter's whole range; it is added to the stored value when sent (the stored value does not change). Several sources on one destination add up.
- **Clear + knob** = source off; **Clear + Shift + knob** = its parameter back to the default; **Clear + pad 6** = all off.
- **Saved with the own-synth patches** (A14); not with the project nor across a power-down. No CC / NRPN. Some 100-250 updates a second, shared by what moves on the track.
""", [])

sec("saltos", "Jump sequencer of MIDI 1 / 2 (from RC6)",
    ["The notes of a MIDI track make another track's pattern jump to the step they indicate."],
    """
- **From RC6.** MIDI 1 / 2 Preset view: **pad 26** opens the flip view; on row 3, **pad 17 = patch flip (PGM seq)** and **pad 18 = step flip** (one or the other; tapping the one on turns it off); with step flip, **row 2** is the eight tracks and a tap picks the target (none picked: the last one used). With the view closed, in step flip pad 26 blinks in the target's colour.
- While pointing, the track does not sound: each note, from the sequencer, the pads or the arpeggiator, makes the other track jump on that very step. Pointing turns the engine off and turning an engine on stops pointing.
- Several notes on a step: the jump goes to one of their steps at random, each with the same chance.
- Note view: pads 17-32 = steps 1-16, Octave ▲ = 17-32; expanded Note view: the 32 pads = steps 1-32. The scale changes nothing.
- With the transport stopped, a pad sounds that step of the other track, with no jump.
- Saved with the project.
""", [])

sec("fm4", "4-operator FM (since RC4)",
    ["**Since RC4.** A variant of the oscillator of the MIDI 1 / 2 own synth: **pad 24** of the engine row (a tap on pad 27), violet; its knobs on **pad 7**.",
     "**K1-K4** = the ratio of operators 1-4 (with a **fine detune** on each ratio's clicks), **K5-K8** = their level; **Shift + K1-K4** = to the right its attack, to the left the operator **percussive** with its own decay; **Shift + K5** = the **algorithm** (16; also by **holding pad 7**: pads 9-24 are the algorithms, a press picks one and plays it), **Shift + K6** feedback, **Shift + K7** noise, **Shift + K8** release (longer with more velocity)."],
    """
- **A/R envelopes with a fixed sustain:** the sustained operators stay up while the note is held; the percussive ones (by the algorithm, or their Shift + knob to the left) fall even while it is held. The loudness comes from the operators (the engine's VCA open).
- **16 algorithms:** 8 classic (stack, branches, two stacks, organ…), 4 percussive (kick and snare with a pitch drop, inharmonic metal / hi-hat, tom / zap), 2 bells (inharmonic ratios) and 2 strings (detuned carriers). The LED of Shift + K5 in the family's colour. **Clear + pad 7** = a playable voice of the chosen algorithm (electric piano, bass, brass, organ, kick, snare, hi-hat, bell…).
- **Brightness:** SHAPE, Env → shape and LFO → shape of the OSC 1 page (and with them the ADSR, the LFO, the matrix and the lanes) change how much the modulators modulate; velocity and the note's height too (by algorithm, as on a DX7).
- **Sound:** the DX7's feedback (a clean saw), near-sine operators, envelopes without steps, no aliasing at high notes and ratios, the phases at zero on every hit of the percussive and bell algorithms, legato with the retrigger off.
- **Polyphony (since RC4):** in the poly voice mode (pad 32 of the track's Preset view), up to 6 notes, each with its own four operators, envelopes and noise; a released note rings through its release. Each voice is turned down by how many are sounding (one or two notes, the same; four, at 0.71; six, at 0.58): chords do not clip. **6 FM voices between the two tracks**: a track alone has 6; with MIDI 1 and MIDI 2 both in FM poly, 3 each (**From RC6:** 6 each, 12 in all, computed on the DSP's other core, taking no time from the rest; when that core cannot keep up, the limiter switches an FM voice off; FM sounds 1.3 ms later than the rest). When the DSP is about to run out of time (many voices with long releases), the quietest voice ringing out (or the oldest held note) is switched off before any rattle is heard, and every 2 s one more is tried; Synth 1 and Synth 2 do not lose voices to it.
- **Starter sounds (since RC4):** with FM on, **hold pad 8**: pads 9-24 are 16 instruments (piano, electric piano, organ, pluck, harp, marimba, bass, bell, strings, pad, flute, clarinet, brass, kick, snare, hi-hat) in their family's colour; pressing one loads that sound's whole FM and plays the tonic. A tap on pad 8 opens the FM page; pad 7 held is still the algorithms.
- **White noise** with one operator's envelope, in any algorithm. The note, TUNE / FINE, the pitch envelope and the vibrato of the oscillator, the filter, the effect and the matrix still apply.
- **Clear + knob** = its value in the algorithm's voice; **Clear + MIDI 1 / 2** = everything to the defaults. Saved with the own-synth patches (A14). No CC / NRPN. **From RC6:** replaced by the 8-operator FM (C, next).
""")

sec("fm8", "8-operator FM (from RC6)",
    ["**From RC6.** It replaces the 4-operator FM on **pad 24** of the engine row: **up to 8 operators**, each with a **DX7-style envelope** (4 rates, 4 levels), and **56 algorithms** (the 4-operator FM's 16, the DX7's 32 and 8 with eight operators). 4-operator FM patches load converted, with the same sound.",
     "FM page = **pad 7** (with the engine row closed): **pads 9-16** = operator 1-8 (the ones the algorithm uses lit: carriers green, modulators light blue), **pad 3** = the pitch envelope (violet). **K1** ratio (0.5 … 31 or fixed in Hz), **K2** fine, **K3** level, **K4** velocity, **K5-K8** rates R1-R4; with Shift **K1** algorithm, **K2** feedback, **K3** rate scaling, **K4** level scaling, **K5-K8** levels L1-L4."],
    """
- **Only the algorithm's operators** take DSP time: with 4, about 10 voices; with 6 (the DX7's), about 6-7; with 8, about 5. Polyphony, unison and glide as before.
- **Pitch envelope** (pad 3): R1-R4 / L1-L4 (L = 50 no shift), transpose, noise and the operator that carries it.
- **Saved** with the own-synth patches (in an extra slot of the same bank on the card, after its 8 patches: the bank grows up to 8 KB) and with the project (in the settings of Synth 1 / 2's patterns). Swapping or copying patches between packs takes the FM along.
- **Components:** «Send patches» and «Send pack» no longer erase own-synth patches or the FM: the device puts them back in each bank (not on the internal pack). Reading the pack and sending one patch leave them alone.
- **From RC6: the algorithm map.** A tap on **pad 7** on the FM page pins it (held ½ s: while held): on pads 9-32 each row is a chain read left (modulator) to right (carrier), a gap = no interaction; the colour tells the ratio's harmonic relation (green integer, teal x.5, orange inharmonic, red fixed; violet the feedback), the brightness the level. A tap picks the operator (all its copies pulse), **Shift + operator** silences it while the map shows, **holding one and tapping another** links or unlinks the two: an **own algorithm** saved with the patch and the project.
- **Shift + pad 7 held** (before, pad 7 held; since Alpha 7.09, **pad 8 held**, and Shift + pad 7 does nothing) = the 56 algorithms on pads 9-32, in three pages with Octave ▼ / ▲; **pad 8 held** = 24 instruments (**From RC6:** no instruments; pad 8 opens the FM page; the sounds are the app's Demo patches) (keys orange, basses blue, leads and brass red, pads and strings green, plucks yellow, percussion white, bells and fx violet); **From RC6:** Octave ▼ / ▲ with pad 8 held = a second page of 24 (pianos, strings, winds in teal, long sounds) and longer releases on the first. On the FM page pads 17-24 are the engine row and pad 28 (two oscillators) does nothing.
- **From RC6:** loading an instrument from the pad 8 list sets page 4 (sequenceable knobs) and Shift + pad 4 (non-sequenceable) to its family's destinations (keys, basses, leads, pads, plucks, percussion, bells, winds): for the keys, Filter, Resonance, Env > filter, FX, LFO > pitch, LFO speed, Tune and VCA gain. The values do not change; Clear held + Shift + knob still brings back the factory one.
- No CC / NRPN. **DX7 voices:** the app (`hr_app.html`, Hacks view, **Custom patches** → **Import DX7…**) turns a 32-voice or single-voice `.syx` into custom patches with this FM.
""")


sec("wavetable", "Wavetable (from RC6)",
    ["**From RC6.** **Pad 21** of the engine row (sand) = the oscillator reading a **wavetable**: both oscillators, the FM / ring / sync between them, the filter, the VCA, polyphony and the voice modes stay as they are.",
     "**One table per patch, up to 9 frames**, for both oscillators; each its own **position**: **K3** of the OSC 1 / OSC 2 page (WAVE; in Beta 5.24-5.26, K7), K7 = LFO → position, Shift + K3 = envelope → position. **SHAPE** (K2) and envelope / LFO → shape (K4 / K6) = **warp**, a bend of the phase."],
    """
- **Nova tables:** with the wavetable playing, **pad 7 held** = the stock synth's 16 wavetables (waves 14-29: sine table, analogue pulse, analogue sync, digital vocal…) on pads 9-24, in sand (the loaded one bright); a tap fills the table with its 9 frames; **Shift** + a table changes only the frame the position (K3) points at (with the same frame of that table). With the engine row open too. The first time the table comes filled with the 7th (digital saw-square).
- **Samples:** **pad 8 held** = the pack's samples on pads 9-32 (Octave ▼ / ▲ = page); a tap puts **one cycle** of that sample **in the frame the position points at** (OSC 1's K3): the device finds its period, cuts it and makes its band-limited versions (it takes a moment).
- **Audition:** every tap on either list sounds the tonic until the pad is let go. With the wavetable, pad 27 shows sand.
- **Clear + pad 7:** the frame the position points at goes back to its table's (the Nova table it had or the starting one).
- **Warp without aliasing:** with SHAPE away from the centre, the band-limited version is chosen for the fastest part of the bent wave (at the ends it sounds a little duller).
- **Wavetable patches in sand** in the own-synth patch list.
- **No aliasing up high:** every frame has 18 band-limited versions (as the stock's); each note uses the one its pitch needs.
- **Saved** with the own-synth patches (the record's padding) and with the project. On a table change the new frames are copied one by one (a moment of mix meanwhile).
""")

sec("master-fx-beta", "Master FX since RC2: mechanical gesture, Glitch, Digitise and saving per session",
    ["**Since RC2.** Pad 6 of Master FX is the **Glitch** and pad 31 a **mechanical gesture** (tape stop, scratch…); Digitise gains **K3 = momentary send to the delay** and **K4 = envelope**; the Master FX knobs and slots **are saved with every project**."],
    """
- **Pad 6 = Glitch** (it replaces the Vinyl): held, latched, assignable to the slots and to the FX sequencer like the other effects; its K1-K4 are the Glitch’s.
- **Pad 31 = mechanical gesture:** on press the audio slows down to a stop; on release it starts again. **K1** = moves per gesture (1-8), **K2** = type, blended continuously and shown in colours (tape stop → baby scratch → tear → back spin → rattle), **K3** = stop time, **K4** = start time.
- **Digitise:** K1 sample rate, K2 bits, **K3 = send to the delay while pad 4 is held** (every track; on release their sends return), **K4 = envelope of the amount** (right: from full to clean; left: it grows).
- **Per session:** the 20 knobs of the top row, the assignment of the bottom-row slots and the attack / release of the master compressor are saved when the project is saved and return when it is loaded. A project without them (an old or a new one) leaves the device as it is. Latched effects are not saved.
""", [])

sec("efectos-master-fx", "Master FX effects",
    ["Gater, Auto-Filter LP / HP, Digitise, Phaser and Glitch on the master output, with 4 parameters each."],
    """
| Pad | Effect | K1-K4 |
|---|---|---|
| 1 | Gater | division, depth, width, smoothing |
| 2 / 3 | Auto-Filter low / high pass | speed, depth, resonance, centre frequency |
| 4 | Digitise | sample-rate reduction, bit reduction, send to the delay (K3), amount envelope (K4; since RC4.02: fixed, in RC4 it never started) |
| 5 | Phaser | speed, depth, feedback, mix |
| 6 | Glitch (in RC0.9, the Vinyl) | speed, repeat, delay, chaos / overload |

- Hold = active; Shift = latched. The brightness of the knob LEDs shows the value.
""")

sec("vca-vcf", "VCA-VCF of the MIDI tracks",
    ["DJ / LP / HP 12 and 24 dB / band pass / notch filters, effects (saturation, folding, wavefold, ring, comb, chorus), VCA with ADSR and LFO."],
    """
- Per-voice chain: VCA → effect → filter, or filter → VCA → effect (pad 29).
- State-variable filter with key tracking; 24 dB LP / HP = two stages.
- VCA with ADSR, velocity, gain up to +18 dB with soft saturation.
- LFO with seven shapes (triangle by default; page 5, Shift + K8) to level, filter, pitch, shape and morph.
- The default values let the input through clean.
""")

sec("osciladores", "Oscillators and paraphony",
    ["Continuous morph sine → triangle → saw → square, wavefold / slope / width, second oscillator with FM, ring, soft sync and bitwise modes; two paraphonic notes."],
    """
- **OSC 1:** WAVE is a continuous morph (0 sine, 42 triangle, 84 saw, 126 square); SHAPE (centre = the pure wave): on the sine and the triangle, right of centre it folds them (wavefold, up to x8; left of centre nothing); on the saw it bends the ramp (left: rises fast and flattens; right: starts flat and rises at the end; **since RC4:** from a plain saw fully left to a **supersaw** of 7 saws fully right, and on the triangle, left of centre, **exponential ramps**); **since RC4: less aliasing** (the saw, the supersaw's saws and the square / pulse with PolyBLEP: on high notes, about 40 dB fewer tones foreign to the note; **fix in RC4.08 and Beta 5.28:** the pulse at a width other than 50 % had its rising edge uncorrected; the wavefold limits its gain on high notes: x6.7 at note 72, x3.9 at 84, x2.4 at 96; **From RC6:** a 4-sample BLEP, about −87 dB below 8 kHz; with one oscillator, **sub-oscillator and noise** on K5 / K6 (Shift = envelope) and LFO → sub / noise on K8 / Shift + K8); on the square it changes the pulse width (centre 50 %, towards either end a narrow pulse, 3 % to 97 %). With WAVE between two waves it acts on both. Envelope and LFO move pitch, shape and morph.
- **OSC 2 (pad 28):** its own TUNE / FINE / WAVE / SHAPE; MIX, FM (OSC 2 → OSC 1 phase), RING and BITSYNC (soft sync every N cycles, xor, or, nor, and, nand; **From RC6:** classic sync (OSC 2 starts again on every cycle of OSC 1; inside the zone, OSC 2 goes up by about 32 semitones), the bitwise with a soft low-pass, FM with a centre: right OSC 2 → OSC 1, left OSC 1 → OSC 2, the ends 50 / 50, and OSC 1's antialiasing with FM).
- **Paraphony:** one note = unison; two = one per oscillator (**since RC2**: with one oscillator the last note has priority; releasing it goes back to the previous one).
""")

sec("va-drum", "VA-drum engine",
    ["Oscillator made for percussion: one-shot VCA, dedicated decay envelopes for pitch (Sustain knob) and filter (Release knob), white noise and random values instead of the LFO."],
    """
| Knob | In VA-drum |
|---|---|
| Attack / Decay | VCA attack and decay (one-shot) |
| Sustain | decay of the pitch envelope |
| Release | decay of the filter envelope |
| LFO speed | white noise level |
| LFO → destination | random value per block to that destination |

- Pad 31: velocity also sets the level of the pitch and filter envelopes.
- *Kick:* sine, Decay ~70, Sustain ~30, Env → pitch to the right. *Snare:* more noise, short Decay, band pass.
""")

sec("granular", "Granular synth",
    ["Up to **16 grains per track** from any sample of the pack or the capture, with interpolation and window.",
     "K1 pitch, K2 position, K3 scan / freeze, K4 size, K5 density, K6 zone, K7 LFO → position, K8 envelope → position; Shift: fine, sprays, reverse, window, slicer (or stretch, since RC2), LFO → size, source."],
    """
**Magenta** state of pad 27; **pad 2** of the page row = granular page.

| Knob | Alone | With Shift |
|---|---|---|
| K1 | Pitch, ±24 semitones | Fine, ±1 semitone |
| K2 | Position in the sample | Position spray |
| K3 | Scan: centre = frozen, right moves forward, left backwards | Since RC4: bipolar, left = probability of a reversed grain, right = pitch spray (±24 st). Before RC4: probability of a reversed grain |
| K4 | Grain size, 5-500 ms | Since RC4: stereo spread (each grain to one side; the track's pan sets the proportion). Before RC4: pitch spray (±12 st) |
| K5 | Density, 1-16 overlapping grains | Window: rectangular → triangular → percussive |
| K6 | Length of the scan zone | Note mode: pitch / slicer / stretch (stretch since RC2) |
| K7 | LFO → position | LFO → size |
| K8 | Envelope → position | **Source**: pack sample 1-64, to the left the capture. **since RC2:** a long travel over five zones: the capture (red) and the sample Drum 1 (orange), 2 (yellow), 3 (violet) and 4 (teal) has now; it stays fixed even if the drum changes its sample; dim white = no drum has that sample any more |

- **Pitch mode:** the note changes the pitch of the grains; with two notes they are shared between both.
- **Slicer mode:** the note picks one of 16 slices of the sample.
- **Stretch mode (since RC2):** the stretch from K2 to the end of the sample lasts **K3** steps (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48 or 64; K3’s LED shows it) at any tempo, without changing the pitch, and starts again in step with the start of the transport; the notes change the pitch as in pitch mode. With the transport stopped it stands still. K7 / K8 do little in this mode.
- It goes through the VCA-VCF of page 1. It shares its saved values with the oscillator page.
""", ["Granular page (pad 2, magenta engine)."])

sec("glitch-dsp", "Glitch engine",
    ["A tape head over a stereo circular buffer of the master (2.7 s): variable speed, repeats with fades, chaos."],
    """
- The master is recorded all the time into a 2.7 s stereo ring.
- On press, the head starts at “now − delay” with a short fade-in.
- Negative speed = backwards; near 0 = tape stop.
- Repeat: at the end of each segment it goes back to its start; at maximum, continuous delay without fades.
- Chaos: random jumps back, silences and reversals.
- Overload (K4 in the upper half, from RC0.2): imitates what was heard when the DSP sample memory was really overloaded (SC35DB): in every 32-sample block, with a probability that grows with K4, the block “comes late” (the head goes 32 samples back and catches up at the next late block); from K4 ≈ 96 the head also brakes down to 0.43 ×. It is a simulation: the DSP is not loaded, so the sequencer, the MIDI clock and the rest of the audio are not affected.
""")

sec("drums-dsp", "Drum DSP",
    ["Ring mod, pitch and filter envelopes, LFO, DJ / band pass / notch / comb (gone from RC6 on) / tilt filters, bitcrush, start point, distortions and sidechain between drums."],
    """
- State-variable filter per drum (DJ, band pass, notch), comb with feedback (gone from RC6 on) and the stock EQ tilt.
- Ring mod with its own oscillator, tremolo / vibrato LFO, soft / hard / folded distortion, bitcrush.
- **Sidechain between drums:** Shift + FX and Octave ▼: ducking pages per drum (rows 3-4) and which drum triggers it (row 1, pads 5-8). **since RC2:** row 1 pads 1-4 = Synth 1, Synth 2, MIDI 1, MIDI 2 as the trigger (every note of their pattern).
""")

sec("entradas", "Audio inputs and returns",
    ["Line input (normal or inverted) as a synth source; reverb / delay returns through strips 3 / 4 with feedback."],
    """
- The synths can use input 1 / 2 (or inverted) instead of the noise (A6).
- With the Setup returns on strips 3 / 4, the sends of those strips send the return again, already processed by the VCF / FX of the track, to the reverb and the delay.
""")

# ===== E. Miscellaneous
sec("guardado", "What is saved and where",
    ["Pattern, project, pack and device settings: what goes where, how to make sure it is saved and what is lost at power-off, in the «Data» chapter of the guide by views."],
    """
| What | Where |
|---|---|
| New drum knobs, Master FX slots, synth source, reverb / delay | The project |
| MIDI track engine (pad 27, granular, sequencer), values of pages 1-2, step-drummer enabled | Device settings |
| Notes and pitch row of the step-drummer, FX sequencer values | The pattern |
| Captures used as drums | The pack, on save (A8) |
| OSC 2, MIX, FM, RING, Shift parameters of the granular, latched effects, song pointer | Not saved |
""")

sec("pack-interno", "The internal memory pack: read only",
    ["Nothing of the mod writes or deletes in the pack of the Circuit’s internal memory (the first one of the Packs view). You can read it and copy from it to a pack of the card, not the other way round."],
    """
- **Refused** (the Save LED lights red for 1.5 s): saving the captured sample with the project, exchanging or copying samples and patches into the internal pack, saving synth or own-synth patches in it, copying projects into it and deleting it from the Packs view.
- **Works:** playing and loading what the internal pack holds, and copying from it to a pack of the card (Duplicate + A in the internal pack, load the other pack, Duplicate + B).
- **Unchanged:** the device’s own saves (Save of a project). What the mod keeps inside the project (chains, Master FX per session…) goes inside that normal save, in the internal memory too. Still, with the builds that do not end in “S” it is better not to use the internal memory for projects: the installer asks for that.
- The “S” builds write nothing of their own to any memory.
""", [])

sec("instalar", "Installing and going back",
    ["`rc_uploader.html` patches Novation's official firmware in the browser and sends it over Web MIDI; it only accepts the official firmware 1.2.1. Recovery: Scales + Preset + Note at power-on."],
    """
0. **Without building:** `tools/rc_uploader.html` patches the official firmware ([Novation download](https://components.novationmusic.com/api/v2/firmwares/168/file)) in the browser and sends it. Pick RC4, RC4S (or the earlier RC2.11 / RC2.11S, RC2.10 / RC2.10S, RC2.09 / RC2.09S, RC2.08 / RC2.08S, RC2.06 / RC2.06S, RC2.05 / RC2.05S, RC2.04 / RC2.04S, RC2.02 / RC2.02S, RC2.01 / RC2.01S, RC2 / RC2S, RC0.9 / RC0.9S) or “Official”.
1. Open `tools/ct_uploader.html` in Chrome and connect the Circuit Tracks over USB.
2. Pick the `.syx` from `firmware/<version>/`: the uploader checks its SHA-256.
3. Send. Novation’s bootloader is not modified.
- **Going back:** send another version or the official firmware. If the device does not start: hold **Scales + Preset + Note** at power-on (bootloader recovery mode).
- **Card and device app** ([in the browser](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) or [`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip), the **Hacks · Circuit Tracks** view): packs, synths, samples, custom patches, patterns and CC presets, on the microSD card or over USB; a preview of the eight tracks, export to the computer, and a snapshot and restore of the device. Use: guide, appendix.
- **Hacks + Remix app** ([in the browser](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html) or [`hr_app.zip`](https://ghillermo.github.io/CIRCUIT-HACKS-RC/hr_app.zip)): samples, patterns (Tracks to Rhythm, each step's lowest note) and 8-operator FM patches between Circuit Tracks and Circuit Rhythm cards, folders and snapshots.
- The RC branch does not publish `.syx` files: they are generated with `tools/patch_official.py` from the official firmware.
- **RC4** (release candidate 4, marker `RC4`) = SC48.6 = RC2.11 + everything this manual marks **since RC4**: what betas 3.1-3.43 had (master filter resonance on Shift + Octave and the filter off on Shift + pad 25, stereo granular, LFOs synced to tempo, page 4 destinations and the Record snapshot, engines on pad 27, supersaw, 4-operator FM, the own synth saved with the project, General MIDI drum mode, Jankó, the chord screen, USB merge, polyphony and voice modes with their limiter, stereo sample mode, PolyBLEP, stereo drum pairs, velocity curve, metronome on the cue, 128 own patches, non-sequenceable knobs, arpeggio modifiers, latch…) and their fixes (Synth 1 / 2 no longer go silent under a poly chord of the own synth). Much of it has not been tried on the device: use it with a copy of the SD card.
- **RC2.11** (files and marker `R211`) = RC2.10 + a fix: the MIDI tracks' **CC editor** no longer leaves dead knobs when a change is discarded; saving goes back to the Preset view.
- **RC2.10** (files and marker `R210`) = RC2.09 + a fix: the **arpeggiator with the transport stopped** (the held notes) always ran at about 120 BPM; it now follows the project's tempo.
- **RC2.09** (files and marker `R209`) = RC2.08 + a fix: the drums' **sample start** (Shift + K3 to the left) now covers the whole sample; before, it reached the end at a quarter of the knob's travel and beyond that the hit was silent. Projects that already used the start have it 4 times closer to the beginning.
- **RC2.08** (files and marker `R208`) = RC2.06 + two fixes (RC2.07 was not published on its own): with the Micro Step view's **fixed length**, the selector no longer leaves its lights when a length is picked, and the length goes to every note entered by hand (chords too, and whichever of the step or the note is let go first); an **external keyboard** on the channel of MIDI 1 / 2 plays its own synth (before, it was only recorded).
- **RC2.06** (files and marker `R206`) = RC2.05 + a fix: two pads of the same note held together (pads 17 and 32, the same C) left the note sounding until touched again; now the second one strikes it again and it stops when let go.
- **RC2.05** (files and marker `R205`) = RC2.04 + a fix: changing the custom scale with the transport running could hang the device (a note not on the keyboard wrote its pad's light out of place); now those notes light no pad.
- **RC2.04** (files and marker `R204`) = RC2.02 + three fixes: the count-in follows the project's tempo (RC2.03, not published on its own); recorded notes of 16 steps or more are no longer cut to 16 steps (they stay tied until released, the arpeggiator's too); in the sample mode's sample picker, holding a sample and tapping steps = those steps' flip.
- **RC2.02** (files and marker `R202`) = RC2.01 + everything marked **since RC2.02**: the mod matrix of the own synth, the split keyboard with any pair of note tracks and the LFO with a triangle by default and slewed sample & hold (what Beta 3.0 had).
- **RC2.01** (files and marker `R201`) = RC2 + the captured sample before the master filter (the filter acts on it as it plays; the capture records the mix without the filter).
- **RC2** (release candidate 2, marker `RC2`) = SC44 = RC0.9 + everything this manual marks **since RC2**: what betas 1.0-1.30 had (mechanical gesture and Glitch on pad 6, Digitise K3 / K4, Master FX per session, side-chain and compressor knobs, step frequency, dynamics and random-mutate, pattern chains and scenes, Nudge and play orders, own-synth patches, arpeggiators, rollers, custom scale, count-in, cue mode, side-chain from the note tracks, quantize, LFO shapes, sample mode…) and their fixes. Much of it is untested on the device: use it with a backup of the SD card.
- **RC0.9** (tenth release candidate) = RC0.8 + the internal memory pack, read only for the mod; RC0.8 = RC0.7 + one fix (the pitch knobs of the step-drummer keep their value: since RC0 every turn wrote only its own delta); RC0.7 = RC0.6 + two fixes (the step-drummer, the FX sequencer and the stretch follow the pattern of their own track, not another one’s; the selector knob of the FX sequencer is slower); RC0.6 = RC0.5 + two fixes (the LFO of the Auto-Filter and of the Phaser starts when the effect comes on; the dim white of Clear no longer pulses); RC0.5 = RC0.4 + the captured sample in front of the Master FX effects; RC0.4 = RC0.3 + the fixes of SC38.2-SC38.6; RC0.3 = SC38, RC0.2 = SC37.5, RC0.1 = SC37.4, RC0 = SC36.2.
- **Safer build:** RC4S (files and marker `RC4S`; before, RC2.11S, RC2.10S, RC2.09S, RC2.08S, RC2.06S, RC2.05S, RC2.04S, RC2.02S, RC2.01S, RC2S) = RC4, but everything the mod would ask to write or delete on the card or in the internal memory is refused (the Save LED turns red): saving the capture with the project (A8), exchanges and copies of samples and patches between packs, the own-synth patches, saving the synth patch, copying projects and deleting packs do nothing; the original's saves (projects, patches, settings) work. The earlier ones: RC0.9S = RC0.9 without those features. **Back up the SD card before installing** any version.
- New features and fixes of every version: [`docs/CHANGELOG.md`](https://github.com/Ghillermo/CIRCUIT-HACKS-RC/blob/main/docs/CHANGELOG.md#changelog).
""")

sec("herramientas", "Development and diagnostic tools",
    ["Reproducible builders, ARM / DSP emulators with tests through the real routes, `verify_builds.py`, remote diagnostics over USB (`ctremote.py`)."],
    """
- `tools/build_scNN.py`: every version is built from the official firmware; `verify_builds.py` checks they all give the same SHA-256.
- `tools/emu_*.py`: emulation tests (Unicorn for the ARM, dsp56300 for the DSP).
- `tools/ctremote.py` + `rdiag`: the PC reads memory, card items and the device’s capture over SysEx. Only in the diagnostic builds and in SC35 / SC36: **SC36.1, SC36.2, the RCs (RC0 … RC2 and their safer builds) and the betas do not include it**, to leave the USB protocol alone.
- `docs/NOTAS.md`: technical map of everything found (in Spanish).
""")

sec("tablas-midi", "MIDI tables",
    ["MIDI engine: CC 74/71/79/73/75/70/72/91/59/26/27/20/21/37/39/30/31/52/54 + NRPN 0:76 and 4:x; drums NRPN 5-8:1-14; Master FX NRPN 9:0-19 (channel 16)."],
    """
### MIDI track engine — track channel

| Value | Message | Value | Message |
|---|---|---|---|
| Filter | CC 74 | TUNE | CC 26 |
| Resonance | CC 71 | FINE | CC 27 |
| Env → filter | CC 79 | WAVE | CC 20 |
| Attack | CC 73 | SHAPE | CC 21 |
| Decay | CC 75 | TUNE 2 | CC 37 |
| Sustain | CC 70 | FINE 2 | CC 39 |
| Release | CC 72 | WAVE 2 | CC 30 |
| Effect | CC 91 | SHAPE 2 | CC 31 |
| Gain | CC 59 | MIX | CC 52 |
| LFO speed | NRPN 0:76 | RING | CC 54 |

The rest, NRPN MSB 4 with LSB = code (4, 12, 13, 15, 16, 21-26, 32, 33).

### Drums — NRPN MSB 5 / 6 / 7 / 8 = Drum 1-4
LSB 1 pitch env., 2 ring (frequency), 3 LFO, 4 LFO speed, 5 env → cutoff, 6 resonance, 7 envelope shape, 8 ring (amount), 9 filter mode, 10 start (0-120; before 0-15), 11 bitcrush, 12 distortion type, 13 cut (0-120), 14 attack.

### Master FX — channel 16, NRPN MSB 9
LSB = 4 × set + knob: Gater 0-3, Auto-Filter 4-7, Digitise 8-11, Phaser 12-15, Glitch 16-19 (in RC0.9, Vinyl).
""")
