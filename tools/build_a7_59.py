"""Circuit Tracks 4486 - Alpha 7.59 (marker "A7.59") = Alpha 7.58 + tools/smpcol.py (the user, 2026-11-30: drum sample colours from a tag in
the sample's name, `NN_Name~K.wav`; shown in the Drum Preset view and on the sample-flip steps; read from the stock's name table in RAM, no
card read).  smpcol in dead runs after clrload (linein3.POST)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import clrload
    clrload.use_patfix()
    import build_a7_57 as A57
    src = Path(A57.__file__).read_text(encoding="utf-8")
    old_m = 'src.replace(\'"A7.56"\', \'"A7.57"\')'
    old_p = 'linein3.POST.append(clrload.add)")'
    assert src.count(old_m) == 1 and src.count(old_p) == 1, "A7.57 builder strings"
    src = src.replace(old_m, 'src.replace(\'"A7.56"\', \'"A7.59"\')')
    src = src.replace(old_p, 'linein3.POST.append(clrload.add); import smpcol; linein3.POST.append(smpcol.add)")')
    sys.argv = [A57.__file__] + sys.argv[1:]
    exec(compile(src, A57.__file__, "exec"), {"__name__": "__main__", "__file__": A57.__file__})
