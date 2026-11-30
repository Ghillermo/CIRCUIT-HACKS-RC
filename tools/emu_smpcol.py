"""Alpha 7.59 tests (tools/smpcol.py): drum sample colours from the name tag, on the RAM dump (the stock's PCM name table written as the device
holds it):
  * Drum Preset view: tagged samples = their category's dim colour, the selected one (tagged) white, untagged = the stock's;
  * a drum's Note view: a flip to a tagged sample = its bright colour, to an untagged one = the stock's rose 0x5F, a plain hit unchanged;
  * the storage task on another pack (its names in the table): no colours;
  * tag_of = the firmware's rule.

    python tools/emu_smpcol.py firmware/a7.59/circuittracks-4486-A7.59.bin firmware/a7.59/manifest.json
"""
from __future__ import annotations
import json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R4  # noqa: E402
from emu_sc35 import E35  # noqa: E402
from emu_sc05 import STOP  # noqa: E402
import packio as PK  # noqa: E402
import smpcol as S  # noqa: E402

MGR = 0x20040B10
TABLE = 0x2000F2C8


def main(img, man):
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    e = E35(img, man)
    press = lambda i: e.call(0x08033320, MGR, i, maxins=60_000_000)
    release = lambda i: e.call(0x0803381A, MGR, i, maxins=8_000_000)
    btn = lambda i: (press(i), release(i))
    def frame():
        e.uc.mem_write(0x2006F000, struct.pack("<4I", 0, 0, MGR, STOP | 1)); e.uc.reg_write(UC_ARM_REG_R4, MGR)
        e.call(0x08033B3E, maxins=200_000_000)
        return struct.unpack("<69H", bytes(e.uc.mem_read(e.r32(e.r32(MGR + 0x90)), 138)))
    def p0(store, k=0):
        e.call(PK.PARAM_GET, store, k, maxins=100000); return e.uc.reg_read(UC_ARM_REG_R0)
    def name(s, n): e.uc.mem_write(TABLE + 40 * s, bytes([s]) + n.encode().ljust(32, b"\0")[:32])
    cur = int(man["report"]["packio"]["labels"]["c_curpack"], 16)
    e.w32(PK.HAL_TICK, 100000)
    e.call(cur, maxins=100000); loaded = e.uc.reg_read(UC_ARM_REG_R0) & 0xFF
    sp = e.r32(S.CUR_PACK_PTR); e.uc.mem_write(sp, bytes([loaded]))                         # the names = the loaded pack's
    e.uc.mem_write(S.CA, bytes(range(8)))                                                    # garbage at power-up
    tags = {0: "~K", 1: "~s", 2: "~H", 3: "~x", 5: "~O", 6: "~Q", 7: "", 9: "~V"}
    for s in range(64): name(s, f"{s:02d}_Smp{s}{tags.get(s, '')}.wav")
    name(4, "04_LongName_______________~T.wav")                                              # 32 chars: no terminator
    # ---- Drum 1's Preset view
    btn(4); btn(8)
    v = e.r32(0x20040DB8 + 0x8C)
    sel = e.r8(p0(e.r32(v + 0x2C))); pg = e.r8(p0(e.r32(v + 0x20)))
    if pg != 0 or sel != 8:
        e.uc.mem_write(p0(e.r32(v + 0x20)), b"\0"); btn(8); btn(4); btn(8)
        sel = e.r8(p0(e.r32(v + 0x2C)))
    f = frame()
    base = struct.unpack("<H", bytes(e.uc.mem_read(v + 0x26, 2)))[0]
    pal = struct.unpack("<400H", img[0x08056464 - 0x08010000:0x08056464 - 0x08010000 + 800])
    want = []
    for s in range(32):
        c = S.tag_of(f"{s:02d}_Smp{s}{tags.get(s, '')}.wav") if s != 4 else S.tag_of("04_LongName_______________~T.wav")
        if s == sel: want.append(S.COLW if c else pal[base + 1])
        else: want.append(S.DIM[c] if c else pal[base + 2])
    print("    sel", sel, "pads", [hex(x) for x in f[:32]])
    check(list(f[:32]) == want, "Drum 1 Preset view: tagged = dim category colour, untagged = stock, the selected one as expected")
    name(sel, f"{sel:02d}_Sel~P.wav")
    check(frame()[sel] == S.COLW, "the selected sample, tagged = white")
    name(sel, f"{sel:02d}_Smp{sel}{tags.get(sel, '')}.wav")
    # ---- the names of another pack: no colours
    e.uc.mem_write(sp, bytes([(loaded + 3) & 0xFF]))
    f2 = frame()
    check(list(f2[:32]) == [pal[base + (1 if s == sel else 2)] for s in range(32)], "names of another pack (storage task elsewhere): the stock's colours")
    e.uc.mem_write(sp, bytes([loaded]))
    # ---- Drum 4 (on its page 2 in the dump)
    btn(7); btn(8)
    v2 = e.r32(0x20040DB8 + 0x8C + 12)
    pg2 = e.r8(p0(e.r32(v2 + 0x20))); sel2 = e.r8(p0(e.r32(v2 + 0x2C))); base2 = struct.unpack("<H", bytes(e.uc.mem_read(v2 + 0x26, 2)))[0]
    name(32 * pg2 + 3, f"{32 * pg2 + 3:02d}_Tom~T.wav")
    f3 = frame()
    exp = S.DIM[6] if 32 * pg2 + 3 != sel2 else S.COLW
    print("    drum 2 page", pg2, "sel", sel2, "pad 3", hex(f3[3]))
    check(f3[3] == exp, f"Drum 4's Preset view (page {pg2 + 1}): a tom on pad 4")
    # ---- Drum 1's Note view: flips
    btn(4); btn(9)
    st = e.r32(e.r32(0x200438DC + 0xC))
    e.call(0x080354FA, st, 0, maxins=100000); e.uc.mem_write(e.uc.reg_read(UC_ARM_REG_R0), bytes([100, 100, 100, 100])); e.call(0x080353C0, st, maxins=2_000_000)
    e.call(0x080354FA, st, 1, maxins=100000); e.uc.mem_write(e.uc.reg_read(UC_ARM_REG_R0), bytes([100, 100, 100, 100])); e.call(0x080353C0, st, maxins=2_000_000)
    e.call(0x080354FA, st, 24, maxins=100000); e.uc.mem_write(e.uc.reg_read(UC_ARM_REG_R0), bytes([0xFF, 5, 40, 2])); e.call(0x080353C0, st, maxins=2_000_000)
    e.call(0x080354FA, st, 25, maxins=100000); e.uc.mem_write(e.uc.reg_read(UC_ARM_REG_R0), bytes([7, 0xFF, 0xFF, 0xFF])); e.call(0x080353C0, st, maxins=2_000_000)
    f = frame()
    if not {0x13, 0x14} & set(f[:8]): btn(9); f = frame()
    print("    steps", [hex(x) for x in f[:8]])
    check(f[1] == S.BRIGHT[5] and f[3] == S.BRIGHT[4], "flip steps to tagged samples = their bright colour (open hat, hat)")
    check(f[2] == 0x5F and f[4] == 0x5F, "flip steps to untagged samples = the stock's rose")
    check(f[0] == 0x13 and f[5] == 0x13, "plain hits = the stock's")
    # ---- the rule
    check([S.tag_of(n) for n in ("03_Kick~k.wav", "03_Kick~K.WAV", "03_Kick~.wav", "~K.wav", "03_K~Kick.wav")] == [1, 1, 0, 1, 0], "tag_of")
    print(f"{man.get('marker', '?')} SMPCOL RESULT:", "ALL PASS" if fails == 0 else f"{fails} FAILURES")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(Path(sys.argv[1]).read_bytes(), json.loads(Path(sys.argv[2]).read_text())) else 0)
