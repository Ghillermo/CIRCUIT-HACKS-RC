"""Circuit Tracks 4486 - B760D3 (DIAGNOSTIC) = Beta 7.60 + rdiag (mem / DSPX reads, element read / write / delete) in the dspz gap, without the FM
algorithm map (room); B760D (the first, with deadstr) did not boot.  What for (2026-12-01): samples 64-127 written to a test pack over USB (the content API takes them with s128), then the
folder, the DSP table and the drums' Preset view read back."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import linein3  # noqa: E402
import rdiag  # noqa: E402
import build_s759d as S  # noqa: E402

NAME = "B760D3"

if __name__ == "__main__":
    import build_sc56_3
    build_sc56_3.DROP_FMMAP = True
    _real = linein3.main

    def _named(name, build, s15, argv, extra=None):
        def ext(img, report):
            if extra: extra(img, report)
            import dspz
            rdiag.DSPX, rdiag.DSPX24, rdiag.DELETE, rdiag.WATCH = True, False, True, False
            dspz.add(img, report, "rdiag", S._RD)
        return _real(name, build, s15, argv, extra=ext)
    linein3.main = _named
    src = Path(__file__).resolve().parent / "build_b7_60.py"
    t = src.read_text(encoding="utf-8").replace('MARKER = "B7.60"', 'MARKER = "%s"' % NAME)
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
