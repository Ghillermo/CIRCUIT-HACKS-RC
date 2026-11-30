"""Circuit Tracks 4486 - Alpha 7.55 (marker "A7.55") = Alpha 7.54 + vcf21_dsp.use_vdperc() (the user, 2026-11-29: «I want the VA-drum to allow
more percussive sounds: kicks, hats, snares»): the VA-drum's pitch envelope twice as far (about 4 octaves), a click at each hit from the
velocity, and the metallic source (six squares at inharmonic ratios) at WAVE's square end with one oscillator.  The DSP program grows: undo
moves to a dead run."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import vcf21_dsp
    import dspz
    import deadruns
    vcf21_dsp.use_vdperc()
    _add = dspz.add
    def add(img, report, name, mod, *a, **k):                        # the DSP program grew: undo (backup SRAM, no card) to a dead run
        if name == "undo":
            return deadruns.add(img, report, name, mod)
        return _add(img, report, name, mod, *a, **k)
    dspz.add = add
    import build_a7_54 as A54
    src = Path(A54.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.53"') == 2 and src.count('"A7.54"') == 2, "A7.54 marker strings"
    src = src.replace('"A7.54"', '"A7.55"')
    sys.argv = [A54.__file__] + sys.argv[1:]
    exec(compile(src, A54.__file__, "exec"), {"__name__": "__main__", "__file__": A54.__file__})
