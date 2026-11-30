"""S752D: which parts of the DSP's shared memory and of the ARM's RAM does nobody write?  Read-only: the PC never writes the device.
The Circuit Tracks on USB with S752D installed, the MIDI ports free (close Components and the apps).

    python tools/sharedmap.py start [STATE]    snapshot A (right after switching on)
    (use the device a while: play patterns, every own-synth engine (FM poly, granular, wavetable, sample), Synth 1 / 2 morph, Sample Rec + the
     captured loop, the Glitch, a big pack load, project loads, Save, an SD app session ...)
    python tools/sharedmap.py end [STATE]      snapshot B, the map printed (A vs B)
    (switch off, switch on, nothing else)
    python tools/sharedmap.py boot [STATE]     snapshot C after the power cycle: blocks that are noise (a few bits differ from A) = never written

Shared memory: $030000-$037FFF (32 Kwords, both DSP cores; rdiag.DSPX24 through the sampler's block copy, 24-bit words), blocks of 256 words.
ARM RAM: 0x20000000-0x2004FFFF (all 320 KB: DTCM + SRAM1 + SRAM2, rdiag mem), blocks of 256 bytes; 0xA5 = a FreeRTOS stack never used that
deep.  Each run is tagged with its zone (the 4486 init table at 0x0805B7B8 and the heap pointers at 0x20002B40..0x20002B48): .data, no-init,
.bss, heap (allocated at boot, never freed), ours (0x20044E58-0x2004FDFF), MSP stack.  Candidates from userx14's dumps (stock objects at
zero in both): 0x2000B404-0x2000C3DF, 0x20011873-0x20011B20, 0x20038860-0x20038C47.
Block verdicts: CHANGED (A != B: in use); STACK-FILL (RAM, all 0xA5 in A and B); ZERO (zero in A and B: cleared at boot or unused, not
decided by this); NOISE (A == B, but C differs from A by a few bits per word: power-on content, never written); STATIC (A == B == C, not zero:
written at boot, tables or state); STABLE (A == B, no C yet).
S752D2 (sentinels; it writes the DSP's shared memory, never the card or the flash):
    python tools/sharedmap.py fill [STATE]     copy pack sample data (Y:$5A0000..) over FILL (the ranges S752D left at zero) and read it back (F)
    (use the device a long while, as above)
    python tools/sharedmap.py check [STATE]    read FILL again: KEPT blocks = nobody wrote them; also prints how many words of F were zero (weak)
STATE defaults to build/sharedmap.json; a .txt with the map is written next to it.
"""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctremote as CR  # noqa: E402

SH_LO, SH_HI, SH_BLK = 0x030000, 0x038000, 256
DT_LO, DT_HI, DT_BLK = 0x20000000, 0x20050000, 256
ZONES = ((0x20000000, ".data"), (0x200033F4, "no-init"), (0x20003D04, ".bss"), (0x20006A54, "heap"), (0x20044E58, "ours"),
         (0x2004FE00, "MSP stack"))
FILL = ((0x031000, 0x035700), (0x035800, 0x037000))                 # S752D's zero ranges, clear of the core-1 lists (they reached $030BFF; a sentinel there locked the device)
SRC = 0x5A0000                                                     # the pack's samples (Y; $580000.. can be silence, or empty while a pack loads)
CANDIDATES = ((0x2000B404, 0x2000C3DF), (0x20011873, 0x20011B20), (0x20038860, 0x20038C47))


def zone(a): return [n for lo, n in ZONES if a >= lo][-1]


def read_shared(L):
    out, a, t0 = [], SH_LO, time.time()
    while a < SH_HI:
        k = min(CR.NX24, SH_HI - a)
        d = CR.dec_dspx24(L.ask(lambda s, a=a, k=k: CR.req_dspx(s, a, k), 8))
        if d["status"]: raise SystemExit(f"dspx status {d['status']} at {a:#x} (3 = a copy busy, 4 = timeout)")
        if len(d["words"]) != k: raise SystemExit(f"dspx at {a:#x}: {len(d['words'])} words, not {k}: is S752D installed?")
        out += d["words"]; a += k
        if (a - SH_LO) % 0x1000 == 0: print(f"  shared {a:#08x} ({time.time() - t0:.0f} s)", end="\r")
    print(f"  shared memory: {len(out)} words in {time.time() - t0:.0f} s          ")
    return out


