"""Circuit Tracks 4486 - Alpha 7.57 (marker "A7.57") = Alpha 7.56 + tools/clrload.py (the user, 2026-11-30: «clear+Patterns: reload all
project patterns. Clear + mixer: reload mixer state. clear+FX: reload fx state. clear+project: restore saved project. clear+note: clear selected
pattern on selected track (notes, automation, settings...)»; chosen: ask first; Mixer = levels / pans / mutes; FX = sends, reverb / delay, Master
FX, sidechain; Clear + Note = everything): Clear + Patterns / Mixer / FX / Projects / Note, each asked first (the button blinks white).
clrload in three dead runs after qz32 (linein3.POST); patrev.use_crled (its LED head's slot for the blink)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import patrev
    patrev.use_crled()
    import build_a7_56 as A56
    src = Path(A56.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.56"') == 2 and src.count("linein3.POST.append(qz32.add)") == 1, "A7.56 builder strings"
    src = src.replace('"A7.56"', '"A7.57"')
    src = src.replace("linein3.POST.append(qz32.add)", "linein3.POST.append(qz32.add); import clrload; linein3.POST.append(clrload.add)")
    sys.argv = [A56.__file__] + sys.argv[1:]
    exec(compile(src, A56.__file__, "exec"), {"__name__": "__main__", "__file__": A56.__file__})
