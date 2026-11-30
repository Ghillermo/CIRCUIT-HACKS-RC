"""Circuit Tracks 4486 - S752D2 (DIAGNOSTIC; follow-up of S752D, 2026-11-26) = S752D + rdiag.DSPCOPY (command 21: the sampler's block copy
Y:src -> Y:dst under the DSP service semaphore) + rdiag.RAMCK (16 rfill / 17 rchk: sentinels in ARM RAM).

What for: S752D's map (A on power-on, B after use, C after a power cycle) left $030900-$0356FF and $035800-$036FFF of the DSP's shared memory
at zero (≈ 26 Kwords) and 0x2000B500-0x2000C2FF of the ARM RAM at zero: zero does not tell "cleared at boot and unused" from "used now and
then".  tools/sharedmap.py fill copies pack sample data (Y:$580000..) over those DSP ranges and reads them back; sharedmap.py check, after a
long use, says which blocks still hold the copy (nobody writes them).  See firmware/s752d2/PRUEBA.md."""
import runpy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rdiag  # noqa: E402

rdiag.DSPCOPY = True
rdiag.RAMCK = True

if __name__ == "__main__":
    import build_s752d
    src = Path(build_s752d.__file__).read_text(encoding="utf-8").replace('NAME = "S752D"', 'NAME = "S752D2"')
    code = compile(src, build_s752d.__file__, "exec")
    sys.argv = [build_s752d.__file__] + sys.argv[1:]
    exec(code, {"__name__": "__main__", "__file__": build_s752d.__file__})
