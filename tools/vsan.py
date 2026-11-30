"""RC6.01 (the user, 2026-11-30: MIDI 2's own synth on one fixed high pitch; S759D / S6WD: its stored TUNE (code 17, a signed byte) was 127, out of
a bipolar knob's -64..63, brought back by every load of the project on pad 25 (projsyn: the engine's values are copied into the project every 256 ms,
so a bad live value got saved); the oscillator adds TUNE in semitones, every note went past the note table's end: one pitch whatever the note,
engine or patch; turning the knob put it back in range): a range check on the own synth's stored values 1..26.

c_vsan(r1 = code, r2 = value) -> r2: a bipolar code (BIP) outside -64..63 = 0, another code below 0 = 0, codes above 26 untouched (their
ranges depend on the engine: the granular's Shift + K3 is -64..63 on a unipolar code); clobbers r3 only.
  * mpatch's c_mpapply copies a patch's codes 1..26 (a slot, or projsyn's project sound = slot 0xFF): its `ldrb r2, [r5, r1]; strb r2, [r0, r3]`
    (ma_v + 4) -> bl c_mpsn (the same, through c_vsan);
  * vcf21's c_vstore (the morph, the lanes, the CC input, Shift + Preset): its `mov r5, r1; mov r6, r2` (+ 4) -> bl c_vstsn (the same, through c_vsan).
Three pieces in dead runs (linein3.POST)."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, b, b_cond, bl, cmp_imm, h, lsls_imm, mov_reg, movs_imm, movt, movw, pop_list, push_list, raw)  # noqa: E402

BIP = (1, 3, 4, 11, 12, 15, 17, 18, 21, 22, 23, 24, 25, 26)    # the bipolar codes 1..26 (c_vfromu of the RC6 image: 0 -> -64)
MASK = sum(1 << c for c in BIP)
MPA_OLD, VST_OLD = bytes.fromhex("6a5cc254"), bytes.fromhex("0d461646")


class _A:
    def __init__(self, base): self.a = Asm(base)
    def E(self, *x, **kw): self.a.emit(*x, **kw)
    def L(self, n): self.a.label(n)
    def done(self):
        import thumb
        saved, thumb.OUTLINE = thumb.OUTLINE, None
        try: return self.a.assemble()
        finally: thumb.OUTLINE = saved


def code_san(base, L):
    A = _A(base); E = A.E
    A.L("c_vsan")
    E(raw, h(0xB252))                                                          # sxtb r2, r2
    E(cmp_imm, 1, 26); E(b_cond, "vs_x", "hi")
    E(movw, 3, MASK & 0xFFFF); E(movt, 3, MASK >> 16); E(raw, h(0x40CB))       # lsrs r3, r1
    E(lsls_imm, 3, 3, 31); E(b_cond, "vs_u", "pl")
    E(mov_reg, 3, 2); E(adds_imm8, 3, 64); E(cmp_imm, 3, 127); E(b_cond, "vs_x", "ls")
    A.L("vs_z"); E(movs_imm, 2, 0); E(raw, h(0x4770))
    A.L("vs_u"); E(cmp_imm, 2, 0); E(b_cond, "vs_z", "lt")
    A.L("vs_x"); E(raw, h(0x4770))
    return A.a.assemble() if False else A.done()


def code_mp(base, L):
    A = _A(base); E = A.E
    A.L("c_mpsn")                                                              # (r5 = the buffer, r1 = the byte, r0 = the values, r3 = code - 1)
    E(raw, h(0x5C6A))                                                          # ldrb r2, [r5, r1]
    E(push_list, [1, 3], lr=True); E(raw, h(0x1C59))                           # adds r1, r3, #1
    E(bl, L["c_vsan"]); E(pop_list, [1, 3]); E(raw, h(0x54C2))                 # strb r2, [r0, r3]
    E(pop_list, [], pc=True)
    return A.done()


def code_st(base, L):
    A = _A(base); E = A.E
    A.L("c_vstsn")
    E(mov_reg, 5, 1); E(push_list, [], lr=True); E(bl, L["c_vsan"]); E(mov_reg, 6, 2); E(pop_list, [], pc=True)
    return A.done()


def _lab(report, m, k): return int(report[m]["labels"][k], 16)


def _part(fn, deps):
    class P:
        @staticmethod
        def install(img, report, base_addr):
            import ct_fw
            code, labels = fn(base_addr, {k: _lab(report, m, k) for k, m in deps.items()})
            img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code
            while len(img) % 4: img += bytes([0xFF])
            return labels, code, {}
    return P


def add(img, report):
    """linein3.POST: the three pieces, then the two call sites."""
    import ct_fw
    import deadruns
    from thumb import bl as bl_enc
    BASE = ct_fw.APP_BASE
    deadruns.add(img, report, "vsan", _part(code_san, {}))
    deadruns.add(img, report, "vsan_m", _part(code_mp, {"c_vsan": "vsan"}))
    deadruns.add(img, report, "vsan_s", _part(code_st, {"c_vsan": "vsan"}))
    for at, old, fn in ((_lab(report, "mpatch", "ma_v") + 4, MPA_OLD, _lab(report, "vsan_m", "c_mpsn")),
                        (_lab(report, "vcf20", "c_vstore") + 4, VST_OLD, _lab(report, "vsan_s", "c_vstsn"))):
        assert bytes(img[at - BASE:at - BASE + 4]) == old, (hex(at), bytes(img[at - BASE:at - BASE + 4]).hex())
        img[at - BASE:at - BASE + 4] = bl_enc(at, fn)
    report["vsan_sites"] = dict(mpapply=hex(_lab(report, "mpatch", "ma_v") + 4), vstore=hex(_lab(report, "vcf20", "c_vstore") + 4))
