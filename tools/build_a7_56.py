"""Circuit Tracks 4486 - Alpha 7.56 (marker "A7.56") = Alpha 7.55 + tools/qz32.py (the user, 2026-11-29: «Change the shift+play behavior: one
tap: quantize to 32nd (closest microstep 1 or 4). While shift is maintained, a second press quantizes to the 16th»): Shift + Play = the nearest
32nd, Play again with Shift still held = the 16th of the original pattern; undo.use_q2 (the second press takes no snapshot).  qz32 in a dead
run (after the build: linein3.POST)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import linein3
    import deadruns
    import undo
    import qz32
    undo.use_q2()
    linein3.POST.append(qz32.add)
    import build_a7_55 as A55
    src = Path(A55.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.55"') == 2 and src.count('"A7.54"') == 2, "A7.55 marker strings"
    src = src.replace('"A7.55"', '"A7.56"')
    sys.argv = [A55.__file__] + sys.argv[1:]
    exec(compile(src, A55.__file__, "exec"), {"__name__": "__main__", "__file__": A55.__file__})
