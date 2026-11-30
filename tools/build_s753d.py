"""Circuit Tracks 4486 - S753D (diagnostic, marker "S753D") = Alpha 7.53 + tools/stocktrap.py over the stock runs unreached since our patches
(fullwalk on A7.53: 23 runs, 2 720 B, mostly the factory-test handlers factcut bypasses; without the one whose bytes changed and the boot-live
ones): any execution there freezes the black box with its PC.  Room for the VA-drum's kick / metallic source (the user, 2026-11-27): hours of use
with no capture = the runs can hold our code."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

RUNS53 = [(0x8026910, 530), (0x80391C6, 310), (0x8026BD4, 264), (0x802904E, 260), (0x80267F6, 258), (0x8023E22, 210), (0x801F282, 186),
          (0x803908A, 122), (0x8026B68, 100), (0x803916A, 48), (0x80295BA, 42), (0x801F4F4, 42), (0x8024F70, 40), (0x803B758, 36),
          (0x80294CA, 36), (0x8029314, 36), (0x802916C, 36), (0x80470A8, 32), (0x804D398, 26), (0x8024872, 18), (0x8038B8C, 16)]

if __name__ == "__main__":
    import dspz
    import stocktrap
    live = {a for a, _ in stocktrap.BOOT_LIVE + stocktrap.LIVE2}
    stocktrap.RUNS = [r for r in RUNS53 if r[0] not in live]
    _add = dspz.add
    def add(img, report, name, mod, *a, **k):
        r = _add(img, report, name, mod, *a, **k)
        if name == "outline":
            stocktrap.install(img, report)
        return r
    dspz.add = add
    import build_a7_53 as A53
    src = Path(A53.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.53"') == 2, "A7.53 marker strings"
    src = src.replace('"A7.53"', '"S753D"')
    sys.argv = [A53.__file__] + sys.argv[1:]
    exec(compile(src, A53.__file__, "exec"), {"__name__": "__main__", "__file__": A53.__file__})
