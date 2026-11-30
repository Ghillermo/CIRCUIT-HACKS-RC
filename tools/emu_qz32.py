"""Alpha 7.56 test (tools/qz32.py): Shift + Play = the nearest 32nd, Play again with Shift held = the 16th of the original.

    python tools/emu_qz32.py NEW_DIR PREV_DIR        (PREV = Alpha 7.55: one press = the 16th)

The emulated firmware through the controller (emu_arp's harness, as emu_sc43_7's quant tests):
  * quant's c_qzstep / c_qzhit entries and c_qzbtn's call go to qz32;
  * Synth 1, micro steps 1 / 2 / 4 / 5 / 3 / 0 / - / 5 on steps 1-8: the first press = 0 / 3 / 3 / the next step's 0 / 3 / 0, the last step's
    micro 5 to the first step; the second press (Shift held) = the previous build's one press on the same pattern, byte for byte; a third: the same;
  * Shift let go (quant's mark cleared) = a 32nd again;
  * Drum 1 the same (micro masks 2 / 4 / 16 / 32 / - / 8 / roll / 1, a lane bit 6 on one step): first press; the second = each single hit at
    its nearest 16th (the previous build's one press merges step 3's hit into step 4's before step 4's moves: it is printed, not compared);
  * undo: the snapshot after the second press is still the pattern before the first.
"""
from __future__ import annotations
import gc, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_arp as EAm  # noqa: E402
import quant as Q  # noqa: E402
import undo as U  # noqa: E402
from thumb import b_w, bl  # noqa: E402
from emu_sc08 import CONT  # noqa: E402

MGR = 0x20040B10


def load(d):
    d = Path(d); return next(d.glob("*.bin")).read_bytes(), json.loads((d / "manifest.json").read_text())


def unit(n, m, v=100, ln=6): return (n, ln, m, v)


def steps(spec):
    out = bytearray()
    for s_ in range(8):
        us = spec.get(s_, [])
        out += bytes([sum(1 << i for i in range(len(us))), 5 if us else 7, 0, 0]) + b"".join(bytes(x) for x in us) + bytes([0, 0, 0, 0x60]) * (6 - len(us))
    return bytes(out)


NOTES = {0: [unit(60, 1)], 1: [unit(62, 2)], 2: [unit(64, 4)], 3: [unit(65, 5)], 4: [unit(67, 3)], 5: [unit(69, 0)], 7: [unit(72, 5)]}
VEL = [90, 80, 70, 60, 0, 50, 40, 30]
PROB = [7, 5, 6, 4, 7, 7, 7, 3]
FLIP = [0xFF, 3, 0xFF, 2, 0xFF, 0xFF, 0xFF, 1]
MIC = [2, 0x44, 16, 32, 0, 8, 0b101, 1]


class Run:
    def __init__(self, img, man):
        gc.collect(); self.e = e = EAm.EA(img, man)
        self.tail = None
    def shift(self, on): self.e.set_p0(self.e.r32(MGR + 0xC), 1 if on else 0)
    def play(self):                                                       # through the controller's vtable (undo's head)
        e = self.e; e.call(e.r32(0x0805A100 + 8), MGR, 17, maxins=8_000_000); e.release(17)
    def clearq(self):
        e = self.e; rec = e.r32(0x2003D71C + 0x14); e.uc.mem_write(rec + Q.TAIL + Q.O_Q, b"\0")
    def track(self, t):
        e = self.e; e.set_p0(e.r32(CONT + 0x188), t); e.press(t); e.release(t); e.press(9); e.release(9)
        p = e.playing(t); return e.settings(t, p)
    def notes(self, spec):
        e = self.e; base = self.track(0) - 0x380
        e.uc.mem_write(base, steps(spec)); e.setpat(0, e.playing(0), 0, 7); e.transport(0); self.clearq(); return base
    def drums(self):
        e = self.e; base = self.track(4) - 0x80
        e.uc.mem_write(base, bytes(VEL + [0] * 24) + bytes(PROB + [7] * 24) + bytes(FLIP + [0xFF] * 24) + bytes(MIC + [0] * 24))
        e.setpat(4, e.playing(4), 0, 7); e.transport(0); self.clearq(); return base
    def nst(self, base):
        b_ = bytes(self.e.uc.mem_read(base, 28 * 8))
        return [sorted(tuple(b_[28 * s + 4 + 4 * i:28 * s + 8 + 4 * i]) for i in range(6) if b_[28 * s] >> i & 1) for s in range(8)]
    def darr(self, base): return [list(self.e.uc.mem_read(base + off, 8)) for off in (0, 0x20, 0x40, 0x60)]


