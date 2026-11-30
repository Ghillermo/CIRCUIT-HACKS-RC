"""S759D: the own synth's poly state read live over USB (rdiag DSPX: core 0's X / Y words; nothing written) — for the «MIDI 2 in poly = one high
pitch on all voices» report (2026-11-30).

    python tools/polydump.py [OUT.json]        prints both tracks side by side and saves the raw words

Read: the OSC1 / OSC2 blocks (X:$3900 + 48 t, X:$3960 + 48 t), the voice records (X:$3E60 + 168 t + 28 v), the scratch (X:$3FE4..), the records'
DSP-only extensions (Y:$3C00 + the same offsets), the note table TINC (X:$5000, 129 words), the mailboxes (X:$3B80 / $3BB0)."""
from __future__ import annotations
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctremote as CR  # noqa: E402


def words(L, space, addr, n):
    out = []
    while n > 0:
        k = min(n, CR.NR)
        d = CR.dec_dspr(L.ask(lambda s, a=addr, k=k: CR.req_dspr(s, space, a, k), 3))
        if d["status"]: raise SystemExit(f"status {d['status']} at {'XY'[space]}:${addr:x}")
        out += d["words"]; addr += k; n -= k
    return out


AREAS = [("osc1", 0, 0x3900, 96), ("osc2", 0, 0x3960, 96), ("recs", 0, 0x3E60, 0x1A0), ("ext", 1, 0x3C00, 0x150), ("tinc", 0, 0x5000, 129),
         ("mbox", 0, 0x3B80, 0x60)]
REC_NAMES = {}


def main(argv):
    L = CR.Link()
    try:
        got = {name: words(L, sp, a, n) for name, sp, a, n in AREAS}
    finally:
        L.close()
    s = lambda v: v - (1 << 24) if v & 0x800000 else v
    print("OSC1 block          MIDI 1     MIDI 2")
    for i in range(48):
        a, b = got["osc1"][i], got["osc1"][48 + i]
        if a or b: print(f"  +{i:2d}  {a:06x} {b:06x}")
    print("OSC2 block")
    for i in range(48):
        a, b = got["osc2"][i], got["osc2"][48 + i]
        if a or b: print(f"  +{i:2d}  {a:06x} {b:06x}")
    for t in (0, 1):
        print(f"records, track {t} (X:${0x3E60 + 168 * t:04x})")
        for v in range(6):
            r = got["recs"][168 * t + 28 * v:168 * t + 28 * (v + 1)]
            e = got["ext"][168 * t + 28 * v:168 * t + 28 * (v + 1)]
            print(f"  v{v} X " + " ".join(f"{x:06x}" for x in r))
            print(f"     Y " + " ".join(f"{x:06x}" for x in e))
    print("scratch X:$3FE4..", " ".join(f"{x:06x}" for x in got["recs"][0x3FE4 - 0x3E60:0x3FE4 - 0x3E60 + 12]))
    print("TINC[36..96:12]", [f"{x:06x}" for x in got["tinc"][36:97:12]])
    out = Path(argv[0]) if argv else Path("build/polydump.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(got))
    print("saved", out)


if __name__ == "__main__":
    main(sys.argv[1:])
