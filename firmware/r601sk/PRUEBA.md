# R601SK — device test (personal build, not a release)

R601SK = RC6.01S (`build_r601s.py`: `rodisk.use_allpacks()`, no writes of its own to the card) + `knobhold.use_gmhold()` (`tools/build_r601sk.py`):
with **Knob hold** on (Setup view, Preset), a global macro knob that keeps turning keeps its page 1 or page 2 job until it rests 1 s, whatever
view or page you switch to. Each knob on its own. Clear pressed during such a held turn erases nothing; a deliberate Clear + knob (Clear first)
erases as before. Loading a project releases every held knob. Knob hold off = RC6.01S.

Emulation: `emu_khgm.py BUILD.bin manifest.json R601S.bin R601S_manifest.json` (68 checks), `emu_knobhold.py`, `emu_gmview.py`. Image `0x6FFAC`.

1. Setup, Preset lit (knob hold on). Macro view (Mixer held + Patterns), link K1 to a track, turn K1 and while still turning press Synth 1:
   K1 keeps moving the macro, Synth 1's view does not change. Stop 1 s, turn again: Synth 1's knob.
2. Same with Octave ▲ (page 1 → page 2) and ▼ (page 2 → page 1), and from page 2 to another view: a page 2 knob keeps its page 2 job.
3. During a held turn, another knob turned at once: it controls the new screen.
4. The held knob's LED stays as it was until it rests; the other knob LEDs show the new screen.
5. Link K3 to a track with automation; turn K3, then press Clear and keep turning: no automation erased. Release Clear, rest 1 s,
   press Clear first then turn K3 left: erases as before.
6. During a held macro turn, load a project: the next turn controls the screen and moves no macro.
7. Knob hold off: the macro view as on RC6.01S.
8. Feel: the 1 s rest is long enough to switch on purpose; nothing stutters while turning (the hold runs on every knob event).

Known: a Clear during a held macro turn with a track view on screen lets undo take a snapshot of that track's pattern (the previous undo is
replaced; no pattern data changes), as with an ordinary held knob.
