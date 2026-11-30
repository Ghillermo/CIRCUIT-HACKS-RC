"""RC6 (the user, 2026-11-30: «can we add a blackbox to help users identify the high pitch?»; chosen: «Hold Save 2 s», «RC6 too»): a capture of the
own synth's voices for the stuck high pitch of MIDI 1 / 2 (one constant tone on every voice, whatever the notes, the engine or the patch; it goes
on after the pads are let go; Clear + the track stops it; not reproduced since).

Save held for 2 s (the black box's last breadcrumb = a press of Save, id 25, at least 2 s old, nothing after it) with nothing frozen: the black box
freezes with state 0x85 (= paintguard's: Save blinks violet until the app reads and clears it) and its two stack copies (STK1 + STK2, 560 B) are
replaced by the snapshot (the app's «Caja negra…» saves it; tools/bbread.py / the app show the tag):
    + 0    "HPS1"
    + 4    poly's track blocks (PY = 0x20046800: + 0 the voices' signature word, then 2 x 128 B: active, age counter, cursor, 6 voices x 12 B
           (note, velocity, state, age, TV, ...), the voices allowed, ...), 260 B
    + 264  the DSP's voice records, X:$3E75 + 28 k, k = 0..11 (MIDI 1's six, then MIDI 2's), 6 words each: NOTE, TGT, TRIG, SEEN, G, TV (the
           word << 8, as 0x08029344 reads it), 288 B
A tap of Save saves as always: the stock's save is not touched (a long press also starts it; cancel it or let it save).
The head of the DSP service chain (the main loop: it may read the DSP); in dead runs, after blackbox (linein3.POST)."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, push_list, pop_list, adds_imm8, adds_reg, b_cond, b_w, bl, cmp_imm, cmp_reg, h, ldr_imm, ldrb_imm, ldrh_imm, lsls_imm, lsrs_imm, mov_reg, movs_imm,  # noqa: E402
                   movt, movw, raw, str_imm, subs_imm8, subs_reg)
import blackbox as BX  # noqa: E402
import build_sc14 as S14  # noqa: E402
import mpatch as MP  # noqa: E402

ID_SAVE, HOLD_MS, STATE = 25, 2000, 0x85
TAG = 0x31535048                                              # "HPS1"
PY, PY_N = 0x20046800, 260
REC0, NREC, NF, RS = 0x3E60 + 21, 12, 6, 28
DSP_READ = 0x08029344
O_SNAP = BX.O.STK1
O_DSP = O_SNAP + 4 + PY_N
assert BX.O.STK1 + BX.N_STK1 == BX.O.STK2 and O_DSP + 4 * NREC * NF <= BX.O.STK2 + BX.N_STK2


def pushw(regs, lr=False): return h(0xE92D) + h(sum(1 << r for r in regs) | (1 << 14 if lr else 0))
def popw(regs, lr=False): return h(0xE8BD) + h(sum(1 << r for r in regs) | (1 << 14 if lr else 0))


class _A:
    def __init__(self, base): self.a = Asm(base)
    def E(self, *x, **kw): self.a.emit(*x, **kw)
    def L(self, n): self.a.label(n)
    def done(self):
        import thumb
        saved, thumb.OUTLINE = thumb.OUTLINE, None
        try: return self.a.assemble()
        finally: thumb.OUTLINE = saved
    def imm32(self, rd, v): self.E(movw, rd, v & 0xFFFF); self.E(movt, rd, (v >> 16) & 0xFFFF)


def code_head(base, L, prev):
    """head: c_hptick, the DSP service chain's head: c_hpdue -> c_hpcap."""
    A = _A(base); E = A.E
    A.L("c_hptick")
    E(raw, pushw([0, 1, 2, 3, 4, 5, 6, 7], lr=True))
    E(bl, L["c_hpdue"]); E(cmp_imm, 0, 0); E(b_cond, "ht_x", "eq"); E(bl, L["c_hpcap"])
    A.L("ht_x"); E(raw, popw([0, 1, 2, 3, 4, 5, 6, 7], lr=True)); E(b_w, prev)
    return A.done()