def read_ram(L):
    out, a, t0 = b"", DT_LO, time.time()
    while a < DT_HI:
        d = CR.dec_mem(L.ask(lambda s, a=a: CR.req_mem(s, a, CR.NMAX), 2))
        if d["status"]: raise SystemExit(f"mem status {d['status']} at {a:#x}")
        out += d["data"]; a += len(d["data"])
        if (a - DT_LO) % 0x4000 == 0: print(f"  RAM {a:#010x} ({time.time() - t0:.0f} s)", end="\r")
    print(f"  ARM RAM: {len(out)} bytes in {time.time() - t0:.0f} s")
    return out


def snap(L):
    p = CR.dec_ping(L.ask(CR.req_ping, 1))
    if not (p["version"] - 0x35D8) & 0x2000:                       # rdiag adds its flags to VERSION = 0x35D8 (not an OR)
        raise SystemExit(f"rdiag version {p['version']:#x} has no 24-bit dspx: install S752D")
    return dict(t=time.strftime("%Y-%m-%d %H:%M:%S"), shared=read_shared(L), ram=read_ram(L).hex())


def fill(L):
    p = CR.dec_ping(L.ask(CR.req_ping, 1))
    if not (p["version"] - 0x35D8) & 0x4000: raise SystemExit(f"rdiag version {p['version']:#x} has no dcopy: install S752D2")
    for lo, hi in FILL:
        a = lo
        while a < hi:
            n = min(CR.NCOPY, hi - a)
            d = CR.dec_rchk(L.ask(lambda s, a=a, n=n: CR.req_dcopy(s, SRC + (a - SH_LO), a, n), 21))
            if d["status"]: raise SystemExit(f"dcopy status {d['status']} at {a:#x} (3 = a copy busy, 4 = timeout)")
            a += n
    print("  filled", ", ".join(f"{lo:#08x}-{hi - 1:#08x}" for lo, hi in FILL))
    sh = read_shared(L)
    z = sum(1 for lo, hi in FILL for w in sh[lo - SH_LO:hi - SH_LO] if w == 0); n = sum(hi - lo for lo, hi in FILL)
    print(f"  {z} of {n} filled words are zero" + ("  ** the source was empty (a pack still loading?): fill again later **" if z > n // 4 else ""))
    return dict(t=time.strftime("%Y-%m-%d %H:%M:%S"), shared=sh)


def fill_report(st):
    F, G = st["F"], st.get("G")
    lines = [f"F {F['t']}" + (f"  G {G['t']}" if G else "  (no G: run 'check' after using the device)")]
    if not G: return "\n".join(lines)
    tot = {}
    for lo, hi in FILL:
        run = None
        for o in list(range(lo - SH_LO, hi - SH_LO, SH_BLK)) + [None]:
            if o is not None:
                f, g = F["shared"][o:o + SH_BLK], G["shared"][o:o + SH_BLK]
                n = sum(1 for x, y in zip(f, g) if x != y); z = f.count(0)
                v = "KEPT" if n == 0 else "OVERWRITTEN"
                if v == "KEPT" and z > SH_BLK // 2: v = "KEPT(weak)"
                tot[v] = tot.get(v, 0) + SH_BLK
            if run and (o is None or v != run[1]):
                lines.append(f"   {SH_LO + run[0]:#08x}-{SH_LO + run[2] + SH_BLK - 1:#08x}  {run[1]:<12} {run[3]}"); run = None
            if o is None: break
            det = f"{n} words differ" if n else (f"{z} zero in F" if z else "")
            if run is None: run = [o, v, o, det]
            else: run[2] = o
    lines.insert(1, "   " + ", ".join(f"{v} {n} words" for v, n in sorted(tot.items())))
    return "\n".join(lines)


def bits(a, b): return bin(a ^ b).count("1")


def classify(A, B, C, blk, unit_bits, fill=None):
    """lists of units (ints) -> [(offset, verdict, detail)] per block"""
    out = []
    for o in range(0, len(A), blk):
        a, b = A[o:o + blk], B[o:o + blk]
        c = C[o:o + blk] if C else None
        if a != b:
            n = sum(1 for x, y in zip(a, b) if x != y)
            out.append((o, "CHANGED", f"{n} of {blk} differ A/B"))
        elif fill is not None and all(x == fill for x in a):
            out.append((o, "STACK-FILL", ""))
        elif not any(a):
            out.append((o, "ZERO", "" if c is None or not any(c) else "(C not zero)"))
        elif c is None:
            out.append((o, "STABLE", ""))
        elif c == a:
            out.append((o, "STATIC", ""))
        else:
            fb = sum(bits(x, y) for x, y in zip(a, c)); nw = sum(1 for x, y in zip(a, c) if x != y)
            v = "NOISE" if fb <= blk * unit_bits * 0.25 else "REWRITTEN"
            out.append((o, v, f"C: {nw} units, {fb} bits differ"))
    return out


def report(st):
    A, B = st.get("A"), st.get("B")
    if not (A and B): return "need start and end"
    C = st.get("C")
    lines = [f"A {A['t']}  B {B['t']}" + (f"  C {C['t']}" if C else "  (no C: run 'boot' after a power cycle)")]
    for name, lo, blk, unit_bits, get, fill, step in (
            ("DSP shared memory (words)", SH_LO, SH_BLK, 24, lambda s: s["shared"], None, 1),
            ("ARM RAM (bytes)", DT_LO, DT_BLK, 8, lambda s: list(bytes.fromhex(s["ram"])), 0xA5, 1)):
        res = classify(get(A), get(B), get(C) if C else None, blk, unit_bits, fill)
        lines.append(f"\n== {name}: {len(res)} blocks of {blk}")
        tot = {}
        for o, v, _ in res: tot[v] = tot.get(v, 0) + blk
        lines.append("   " + ", ".join(f"{v} {n}" for v, n in sorted(tot.items())))
        run = None
        for o, v, det in res + [(None, None, None)]:
            if run and (v != run[1]):
                z = f"  [{zone(lo + run[0])}]" if lo == DT_LO else ""
                lines.append(f"   {lo + run[0]:#010x}-{lo + run[2] + blk - 1:#010x}  {run[1]:<10} {run[3]}{z}")
                run = None
            if v is None: break
            if run is None: run = [o, v, o, det]
            else: run[2] = o
        if lo == DT_LO:
            lines.append("   candidates (stock objects at zero in userx14's dumps):")
            for c0, c1 in CANDIDATES:
                vs = [v for o, v, _ in res if lo + o + blk > c0 and lo + o <= c1]
                lines.append(f"     {c0:#010x}-{c1:#010x}  " + ", ".join(sorted(set(vs))))
    return "\n".join(lines)


def main(a):
    cmd = a[0] if a else ""
    st_p = Path(a[1]) if len(a) > 1 else Path(__file__).resolve().parents[1] / "build/sharedmap.json"
    if cmd not in ("start", "end", "boot", "report", "fill", "check"): raise SystemExit(__doc__)
    if cmd in ("fill", "check"):
        st = json.loads(st_p.read_text()) if st_p.exists() else {}
        L = CR.Link()
        try:
            if cmd == "fill": st["F"] = fill(L); st.pop("G", None)
            else:
                if "F" not in st: raise SystemExit("run 'fill' first")
                st["G"] = dict(t=time.strftime("%Y-%m-%d %H:%M:%S"), shared=read_shared(L))
        finally: L.close()
        st_p.parent.mkdir(parents=True, exist_ok=True); st_p.write_text(json.dumps(st))
        r = fill_report(st); print(r); st_p.with_name(st_p.stem + "_fill.txt").write_text(r, encoding="utf-8")
        return
    st = json.loads(st_p.read_text()) if st_p.exists() and cmd != "start" else {}
    if cmd != "report":
        L = CR.Link()
        try: st[{"start": "A", "end": "B", "boot": "C"}[cmd]] = snap(L)
        finally: L.close()
        st_p.parent.mkdir(parents=True, exist_ok=True); st_p.write_text(json.dumps(st))
    if "B" in st:
        r = report(st); print(r); st_p.with_suffix(".txt").write_text(r, encoding="utf-8")
    else:
        print(f"snapshot A saved in {st_p}; use the device, then: python tools/sharedmap.py end")


if __name__ == "__main__":
    main(sys.argv[1:])
