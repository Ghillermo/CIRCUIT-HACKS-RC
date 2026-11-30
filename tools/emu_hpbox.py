"""RC6 test (hpbox): Save held 2 s = the own synth's voices into the black box.

    python tools/emu_hpbox.py RC6.bin RC6_manifest.json

The ring's last entry set by hand (time, kind, id); the head c_hptick called with the stock service chain skipped:
  * a press of Save 2 s old or more, nothing frozen: frozen with 0x85, "HPS1", poly's 260 B, the 72 DSP words (each read X:addr answered addr << 8 | 0x5A);
  * less than 2 s, a release, another button, already frozen: nothing changes."""
from __future__ import annotations
import gc, json, struct, sys
from pathlib import Path
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_LR, UC_ARM_REG_PC
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_lazysave as T  # noqa: E402
import blackbox as BX  # noqa: E402
import hpbox as HP  # noqa: E402

fails = 0
def check(c, m):
    global fails
    print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1


def setup(img, rep):
    e = T.EL(img)
    lab = lambda m, k: int(rep[m]["labels"][k], 16)
    def dsp(uc, a, s, d):
        uc.reg_write(UC_ARM_REG_R0, ((uc.reg_read(UC_ARM_REG_R1) & 0xFFFF) << 8) | 0x5A)
        uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1)
    e.uc.hook_add(UC_HOOK_CODE, dsp, begin=HP.DSP_READ, end=HP.DSP_READ)
    prev = int(rep["hpbox"]["prev"]["svc"], 16) & ~1
    e.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, d: uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1), begin=prev, end=prev)
    return e, lab("hpbox", "c_hptick")


def state(e, t, kind, ident, st=0):
    e.uc.mem_write(BX.BB, bytes(BX.SIZE)); e.uc.mem_write(BX.BB, struct.pack("<I", BX.SIG))
    e.uc.mem_write(BX.BB + BX.O.ST, bytes([st])); e.uc.mem_write(BX.BB + BX.O.RI, bytes([3]))
    e.uc.mem_write(BX.BB + BX.O.RING + 2 * BX.RING_E, struct.pack("<IBBH", t, kind, ident, 9))
    e.uc.mem_write(HP.PY, bytes((i * 7 + 3) & 0xFF for i in range(HP.PY_N)))


def run(e, tick, now):
    e.at(now); e.call(tick, maxins=2_000_000)
    return bytes(e.uc.mem_read(BX.BB, BX.SIZE))


img = Path(sys.argv[1]).read_bytes(); rep = json.loads(Path(sys.argv[2]).read_text())["report"]
e, tick = setup(img, rep)
NEG = (("1.9 s", 1000, BX.K_PRESS, HP.ID_SAVE, 0, 2900), ("release", 1000, BX.K_RELEASE, HP.ID_SAVE, 0, 5000),
       ("another button", 1000, BX.K_PRESS, 24, 0, 5000), ("frozen already", 1000, BX.K_PRESS, HP.ID_SAVE, 0x85, 5000))
for name, t, k, i, st, now in NEG:
    state(e, t, k, i, st); before = bytes(e.uc.mem_read(BX.BB, BX.SIZE))
    check(run(e, tick, now) == before, f"{name}: the black box unchanged")
state(e, 1000, BX.K_PRESS, HP.ID_SAVE); bb = run(e, tick, 3000)
o = BX.O.STK1
check(bb[BX.O.ST] == 0x85, f"2 s: frozen 0x85 ({bb[BX.O.ST]:#x})")
check(bb[o:o + 4] == b"HPS1", f"tag {bb[o:o + 4]!r}")
check(bb[o + 4:o + 4 + HP.PY_N] == bytes((i * 7 + 3) & 0xFF for i in range(HP.PY_N)), "poly's blocks copied")
want = [(((HP.REC0 + HP.RS * k + f) << 8) | 0x5A) for k in range(HP.NREC) for f in range(HP.NF)]
got = list(struct.unpack_from(f"<{len(want)}I", bb, HP.O_DSP))
check(got == want, f"the {len(want)} DSP words ({[hex(x) for x in got[:3]]} …)")
check(struct.unpack_from("<I", bb, 0)[0] == BX.SIG, "signature kept")
state(e, 1000, BX.K_PRESS, HP.ID_SAVE, 0x85); before = bytes(e.uc.mem_read(BX.BB, BX.SIZE))
check(run(e, tick, 9000) == before, "a second time: nothing (frozen until read)")
del e; gc.collect()
print("RC6 HPBOX RESULT:", "ALL PASS" if not fails else f"{fails} FAILURES"); sys.exit(1 if fails else 0)
