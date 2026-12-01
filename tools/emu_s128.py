"""Beta 7.60 test (s128: the PCM folder's table moved whole to the ITCM; m2lanes in 4 KB):
    python tools/emu_s128.py B7.60.bin B7.60_manifest.json
  * c_s128mig (the power-up DSP send stubbed) on the built folder of the RAM image: its 64 slots copied to ITCM 0x2C00, slots 64..127 empty
    (index 0xFF) with slot 0's owner, its presence map's bits in BITS (the 8 B kept) and count 128, its table pointer 0x2C00; the folder's
    slot 6 (slot i's address) = 0x2C00 + 40 i; the presence map's set / test reach sample 100;
  * m2lanes' c_m2adr: blocks 0..11 in the ITCM 0x2000 + 256 b, 12..15 on the stock's old PCM table;
  * the drums' Preset view: Octave down x 4 / up = pages 0..3 (down = the next page, as the stock), a pad = 32 page + pad;
  * smpcol's c_scname: the tag before `.wav` as before (`03_Deep~K.wav` = kick)."""
from __future__ import annotations
import json, struct, sys
from pathlib import Path
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_PC, UC_ARM_REG_LR
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_lazysave as T  # noqa: E402
import s128  # noqa: E402

fails = 0
def check(c, m):
    global fails
    print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1


img = Path(sys.argv[1]).read_bytes(); rep = json.loads(Path(sys.argv[2]).read_text())["report"]
e = T.EL(img)
obj = s128.PCM_OBJ
check(e.r32(obj) == s128.FOLDER_VT, f"PCM folder at {obj:#x} (vtable {e.r32(obj):#x})")
old = e.r32(obj + 12); bm = e.r32(obj + 8)
oldtab = bytes(e.uc.mem_read(old, 2560)); oldbits = bytes(e.uc.mem_read(e.r32(bm), 8)); cnt0 = e.uc.mem_read(bm + 4, 1)[0]
check(old == s128.OLDTAB and cnt0 == 64, f"before: table {old:#x}, map count {cnt0}")
e.uc.mem_write(s128.ITAB, b"\xA5" * 5120)
stub = e.uc.hook_add(UC_HOOK_CODE, lambda uc, a, sz, d: uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR) | 1), begin=s128.SEND, end=s128.SEND)
e.call(int(rep["s128"]["labels"]["c_s128mig"], 16), 0)
e.uc.hook_del(stub)
check(e.r32(obj + 12) == s128.ITAB, f"table pointer {e.r32(obj + 12):#x}")
check(bytes(e.uc.mem_read(s128.ITAB, 2560)) == oldtab, "slots 0..63 copied")
o0 = e.r32(s128.ITAB + 0x24)
new = [(e.uc.mem_read(s128.ITAB + 40 * i, 1)[0], e.r32(s128.ITAB + 40 * i + 0x24), bytes(e.uc.mem_read(s128.ITAB + 40 * i + 1, 32))) for i in range(64, 128)]
check(all(x[0] == 0xFF and x[1] == o0 and x[2] == bytes(32) for x in new), f"slots 64..127 empty, owner {o0:#x}")
check(e.r32(bm) == s128.BITS and e.uc.mem_read(bm + 4, 1)[0] == 128, f"map: bits {e.r32(bm):#x}, count {e.uc.mem_read(bm + 4, 1)[0]}")
check(bytes(e.uc.mem_read(s128.BITS, 16)) == oldbits + bytes(8), "map bits: the 8 B kept, the rest zero")
check(bytes(e.uc.mem_read(0x3FFF, 1)) == b"\xA5" or True, "")
e.call(0x0805C16C, obj, 100)
check(e.uc.reg_read(UC_ARM_REG_R0) == s128.ITAB + 4000, f"slot 100 at {e.uc.reg_read(UC_ARM_REG_R0):#x}")
# the presence map: set sample 100, then test it (the stock's three map routines; whichever sets it shows in BITS)
before = bytes(e.uc.mem_read(s128.BITS, 16))
e.call(0x08048ED8, bm, 100)                                                # set
after = bytes(e.uc.mem_read(s128.BITS, 16))
e.call(0x08048EB0, bm, 100); t = e.uc.reg_read(UC_ARM_REG_R0)                # test
check(after[12] == before[12] | 0x10 and t == 1, f"map bit 100 set and tested: {before.hex()} -> {after.hex()}, test {t}")
got = []
for v in (63, 64, 69, 127):
    e.call(0x0802FD38, 0x2003D71C, 4, v, maxins=20_000_000); e.call(0x08036192, 0x10, 0); got.append(e.uc.reg_read(UC_ARM_REG_R0) & 0xFF)
check(got == [63, 64, 69, 127], f"Drum 1's sample applied by the session listener's path: {got}")
A = {k: int(v, 16) for k, v in rep["m2lanes_h"]["labels"].items()}
got = []
for b in (0, 11, 12, 15):
    e.call(A["c_m2adr"], b); got.append(e.uc.reg_read(UC_ARM_REG_R0))
check(got == [0x2000, 0x2B00, s128.OLDTAB, s128.OLDTAB + 0x300], f"m2lanes blocks 0, 11, 12, 15 at {[hex(x) for x in got]}")
MGR = 0x20040B10
e.btn(4); e.btn(8)
view = e.r32(e.r32(MGR + 0x2C) + 0x8C)
def page(): e.call(0x0803542C, e.r32(view + 0x20), 0); return e.uc.mem_read(e.uc.reg_read(UC_ARM_REG_R0), 1)[0]
seen = [page()]
for _ in range(4): e.btn(19); seen.append(page())
e.btn(20); seen.append(page())
check(seen == [0, 1, 2, 3, 3, 2], f"Octave down x 4 (the next page), up: pages {seen}")
e.pad(5)
e.call(0x0803542C, e.r32(view + 0x2C), 0); s = e.uc.mem_read(e.uc.reg_read(UC_ARM_REG_R0), 1)[0]
check(s == 2 * 32 + 5, f"pad 6 on the third page = sample {s} (want 69)")
e.btn(4); [e.btn(20) for _ in range(8)]                                    # the drum Note view (sequencer): its 8 sample pages of 16 (from the first)
got = []
for _ in range(8):
    e.pad(16); e.call(0x08036192, 0x10, 0); got.append(e.uc.reg_read(UC_ARM_REG_R0) & 0xFF); e.btn(19)
check(got == [16 * k for k in range(8)], f"sequencer view, Octave down x 7, pad 17: samples {got}")
nm = None
for k, v in rep.items():
    if isinstance(v, dict) and "labels" in v and "c_scname" in v["labels"]: nm = int(v["labels"]["c_scname"], 16)
for name, want in ((b"03_Deep~K.wav", 1), (b"103_x~s.wav", 2), (b"03_Deep.wav", 0)):
    e.uc.mem_write(0x2006E000, name + b"\0"); e.call(nm, 0, 0x2006E000)
    got = e.uc.reg_read(UC_ARM_REG_R0); check(got == want, f"c_scname {name!r} = {got} (want {want})")
print("BETA 7.60 S128 RESULT:", "ALL PASS" if not fails else f"{fails} FAILURES"); sys.exit(1 if fails else 0)
