"""Circuit Tracks 4486 - R601M (DIAGNOSTIC) = RC6.01 + rdiag (mem / DSPX reads + RAMCK sentinels) in the dspz gap, without the FM algorithm map (room), as S759D.
What for (2026-12-01): 128 samples per pack (Beta 7.60): the free RAM in real use (rfill / rchk sentinels), a pack with more than 64 samples
(the PCM folder object 0x2000F2A8, its name table and bitmap), the DSP sample table X:$1D8D.. and what follows."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import linein3  # noqa: E402
import rdiag  # noqa: E402
import build_s759d as S  # noqa: E402

NAME = "R601M"

if __name__ == "__main__":
    import build_sc56_3
    build_sc56_3.DROP_FMMAP = True
    _real = linein3.main

    def _named(name, build, s15, argv, extra=None):
        def ext(img, report):
            if extra: extra(img, report)
            import dspz
            rdiag.DSPX, rdiag.DSPX24, rdiag.DELETE, rdiag.WATCH, rdiag.RAMCK = True, False, False, False, True
            dspz.add(img, report, "rdiag", S._RD)
        return _real(name, build, s15, argv, extra=ext)
    linein3.main = _named
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8").replace('MARKER = "R601"', 'MARKER = "%s"' % NAME)
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
