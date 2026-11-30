"""Circuit Tracks 4486 - S6WD (DIAGNOSTIC) = RC6 + rdiag (mem / DSPX reads and the DWT watch, commands 10-12) in the dspz gap, in front of the
black box on the SysEx entry (as S759D), without the FM algorithm map (room).  What for (2026-11-30): MIDI 2's own synth stuck on one high pitch:
its stored TUNE (code 17, the signed byte at 0x200397B4) held 127, out of a bipolar knob's -64..63 range (read on S759D).  `ctremote.py watch`
puts the DWT comparator on that byte (writes, the word's 4 bytes); rdiag.BADBYTE: c_dmon logs (PC, LR) only when the byte then holds a value
outside -64..63; the log lives in the black box's second stack copy (written only when it freezes).  `ctremote.py wlog` reads it."""
import runpy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import linein3  # noqa: E402
import rdiag  # noqa: E402
import blackbox as BX  # noqa: E402
import build_s759d as S  # noqa: E402

NAME = "S6WD"
rdiag.DSPX, rdiag.DSPX24, rdiag.DELETE = False, False, False
rdiag.WATCH, rdiag.BADBYTE = True, True
rdiag.LOG_ABS = BX.BB + BX.O.STK2
assert 4 + 8 * rdiag.LOG_N <= BX.N_STK2

if __name__ == "__main__":
    import build_sc56_3
    build_sc56_3.DROP_FMMAP = True
    _real = linein3.main

    def _named(name, build, s15, argv, extra=None):
        def ext(img, report):
            if extra: extra(img, report)
            import dspz
            rdiag.DSPX, rdiag.DSPX24, rdiag.DELETE, rdiag.WATCH, rdiag.BADBYTE = False, False, False, True, True   # (a builder of the chain sets DSPX at import)
            dspz.add(img, report, "rdiag", S._RD)
        return _real(name, build, s15, argv, extra=ext)
    linein3.main = _named
    src = Path(__file__).resolve().parent / "build_rc6.py"
    t = src.read_text(encoding="utf-8").replace('MARKER = "RC6"', 'MARKER = "%s"' % NAME)
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
