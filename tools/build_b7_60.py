"""Circuit Tracks 4486 - Beta 7.60 (marker "B7.60") = RC6.01 + s128 (128 samples per pack: the PCM folder's name table moved whole to the ITCM
0x2C00 after the power-up DSP send, its map at 128, the pack load, the DSP's sample table at X:$4700, the drum sample's parameter rows to 127, the
drums' Preset view on 4 pages of 32 and their Note view on 8 of 16) + m2lanes in 4 KB (one value a step, s128.use) + smpcol.use_s128, without
RC6's hpbox (room).  Tested on the device (B760D4-D6, 2026-12-01).  Our modules that still count 64 (packio, smpick, the granular / sample
engines, stpair…): next."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

MARKER = "B7.60"

if __name__ == "__main__":
    import s128, smpcol, hpbox
    s128.use(); smpcol.use_s128()
    hpbox.add = lambda img, report: None              # (room: the high-pitch capture is RC6's; its cause is fixed by vsan)
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8")
    old = "import vsan; linein3.POST.append(vsan.add)"
    assert t.count('MARKER = "R601"') == 1 and t.count(old) == 1
    t = t.replace('MARKER = "R601"', 'MARKER = "%s"' % MARKER).replace(old, old + "; import s128; linein3.POST.append(s128.add)")
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
