"""RC4.24 / Alpha 7.54 tests (tools/latchaud.py, issue #26): a latched note survives the Preset view's patch audition.

    python tools/emu_latchaud.py BUILD_DIR
  * both calls of the stock's audition-off (0x0804D29E, 0x0804D314) go to c_lkaud;
  * Synth 1, arpeggiator off, Shift + a key (note 67) latched; the stock's audition (0x0804D438, a mono patch: one note) then c_lkaud: the
    audition's note-off, then note 67 again through the track view's note interface;
  * a poly patch (chord flag): only a latched note the audition used (root, + 3, + 7) comes back; another stays as it is;
  * a key pressed and let go (not latched): nothing; the arpeggiator on: nothing (it plays them again itself).
"""
from __future__ import annotations
import gc, json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_arpx as AX  # noqa: E402
import emu_arp as EA_  # noqa: E402
import latchaud as LA  # noqa: E402
from thumb import bl  # noqa: E402

PV, AUD_ON = 0x20042980, 0x0804D438


def main(d):
    d = Path(d); man = json.loads((d / "manifest.json").read_text()); img = next(d.glob("*.bin")).read_bytes()
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    lk = int(man["report"]["latchaud"]["labels"]["c_lkaud"], 16)
    check(all(img[s - 0x08010000:s - 0x08010000 + 4] == bl(s, lk) for s in LA.SITES), "both calls of the audition-off go to c_lkaud")
    TV = EA_.VIEW_IFC

    def run(setting, latch=True, root=None, chord=None):
        e = AX.EX(img, man); e.note_view(setting=setting)
        if latch: e.pad(20, shift=True)                                            # pad 21 = 67
        else: e.pad(20)
        e.ifc.clear(); e.call(AUD_ON, PV, maxins=5_000_000)
        if root is not None: e.uc.mem_write(PV + LA.P_ROOT, bytes([root, chord]))
        aud = list(e.ifc); e.ifc.clear(); e.call(lk, PV, maxins=5_000_000)
        r = (aud, list(e.ifc)); del e; gc.collect(); return r

    aud, out = run(0)
    pv_ifc = aud[0][1] if aud else None
    check(aud and aud[0][0] == "on" and pv_ifc != TV, f"the stock's audition plays through the Preset view's interface ({aud})")
    check(out[:1] == [("off", pv_ifc, aud[0][2])] and ("on", TV, 67) in out, f"mono: the audition off, then the latched 67 again ({out})")
    _, out = run(0, root=60, chord=1)
    check(("on", TV, 67) in out and [x for x in out if x[0] == "off"] == [("off", pv_ifc, 60), ("off", pv_ifc, 63), ("off", pv_ifc, 67)],
          f"poly, root 60 (60, 63, 67): the latched 67 again ({out})")
    _, out = run(0, root=50, chord=1)
    check(not any(x[0] == "on" for x in out), f"poly, root 50: 67 not used by the audition, left alone ({out})")
    _, out = run(0, latch=False)
    check(not any(x[0] == "on" for x in out), f"not latched: nothing played ({out})")
    _, out = run(0x80 | AX.A.M_UP)
    check(not any(x[0] == "on" and x[1] == TV for x in out), f"the arpeggiator on: nothing ({out})")
    return fails


if __name__ == "__main__":
    n = main(sys.argv[1])
    print("RESULT:", "PASS" if n == 0 else f"{n} FAIL")
    sys.exit(1 if n else 0)
