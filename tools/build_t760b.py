"""Circuit Tracks 4486 - T760B (TEST, 2026-12-01: which part of Beta 7.60 stops the boot) = RC6.01 (without hpbox) + s128 groups {"names"}."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

MARKER = "T760B"

if __name__ == "__main__":
    import s128, smpcol, hpbox
    s128.ONLY = {"names"}
    s128.use()
    if True: smpcol.use_s128()
    hpbox.add = lambda img, report: None
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8")
    old = "import vsan; linein3.POST.append(vsan.add)"
    t = t.replace('MARKER = "R601"', 'MARKER = "%s"' % MARKER).replace(old, old + "; import s128; linein3.POST.append(s128.add)")
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
