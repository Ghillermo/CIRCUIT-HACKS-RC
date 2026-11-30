"""Read over USB (rdiag mem, any build with it: S759D, S6WD): projsyn's state and the loaded project's own-synth blocks (MIDI 1 / 2), and MIDI 2's
stored codes 17..20.   python tools/ysdump.py"""
from __future__ import annotations
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctremote as CR  # noqa: E402
import projsyn as Y  # noqa: E402


def mem(L, a, n):
    out = b""
    while n > 0:
        k = min(n, CR.NMAX); d = CR.dec_mem(L.ask(lambda s, a=a, k=k: CR.req_mem(s, a, k), 2)); out += d["data"][:k]; a += k; n -= k
    return out


L = CR.Link()
try:
    st = mem(L, Y.STR, 12)
    print(f"projsyn: VS {st[Y.O_VS]}  pending {st[Y.O_PEND]}  valid {st[Y.O_VALID]}  time {struct.unpack_from('<I', st, Y.O_T)[0]}  sig {st[8:12]!r}")
    rec = struct.unpack("<I", mem(L, Y.SESSION_OBJ + 0x14, 4))[0]
    print("record", hex(rec))
    for t in (0, 1):
        heads = []
        for k in range(Y.NBLK):
            o = rec + Y.AREA + Y.PSIZE * (8 * t + k) + Y.SET + Y.BYTE0
            b = mem(L, o, 4); heads.append(b[:2].hex())
        print(f"MIDI {t + 1} blocks (0xC6, {t}k expected):", heads)
    print("MIDI 2 codes 17-20 (TAIL + 0x2B):", [x - 256 if x > 127 else x for x in mem(L, 0x2003974C + 0x3D + 0x2B, 4)])
finally:
    L.close()
