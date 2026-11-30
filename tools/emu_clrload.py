"""Alpha 7.57 tests (tools/clrload.py): Clear + Patterns / Mixer / FX / Projects / Note, each asked first, on the RAM dump with emu_sc35's card /
DSP model, through the controller (0x08033320 / 0x0803381A) and the LED task call (patrev's harness).

    python tools/emu_clrload.py BUILD.bin manifest.json
  * the first Clear + button asks: nothing changes, the view stays, the button's LED (32 + id) blinks white; a second within ~5 s does it;
    after ~7 s the next press asks again; Shift + Clear + button and Clear + Note outside a track view go on as before;
  * Patterns: two patterns edited (Synth 1, Drum 1) = the file's again; the extra / Macros 2 lanes asked to load;
  * Mixer: a level (Synth 1), a drum level / pan, two mutes changed = the file's again; a send not touched;
  * FX: a send, a reverb parameter, a sidechain value = the file's; fxsess' block copied into the record and «applied» cleared;
  * Projects: the stock's load request for the loaded slot;
  * Note (Synth 1, Note view): the stock's pattern clear request (op 2, that pattern and track), the play-order byte zeroed, undo's snapshot =
    the pattern before; Clear + Duplicate brings it back;
  * refused (a new project never saved): Save red, nothing changed;
  * the buffer lock balanced.
"""
from __future__ import annotations
import json, random, struct, sys
from pathlib import Path
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3, UC_ARM_REG_R4, UC_ARM_REG_PC, UC_ARM_REG_LR
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_sc35 import E35  # noqa: E402
from emu_sc05 import STOP  # noqa: E402
import packio as PK  # noqa: E402
import xlanes as XL  # noqa: E402
import patrev as PR  # noqa: E402
import undo as U  # noqa: E402
import m2lanes as M2  # noqa: E402
import fxsess as FS  # noqa: E402
import clrload as C  # noqa: E402

MGR = 0x20040B10
SES = XL.SESSION_OBJ
CLEAR, DUP, SHIFT_P0 = 23, 24, 0xC
T_S1, T_D1 = 0, 4
V_NOTE = 9


