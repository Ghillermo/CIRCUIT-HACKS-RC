"""Alpha 7.53 tests: undo of the last destructive edit of a track's pattern (tools/undo.py, patrev's first Clear + Duplicate), on the RAM dump
with emu_sc35's card / DSP model, through the controller's vtable (slots 0 / 2 / 4: the path the stock takes, in front of every chain).

    python tools/emu_undo.py BUILD.bin manifest.json
  * Synth 1, Note view: Clear + a step takes the snapshot (the pattern as it was); Clear + Duplicate puts it back at once (the steps, the lanes,
    the settings' bytes 0..7; bytes 8..39 kept), the stores follow, the snapshot is spent, Duplicate asks as before and a second press = the card;
  * one Clear hold = one snapshot (a second step in the same hold takes none); Duplicate pressed alone takes one; a knob turned with Clear held;
  * Record pressed with recording off takes one, pressed again (recording on) none;
  * a project loaded since (xlanes' load sum changed): no undo, only the question;
  * Drum 1, Velocity view: the pattern back (its bytes 4..39 stay);
  * Patterns view, Sidechain: no snapshot; the buffer lock balanced.
"""
from __future__ import annotations
import json, random, struct, sys
from pathlib import Path
from unicorn.arm_const import UC_ARM_REG_R0
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_sc35 import E35  # noqa: E402
import packio as PK  # noqa: E402
import xlanes as XL  # noqa: E402
import patrev as PR  # noqa: E402
import undo as U  # noqa: E402

MGR, ENG = 0x20040B10, 0x20038EC0
SES = XL.SESSION_OBJ
CLEAR, DUP, REC = 23, 24, 16
T_S1, T_D1 = 0, 4
V_NOTE, V_VEL, V_PATTERNS, V_FX = 9, 10, 13, 15


