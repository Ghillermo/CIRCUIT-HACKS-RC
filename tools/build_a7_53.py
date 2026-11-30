"""Circuit Tracks 4486 - Alpha 7.53 (marker "A7.53") = Alpha 7.52 + tabpack.use_more() + tools/undo.py (the user, 2026-11-27: «1 and 2», «Merge
with Clear + Duplicate»): the FM's slope and Master FX's AFTAB packed as 3-byte second differences (AFTAB rebuilt in the backup SRAM), fm8ui's
voic / olt / rat / rel2r / atk2r in the LZ group; undo of the last destructive edit of a track's pattern (snapshot in the backup SRAM), on
patrev's first Clear + Duplicate."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__":
    import dspz
    import tabpack
    import undo
    tabpack.use_more()
    undo.use()
    _add = dspz.add
    def add(img, report, name, mod, *a, **k):
        if name != "outline":
            return _add(img, report, name, mod, *a, **k)
        import thumb
        import outline
        _add(img, report, "undo", undo, gap=1)
        d = report["dspz"]
        keys = sorted(thumb.OUT_REG, key=lambda k_: thumb.OUT_REG[k_])
        free = []                                                     # the gaps' leftovers, biggest first
        for g, (lo, hi) in enumerate(d["gaps"]):
            nk = "next" if g == 0 else f"next{g}"
            at = (int(d.get(nk, lo), 16) + 3) & ~3
            free.append([int(hi, 16) - at, g, []])
        free.sort(reverse=True)
        rest = []
        for key in sorted(keys, key=outline.helper_size, reverse=True):  # first fit, biggest helpers first
            sz = (outline.helper_size(key) + 3) & ~3
            for f in free:
                if f[0] >= sz: f[0] -= sz; f[2].append(key); break
            else: rest.append(key)
        labels = {}
        for f in free:
            if f[2]: labels.update(_add(img, report, f"outline_g{f[1]}", outline.Part(f[2]), gap=f[1]))
        if rest: labels.update(_add(img, report, "outline", outline.Part(rest), *a, **k))
        return labels
    dspz.add = add
    import build_a7_52 as A52
    src = Path(A52.__file__).read_text(encoding="utf-8")
    assert src.count('"A7.52"') == 2, "A7.52 marker strings"
    src = src.replace('"A7.52"', '"A7.53"')
    sys.argv = [A52.__file__] + sys.argv[1:]
    exec(compile(src, A52.__file__, "exec"), {"__name__": "__main__", "__file__": A52.__file__})
