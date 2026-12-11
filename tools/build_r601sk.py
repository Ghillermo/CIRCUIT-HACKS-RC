"""Circuit Tracks 4486 - R601SK (marker "R601SK") = RC6.01S + knobhold.use_gmhold(): knob hold for the global macro view (a personal build, the
user, 2026-12-11, KNOBHOLD_GM_TASK.md).  Still no own writes to the card (rodisk.use_allpacks).  With knob hold on (Setup, Preset), a macro knob
being turned keeps its macro job (page 1 or 2) until it rests 1 s, whatever the screen becomes; Clear pressed during that turn erases nothing;
a project load drops every held knob.  knobhold.rethread (the build's last step) puts knobhold in front of gmview on the knob entry and
outermost on the LED task."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import rodisk, knobhold, linein3
    rodisk.use_allpacks()
    knobhold.use_gmhold()
    _real = linein3.main
    def _main(*a, **k):
        linein3.POST.append(knobhold.rethread)               # after every other POST step (vsan, hpbox, smpcol, clrload ...)
        return _real(*a, **k)
    linein3.main = _main
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8")
    assert t.count('MARKER = "R601"') == 1
    t = t.replace('MARKER = "R601"', 'MARKER = "R601SK"')
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
