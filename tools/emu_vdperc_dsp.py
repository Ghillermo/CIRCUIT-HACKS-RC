"""Alpha 7.55 DSP test (vcf21_dsp.use_vdperc): the VA-drum's wider pitch sweep, its click from the velocity, its metallic source.

    python tools/emu_vdperc_dsp.py NEW_DIR PREV_DIR        (PREV = Alpha 7.54)

vpre once a block on the interpreter (emu_glide_dsp's harness), MIDI 1, one voice, the chain neutral:
  * the oscillator engine with Env -> pitch: the increments as the previous build's (within the LSB the halved envelope loses), the ring too with no
    envelope depth; the VA-drum with no depth, no noise, velocity 0 (no click), a sine: bit for bit as before;
  * the VA-drum's pitch sweep: the offset in semitones at a hit = twice the previous build's;
  * the click: a hit at velocity 127 puts (127 / 128)^2 into OS2 + VD_CK, the noise level gets it (saturating), it falls to 0.45 a block;
    velocity 0: no click;
  * the metallic source (WAVE 126, one oscillator): the square's weight 0, the bank's weight = w / 3, the six phases step by 4 inc x r / 4 a
    sample, the ring sounds and differs from the previous build's (the pulse); with two oscillators: as before (no bank).
"""
from __future__ import annotations
import gc, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dspemu import run  # noqa: E402
from dsp_session import dsp_program  # noqa: E402
import emu_smstereo_dsp as S  # noqa: E402
from emu_masterfx_dsp import s24  # noqa: E402
import granular_dsp as GD  # noqa: E402
V = S.V
N, RING, OSB = S.N, S.RING, S.OSB
O2 = V.OS2B0 - OSB
CK, MW, MI, MP = O2 + V.VD_CK, O2 + V.MT_W, O2 + V.MT_I, O2 + V.MT_PH
REC, RS = V.PV_REC0, V.PV_RS


def gentabs():
    """the tables the DSP makes at its start (the harness starts at vpre), where these builds keep them (gentab.use_xtab + use_xtf)"""
    import gentab as G
    if not G.XTAB: G.use_xtab()
    if not G.XTF: G.use_xtf()
    t = G.tables()
    return ([('p', G.GEN_TATK, t["TATK"][1]), ('p', G.GEN_TDEC, t["TDEC"][1]), ('p', G.GEN_TEXP, t["TEXP"][1]),
             ('x', G.XT_TINC, t["TINC"][1]), ('x', G.XT_TLFO, t["TLFO"][1]), ('x', G.XT_TF, t["TF"][1])])


