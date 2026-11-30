"""Circuit Tracks 4486 - R601D (DIAGNOSTIC) = RC6.01 + rdiag (mem / DSPX reads) in the dspz gap, without the FM algorithm map (room), as S759D.
What for (2026-11-30): MIDI 2 still on one high pitch after RC6.01 loads the project: polydump.py / ysdump.py read the engine, the DSP and the
project's own-synth blocks."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import linein3  # noqa: E402
import rdiag  # noqa: E402
import build_s759d as S  # noqa: E402

NAME = "R601D"

if __name__ == "__main__":
    import build_sc56_3
    build_sc56_3.DROP_FMMAP = True
    _real = linein3.main

    def _named(name, build, s15, argv, extra=None):
        def ext(img, report):
            if extra: extra(img, report)
            import dspz
            rdiag.DSPX, rdiag.DSPX24, rdiag.DELETE, rdiag.WATCH = True, False, False, False
            dspz.add(img, report, "rdiag", S._RD)
        return _real(name, build, s15, argv, extra=ext)
    linein3.main = _named
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8").replace('MARKER = "R601"', 'MARKER = "%s"' % NAME)
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