def main(img, man):
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    e = E35(img, man)
    R = man["report"]
    cur = int(R["packio"]["labels"]["c_curpack"], 16)
    xst = int(R["xlanes"]["labels"]["c_xlst"], 16)
    def press(i):
        try: e.call(0x08033320, MGR, i, maxins=60_000_000)
        except Exception:
            from unicorn.arm_const import UC_ARM_REG_SP
            print("CRASH pc", hex(e.uc.reg_read(UC_ARM_REG_PC)), "lr", hex(e.uc.reg_read(UC_ARM_REG_LR)), "sp", hex(e.uc.reg_read(UC_ARM_REG_SP)), [hex(e.uc.reg_read(r)) for r in (UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3, UC_ARM_REG_R4)]); raise
    release = lambda i: e.call(0x0803381A, MGR, i, maxins=8_000_000)
    btn = lambda i: (press(i), release(i))
    def at(ms): e.w32(PK.HAL_TICK, ms)
    def frame():
        e.uc.mem_write(0x2006F000, struct.pack("<4I", 0, 0, MGR, STOP | 1)); e.uc.reg_write(UC_ARM_REG_R4, MGR)
        e.call(0x08033B3E, maxins=200_000_000)
        return struct.unpack("<69H", bytes(e.uc.mem_read(e.r32(e.r32(MGR + 0x90)), 138)))
    def p0(store, k=0):
        e.call(PK.PARAM_GET, store, k, maxins=100000); return e.uc.reg_read(UC_ARM_REG_R0)
    def get(t, i):
        e.call(0x08036192, t, i, maxins=200000); return e.uc.reg_read(UC_ARM_REG_R0) & 0xFF
    def setp(t, i, v):
        ctx = e.r32(e.r32(e.r32(C.CTX) + 0x10)); e.call(C.PARAM_SET, ctx + 4, t, i, v, maxins=2_000_000)
    def mute_store(t): return e.r32(e.r32(C.MIX_VIEW + 0x68) + e.r32(C.MIX_VIEW + 0x60) * t)
    def mute(t): return e.r8(p0(mute_store(t)))
    def set_mute(t, v):
        e.call(C.WPTR, mute_store(t), 0, maxins=100000); e.uc.mem_write(e.uc.reg_read(UC_ARM_REG_R0), bytes([v])); e.call(C.COMMIT, mute_store(t), maxins=2_000_000)
    xlr = lambda o, n=1: bytes(e.uc.mem_read(XL.XLR + o, n))
    sinks = []
    def sink(uc, a, s, d):
        args = tuple(uc.reg_read(r) for r in (UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3)); sinks.append(args)
        if args[0] == e.r32(XL.PROJ_OBJ + 0xC):                                   # the project load: no storage task in emulation
            uc.reg_write(UC_ARM_REG_R0, 0); uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1)
    e.uc.hook_add(UC_HOOK_CODE, sink, begin=C.SINK, end=C.SINK)

    at(100000)
    e.call(xst, maxins=10000)
    e.uc.mem_write(__import__("savedefer").RAM, b"SD01" + bytes([0, 0xA5]) + bytes(10))
    e.uc.mem_write(C.CR, bytes(random.Random(3).randbytes(4)))                    # garbage at power-up
    rec = e.r32(SES + 0x14)
    slot = e.r8(p0(e.r32(XL.PROJ_OBJ + 0x20), 8))
    e.call(cur, maxins=100000); pk = e.uc.reg_read(UC_ARM_REG_R0) & 0xFF
    e.cur = pk
    key = (XL.KIND_SES, slot, 0xFF)
    rnd = random.Random(7)
    card = bytearray(e.uc.mem_read(rec, XL.SZ0))
    mfx = b"MFX1" + bytes(rnd.randrange(128) for _ in range(FS.B_END - 4))
    card += bytes(1000); card[C.TAILB:C.TAILB + FS.B_END] = mfx
    e.sd[key] = bytes(card)

    def ask(bid, dt=1000, shift=False):
        t0 = e.r32(PK.HAL_TICK)
        press(CLEAR); press(bid); release(bid)
        st = bytes(e.uc.mem_read(C.CR, 4))
        at(t0 + dt); press(bid); release(bid); release(CLEAR)
        return st
    def base(t, p):
        if t < 2: return rec + 0x2E4 + 0x6540 * t + PR.NLEN * p
        return rec + 0xCD74 + 0x3540 * (t - 4) + PR.DLEN * p

    # ---- the question
    btn(T_S1); btn(V_NOTE)
    view0 = e.r32(MGR + 0x6C)
    setp(0x20, 46, 7)
    press(CLEAR); press(C.ID_MIX); release(C.ID_MIX)
    st = bytes(e.uc.mem_read(C.CR, 4))
    check(st[0] == C.ID_MIX and st[1] == C.ID_MIX ^ C.CHK and e.r32(MGR + 0x6C) == view0 and get(0x20, 46) == 7,
          f"Clear + Mixer: asked ({st.hex()}), the view stays, nothing changed")
    seen = set()
    for dt in (0, 128, 256, 384):
        at(100000 + dt); seen.add(frame()[32 + C.ID_MIX])
    check(seen == {0, C.COLW}, f"... the Mixer's LED blinks white ({sorted(hex(x) for x in seen)})")
    at(108000); press(C.ID_MIX); release(C.ID_MIX); release(CLEAR)
    check(get(0x20, 46) == 7 and e.r8(C.CR) == C.ID_MIX, "after ~8 s the second press asks again (nothing changed)")
    at(108500); press(CLEAR); press(C.ID_MIX); release(C.ID_MIX); release(CLEAR)
    check(get(0x20, 46) == card[C.R0 + C.O20 + 46] and e.r8(C.CR) == 0, f"... and a press within the time does it ({get(0x20, 46)})")
    shift = e.r32(MGR + SHIFT_P0)
    e.set_p0(shift, 1); press(CLEAR); press(C.ID_FX); release(C.ID_FX); release(CLEAR); e.set_p0(shift, 0)
    check(e.r8(C.CR) == 0, "Shift + Clear + FX: as before (no question)")
    btn(T_S1); btn(V_NOTE)

    # ---- Mixer
    at(120000)
    setp(0x20, 46, 5); setp(0x20, 49, 6); setp(0x10, 1, 9); setp(0x10, 7 * 2 + 6, 3); setp(0x20, 0, 77)
    m0, m5 = mute(0), mute(5)
    set_mute(0, 1 - m0); set_mute(5, 1 - m5)
    dmf = card[C.R0 + C.ODR:]
    want_m = (card[0xCD64 + 2], card[0x1A274 + 1])
    ask(C.ID_MIX)
    got = (get(0x20, 46), get(0x20, 49), get(0x10, 1), get(0x10, 20))
    exp = (card[C.R0 + C.O20 + 46], card[C.R0 + C.O20 + 49], dmf[1], dmf[22 + 6])
    check(got == exp, f"Mixer: levels / pans of Synth 1, MIDI 2, Drum 1 level, Drum 3 pan = the file's ({got} / {exp})")
    check((mute(0), mute(5)) == want_m, f"... the mutes of Synth 1 and Drum 2 = the file's ({(mute(0), mute(5))} / {want_m})")
    check(get(0x20, 0) == 77, "... a reverb send not touched")
    check(e.lock == 0, f"... the buffer lock balanced ({e.lock})")

    # ---- FX
    at(130000)
    setp(0x20, 0, 77); setp(0x20, 9, 1); setp(0x20, 29, 2); setp(0x20, 46, 3)
    e.uc.mem_write(rec + C.APPL, bytes([FS.APPL]))
    ask(C.ID_FX)
    got = (get(0x20, 0), get(0x20, 9), get(0x20, 29)); exp = tuple(card[C.R0 + C.O20 + i] for i in (0, 9, 29))
    check(got == exp and get(0x20, 46) == 3, f"FX: reverb send, reverb parameter, sidechain = the file's ({got} / {exp}); a level not touched")
    check(bytes(e.uc.mem_read(rec + C.TAILB, FS.B_END)) == mfx and e.r8(rec + C.APPL) == 0, "... fxsess' block in the record, «applied» cleared")

    # ---- Projects
    at(140000); sinks.clear()
    ask(C.ID_PROJ)
    pr = [s for s in sinks if s[0] == e.r32(XL.PROJ_OBJ + 0xC)]
    lflag = 0x40 if e.r8(p0(e.r32(XL.PROJ_OBJ + 0x1C))) == 0 else 0
    check(len(pr) == 1 and pr[0][1:] == (slot | lflag, 0, 0), f"Projects: the stock's load of slot {slot} ({[tuple(hex(x) for x in s) for s in pr]})")

    # ---- Note
    at(150000); btn(T_S1); btn(V_NOTE)
    p = e.r8(p0(e.r32(PR.NOBJ + 0x24))); b = base(T_S1, p)
    for st_ in range(8): e.uc.mem_write(b + 28 * st_, bytes([1, 7, 0, 0, 50 + st_, 6, 0, 100]))
    e.uc.mem_write(b + 0x387, b"\x02")
    before = bytes(e.uc.mem_read(b, PR.NLEN)); sinks.clear()
    ask(V_NOTE)
    cl = [s for s in sinks if s[1] == 2]
    now = bytes(e.uc.mem_read(b, PR.NLEN))
    check(len(cl) == 1 and cl[0][2:] == (p, T_S1), f"Note: the stock's clear of pattern {p}, Synth 1 ({[tuple(hex(x) for x in s) for s in cl]})")
    check(all(now[28 * s_] & 0x3F == 0 for s_ in range(32)) and now[0x387] == 0, f"... the steps empty, the play order 0 ({now[:8].hex()}, {now[0x387]})")
    check(bytes(e.uc.mem_read(U.DATA, PR.NLEN)) == before, "... undo's snapshot = the pattern before")
    at(151000); press(CLEAR); press(DUP); release(DUP); release(CLEAR)
    check(bytes(e.uc.mem_read(b, 0x388)) == before[:0x388], "... Clear + Duplicate brings it back")
    btn(14); view_m = e.r32(MGR + 0x6C); sinks.clear()
    press(CLEAR); press(V_NOTE); release(V_NOTE); release(CLEAR)
    check(e.r8(C.CR) != V_NOTE and not [s for s in sinks if s[1] == 2] and e.r32(MGR + 0x6C) != view_m, "Clear + Note in the Mixer: as before (no question)")

    # ---- Patterns
    at(160000); btn(T_S1); btn(V_NOTE)
    bs, bd = base(T_S1, 1), base(T_D1, 2)
    e.uc.mem_write(bs, bytes([1, 7, 0, 0, 61, 6, 0, 99])); e.uc.mem_write(bd, bytes([111] * 8))
    e.uc.mem_write(XL.XLR + XL.O_FL, b"\0"); e.uc.mem_write(M2.M2 + M2.O_FL, b"\0")
    ask(C.ID_PAT)
    check(bytes(e.uc.mem_read(bs, 0x388)) == bytes(card[bs - rec:bs - rec + 0x388]) and bytes(e.uc.mem_read(bd, 0x80)) == bytes(card[bd - rec:bd - rec + 0x80]),
          "Patterns: Synth 1 pattern 2 and Drum 1 pattern 3 = the file's")
    check(xlr(XL.O_FL)[0] & XL.F_LOAD and e.r8(M2.M2 + M2.O_FL) & M2.F_LOAD and xlr(XL.O_RQ)[0] == 0, "... the extra lanes and the Macros 2 lanes asked to load")
    check(e.lock == 0, f"... the buffer lock balanced ({e.lock})")

    # ---- refused
    at(170000)
    e.uc.mem_write(XL.XLR + XL.O_FL, b"\0"); e.uc.mem_write(XL.XLR + XL.O_NB, b"\x01")
    setp(0x20, 46, 5)
    ask(C.ID_MIX)
    fl = struct.unpack("<H", xlr(PR.O_FAIL, 2))[0]
    check(get(0x20, 46) == 5 and fl != 0, f"a new project never saved: refused (Save red, {fl}), nothing changed")
    print(f"{man.get('marker', '?')} CLRLOAD RESULT:", "ALL PASS" if fails == 0 else f"{fails} FAILURES")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(Path(sys.argv[1]).read_bytes(), json.loads(Path(sys.argv[2]).read_text())) else 0)