def main(new_dir, old_dir):
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    img, man = load(new_dir); R = man["report"]
    BASE = 0x08010000
    rd = lambda a, n: img[a - BASE:a - BASE + n]
    lq = lambda k: int(R["quant"]["labels"][k], 16)
    s3 = lambda part, k: int(R[part]["labels"][k], 16)
    call = int(R["qz32"]["prev"]["call"], 16) if "prev" in R["qz32"] else None
    check(rd(lq("c_qzstep"), 4) == b_w(lq("c_qzstep"), s3("qz32", "c_q3st")) and rd(lq("c_qzhit"), 4) == b_w(lq("c_qzhit"), s3("qz32h", "c_q3hit"))
          and (call is None or rd(call, 4) == bl(call, s3("qz32", "c_q3do"))), "quant's entries and its call go to qz32")

    # ---- the previous build: one press = the 16th (the reference)
    oimg, oman = load(old_dir)
    r = Run(oimg, oman); nb = r.notes(NOTES); r.shift(True); r.play(); r.shift(False); ref_n = r.nst(nb)
    db = r.drums(); r.shift(True); r.play(); r.shift(False); ref_d = r.darr(db)
    del r; gc.collect()

    r = Run(img, man)
    nb = r.notes(NOTES); orig = bytes(r.e.uc.mem_read(nb, 28 * 8))
    r.shift(True); r.play(); g1 = r.nst(nb)
    want = [[(60, 6, 0, 100), (72, 6, 0, 100)], [(62, 6, 3, 100)], [(64, 6, 3, 100)], [], [(65, 6, 0, 100), (67, 6, 3, 100)], [(69, 6, 0, 100)], [], []]
    check(g1 == want, f"Synth 1, first press = the nearest 32nd ({g1})")
    snap1 = bytes(r.e.uc.mem_read(U.DATA, 28 * 8))
    r.play(); g2 = r.nst(nb)
    check(g2 == ref_n, f"Shift held, Play again = the previous build's 16th of the original ({g2} / {ref_n})")
    r.play(); g3 = r.nst(nb)
    check(g3 == g2, "a third press: nothing moves")
    snap2 = bytes(r.e.uc.mem_read(U.DATA, 28 * 8))
    check(snap1 == orig and snap2 == orig, f"undo: the snapshot = the pattern before the first press, after the second too ({snap1 == orig}, {snap2 == orig})")
    r.shift(False); r.clearq()                                         # (the LED task clears quant's mark when Shift is let go)
    r.e.uc.mem_write(nb, orig); r.shift(True); r.play(); r.shift(False)
    check(r.nst(nb) == want, "Shift let go: the next press is a 32nd again")

    db = r.drums()
    r.shift(True); r.play(); d1 = r.darr(db)
    v_, pr, fl, mc = d1
    check(mc == [1, 0x48, 8, 0, 1, 8, 0b101, 1] and v_[3] == 0 and fl[3] == 0xFF and v_[4] == 60 and fl[4] == 2 and pr[4] & 7 == 4,
          f"Drum 1, first press: micro 1 -> 0, 2 -> 3 (lane bit kept), 4 -> 3, 5 -> the next step with its velocity / flip, 3 / the roll / 0 stay ({d1})")
    r.play(); d2 = r.darr(db)
    want_d = [[90, 80, 0, 70, 60, 0, 40, 30], [7, 5, 6, 6, 4, 7, 7, 3], [0xFF, 3, 0xFF, 0xFF, 2, 0xFF, 0xFF, 1], [1, 0x41, 0, 1, 1, 0, 5, 1]]
    check(d2 == want_d, f"Drum 1, second press = each single hit at its nearest 16th of the original ({d2}); the previous build's one press: {ref_d} "
                        "(there step 4's micro 5 hit stays, merged with step 3's: quant moves a hit into a step before that step's own hit has moved)")
    del r; gc.collect()
    print("QZ32 RESULT:", "ALL PASS" if not fails else f"{fails} FAILURES")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)
