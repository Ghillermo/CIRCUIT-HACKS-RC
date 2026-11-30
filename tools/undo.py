"""Alpha 7.53 (the user, 2026-11-27: «1 and 2», undo «Merge with Clear + Duplicate»): undo of the last destructive edit of the pattern edited in a
track view, kept in the backup SRAM (lost at power-off; icache.use_bkpon enables it at reset, the drive class is never registered).

  * Snapshots (the pattern edited in the track view on the screen; not Sidechain): Clear pressed arms one, taken at the next pad or knob turned
    while Clear is held (Clear + steps / Clear + knob: the whole hold is one undo); Duplicate pressed without Clear (Duplicate + steps); Record
    pressed with recording off (the recording, recinst's Record + step); Shift + Play (quant).  Not the Pattern Settings view (Nudge, length,
    order: undone by hand; no room).  Heads: the controller's vtable slots 0 / 2 / 4 (pad, button, knob: in front of every chain).
  * Undo = patrev's first Clear + Duplicate (pb_a): when the snapshot is of that track and pattern and no project was loaded since (xlanes' load sum), it comes back by the stock's
    paste (through the shared 4 KB buffer: the backup SRAM is device memory) and the snapshot is spent; Duplicate blinks as before and a second
    Clear + Duplicate = the pattern from the card.  Kept as patrev keeps them: a note pattern's settings bytes 8..39 (project data); a drum
    pattern's bytes 4..39 stay (the paste skips them; drumpat's per-step data, which no snapshot gesture changes).  Not covered: MIDI 1 / 2's extra lanes (xlanes), the record's tail.

Backup SRAM: BUF 0x40024120 (after m2lanes' 32 B): + 0 "UND1", + 4 the key ((track | pattern << 8) ^ xlanes' sum of the last load), + 8 the arm flag, + 12 the
pattern (a note pattern 3 240 B, a drum pattern 1 704 B).  tabpack.use_more puts AFTAB after END."""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, b, b_cond, b_w, bl, cbz, cmp_imm, cmp_reg, ldr_imm, ldr_sp, ldrb_imm, ldrb_w, lsls_imm, lsrs_imm, mov_reg,  # noqa: E402
                   movs_imm, movt, movw, orrs_reg, pop_list, push_list, raw, str_imm, strb_imm, subs_imm8, subs_reg, h)
import packio as PK  # noqa: E402
import patrev as PR  # noqa: E402
import xlanes as XL  # noqa: E402

BUF = 0x40024120
O_KEY, O_ARM = 4, 8
DATA = BUF + 12
END = 0x40024DE0
SIG = 0x31444E55                                # "UND1"
assert DATA + PR.NLEN <= END
CTRL_VT, PS_VT = 0x0805A100, 0x0805AB4C
MGR = 0x20040B10
TRANSPORT = 0x20011034                          # p1 = recording
ID_CLEAR, ID_DUP, ID_REC, ID_PLAY = 23, 24, 16, 17
ON = False
Q2 = False                                      # (Alpha 7.56, use_q2)


def use_q2():
    """Alpha 7.56 (qz32: Shift + Play twice = the 32nd, then the 16th): Shift + Play takes no snapshot while quant's last press is still marked
    (its tail + 939 = 0xD1: Shift held since), so the undo of the second press = the pattern before the first."""
    global Q2
    Q2 = True


def use():
    global ON
    ON = True
    PR.UNDO = True