def main(new_dir, old_dir):
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    import poly as _PL
    gt = gentabs()
    progs = {}
    for name, d in (("new", new_dir), ("old", old_dir)):
        d = Path(d); im = next(d.glob("*.bin")).read_bytes(); mf = json.loads((d / "manifest.json").read_text())
        if name == "new": _PL.adopt(mf["report"])
        sp = dsp_program(im)
        progs[name] = ([int.from_bytes(sp[i:i + 3], 'big') for i in range(0, len(sp), 3)], int(mf["report"]["sc16"]["dsp_labels"]["vpre"], 16))
    check(len(progs["new"][0]) <= 0x3F4E, f"core 0's program ends at P:${len(progs['new'][0]):x} (the previous build: ${len(progs['old'][0]):x}; the tables at $3F4E)")

    def go(which, blocks, dflags=0, wave=0, envp=0, lrate=-64, vel=127, sus=100, note=60, poly=False):
        P, vpre = progs[which]
        blk = [0] * (2 * V.VBS)
        for k_, v_ in ((V.P_GAIN, 64), (V.P_DEC, 40), (V.P_SUS, sus), (V.P_REL, 40), (V.P_FXMOD, 64), (V.ACT, 2), (V.VEL, vel), (V.P_LRATE, lrate & 0xFFFFFF),
                       (V.NOTE, note), (V.GATE, 1), (V.GNEW, 1)):
            blk[k_] = v_
        osb = [0] * 144
        osb[2], osb[3], osb[5], osb[V.DFLAGS_OFF] = wave, 50, envp & 0xFFFFFF, dflags
        rec = [0] * (RS * V.PV_N)
        if poly:                                                                       # one voice record (poly's path)
            osb[O2 + V.PV_OFF] = REC; rec[V.PV_NOTE], rec[V.PV_TGT], rec[V.PV_TRIG] = note, 0x400000, 1
        outs, osbs, blks = [], [], []
        for _ in range(blocks):
            res, ran = run(P, vpre, mem=[('x', 0x3A, [N]), ('x', V.VB0, blk), ('x', V.FLAGS, [0]), ('y', V.RING_PTR, [RING]), ('y', RING, [0] * (2 * N)),
                                         ('x', OSB, osb), ('x', GD.RDOFS, [0x40]), ('x', GD.SOUT, [0] * 128), ('x', V.SIDE0, [0, 0]), ('x', REC, rec),
                                         ('y', V.PV_Y0, [0] * (RS * V.PV_N))] + gt,
                           dumps=[('x', V.VB0, 2 * V.VBS), ('y', RING, 2 * N), ('x', OSB, 144), ('x', REC, RS * V.PV_N)], regs_code=[], maxins=20_000_000)
            assert 'pc=00' in ran, ran
            blk, osb, rec = list(res[('x', V.VB0)]), list(res[('x', OSB)]), list(res[('x', REC)])
            outs.append(res[('y', RING)][0::2]); osbs.append(osb); blks.append(blk)
        gc.collect()
        return outs, osbs, blks

    # ---- the oscillator engine: the envelope -> pitch as before
    a_, ao, _ = go("new", 4, envp=40); b_, bo, _ = go("old", 4, envp=40)
    di = [abs(x[11] - y[11]) for x, y in zip(ao, bo)]
    check(max(di) <= max(4, max(y[11] for y in bo) >> 16), f"oscillator, Env -> pitch 40: the increments as before ({[x[11] for x in ao]} / {[y[11] for y in bo]})")
    a_, _, _ = go("new", 3); b_, _, _ = go("old", 3)
    check(a_ == b_ and any(any(x) for x in a_), "oscillator, no depth: the ring bit for bit")
    a_, _, _ = go("new", 3, dflags=4, vel=0); b_, _, _ = go("old", 3, dflags=4, vel=0)
    check(a_ == b_ and any(any(x) for x in a_), "VA-drum, sine, no depth / noise / click: the ring bit for bit")

    # ---- the sweep: twice the offset
    def st(o, base): return 12 * math.log2(o[11] / base)
    _, n0, _ = go("new", 1, dflags=4, vel=0); base = n0[0][11]
    _, n1, _ = go("new", 1, dflags=4, envp=20, vel=0); _, o1, _ = go("old", 1, dflags=4, envp=20, vel=0)
    sn, so = st(n1[0], base), st(o1[0], base)
    check(so > 1 and abs(sn - 2 * so) < 0.2, f"VA-drum, Env -> pitch 20 at a hit: {sn:.2f} semitones (the previous build: {so:.2f})")

    # ---- the click
    _, co, _ = go("new", 4, dflags=4, vel=127, lrate=-64)
    want0 = (127 << 16) * (127 << 16) * 2 >> 24
    cks = [s24(o[CK]) for o in co]; nls = [o[V.VD_NL] for o in co]
    check(abs(cks[0] - (want0 * 0x39999A * 2 >> 24)) <= 2 and all(abs(cks[i + 1] - (cks[i] * 0x39999A * 2 >> 24)) <= 2 for i in range(3)),
          f"velocity 127: the click {want0:#x} at the hit, x 0.45 a block ({[hex(c) for c in cks]})")
    check(nls[0] >= 0x7c0000 and nls[1] < nls[0] and nls[3] < nls[1], f"... into the noise level ({[hex(x) for x in nls]})")
    _, zo, _ = go("new", 2, dflags=4, vel=0, lrate=-64)
    check(all(o[V.VD_NL] == 0 for o in zo), f"velocity 0: no click ({[hex(o[V.VD_NL]) for o in zo]})")

    # ---- the metallic source
    mo, mm, _ = go("new", 3, dflags=4, wave=126, vel=0); po, _, _ = go("old", 3, dflags=4, wave=126, vel=0)
    o = mm[-1]
    inc4 = min(0x7fffff, o[11] * 4)
    ok_ph = True
    for k, r in enumerate(V.MT_R):
        step = (inc4 * min(0x7fffff, int(round(r / 4 * (1 << 23)))) * 2) >> 24
        ok_ph &= o[MP + k] == (3 * N * step) & 0xFFFFFF
    check(o[18] == 0 and abs(s24(o[MW]) - (0x7fffff * 0x2aaaab * 2 >> 24)) <= 0x100 and o[MI] == inc4, f"WAVE 126: the square's weight 0, the bank's {o[MW]:#x}, 4 inc {o[MI]:#x}")
    check(ok_ph, f"... the six phases step by 4 inc x r / 4 a sample ({[hex(o[MP + k]) for k in range(6)]})")
    check(mo != po and any(any(x) for x in mo), "... the ring sounds and differs from the previous build's pulse")
    do_, dm, _ = go("new", 2, dflags=6, wave=126, vel=0); dp, _, _ = go("old", 2, dflags=6, wave=126, vel=0)
    check(do_ == dp and dm[-1][MW] == 0, "two oscillators: as before, no bank")
    qo, _, _ = go("new", 3, dflags=4, wave=126, vel=0, poly=True); qp, _, _ = go("old", 3, dflags=4, wave=126, vel=0, poly=True)
    rn, _, _ = go("new", 3, dflags=4, wave=0, vel=0, poly=True); rp, _, _ = go("old", 3, dflags=4, wave=0, vel=0, poly=True)
    check(qo != qp and any(any(x) for x in qo) and rn == rp, "poly (one voice record): the metallic bank sounds; a sine as before, bit for bit")
    print("VDPERC DSP RESULT:", "ALL PASS" if fails == 0 else f"{fails} FAILURES")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)
