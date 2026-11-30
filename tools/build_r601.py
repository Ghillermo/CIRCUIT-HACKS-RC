"""Circuit Tracks 4486 - RC6.01 (marker "R601") = RC6 + vsan (a fix: the own synth's stored values 1..26 range-checked on a patch / project-sound
load and on every store: MIDI 2's TUNE at 127, saved in a project, gave one fixed high pitch on every note)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

MARKER = "R601"

if __name__ == "__main__":
    src = Path(__file__).resolve().parent / "build_rc6.py"
    t = src.read_text(encoding="utf-8")
    old = 'import hpbox; linein3.POST.append(hpbox.add)'
    assert t.count('MARKER = "RC6"') == 1 and t.count(old) == 1
    t = t.replace('MARKER = "RC6"', 'MARKER = "%s"' % MARKER).replace(old, old + '; import vsan; linein3.POST.append(vsan.add)')
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
