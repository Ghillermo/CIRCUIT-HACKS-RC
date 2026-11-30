"""RC6.01 test (vsan): the own synth's stored values range-checked.
    python tools/emu_vsan.py R601.bin R601_manifest.json
c_vstore(track, code, value) with out-of-range values (bipolar 127 / -100, unipolar -3) and in-range ones, codes above 26 untouched; mpatch's
c_mpapply on a buffer holding TUNE = 127 (a project's saved sound): stored 0, the other codes as in the buffer."""
from __future__ import annotations
import gc, json, sys
from pathlib import Path
from unicorn.arm_const import UC_ARM_REG_R0
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_lazysave as T  # noqa: E402
import mpatch as MP  # noqa: E402
import packio as PK  # noqa: E402

fails = 0
def check(c, m):
    global fails
    print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1


img = Path(sys.argv[1]).read_bytes(); rep = json.loads(Path(sys.argv[2]).read_text())["report"]
L = rep["vcf20"]["labels"]; lab = lambda k: int(L[k], 16)
e = T.EL(img)
def addr(t, c): e.call(lab("c_vvaddr"), t, c); return e.uc.reg_read(UC_ARM_REG_R0)
def get(t, c): v = e.uc.mem_read(addr(t, c), 1)[0]; return v - 256 if v > 127 else v
def store(t, c, v): e.call(lab("c_vstore"), t, c, v & 0xFFFFFFFF, maxins=2_000_000)
for t, c, v, want in ((1, 17, 127, 0), (1, 17, -100, 0), (1, 17, 12, 12), (1, 17, -64, -64), (1, 17, 63, 63), (0, 19, -3, 0), (0, 19, 126, 126),
                      (1, 1, 100, 0), (1, 20, 90, 90), (1, 34, -20, -20), (1, 25, -1, -1)):
    store(t, c, v); g = get(t, c)
    check(g == want, f"c_vstore track {t} code {c} value {v}: stored {g} (want {want})")
buf = bytearray(e.uc.mem_read(PK.BUF, 64))
buf[0:4] = b"CTM1"; buf[4] = 0x03; buf[5] = 0
vals = {17: 127, 18: 5, 19: 84, 20: 50, 21: -10, 3: 70}
for c in range(1, 27): buf[5 + c] = (vals.get(c, 0)) & 0xFF
e.uc.mem_write(PK.BUF, bytes(buf))
e.call(int(rep["mpatch"]["labels"]["c_mpapply"], 16), 1, maxins=5_000_000)
got = {c: get(1, c) for c in vals}
check(got == {17: 0, 18: 5, 19: 84, 20: 50, 21: -10, 3: 0}, f"c_mpapply: {got} (TUNE 127 -> 0, code 3 = 70 -> 0, the rest as loaded)")
del e; gc.collect()
print("RC6.01 VSAN RESULT:", "ALL PASS" if not fails else f"{fails} FAILURES"); sys.exit(1 if fails else 0)
