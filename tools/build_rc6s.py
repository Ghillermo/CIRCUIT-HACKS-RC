"""Circuit Tracks 4486 - RC6S (marker "RC6S") = RC6 + rodisk.use_allpacks(): the safer twin (as RC2S … RC4.23S): every write and delete the mod
starts is refused on every pack (the red Save LED), the stock's own saves pass.  What the mod writes itself fails: the captured sample saved with
the project, exchanges and copies between packs, own-synth patches, the synth patch save, copies of projects, deleting a pack, and the data kept
after the project file (MIDI 1 / 2's extra lanes, the Macros 2 lanes, the pattern-group chains of the scenes)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import rodisk
    rodisk.use_allpacks()
    import build_rc6 as R
    src = Path(R.__file__).read_text(encoding="utf-8")
    assert src.count('MARKER = "RC6"\n') == 1, "RC6 marker line"
    src = src.replace('MARKER = "RC6"\n', 'MARKER = "RC6S"\n')
    sys.argv = [R.__file__] + sys.argv[1:]
    exec(compile(src, R.__file__, "exec"), {"__name__": "__main__", "__file__": R.__file__})
