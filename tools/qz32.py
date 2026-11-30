"""(Alpha 7.56, 2026-11-29; the user: «Change the shift+play behavior: one tap: quantize to 32nd (closest microstep 1 or 4). While shift is
maintained, a second press quantizes to the 16th») Shift + Play in two grades, over quant.py.

The micro steps of a step are 0..5 (the manual's 1..6); a 32nd = micro steps 0 and 3.
  * First Shift + Play (quant's tail + 939 not yet 0xD1, or another pattern): to the nearest 32nd: micro 1 -> 0, micro 2 -> 3, micro 4 -> 3,
    micro 5 -> micro 0 of the next step (quant's move: the same note there = dropped, a free unit, an empty step takes the probability; no
    room = its own step's 0); 0 and 3 stay.  A drum's single hit the same (a roll stays).
  * Shift still held, Play again (the same pattern: its settings' address, kept with a signature): the 16th of the original: the units / hits
    the first press moved 2 -> 3 go back to 2 (a mark per step in RAM), then quant's pass as before (1-2 -> 0, 3-5 -> next).  A third press = the
    16th again (nothing moves).  Shift let go (quant's LED task clears + 939) = the next press is a 32nd again.
How: a mode byte read at the entries of quant's c_qzstep / c_qzhit (their first 4 bytes = b.w here), set around quant's c_qzdo (the bl of
c_qzbtn).  Mode 1, a note step: the units mapped in place, those on 3 hidden from the step's mask while quant's step moves the micro 5 ones.
undo.use_q2(): the second press takes no new snapshot (one Shift hold = one undo).

RAM Q3 = 0x2004FB90 (40 B: + 0 the key = the pattern's settings address ^ SIGK, + 4 the mode, + 8..39 a mark per step); patscan's ring is
there too (a diagnostic, never in an alpha).  No card, no settings: a dead run (deadruns.add)."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, adds_reg, b, b_cond, b_w, bics_reg, bl, cbz, cmp_imm, cmp_reg, eors_reg, h, ldr_imm, ldrb_imm, ldrb_reg,  # noqa: E402
                   lsls_imm, lsrs_imm, mov_reg, movs_imm, movt, movw, orrs_reg, pop_list, push_list, raw, str_imm, strb_imm, strb_reg,
                   subs_imm8)
import quant as Q  # noqa: E402

Q3 = 0x2004FB90
O_KEY, O_MODE, O_MARK = 0, 4, 8
SIGK = 0x51335A00
PUSH47, MOV40, ADD401 = 0xB5F0, 0x4604, 0x1844


def arm_code(base, L, entry, part):
    a = Asm(base)
    E = a.emit
    def imm32(rd, v): E(movw, rd, v & 0xFFFF); E(movt, rd, (v >> 16) & 0xFFFF)

    if part == "hit": return hit_code(a, entry)

    # ---- c_q3do (quant's c_qzbtn, in place of its bl c_qzdo; r4 = the record's tail): the mode, then quant's pass
    a.label("c_q3do")
    E(push_list, [4, 5, 6, 7], lr=True)
    E(mov_reg, 7, 4); imm32(6, Q3)
    E(bl, L["c_pmtp"]); E(cmp_imm, 0, 7); E(b_cond, "qd_z", "hi")
    E(bl, L["c_pcrule"]); E(b, "qd_k")
    a.label("qd_z"); E(movs_imm, 0, 0)
    a.label("qd_k"); imm32(1, SIGK); E(eors_reg, 0, 1)                                             # r0 = the key
    E(raw, h(0xF897) + h(1 << 12 | Q.O_Q)); E(cmp_imm, 1, Q.Q_DONE); E(b_cond, "qd_1", "ne")   # ldrb.w r1, [r7, #939]: a press done, Shift held
    E(ldr_imm, 1, 6, O_KEY); E(cmp_reg, 1, 0); E(b_cond, "qd_1", "ne")
    E(movs_imm, 1, 2); E(b, "qd_r")                                                            # the second: the 16th
    a.label("qd_1"); E(str_imm, 0, 6, O_KEY)                                                   # the first: the 32nd, the marks cleared
    E(movs_imm, 1, 0); E(movs_imm, 2, 32)
    a.label("qd_c"); E(subs_imm8, 2, 1); E(adds_reg, 3, 6, 2); E(strb_imm, 1, 3, O_MARK); E(cmp_imm, 2, 0); E(b_cond, "qd_c", "ne")
    E(movs_imm, 1, 1)
    a.label("qd_r"); E(strb_imm, 1, 6, O_MODE)
    E(bl, L["c_qzdo"])
    E(movs_imm, 0, 0); E(strb_imm, 0, 6, O_MODE)
    E(pop_list, [4, 5, 6, 7], pc=True)

    # ---- c_q3st (quant's c_qzstep entry: r0 = the step, r1 = the next or 0; the caller's r5 = the step's index)
    a.label("c_q3st")
    E(push_list, [4, 5, 6, 7], lr=True)                                                        # = quant's own first instruction
    imm32(4, Q3); E(ldrb_imm, 6, 4, O_MODE)
    E(cmp_imm, 6, 1); E(b_cond, "st_32", "eq"); E(cmp_imm, 6, 2); E(b_cond, "st_o", "ne")
    E(adds_reg, 7, 4, 5); E(ldrb_imm, 6, 7, O_MARK); E(cbz, "st_o", 6)                          # the 16th: the marked units 3 -> 2
    E(movs_imm, 2, 0); E(strb_imm, 2, 7, O_MARK); E(movs_imm, 3, 0)
    a.label("rv_l"); E(mov_reg, 2, 6); E(raw, h(0x40DA)); E(lsls_imm, 2, 2, 31); E(b_cond, "rv_n", "pl")     # lsrs r2, r3
    E(lsls_imm, 2, 3, 2); E(adds_reg, 2, 2, 0); E(ldrb_imm, 7, 2, 6); E(cmp_imm, 7, 3); E(b_cond, "rv_n", "ne")
    E(movs_imm, 7, 2); E(strb_imm, 7, 2, 6)
    a.label("rv_n"); E(adds_imm8, 3, 1); E(cmp_imm, 3, 6); E(b_cond, "rv_l", "lo")
    a.label("st_o"); E(raw, h(MOV40)); E(b_w, entry["step"] + 4)                                # quant's own step
    a.label("st_32")                                                                           # the 32nd: r7 = hidden (bits 0-5) | marks << 8
    E(push_list, [0, 1]); E(movs_imm, 7, 0); E(movs_imm, 3, 0)
    a.label("n_l"); E(ldrb_imm, 6, 0, 0); E(raw, h(0x40DE)); E(lsls_imm, 6, 6, 31); E(b_cond, "n_n", "pl")   # lsrs r6, r3: unit u used
    E(lsls_imm, 2, 3, 2); E(adds_reg, 2, 2, 0); E(ldrb_imm, 6, 2, 6)                            # r2 + 6 = its micro step
    E(cmp_imm, 6, 1); E(b_cond, "n_2", "ne"); E(movs_imm, 6, 0); E(strb_imm, 6, 2, 6); E(b, "n_n")
    a.label("n_2"); E(cmp_imm, 6, 2); E(b_cond, "n_4", "ne")
    E(movs_imm, 6, 1); E(raw, h(0x409E)); E(lsls_imm, 6, 6, 8); E(orrs_reg, 7, 6); E(b, "n_s")  # lsls r6, r3: marked
    a.label("n_4"); E(cmp_imm, 6, 4); E(b_cond, "n_3", "ne")
    a.label("n_s"); E(movs_imm, 6, 3); E(strb_imm, 6, 2, 6); E(b, "n_h")
    a.label("n_3"); E(cmp_imm, 6, 3); E(b_cond, "n_n", "ne")
    a.label("n_h"); E(movs_imm, 6, 1); E(raw, h(0x409E)); E(orrs_reg, 7, 6)                    # on 3: hidden
    a.label("n_n"); E(adds_imm8, 3, 1); E(cmp_imm, 3, 6); E(b_cond, "n_l", "lo")
    E(lsrs_imm, 6, 7, 8); E(adds_reg, 1, 4, 5); E(strb_imm, 6, 1, O_MARK)
    E(lsls_imm, 7, 7, 26); E(lsrs_imm, 7, 7, 26)
    E(ldrb_imm, 6, 0, 0); E(bics_reg, 6, 7); E(strb_imm, 6, 0, 0); E(mov_reg, 5, 0)
    E(pop_list, [0, 1]); E(bl, "c_q3o")                                                        # quant's step moves the micro 5 ones
    E(ldrb_imm, 6, 5, 0); E(orrs_reg, 6, 7); E(strb_imm, 6, 5, 0)
    E(pop_list, [4, 5, 6, 7], pc=True)
    a.label("c_q3o"); E(raw, h(PUSH47) + h(MOV40)); E(b_w, entry["step"] + 4)
    return a.assemble()


def hit_code(a, entry):
    E = a.emit
    def imm32(rd, v): E(movw, rd, v & 0xFFFF); E(movt, rd, (v >> 16) & 0xFFFF)
    # ---- c_q3hit (quant's c_qzhit entry: r0 = the drum pattern, r1 = the step, r2 = the next or 0xFF)
    push, pop = entry["hpush"], entry["hpush"] ^ 0x0800
    a.label("c_q3hit")
    E(raw, h(push))                                                                            # = quant's own (r4-r6 at least)
    imm32(4, Q3); E(ldrb_imm, 5, 4, O_MODE)
    E(cmp_imm, 5, 1); E(b_cond, "h_32", "eq"); E(cmp_imm, 5, 2); E(b_cond, "h_o", "ne")
    E(adds_reg, 4, 4, 1); E(ldrb_imm, 5, 4, O_MARK); E(cbz, "h_o", 5)                          # the 16th: a marked hit 3 -> 2
    E(movs_imm, 5, 0); E(strb_imm, 5, 4, O_MARK)
    E(adds_reg, 4, 0, 1); E(movs_imm, 3, 0x60); E(ldrb_reg, 5, 4, 3); E(lsls_imm, 6, 5, 26); E(lsrs_imm, 6, 6, 26)
    E(cmp_imm, 6, 8); E(b_cond, "h_o", "ne")
    E(lsrs_imm, 5, 5, 6); E(lsls_imm, 5, 5, 6); E(adds_imm8, 5, 4); E(strb_reg, 5, 4, 3)
    a.label("h_o"); E(raw, h(ADD401)); E(b_w, entry["hit"] + 4)                                 # quant's own hit
    a.label("h_32")
    E(adds_reg, 4, 4, 1); E(adds_reg, 5, 0, 1); E(movs_imm, 3, 0x60); E(ldrb_reg, 6, 5, 3); E(lsls_imm, 6, 6, 26); E(lsrs_imm, 6, 6, 26)
    E(cmp_imm, 6, 32); E(b_cond, "h_o", "eq")                                                  # micro 5: quant moves it to the next step
    E(cmp_imm, 6, 2); E(b_cond, "h_0", "eq"); E(cmp_imm, 6, 16); E(b_cond, "h_3", "eq")
    E(cmp_imm, 6, 4); E(b_cond, "h_x", "ne")
    E(movs_imm, 6, 1); E(strb_imm, 6, 4, O_MARK)                                               # 2 -> 3: marked
    a.label("h_3"); E(movs_imm, 6, 8); E(b, "h_w")
    a.label("h_0"); E(movs_imm, 6, 1)
    a.label("h_w"); E(ldrb_reg, 4, 5, 3); E(lsrs_imm, 4, 4, 6); E(lsls_imm, 4, 4, 6); E(orrs_reg, 4, 6); E(strb_reg, 4, 5, 3)
    a.label("h_x"); E(raw, h(pop))
    return a.assemble()


def _entry(img, report):
    import ct_fw
    BASE = ct_fw.APP_BASE
    rd = lambda at, n: bytes(img[at - BASE:at - BASE + n])
    lab = lambda m, k: int(report[m]["labels"][k], 16)
    st, ht, do, bt = (lab("quant", k) for k in ("c_qzstep", "c_qzhit", "c_qzdo", "c_qzbtn"))
    return BASE, rd, lab, st, ht, do, bt


def _place(img, base_addr, code):
    import ct_fw
    img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code
    while len(img) % 4:
        img += bytes([0xFF])


def _put(img, report, at, data):
    import ct_fw
    import hole
    img[at - ct_fw.APP_BASE:at - ct_fw.APP_BASE + len(data)] = data; hole.rehash(img, report, at)


class Step:
    """The notes and the mode: c_q3do (quant's c_qzbtn bl), c_q3st (quant's c_qzstep entry)."""
    @staticmethod
    def install(img, report, base_addr):
        BASE, rd, lab, st, ht, do, bt = _entry(img, report)
        assert rd(st, 4) == h(PUSH47) + h(MOV40), f"quant's c_qzstep entry {rd(st, 4).hex()}"
        calls = [x for x in range(bt, bt + 0x40, 2) if rd(x, 4) == bl(x, do)]
        assert len(calls) == 1, [hex(x) for x in calls]
        L = dict(c_pmtp=lab("playmode", "c_pmtp"), c_pcrule=lab("patchain", "c_pcrule"), c_qzdo=do)
        code, labels = arm_code(base_addr, L, dict(step=st), "step")
        _place(img, base_addr, code)
        _put(img, report, st, b_w(st, labels["c_q3st"])); _put(img, report, calls[0], bl(calls[0], labels["c_q3do"]))
        return labels, code, dict(qzstep=st, call=calls[0])


class Hit:
    """The drums: c_q3hit (quant's c_qzhit entry)."""
    @staticmethod
    def install(img, report, base_addr):
        BASE, rd, lab, st, ht, do, bt = _entry(img, report)
        hp = int.from_bytes(rd(ht, 2), "little")
        assert hp in (0xB5F0, 0xB570) and rd(ht + 2, 2) == h(ADD401), f"quant's c_qzhit entry {rd(ht, 4).hex()}"
        code, labels = arm_code(base_addr, {}, dict(hit=ht, hpush=hp), "hit")
        _place(img, base_addr, code)
        _put(img, report, ht, b_w(ht, labels["c_q3hit"]))
        return labels, code, dict(qzhit=ht)


def add(img, report):
    """linein3.POST: the two parts in dead runs."""
    import deadruns
    deadruns.add(img, report, "qz32", Step)
    deadruns.add(img, report, "qz32h", Hit)
