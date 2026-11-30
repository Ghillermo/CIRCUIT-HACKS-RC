"""Circuit Tracks 4486 - Alpha 7.54 (marker "A7.54") = Alpha 7.53 + the stock's dead runs as room (tools/deadruns.py: the 2 648 B S753D trapped,
proved unused on 2026-11-27 / 11-29) + tools/latchaud.py (issue #26: a latched note survives the Preset view's patch audition) +
usbmerge.use_din() (issue #23: the USB In to the MIDI Out / Thru jack, Advanced Setup pad 24; one routine with the USB merge, +32 B):
usbmerge moves from the hole to a dead run, latchaud goes to another."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import dspz
    import hole
    import deadruns
    import latchaud
    import usbmerge
    usbmerge.use_din()
    _hadd = hole.add
    def hadd(img, report, name, mod, *a, **k):
        if name == "usbmerge":
            return deadruns.add(img, report, name, mod)
        return _hadd(img, report, name, mod, *a, **k)
    hole.add = hadd
    _add = dspz.add
    def add(img, report, name, mod, *a, **k):
        if name == "undo":                                            # (build_a7_53 adds undo first among its last modules)
            deadruns.add(img, report, "latchaud", latchaud)
        return _add(img, report, name, mod, *a, **k)
    dspz.add = add
    import build_a7_53 as A53
    src = Path(A53.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.53"') == 2, "A7.53 marker strings"
    src = src.replace('"A7.53"', '"A7.54"')
    sys.argv = [A53.__file__] + sys.argv[1:]
    exec(compile(src, A53.__file__, "exec"), {"__name__": "__main__", "__file__": A53.__file__})
