"""Read-only RAM snapshots over USB (rdiag mem): which ranges above the heap never change in real use (candidates for new RAM, then a sentinel test).
    python tools/ramsnap.py snap NAME            0x20044E58-0x2004FFFF -> build/ramsnap_NAME.bin
    python tools/ramsnap.py diff A B [C ...]     256-byte pieces: the same in every snapshot (and all 0x00 / all 0xFF / other) or changed"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctremote as CR  # noqa: E402

LO, HI = 0x20044E58, 0x20050000
OUT = Path(__file__).resolve().parents[1] / "build"


def snap(name):
    L = CR.Link(); data = bytearray()
    try:
        a = LO
        while a < HI:
            k = min(CR.NMAX, HI - a); d = CR.dec_mem(L.ask(lambda s, a=a, k=k: CR.req_mem(s, a, k), 2))
            if d["status"]: raise SystemExit(f"mem status {d['status']} at {a:#x}")
            data += d["data"][:k]; a += k
    finally:
        L.close()
    OUT.mkdir(exist_ok=True); (OUT / f"ramsnap_{name}.bin").write_bytes(data); print("saved", len(data), "B")


def diff(names):
    s = [(OUT / f"ramsnap_{n}.bin").read_bytes() for n in names]
    P = 256; runs = []; cur = None
    for o in range(0, len(s[0]), P):
        same = all(x[o:o + P] == s[0][o:o + P] for x in s)
        piece = s[0][o:o + P]
        kind = ("zero" if not any(piece) else "ff" if all(b == 0xFF for b in piece) else "const") if same else "chg"
        if cur and cur[2] == kind: cur[1] = o + P
        else:
            cur = [o, o + P, kind]; runs.append(cur)
    for a, b, k in runs:
        if k != "chg" or True: print(f"{LO + a:#010x}-{LO + b:#010x} {b - a:6d} {k}")


if __name__ == "__main__":
    (snap if sys.argv[1] == "snap" else lambda n: diff(sys.argv[2:]))(sys.argv[2] if sys.argv[1] == "snap" else None)
