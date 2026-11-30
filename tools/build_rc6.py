"""Circuit Tracks 4486 - RC6 (marker "RC6") = Alpha 7.59 as the release candidate 6 (the user, 2026-11-30: «publish as RC6 … the sample count
expansion will come as Beta 7.60»): every Alpha 7.x feature and fix up to 7.59, and poly.use_relnew (a fix: with a note latched, the
sequence's same note no longer lets go of the latched voice), and hpbox (Save held 2 s = the own synth's voices into the black box)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

MARKER = "RC6"

if __name__ == "__main__":
    import clrload
    clrload.use_patfix()
    import poly
    poly.use_relnew()                                                       # (a fix: a note-off lets go of the newest voice of its note)
    import build_a7_57 as A57
    src = Path(A57.__file__).read_text(encoding="utf-8")
    old_m = """src.replace('"A7.56"', '"A7.57"')"""
    old_p = """linein3.POST.append(clrload.add)")"""
    assert src.count(old_m) == 1 and src.count(old_p) == 1, "A7.57 builder strings"
    src = src.replace(old_m, """src.replace('"A7.56"', '"%s"')""" % MARKER)
    src = src.replace(old_p, """linein3.POST.append(clrload.add); import smpcol; linein3.POST.append(smpcol.add); import hpbox; linein3.POST.append(hpbox.add)")""")
    sys.argv = [A57.__file__] + sys.argv[1:]
    exec(compile(src, A57.__file__, "exec"), {"__name__": "__main__", "__file__": A57.__file__})