def arm_code(base, L, prev):
    a = Asm(base)
    E = a.emit
    def imm32(rd, v): E(movw, rd, v & 0xFFFF); E(movt, rd, (v >> 16) & 0xFFFF)
    def copyw(tag): E(bl, "c_uncp")                                                   # r0 = dst, r1 = src, r2 = words; clobbers r3
    TAIL = h(0xF85D) + h(0xEB04)                                                      # ldr.w lr, [sp], #4

    # ---- the heads: c_unpad / c_unknob (controller vtable slots 0 / 4), c_unps (Pattern Settings slot 0), c_unbtn (slot 2); keep r0-r3
    for nm, sub, key in (("c_unpad", "c_unarm", "pad"), ("c_unknob", "c_unarm", "knob"), ("c_unbtn", "c_unbt", "btn")):
        a.label(nm); E(push_list, [], lr=True); E(bl, sub); E(raw, TAIL); E(b_w, prev[key])

    # ---- c_uncp(r0 = dst, r1 = src, r2 = words): copy; clobbers r0-r3
    a.label("c_uncp")
    E(ldr_imm, 3, 1, 0); E(str_imm, 3, 0, 0); E(adds_imm8, 1, 4); E(adds_imm8, 0, 4); E(subs_imm8, 2, 1); E(b_cond, "c_uncp", "ne"); E(raw, h(0x4770))

    # ---- c_unkey(r0 = track, r1 = pattern) -> r0 = (track | pattern << 8) ^ xlanes' sum of the last project load; clobbers r1
    a.label("c_unkey")
    E(lsls_imm, 1, 1, 8); E(orrs_reg, 0, 1); imm32(1, XL.XLR); E(ldr_imm, 1, 1, XL.O_LSUM); E(raw, h(0x4048)); E(raw, h(0x4770))   # eors r0, r1; bx lr

    # ---- c_unraw(r0 = track, r1 = pattern) -> r0 = the pattern in RAM (0 none), r1 = its words; clobbers r2, r3
    a.label("c_unraw")
    E(push_list, [4], lr=True); E(mov_reg, 4, 0)
    E(bl, L["c_pcrule"]); E(cmp_imm, 0, 0); E(b_cond, "ur_x", "eq")
    E(subs_imm8, 0, 4)
    E(cmp_imm, 4, 4); E(b_cond, "ur_d", "hs")
    E(movw, 1, PR.N_SET); E(subs_reg, 0, 0, 1); E(movw, 1, PR.NLEN // 4); E(b, "ur_x")
    a.label("ur_d"); E(subs_imm8, 0, PR.D_SET); E(movw, 1, PR.DLEN // 4)
    a.label("ur_x"); E(pop_list, [4], pc=True)

    # ---- c_unarm(r0 = ctrl): armed and Clear held = the snapshot, once; keeps r0-r3
    a.label("c_unarm")
    E(push_list, [0, 1, 2, 3, 4], lr=True)
    imm32(4, BUF); E(ldrb_imm, 2, 4, O_ARM); E(cbz, "ua_x", 2)
    E(bl, L["c_pmheld"]); E(lsrs_imm, 0, 0, 1); E(b_cond, "ua_x", "cc")
    E(movs_imm, 2, 0); E(strb_imm, 2, 4, O_ARM)
    E(bl, "c_unsnap")
    a.label("ua_x"); E(pop_list, [0, 1, 2, 3, 4], pc=True)

    # ---- c_unbt(r0 = ctrl, r1 = id): Clear arms; Duplicate (no Clear), Record (recording off), Shift + Play snapshot; keeps r0-r3
    a.label("c_unbt")
    E(push_list, [0, 1, 2, 3], lr=True)
    E(cmp_imm, 1, ID_CLEAR); E(b_cond, "ub_c", "eq")
    E(cmp_imm, 1, ID_PLAY); E(b_cond, "ub_p", "eq")
    E(cmp_imm, 1, ID_REC); E(b_cond, "ub_d", "ne")
    imm32(0, TRANSPORT); E(movs_imm, 1, 1); E(bl, PK.PARAM_GET); E(ldrb_imm, 0, 0, 0); E(cbz, "ub_s", 0); E(b, "ub_x")   # recording off
    a.label("ub_d")
    E(cmp_imm, 1, ID_DUP); E(b_cond, "ub_x", "ne")
    E(bl, L["c_pmheld"]); E(lsrs_imm, 0, 0, 1); E(b_cond, "ub_x", "cs")                       # Clear held: patrev's undo
    a.label("ub_s"); E(bl, "c_unsnap")
    a.label("ub_x"); E(pop_list, [0, 1, 2, 3], pc=True)
    a.label("ub_c"); imm32(2, BUF); E(strb_imm, 1, 2, O_ARM); E(b, "ub_x")                    # armed (the id, not 0)
    if Q2:
        import quant as Q
        a.label("ub_p"); E(bl, L["c_shift"]); E(cmp_imm, 0, 0); E(b_cond, "ub_x", "eq")
        E(bl, L["c_qzt"]); E(cmp_imm, 0, 0); E(b_cond, "ub_s", "eq"); E(ldrb_w, 0, 0, Q.O_Q); E(cmp_imm, 0, Q.Q_DONE); E(b_cond, "ub_s", "ne"); E(b, "ub_x")
    else:
        a.label("ub_p"); E(bl, L["c_shift"]); E(cmp_imm, 0, 0); E(b_cond, "ub_s", "ne"); E(b, "ub_x")

    # ---- c_unsnap(): the pattern edited in the track view on the screen into the backup SRAM; keeps r0-r6
    a.label("c_unsnap")
    E(push_list, [0, 1, 2, 3, 4, 5, 6], lr=True)
    imm32(4, MGR); E(bl, L["c_prctx"]); E(cmp_imm, 0, 0); E(b_cond, "us_x", "ne")              # r4 = the object, r5 = track, r6 = pattern
    E(mov_reg, 0, 5); E(mov_reg, 1, 6); E(bl, "c_unraw"); E(cmp_imm, 0, 0); E(b_cond, "us_x", "eq")
    E(mov_reg, 2, 1); E(mov_reg, 1, 0); imm32(4, BUF)
    E(mov_reg, 0, 4); E(adds_imm8, 0, DATA - BUF); copyw("s")
    E(mov_reg, 0, 5); E(mov_reg, 1, 6); E(bl, "c_unkey"); E(str_imm, 0, 4, O_KEY)
    imm32(0, SIG); E(str_imm, 0, 4, 0)
    a.label("us_x"); E(pop_list, [0, 1, 2, 3, 4, 5, 6], pc=True)

    # ---- c_unrest (patrev's pb_a: r4 = the pattern object, r5 = track, r6 = pattern): the snapshot back when it is this one; keeps r0-r7
    a.label("c_unrest")
    E(push_list, [0, 1, 2, 3, 4, 5, 6, 7], lr=True)
    imm32(7, BUF); E(ldr_imm, 0, 7, 0); imm32(1, SIG); E(cmp_reg, 0, 1); E(b_cond, "ux_x", "ne")
    E(mov_reg, 0, 5); E(mov_reg, 1, 6); E(bl, "c_unkey"); E(ldr_imm, 1, 7, O_KEY); E(cmp_reg, 0, 1); E(b_cond, "ux_x", "ne")
    E(mov_reg, 0, 5); E(mov_reg, 1, 6); E(bl, "c_unraw"); E(cmp_imm, 0, 0); E(b_cond, "ux_x", "eq")
    E(push_list, [0, 1])                                                                      # the pattern in RAM, its words
    E(movs_imm, 0, 5); E(bl, PK.BUF_LOCK)
    E(ldr_sp, 2, 4); imm32(0, PK.BUF); E(mov_reg, 1, 7); E(adds_imm8, 1, DATA - BUF); copyw("r")   # the snapshot to the shared buffer
    E(pop_list, [0, 1])
    E(cmp_imm, 5, 4); E(b_cond, "ux_d", "hs")
    E(movw, 1, PR.N_SET + 8); E(raw, h(0x1841)); imm32(0, PK.BUF + PR.N_SET + 8); E(movs_imm, 2, 8); copyw("n")   # adds r1, r0, r1: its settings 8..39 stay
    E(mov_reg, 0, 4); imm32(1, PK.BUF); E(mov_reg, 2, 6); E(bl, PR.PASTE_N); E(b, "ux_u")
    a.label("ux_d")                                                                           # (a drum pattern's bytes 4..39 stay: the paste skips them)
    E(mov_reg, 0, 4); imm32(1, PK.BUF); E(mov_reg, 2, 6); E(bl, PR.PASTE_D)
    a.label("ux_u"); E(bl, PK.BUF_UNLOCK)
    E(movs_imm, 0, 0); E(str_imm, 0, 7, 0)                                                     # spent
    a.label("ux_x"); E(pop_list, [0, 1, 2, 3, 4, 5, 6, 7], pc=True)
    return a.assemble()


def install(img, report, base_addr):
    """At base_addr (dspz.add); heads: the controller's vtable slots 0 / 2 / 4, the Pattern Settings view's slot 0, patrev's pb_ux."""
    import ct_fw
    BASE = ct_fw.APP_BASE
    u = lambda a_: struct.unpack_from("<I", img, a_ - BASE)[0]
    lab = lambda m, k: int(report[m]["labels"][k], 16)
    L = dict(c_pmheld=lab("patmut", "c_pmheld"), c_shift=lab("sc15", "c_shift"),
             c_pcrule=lab("patchain", "c_pcrule"), c_curpack=lab("packio", "c_curpack"), c_prctx=lab("patrev", "c_prctx"))
    if Q2: L["c_qzt"] = lab("quant", "c_qzt")
    ux = lab("patrev", "pb_ux")
    assert bytes(img[ux - BASE:ux - BASE + 4]) == h(0x4770) + h(0xBF00), "patrev without use(): no pb_ux"
    prev = dict(pad=u(CTRL_VT) & ~1, btn=u(CTRL_VT + 8) & ~1, knob=u(CTRL_VT + 16) & ~1)
    assert (prev["pad"], prev["btn"], prev["knob"]) == (0x08033282, 0x08033320, 0x08033848), prev
    code, labels = arm_code(base_addr, L, prev)
    img += bytes([0xFF]) * (base_addr - BASE - len(img)) + code
    while len(img) % 4:
        img += bytes([0xFF])
    struct.pack_into("<I", img, CTRL_VT - BASE, labels["c_unpad"] | 1)
    struct.pack_into("<I", img, CTRL_VT + 8 - BASE, labels["c_unbtn"] | 1)
    struct.pack_into("<I", img, CTRL_VT + 16 - BASE, labels["c_unknob"] | 1)
    img[ux - BASE:ux - BASE + 4] = b_w(ux, labels["c_unrest"])
    return labels, code, prev