def code_due(base, L):
    """due: c_hpdue() -> r0 = 1: nothing frozen and the last breadcrumb a press of Save HOLD_MS old or more (c_hpdue2); clobbers r1-r3."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_hpdue")
    imm32(3, BX.BB); E(ldrb_imm, 0, 3, BX.O.ST); E(lsls_imm, 0, 0, 31); E(b_cond, "hd_n", "mi")            # frozen already
    E(ldrb_imm, 1, 3, BX.O.RI); E(subs_imm8, 1, 1); E(lsls_imm, 1, 1, 28); E(lsrs_imm, 1, 1, 25); E(adds_reg, 1, 1, 3)
    E(adds_imm8, 1, BX.O.RING); E(b_w, L["c_hpdue2"])                                                  # r1 = the last entry
    A.L("hd_n"); E(movs_imm, 0, 0); E(raw, h(0x4770))
    return A.done()


def code_due2(base, L):
    """due2: c_hpdue2(r1 = the ring's last entry) -> r0 = 1: a press of Save, HOLD_MS old or more."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_hpdue2")
    E(ldrh_imm, 0, 1, 4); E(movw, 2, ID_SAVE << 8 | BX.K_PRESS); E(cmp_reg, 0, 2); E(b_cond, "h2_n", "ne")
    E(ldr_imm, 0, 1, 0); imm32(2, BX.HAL_TICK); E(ldr_imm, 2, 2, 0); E(subs_reg, 2, 2, 0); E(movw, 0, HOLD_MS); E(cmp_reg, 2, 0)
    E(b_cond, "h2_n", "lo")
    E(movs_imm, 0, 1); E(raw, h(0x4770))
    A.L("h2_n"); E(movs_imm, 0, 0); E(raw, h(0x4770))
    return A.done()


def code_cap(base, L):
    """cap: c_hpcap: freeze (state 0x85), then c_hpsnap and c_hpdsp with r4 = BB."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_hpcap")
    E(push_list, [4], lr=True)
    E(movs_imm, 0, STATE); E(bl, L["c_bbfrz"])
    imm32(4, BX.BB); E(bl, L["c_hpsnap"]); E(bl, L["c_hpdsp"])
    E(pop_list, [4], pc=True)
    return A.done()


def code_snap(base, L):
    """snap: c_hpsnap (r4 = BB): the tag, then poly's blocks (tail call of c_bbcpy)."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_hpsnap")
    imm32(0, TAG); E(raw, h(0xF8C4) + h(O_SNAP))                                          # str.w r0, [r4, #O_SNAP]
    E(movw, 0, O_SNAP + 4); E(adds_reg, 0, 0, 4); imm32(1, PY); E(movw, 2, PY_N); E(b_w, L["c_bbcpy"])
    return A.done()


def code_dsp(base, L):
    """dsp: c_hpdsp (r4 = BB): the NREC records, c_hprec each, after poly's blocks."""
    A = _A(base); E = A.E
    A.L("c_hpdsp")
    E(push_list, [5, 6], lr=True)
    E(movw, 5, REC0); E(movw, 6, O_DSP); E(adds_reg, 6, 6, 4)
    A.L("hd_k"); E(bl, L["c_hprec"]); E(adds_imm8, 5, RS); E(movw, 0, REC0 + RS * NREC); E(cmp_reg, 5, 0); E(b_cond, "hd_k", "lo")
    E(pop_list, [5, 6], pc=True)
    return A.done()


def code_rec(base, L):
    """rec: c_hprec(r5 = the record's first field, r6 = the out) -> r6 past its NF words (X core 0, as 0x08029344 reads them)."""
    A = _A(base); E = A.E
    A.L("c_hprec")
    E(push_list, [7], lr=True); E(movs_imm, 7, 0)
    A.L("hr_f"); E(movs_imm, 0, 0); E(adds_reg, 1, 5, 7); E(bl, DSP_READ); E(str_imm, 0, 6, 0); E(adds_imm8, 6, 4); E(adds_imm8, 7, 1)
    E(cmp_imm, 7, NF); E(b_cond, "hr_f", "lo")
    E(pop_list, [7], pc=True)
    return A.done()


def _lab(report, m, k): return int(report[m]["labels"][k], 16)


def _place(img, base_addr, code):
    import ct_fw
    img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code
    while len(img) % 4: img += bytes([0xFF])


def _part(fn, deps):
    class P:
        @staticmethod
        def install(img, report, base_addr):
            code, labels = fn(base_addr, {k: _lab(report, m, k) for k, m in deps.items()})
            _place(img, base_addr, code)
            return labels, code, {}
    return P


class HEAD:
    @staticmethod
    def install(img, report, base_addr):
        import ct_fw
        BASE = ct_fw.APP_BASE
        prev = MP.bw_target(img, S14.SVC_HOOK, BASE)
        code, labels = code_head(base_addr, dict(c_hpdue=_lab(report, "hpbox_u", "c_hpdue"), c_hpcap=_lab(report, "hpbox_c", "c_hpcap")), prev)
        _place(img, base_addr, code)
        img[S14.SVC_HOOK - BASE:S14.SVC_HOOK - BASE + 4] = b_w(S14.SVC_HOOK, labels["c_hptick"])
        return labels, code, dict(svc=prev)


PARTS = (("hpbox_r", code_rec, {}), ("hpbox_d", code_dsp, {"c_hprec": "hpbox_r"}),
         ("hpbox_s", code_snap, {"c_bbcpy": "blackbox"}), ("hpbox_c", code_cap, {"c_bbfrz": "blackbox", "c_hpsnap": "hpbox_s", "c_hpdsp": "hpbox_d"}),
         ("hpbox_2", code_due2, {}), ("hpbox_u", code_due, {"c_hpdue2": "hpbox_2"}))
NAMES = tuple(p[0] for p in PARTS) + ("hpbox",)


def add(img, report):
    """linein3.POST: the parts in dead runs (each after the ones it calls), the head last."""
    import deadruns
    import thumb
    for name, fn, deps in PARTS: deadruns.add(img, report, name, _part(fn, deps))
    deadruns.add(img, report, "hpbox", HEAD)
    for name in NAMES:
        lst = " ".join(report[name]["listing"])
        assert not any(f"#{thumb.OUT_BASE + 4 * k:#x}" in lst for k in range(256)), name


def decode(raw):
    """bbread / the app: the snapshot in a black-box record (None if not one): poly's two tracks and the DSP records."""
    import struct
    o = BX.O.STK1
    if raw[BX.O.ST] != STATE or raw[o:o + 4] != b"HPS1": return None
    py = raw[o + 4:o + 4 + PY_N]
    tracks = []
    for t in range(2):
        b = py[4 + 128 * t:4 + 128 * (t + 1)]
        voices = [dict(note=b[4 + 12 * v], velocity=b[5 + 12 * v], state=b[6 + 12 * v], age=b[7 + 12 * v], raw=b[4 + 12 * v:16 + 12 * v].hex())
                  for v in range(6)]
        dsp = [dict(zip(("note", "target", "trig", "seen", "g", "tv"), (hex(w >> 8) for w in struct.unpack_from("<6I", raw, O_DSP + 4 * NF * (6 * t + v)))))
               for v in range(6)]
        tracks.append(dict(track=("MIDI 1", "MIDI 2")[t], head=b[:4].hex(), voices=voices, dsp=dsp, block=b.hex()))
    return dict(signature=py[:4].hex(), tracks=tracks)
