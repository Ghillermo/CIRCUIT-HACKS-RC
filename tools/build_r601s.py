"""Circuit Tracks 4486 - RC6.01S (marker "R601S") = RC6.01 + rodisk.use_allpacks(): the safer twin (no own writes to the card)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import rodisk
    rodisk.use_allpacks()
    src = Path(__file__).resolve().parent / "build_r601.py"
    t = src.read_text(encoding="utf-8")
    assert t.count('MARKER = "R601"') == 1
    t = t.replace('MARKER = "R601"', 'MARKER = "R601S"')
    sys.argv = [str(src)] + sys.argv[1:]
    exec(compile(t, str(src), "exec"), {"__name__": "__main__", "__file__": str(src)})
