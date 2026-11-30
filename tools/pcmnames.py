"""S758D: read the stock's PCM folder name table over USB (tools/rdiag mem reads; nothing written) - for the drum sample colours.

The PCM folder object (0x2000F2A8, vtable 0x0805B708): [+4] count of files found by the last scan, [+8] the presence bitmap object,
[+0xC] 64 entries of 40 B (byte 0 = slot, + 1 = the on-disk name, 32 B).  The storage task's current pack = [[0x20006914]] (byte + folder name).

    python tools/pcmnames.py            # the table now
    python tools/pcmnames.py --raw      # + the bitmap object's bytes
"""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctremote as CR  # noqa: E402

FOLDER = {"Sessions": 0x2000E58C, "Patches": 0x2000EFDC, "PCM": 0x2000F2A8, "meta": 0x2000FCF8}
CURPACK = 0x20006914


def mem(L, addr, n):
    out = b""
    while n > 0:
        d = CR.dec_mem(L.ask(lambda s, a=addr, k=min(n, CR.NMAX): CR.req_mem(s, a, k), 2))
        if d["status"]: raise SystemExit(f"status {d['status']} at {addr:#x}")
        out += d["data"]; addr += len(d["data"]); n -= len(d["data"])
    return out


def main(argv):
    L = CR.Link()
    try:
        cp = struct.unpack("<I", mem(L, CURPACK, 4))[0]
        c = mem(L, cp, 40)
        print(f"storage task's current pack: {c[0]}  {c[1:].split(b'\0')[0].decode('latin-1')!r}")
        for name in ("Sessions", "PCM"):
            o = FOLDER[name]
            hdr = mem(L, o, 0x18)
            vt, cnt, bm, tab = struct.unpack_from("<4I", hdr)
            print(f"\n{name}: object {o:#x} vtable {vt:#x} count {cnt} bitmap {bm:#x} table {tab:#x}")
            if "--raw" in argv: print("  bitmap object:", mem(L, bm, 16).hex(" "))
            n = 64 if name == "PCM" else 64
            t = mem(L, tab, 40 * n)
            for i in range(n):
                e = t[40 * i:40 * i + 40]
                nm = e[1:33].split(b"\0")[0].decode("latin-1")
                if name == "PCM" or not nm.endswith("_SESSION.ncs"):
                    print(f"  {i:2d} slot {e[0]:3d}  {nm}")
    finally:
        L.close()


if __name__ == "__main__":
    main(sys.argv[1:])
