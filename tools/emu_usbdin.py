"""usbmerge.use_din (issue #23): the USB In's short messages also to the MIDI Out, one routine with the USB merge.  The emulated firmware, through
the controller (Advanced Setup pads 23 / 24), the real LED task and the two posts (the DIN In's bl at 0x08021024, the USB In's at 0x08020F2A):
  * both posts go to c_usbin; off by default: a USB In note goes nowhere but the post;
  * pad 24 = on: bit 5 of gmdrum's flags in both copies, the save asked; pad 24 green (dim while off), pad 23 still dim;
  * on: a USB In note / CC to the MIDI Out (port 1) and the Thru jack (port 2); in Filter only port 1; a DIN In note not to the USB (merge off);
    the USB In's clock with Clock Tx on: not copied, with it off: copied;
  * pad 23 (the USB merge) on too: a DIN In note to the USB port only; a USB In note still to ports 1 / 2;
  * pad 24 again = off.

    python tools/emu_usbdin.py BUILD_DIR
"""
from __future__ import annotations
import gc, json, struct, sys
from pathlib import Path
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_LR, UC_ARM_REG_PC
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_gmdrum as EGM  # noqa: E402
import emu_sc42_6 as X  # noqa: E402
import midithru as MT  # noqa: E402
import usbmerge as U  # noqa: E402
import gmdrum as G  # noqa: E402
from thumb import bl as bl_enc  # noqa: E402

MSG = 0x2006E100


def main(d):
    d = Path(d); man = json.loads((d / "manifest.json").read_text()); raw = next(d.glob("*.bin")).read_bytes()
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    e = EGM.EG(raw, man)
    R = man["report"]
    post = int(R["usbmerge"]["labels"]["c_usbin"], 16)
    check(all(raw[s - 0x08010000:s - 0x08010000 + 4] == bl_enc(s, post) for s in (MT.POST_CALL, U.USB_POST)), "both posts go to c_usbin")
    ports = [e.r32(e.r32(e.r32(MT.ROUTER_PTR) + 0x14) + 4 * k) for k in range(3)]
    sent = []
    def skip(uc): uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1)
    def snd(uc, a, s, d_):
        p = uc.reg_read(UC_ARM_REG_R0)
        sent.append((ports.index(p) if p in ports else hex(p), bytes(uc.mem_read(uc.reg_read(UC_ARM_REG_R1), 3)))); skip(uc)
    e.uc.hook_add(UC_HOOK_CODE, snd, begin=MT.PORT_SEND, end=MT.PORT_SEND)
    e.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, d_: skip(uc), begin=MT.POST, end=MT.POST)
    def msg(port, b):
        sent.clear(); e.uc.mem_write(MSG, bytes(b) + bytes(4 - len(b)))
        e.call(post, 0x20000000, port, MSG, maxins=2_000_000); return list(sent)
    def clock_tx(on):
        v = e.r8(U.TX + 0x18); e.uc.mem_write(U.TX + 0x18, bytes([(v | U.CLOCK_TX) if on else (v & ~U.CLOCK_TX)]))
    def filt(on):
        e.call(MT.PARAM_WPTR, e.r32(e.r32(e.r32(MT.CTX_PTR)) + 0x54), 2, maxins=200000); a = e.uc.reg_read(UC_ARM_REG_R0)
        v = struct.unpack("<I", bytes(e.uc.mem_read(a, 4)))[0]; v = (v | 1 << 31) & ~(1 << 16) if on else v & ~(1 << 31)
        e.uc.mem_write(a, struct.pack("<I", v))
        e.call(MT.PARAM_GET, e.r32(e.r32(e.r32(MT.CTX_PTR)) + 0x54), 2, maxins=200000); a2 = e.uc.reg_read(UC_ARM_REG_R0)
        e.uc.mem_write(a2, struct.pack("<I", v))
    note = bytes([0x90, 60, 100])
    clock_tx(False)
    check(msg(0, note) == [], "off: a USB In note goes nowhere else")
    e.setup(True, adv=1); f0 = X.frame(e); e.unpend(); e.pad(U.PAD_DIN); f1 = X.frame(e)
    fl = [e.param(G.P0, c) for c in (0, 1)]
    check(all(p[1] == G.SIG and p[2] & U.F_DIN and not p[2] & U.F_USB for p in fl) and e.pending(), f"pad 24: on in both copies, the save asked ({[p.hex() for p in fl]})")
    check((f0[U.PAD_DIN], f1[U.PAD_DIN], f1[U.PAD_USB]) == (U.COL_OFF, U.COL_ON, U.COL_OFF), f"pad 24 dim / green, pad 23 dim ({f0[U.PAD_DIN]:#x}, {f1[U.PAD_DIN]:#x}, {f1[U.PAD_USB]:#x})")
    check(msg(0, note) == [(1, note), (2, note)], f"on: a USB In note to the MIDI Out and the Thru jack ({sent})")
    check(msg(0, [0xB3, 74, 20]) == [(1, bytes([0xB3, 74, 20])), (2, bytes([0xB3, 74, 20]))], "... a CC too")
    check(msg(MT.DIN_IN, note) == [], f"... a DIN In note not to the USB (merge off) ({sent})")
    clock_tx(True); check(msg(0, [0xF8]) == [], f"Clock Tx on: the USB In's clock not copied ({sent})")
    clock_tx(False); check(msg(0, [0xF8]) == [(1, bytes([0xF8, 0, 0])), (2, bytes([0xF8, 0, 0]))], f"Clock Tx off: copied ({sent})")
    filt(True); r = msg(0, note); filt(False)
    check(r == [(1, note)], f"Filter: the MIDI Out only ({r})")
    e.pad(U.PAD_USB)
    check(msg(MT.DIN_IN, note) == [(0, note)] and msg(0, note) == [(1, note), (2, note)], f"the USB merge on too: each its own way ({sent})")
    e.pad(U.PAD_DIN); fl = e.param(G.P0, 0)
    check(not fl[2] & U.F_DIN and fl[2] & U.F_USB and msg(0, note) == [], f"pad 24 again: off, the merge kept ({fl.hex()}, {sent})")
    print("RESULT:", "PASS" if not fails else f"{fails} FAIL")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)