def main(img, man):
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    e = E35(img, man)
    R = man["report"]
    vt = [struct.unpack_from("<I", img, U.CTRL_VT - 0x08010000 + 4 * i)[0] & ~1 for i in range(5)]
    check(vt[0] == int(R["undo"]["labels"]["c_unpad"], 16) and vt[2] == int(R["undo"]["labels"]["c_unbtn"], 16)
          and vt[4] == int(R["undo"]["labels"]["c_unknob"], 16), "the controller's vtable slots 0 / 2 / 4 point at undo's heads")
    cur = int(R["packio"]["labels"]["c_curpack"], 16)
    xst = int(R["xlanes"]["labels"]["c_xlst"], 16)
    press = lambda i: e.call(vt[2], MGR, i, maxins=20_000_000)
    release = lambda i: e.call(0x0803381A, MGR, i, maxins=8_000_000)
    btn = lambda i: (press(i), release(i))
    pad = lambda p: e.call(vt[0], MGR, p, 100, maxins=20_000_000)
    knob = lambda k, d: e.call(vt[4], MGR, k, d, maxins=20_000_000)
    def at(ms): e.w32(PK.HAL_TICK, ms)
    def p0(store, k=0):
        e.call(PK.PARAM_GET, store, k, maxins=100000); return e.uc.reg_read(UC_ARM_REG_R0)
    xlr = lambda o, n=1: bytes(e.uc.mem_read(XL.XLR + o, n))
    sig = lambda: struct.unpack("<I", bytes(e.uc.mem_read(U.BUF, 4)))[0]
    def unsig(): e.uc.mem_write(U.BUF, bytes(4))

    at(100000)
    e.call(xst, maxins=10000)
    e.uc.mem_write(__import__("savedefer").RAM, b"SD01" + bytes([0, 0xA5]) + bytes(10))
    e.uc.mem_write(U.BUF, bytes(rnd_b := random.Random(5).randbytes(64)))                 # the backup SRAM is not cleared at power-up
    rec = e.r32(SES + 0x14)
    slot = e.r8(p0(e.r32(XL.PROJ_OBJ + 0x20), 8))
    e.call(cur, maxins=100000); pk = e.uc.reg_read(UC_ARM_REG_R0) & 0xFF
    e.cur = pk
    key = (XL.KIND_SES, slot, 0xFF)
    rnd = random.Random(12)
    card = bytearray(e.uc.mem_read(rec, XL.SZ0))
    e.sd[key] = bytes(card)

    def edited(t):
        obj = PR.NOBJ + PR.NSTRIDE * t if t < 4 else PR.DOBJ + PR.DSTRIDE * (t - 4)
        return obj, e.r8(p0(e.r32(obj + (0x24 if t < 4 else 0x20))))
    def base(t, p):
        if t < 2: return rec + 0x2E4 + 0x6540 * t + PR.NLEN * p
        if t < 4: return rec + 0x1A27C + 0x6540 * (t - 2) + PR.NLEN * p
        return rec + 0xCD74 + 0x3540 * (t - 4) + PR.DLEN * p
    def edit_notes(b_):
        n0 = rnd.randrange(36, 80)
        for st_ in range(8):
            e.uc.mem_write(b_ + 28 * st_, bytes([1, 7, 0, 0, n0 + st_, 6, 0, 100]))
        e.uc.mem_write(b_ + 0x3A8, bytes(rnd.randrange(128) for _ in range(64)))
        e.uc.mem_write(b_ + 0x380, bytes([rnd.randrange(8, 32), rnd.randrange(0, 8)]))
    def edit_drum(b_):
        e.uc.mem_write(b_, bytes(rnd.randrange(128) for _ in range(32)) + bytes(rnd.randrange(8) for _ in range(32))
                       + bytes(rnd.randrange(16) for _ in range(32)) + bytes(rnd.randrange(64) for _ in range(32)))
        e.uc.mem_write(b_ + 0xA8, bytes(rnd.randrange(128) for _ in range(64)))
    def undo_press():
        press(CLEAR); press(DUP); release(DUP); release(CLEAR)

    # ---- Synth 1, Note view: Clear + step = the snapshot; Clear + Duplicate = undo
    btn(T_S1); btn(V_NOTE)
    obj, p = edited(T_S1); b = base(T_S1, p)
    edit_notes(b); s0 = bytes(e.uc.mem_read(b, PR.NLEN))
    press(CLEAR); pad(16)
    check(sig() == U.SIG and bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s0, "Synth 1 Note: Clear + a step takes the snapshot (the pattern as it was)")
    edit_notes(b); pad(17)
    check(bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s0, "... a second step in the same Clear hold takes none")
    release(CLEAR)
    keep = bytes(rnd.randrange(256) for _ in range(32)); e.uc.mem_write(b + 0x388, keep)
    at(120000); e.api.clear()
    undo_press()
    now = bytes(e.uc.mem_read(b, PR.NLEN))
    check(now[:0x388] == s0[:0x388] and now[0x3A8:] == s0[0x3A8:], "... Clear + Duplicate: the steps, the settings' bytes 0..7 and the lanes as before")
    check(now[0x388:0x3A8] == keep, "... the settings' bytes 8..39 kept (project data)")
    sp = p0(e.r32(obj + 0x1C)); ep = p0(e.r32(ENG + 0x50 + 4 * T_S1))
    check(e.r8(sp) == s0[0x380] and e.r8(ep) == s0[0x380], f"... the settings store and the engine's follow ({e.r8(sp):#x}, {e.r8(ep):#x})")
    check(not any(x[0] == "read" for x in e.api), "... nothing read from the card")
    check(sig() == 0 and xlr(PR.O_T)[0] == T_S1 + 1, "... the snapshot spent; patrev's question set (Duplicate blinks)")
    at(121000); press(CLEAR); press(DUP); release(DUP); release(CLEAR)
    check(bytes(e.uc.mem_read(b, 0x388)) == bytes(card[b - rec:b - rec + 0x388]), "... a second Clear + Duplicate: the pattern from the card")
    check(e.lock == 0, f"... the buffer lock balanced ({e.lock})")

    # ---- Duplicate alone, a knob with Clear held
    edit_notes(b); s1 = bytes(e.uc.mem_read(b, PR.NLEN)); unsig()
    btn(DUP)
    check(sig() == U.SIG and bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s1, "Duplicate pressed alone takes the snapshot")
    edit_notes(b); s2 = bytes(e.uc.mem_read(b, PR.NLEN)); unsig()
    press(CLEAR); knob(0, -1); release(CLEAR)
    check(sig() == U.SIG and bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s2, "a knob turned with Clear held takes the snapshot")
    knob(0, 1)

    # ---- Record: off -> on takes one, on -> off none
    edit_notes(b); s3 = bytes(e.uc.mem_read(b, PR.NLEN)); unsig()
    tr = lambda: e.r8(p0(U.TRANSPORT, 1))
    r0 = tr(); btn(REC); r1 = tr()
    check(r0 == 0 and sig() == U.SIG and bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s3, f"Record pressed with recording off takes the snapshot (p1 {r0} -> {r1})")
    edit_notes(b); btn(REC)
    check(bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == s3, f"... pressed again (recording {r1}): none")
    at(130000); undo_press()
    check(bytes(e.uc.mem_read(b, 0x388)) == s3[:0x388], "... and undo brings back the pattern before the recording")

    # ---- a project loaded since: no undo
    edit_notes(b); btn(DUP); edit_notes(b); s4 = bytes(e.uc.mem_read(b, PR.NLEN))
    ls = struct.unpack("<I", xlr(XL.O_LSUM, 4))[0]
    e.uc.mem_write(XL.XLR + XL.O_LSUM, struct.pack("<I", ls ^ 0x5A5A))
    at(140000); undo_press()
    check(bytes(e.uc.mem_read(b, PR.NLEN)) == s4 and sig() == U.SIG and xlr(PR.O_T)[0] == T_S1 + 1,
          "a project loaded since (xlanes' load sum): no undo, only the question")
    e.uc.mem_write(XL.XLR + XL.O_LSUM, struct.pack("<I", ls))
    e.uc.mem_write(XL.XLR + PR.O_T, b"\x00")

    # ---- Drum 1, Velocity view
    btn(T_D1); btn(V_VEL)
    dobj, dp = edited(T_D1); db = base(T_D1, dp)
    edit_drum(db); d0 = bytes(e.uc.mem_read(db, PR.DLEN))
    press(CLEAR); pad(16); release(CLEAR)
    check(sig() == U.SIG and bytes(e.uc.mem_read(U.DATA, PR.DLEN)) == d0, "Drum 1 Velocity: Clear + a step takes the snapshot")
    edit_drum(db); mid = bytes(e.uc.mem_read(db + 0x84, 0x24))
    at(150000); undo_press()
    now = bytes(e.uc.mem_read(db, PR.DLEN))
    exp = d0[:0x84] + mid + d0[0xA8:]
    check(now == exp, f"... Clear + Duplicate: the pattern back, bytes 4..39 as they are ({sum(x != y for x, y in zip(now, exp))} bytes differ)")
    check(e.lock == 0, f"... the buffer lock balanced ({e.lock})")

    # ---- elsewhere: no snapshot
    for name, seq in (("Patterns", (V_PATTERNS,)), ("Sidechain", (T_S1, V_FX, V_FX))):
        for i in seq: btn(i)
        unsig(); press(CLEAR); pad(16); release(CLEAR); btn(DUP)
        check(sig() == 0, f"{name}: no snapshot")
    return fails


if __name__ == "__main__":
    img = Path(sys.argv[1]).read_bytes(); man = json.loads(Path(sys.argv[2]).read_text())
    n = main(img, man)
    print("RESULT:", "PASS" if n == 0 else f"{n} FAIL")
    sys.exit(1 if n else 0)
