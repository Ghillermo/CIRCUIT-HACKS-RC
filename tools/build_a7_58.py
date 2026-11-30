"""Circuit Tracks 4486 - Alpha 7.58 (marker "A7.58") = Alpha 7.57 + clrload.use_patfix() (the user, 2026-11-30, on the device: «clear+pattern
shows all patterns empty until play is pressed»): the stock's paste makes the pasted pattern the edited one, so Alpha 7.57 left every track
editing pattern 8; now each track's edited pattern is reloaded last and stays the edited one."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import clrload
    clrload.use_patfix()
    import build_a7_57 as A57
    src = Path(A57.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.56"') == 2, "A7.57 builder strings"
    src = src.replace('src.replace(\'"A7.56"\', \'"A7.57"\')', 'src.replace(\'"A7.56"\', \'"A7.58"\')')
    assert '"A7.58"' in src
    sys.argv = [A57.__file__] + sys.argv[1:]
    exec(compile(src, A57.__file__, "exec"), {"__name__": "__main__", "__file__": A57.__file__})
