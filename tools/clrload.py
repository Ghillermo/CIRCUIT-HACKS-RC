"""Alpha 7.57 (the user, 2026-11-30: «clear+Patterns: reload all project patterns. Clear + mixer: reload mixer state. clear+FX: reload fx state.
clear+project: restore saved project. clear+note: clear selected pattern on selected track (notes, automation, settings...)»; chosen: «Ask first»,
the Mixer = levels, pans, mutes; FX = the sends, reverb / delay, Master FX «+ sidechain»; Clear + Note «Everything»).

Every gesture asks first, as patrev's Clear + Duplicate: Clear held (not Shift) + the button = its LED blinks white ~5 s; Clear + the same button
again within that time = done.  Both presses are swallowed (the view does not change).  Refused (Save red 1.5 s, patrev's O_FAIL): a new project
never saved, a save in flight or kept by the delayed save, the extra lanes busy, a read that fails.  In the stock (A7.56 emulated) Clear + these
buttons only change the view.

  * Clear + Patterns (13): the 64 patterns read again from the loaded project's file, each by patrev's c_prdo (the stock's paste; a note pattern's
    settings bytes 8..39 stay: project data); then the MIDI 1 / 2 extra lanes (xlanes) and the Macros 2 lanes (m2lanes) read again, as after a load.
  * Clear + Mixer (14): from the file: the levels / pans (type 0x20 indices 46..53 = Synth 1 .. MIDI 2, type 0x10 indices 7 d + 1 / 7 d + 6 =
    Drum d) through the stock's setter (the MIDI input's path: the store, the DSP, MIDI out), the mutes (the Mixer's stores, p0 + commit, as the
    stock's «apply session»: Synth 1 / 2 at record 0xCD64 + 8 t + 2, MIDI 1 / 2 at 0x26CFC + 8 (t - 2) + 2, Drum d at 0x1A274 + d).
  * Clear + FX (15): type 0x20 indices 0..45 (reverb / delay sends and parameters, the sidechain of Synth 1 .. MIDI 2) through the setter, and
    fxsess' Master FX block (the record's tail + 128, "MFX1": the 20 knobs, the compressor): copied into the record and «applied» cleared, so the
    LED task applies it as after a load.  The Master FX slots (the lower row) stay.
  * Clear + Projects (26): the loaded project requested again (0x0803C68C([Projects + 0xC], slot | 0x40 when [Projects + 0x1C] p0 = 0), as the
    Projects view's pad does: the stock's own load and everything that hangs on it).
  * Clear + Note (9), in a view of a track (not Sidechain): undo's snapshot, then the stock's pattern clear (the Patterns view's Clear + pad:
    0x0803C68C([[Patterns + 0x34]], 2, pattern, track); its dispatcher's clear also empties the extra / Macros 2 lanes), the play order (a note
    pattern's settings byte 7) and drumpat's per-step bytes (a drum pattern's settings bytes 8..39).  Clear + Duplicate brings it back (undo).
    Elsewhere Clear + Note goes on as before.
Five parts: in the stock's dead runs (deadruns.add) io (c_crok, c_crrd, c_crset, c_crrb), mf (c_crmf), ui (the head of the button press) and led
(c_crled: patrev.use_crled's slot at the end of its LED head); in dspz's first gap act (c_crpat, c_crprj, c_crnote).
RAM 0x2004FBB8 (4 B): + 0 the button asked, + 1 the same ^ 0x5A, + 2 when (u16, 256 ms)."""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, adds_reg, b, b_cond, b_w, bl, cmp_imm, cmp_reg, eors_reg, h, ldr_imm, ldr_sp, ldrb_imm, ldrb_reg,  # noqa: E402
                   ldrb_w, ldrh_imm, lsls_imm, lsrs_imm, mov_reg, movs_imm, movt, movw, muls, orrs_reg, pop_list, push_list, raw, str_imm,
                   str_sp, strb_imm, strh_imm, sub_sp_imm, add_sp_imm, subs_imm8, subs_reg)
import packio as PK  # noqa: E402
import xlanes as XL  # noqa: E402
import patrev as PR  # noqa: E402
import savedefer as SDF  # noqa: E402
import m2lanes as M2  # noqa: E402
import fxsess as FS  # noqa: E402
import mpatch as MP  # noqa: E402

CR = 0x2004FBB8
PATFIX = False             # (Alpha 7.58) Clear + Patterns: each track's edited pattern reloaded last (the stock's paste makes it the edited one)


def use_patfix():
    global PATFIX
    PATFIX = True

ID_NOTE, ID_PAT, ID_MIX, ID_FX, ID_PROJ = 9, 13, 14, 15, 26
LIFE, CHK, COLW = 20, 0x5A, 0x01
MGR, CTX = 0x20040B10, 0x200069E4
PARAM_SET, SINK, WPTR, COMMIT = 0x08034D92, 0x0803C68C, 0x080354FA, 0x080353C0
MIX_VIEW, PAT_VIEW = 0x200447D4, 0x200441A8
R0 = 0x26CFC                                      # the file region read: the MIDI 1 / 2 track blocks .. fxsess' block
TAILB = 0x27024 + FS.BLK
RLEN = (TAILB + FS.B_END - R0 + 3) & ~3           # 964
R_SYN, R_DRM = RLEN, RLEN + 16                    # then Synth 1 / 2's blocks (0xCD64, 16 B), the drums' mutes (0x1A274, 4 B)
O20, ODR, OFX = 0x26FEE - R0, 0x26FBC - R0, TAILB - R0     # type 0x20's 54 values, the drums' 4 x 11, fxsess' block
APPL = 0x27024 + FS.S_APPL                        # fxsess: «applied» in the record
assert RLEN == 964 and O20 == 0x2F2 and ODR == 0x2C0 and OFX == 0x3A8 and FS.B_END == 27 and R_DRM + 4 <= PK.BUFSZ


def popw(regs, lr=False): return h(0xE8BD) + h(sum(1 << r for r in regs) | (1 << 14 if lr else 0))
def add_rsp(rd, imm): return h(0xA800 | rd << 8 | imm // 4)            # ADD Rd, SP, #imm
def ldr_reg(rt, rn, rm): return h(0x5800 | rm << 6 | rn << 3 | rt)


class _A:
    def __init__(self, base):
        self.a = Asm(base); self.n = 0
    def E(self, *x, **kw): self.a.emit(*x, **kw)
    def L(self, n): self.a.label(n)
    def done(self):                                # (linein3.POST: after outline.install, so nothing folded into its placeholders)
        import thumb
        saved, thumb.OUTLINE = thumb.OUTLINE, None
        try: return self.a.assemble()
        finally: thumb.OUTLINE = saved
    def imm32(self, rd, v): self.E(movw, rd, v & 0xFFFF); self.E(movt, rd, (v >> 16) & 0xFFFF)
    def bc(self, target, cond):                    # a conditional branch of any reach
        inv = {"eq": "ne", "ne": "eq", "hs": "lo", "lo": "hs", "cc": "cs", "cs": "cc", "hi": "ls", "ls": "hi"}
        self.n += 1; k = f"_c{self.n}"
        self.E(b_cond, k, inv[cond]); self.E(b, target); self.L(k)


def code_io(base, L):
    """Part io: c_crok, c_crrd, c_crset, c_crrb."""
    A = _A(base); E, imm32, bc = A.E, A.imm32, A.bc
    # ---- c_crok() -> r0 = 0 ok, 1 refused (new, the lanes busy, a save kept or in flight); clobbers r1-r3
    A.L("c_crok")
    E(push_list, [4], lr=True)
    E(bl, L["c_xlst"])
    E(ldrb_w, 1, 0, XL.O_NB); E(ldrb_imm, 2, 0, XL.O_FL); E(orrs_reg, 1, 2); E(ldrb_imm, 2, 0, XL.O_RQ); E(orrs_reg, 1, 2)
    E(cmp_imm, 1, 0); E(b_cond, "ok_f", "ne")
    imm32(0, SDF.RAM); E(ldr_imm, 1, 0, 0); imm32(2, SDF.SIG); E(cmp_reg, 1, 2); E(b_cond, "ok_m", "ne")
    E(ldrb_imm, 1, 0, 4); E(cmp_imm, 1, 0); E(b_cond, "ok_f", "ne")
    A.L("ok_m")
    imm32(0, XL.SESSION_OBJ); E(ldr_imm, 0, 0, 0x64); E(movs_imm, 1, 1); E(bl, PK.PARAM_GET); E(ldrb_imm, 0, 0, 0)
    E(cmp_imm, 0, 2); E(b_cond, "ok_f", "eq")
    E(movs_imm, 0, 0); E(pop_list, [4], pc=True)
    A.L("ok_f"); E(movs_imm, 0, 1); E(pop_list, [4], pc=True)

    # ---- c_crrd(r1 = offset in the file, r2 = dst, r3 = bytes) -> r0 = 0 read: the loaded project's file; keeps r1-r5.  Frame (28 B) as
    #      patrev's: [0] cb 0, [4] ctx 0, [8] &done, [12] done, [16..27] the item {KIND_SES, slot, pack}
    A.L("c_crrd")
    E(push_list, [1, 2, 3, 4, 5], lr=True); E(sub_sp_imm, 28)
    E(movs_imm, 0, 0)
    for o in (0, 4, 12, 20, 24): E(str_sp, 0, o)
    E(raw, add_rsp(0, 12)); E(str_sp, 0, 8)
    E(movs_imm, 0, XL.KIND_SES); E(str_sp, 0, 16)
    imm32(0, XL.PROJ_OBJ + 0x20); E(ldr_imm, 0, 0, 0); E(movs_imm, 1, 8); E(bl, PK.PARAM_GET); E(ldrb_imm, 0, 0, 0)
    E(raw, add_rsp(1, 20)); E(strb_imm, 0, 1, 0)
    E(bl, L["c_curpack"]); E(raw, add_rsp(1, 24)); E(strb_imm, 0, 1, 0)
    E(raw, add_rsp(0, 16)); E(ldr_sp, 1, 28); E(ldr_sp, 2, 32); E(ldr_sp, 3, 36); E(bl, PK.READ)
    E(add_sp_imm, 28); E(pop_list, [1, 2, 3, 4, 5], pc=True)

    # ---- c_crset(r1 = type, r2 = index, r3 = value): the stock's setter (the MIDI input's path)
    A.L("c_crset")
    imm32(0, CTX); E(ldr_imm, 0, 0, 0); E(ldr_imm, 0, 0, 0x10); E(ldr_imm, 0, 0, 0); E(adds_imm8, 0, 4); E(b_w, PARAM_SET)

    # ---- c_crrb() -> r0 = 0: the shared buffer locked and the file's regions in it; 1 refused (unlocked)
    A.L("c_crrb")
    E(push_list, [4], lr=True)
    E(bl, "c_crok"); E(cmp_imm, 0, 0); E(b_cond, "rb_f", "ne")
    E(movs_imm, 0, 5); E(bl, PK.BUF_LOCK)
    imm32(4, PK.BUF)
    for off, dst, n in ((R0, 0, RLEN), (0xCD64, R_SYN, 16), (0x1A274, R_DRM, 4)):
        imm32(1, off); E(movw, 2, dst); E(adds_reg, 2, 2, 4); E(movw, 3, n); E(bl, "c_crrd"); E(cmp_imm, 0, 0); E(b_cond, "rb_u", "ne")
    E(pop_list, [4], pc=True)
    A.L("rb_u"); E(bl, PK.BUF_UNLOCK)
    A.L("rb_f"); E(movs_imm, 0, 1); E(pop_list, [4], pc=True)
    return A.done()


def code_mf(base, L):
    """Part mf: c_crmf (Mixer / FX)."""
    A = _A(base); E, imm32, bc = A.E, A.imm32, A.bc
    # ---- c_crmf(r5 = 14 Mixer / 15 FX) -> r0 = 0 done, 1 refused
    A.L("c_crmf")
    E(push_list, [4, 5, 6, 7], lr=True)
    E(bl, L["c_crrb"]); E(cmp_imm, 0, 0); E(b_cond, "mf_f", "ne")
    imm32(6, PK.BUF)
    E(movw, 7, O20); E(adds_reg, 7, 7, 6)                                                  # r7 = type 0x20's values
    E(cmp_imm, 5, ID_MIX); bc("mf_fx", "ne")
    # the Mixer: levels / pans of Synth 1 .. MIDI 2 (type 0x20 46..53)
    E(movs_imm, 4, 46)
    A.L("mf_l"); E(ldrb_reg, 3, 7, 4); E(movs_imm, 1, 0x20); E(mov_reg, 2, 4); E(bl, L["c_crset"])
    E(adds_imm8, 4, 1); E(cmp_imm, 4, 54); E(b_cond, "mf_l", "lo")
    # the drums' levels / pans (type 0x10, 7 d + 1 / 7 d + 6)
    E(movs_imm, 4, 0); E(movw, 7, ODR); E(adds_reg, 7, 7, 6)
    A.L("mf_d")
    for k in (1, 6):
        E(lsls_imm, 2, 4, 3); E(subs_reg, 2, 2, 4); E(adds_imm8, 2, k); E(ldrb_imm, 3, 7, k); E(movs_imm, 1, 0x10); E(bl, L["c_crset"])
    E(adds_imm8, 7, 11); E(adds_imm8, 4, 1); E(cmp_imm, 4, 4); E(b_cond, "mf_d", "lo")
    # the mutes: the Mixer's stores [[view + 0x68] + [view + 0x60] t], p0 + commit
    E(movs_imm, 4, 0)
    A.L("mf_m")
    imm32(0, MIX_VIEW); E(ldr_imm, 1, 0, 0x60); E(muls, 1, 4); E(ldr_imm, 0, 0, 0x68); E(raw, ldr_reg(7, 0, 1))
    E(cmp_imm, 4, 4); E(b_cond, "mf_md", "hs")
    E(lsls_imm, 3, 4, 3); E(subs_imm8, 3, 14)                                              # MIDI 1 / 2: 8 (t - 2) + 2
    E(cmp_imm, 4, 2); E(b_cond, "mf_mg", "hs")
    E(movw, 2, R_SYN + 16); E(adds_reg, 3, 3, 2); E(b, "mf_mg")                           # Synth 1 / 2: R_SYN + 8 t + 2
    A.L("mf_md"); E(movw, 3, R_DRM - 4); E(adds_reg, 3, 3, 4)                             # Drum 1-4
    A.L("mf_mg"); E(ldrb_reg, 5, 6, 3)
    E(mov_reg, 0, 7); E(movs_imm, 1, 0); E(bl, WPTR); E(strb_imm, 5, 0, 0); E(mov_reg, 0, 7); E(bl, COMMIT)
    E(adds_imm8, 4, 1); E(cmp_imm, 4, 8); E(b_cond, "mf_m", "lo")
    E(b, "mf_ok")
    # FX: type 0x20 indices 0..45, then fxsess' block
    A.L("mf_fx")
    E(movs_imm, 4, 0)
    A.L("mf_x"); E(ldrb_reg, 3, 7, 4); E(movs_imm, 1, 0x20); E(mov_reg, 2, 4); E(bl, L["c_crset"])
    E(adds_imm8, 4, 1); E(cmp_imm, 4, 46); E(b_cond, "mf_x", "lo")
    E(movw, 7, OFX); E(adds_reg, 7, 7, 6); E(ldr_imm, 0, 7, 0); imm32(1, FS.MAGIC); E(cmp_reg, 0, 1); E(b_cond, "mf_ok", "ne")
    imm32(0, XL.SESSION_OBJ); E(ldr_imm, 5, 0, 0x14); imm32(1, TAILB); E(adds_reg, 1, 1, 5)
    E(movs_imm, 2, FS.B_END)
    A.L("mf_c"); E(ldrb_imm, 3, 7, 0); E(strb_imm, 3, 1, 0); E(adds_imm8, 7, 1); E(adds_imm8, 1, 1); E(subs_imm8, 2, 1); E(b_cond, "mf_c", "ne")
    imm32(1, APPL); E(adds_reg, 1, 1, 5); E(strb_imm, 2, 1, 0)                             # «applied» = 0 (r2 = 0)
    A.L("mf_ok"); E(bl, PK.BUF_UNLOCK); E(movs_imm, 0, 0); E(pop_list, [4, 5, 6, 7], pc=True)
    A.L("mf_f"); E(movs_imm, 0, 1); E(pop_list, [4, 5, 6, 7], pc=True)
    return A.done()


def code_act(base, L):
    """Part act: c_crpat (Patterns), c_crprj (Projects), c_crnote (Note)."""
    A = _A(base); E, imm32, bc = A.E, A.imm32, A.bc
    # ---- c_crpat() -> r0 = 0 done, 1 refused: the 64 patterns by patrev's c_prdo (r4 = the object, r5 = track, r6 = pattern, r7 = XLR)
    A.L("c_crpat")
    if PATFIX:
        # (the stock's paste makes the pasted pattern the edited one: each track's edited pattern goes last, so it stays edited; [sp] = it,
        # [sp + 4] = the count)
        E(push_list, [4, 5, 6, 7], lr=True); E(sub_sp_imm, 8)
        E(bl, L["c_xlst"]); E(mov_reg, 7, 0); E(movs_imm, 5, 0)
        A.L("cp_t"); E(mov_reg, 0, 5); E(bl, L["c_probj"]); E(mov_reg, 4, 0)
        E(movs_imm, 1, 0x24); E(cmp_imm, 5, 4); E(b_cond, "cp_e", "lo"); E(movs_imm, 1, 0x20)
        A.L("cp_e"); E(raw, ldr_reg(0, 4, 1)); E(movs_imm, 1, 0); E(bl, PK.PARAM_GET); E(ldrb_imm, 0, 0, 0); E(str_sp, 0, 0)
        E(movs_imm, 0, 0); E(str_sp, 0, 4)
        A.L("cp_p"); E(ldr_sp, 0, 0); E(ldr_sp, 1, 4); E(adds_reg, 0, 0, 1); E(adds_imm8, 0, 1); E(lsls_imm, 0, 0, 29); E(lsrs_imm, 6, 0, 29)
        E(bl, L["c_prdo"]); E(cmp_imm, 0, 0); bc("cp_x", "ne")
        E(movs_imm, 0, 0); E(strb_imm, 0, 7, XL.O_RQ)                                         # (all the lanes below, not one block)
        E(ldr_sp, 0, 4); E(adds_imm8, 0, 1); E(str_sp, 0, 4); E(cmp_imm, 0, 8); bc("cp_p", "lo")
        E(adds_imm8, 5, 1); E(cmp_imm, 5, 8); bc("cp_t", "lo")
    else:
        E(push_list, [4, 5, 6, 7], lr=True)
        E(bl, L["c_xlst"]); E(mov_reg, 7, 0); E(movs_imm, 5, 0)
        A.L("cp_t"); E(mov_reg, 0, 5); E(bl, L["c_probj"]); E(mov_reg, 4, 0); E(movs_imm, 6, 0)
        A.L("cp_p"); E(bl, L["c_prdo"]); E(cmp_imm, 0, 0); E(b_cond, "cp_x", "ne")
        E(movs_imm, 0, 0); E(strb_imm, 0, 7, XL.O_RQ)                                         # (all the lanes below, not one block)
        E(adds_imm8, 6, 1); E(cmp_imm, 6, 8); E(b_cond, "cp_p", "lo")
        E(adds_imm8, 5, 1); E(cmp_imm, 5, 8); E(b_cond, "cp_t", "lo")
    E(bl, L["c_xlsum"]); E(str_imm, 0, 7, XL.O_LSUM)                                      # the extra lanes: as xlanes' load head
    E(ldrb_imm, 0, 7, XL.O_FL); E(movs_imm, 1, XL.F_LOAD); E(orrs_reg, 0, 1); E(strb_imm, 0, 7, XL.O_FL); E(movs_imm, 0, 0); E(strb_imm, 0, 7, XL.O_TRY)
    imm32(4, M2.M2); E(strb_imm, 0, 4, M2.O_VAL); E(strb_imm, 0, 4, M2.O_TRY)              # the Macros 2 lanes: as m2lanes' load head
    E(bl, L["c_m2sum"]); E(str_imm, 0, 4, M2.O_LSUM)
    E(ldrb_imm, 0, 4, M2.O_FL); E(movs_imm, 1, M2.F_LOAD); E(orrs_reg, 0, 1); E(strb_imm, 0, 4, M2.O_FL)
    E(movs_imm, 0, 0)
    A.L("cp_x")
    if PATFIX: E(add_sp_imm, 8)
    E(pop_list, [4, 5, 6, 7], pc=True)

    # ---- c_crprj() -> r0: the loaded project requested again, as the Projects view's pad
    A.L("c_crprj")
    E(push_list, [4, 5], lr=True)
    E(bl, L["c_crok"]); E(cmp_imm, 0, 0); E(b_cond, "pj_x", "ne")
    imm32(4, XL.PROJ_OBJ)
    E(ldr_imm, 0, 4, 0x20); E(movs_imm, 1, 8); E(bl, PK.PARAM_GET); E(ldrb_imm, 5, 0, 0)
    E(ldr_imm, 0, 4, 0x1C); E(movs_imm, 1, 0); E(bl, PK.PARAM_GET); E(ldrb_imm, 0, 0, 0); E(cmp_imm, 0, 0); E(b_cond, "pj_n", "ne")
    E(adds_imm8, 5, 0x40)
    A.L("pj_n"); E(ldr_imm, 0, 4, 0xC); E(mov_reg, 1, 5); E(movs_imm, 2, 0); E(movs_imm, 3, 0); E(bl, SINK)
    E(movs_imm, 0, 0)
    A.L("pj_x"); E(pop_list, [4, 5], pc=True)

    # ---- c_crnote() -> r0 = 0: the pattern edited in the track view on the screen cleared (undo's snapshot first)
    A.L("c_crnote")
    E(push_list, [4, 5, 6], lr=True)
    imm32(4, MGR); E(bl, L["c_prctx"]); E(cmp_imm, 0, 0); E(b_cond, "cn_x", "ne")           # r5 = track, r6 = pattern
    E(bl, L["c_unsnap"])
    imm32(0, PAT_VIEW); E(ldr_imm, 0, 0, 0x34); E(ldr_imm, 0, 0, 0); E(movs_imm, 1, 2); E(mov_reg, 2, 6); E(mov_reg, 3, 5); E(bl, SINK)
    E(mov_reg, 0, 5); E(mov_reg, 1, 6); E(bl, L["c_pcrule"]); E(cmp_imm, 0, 0); E(b_cond, "cn_x", "eq")   # r0 = the settings + 4
    E(movs_imm, 1, 0)
    E(cmp_imm, 5, 4); E(b_cond, "cn_d", "hs")
    E(strb_imm, 1, 0, 3); E(b, "cn_x")                                                     # the play order (byte 7)
    A.L("cn_d"); E(movs_imm, 2, 8)                                                         # drumpat's bytes 8..39
    A.L("cn_z"); E(str_imm, 1, 0, 4); E(adds_imm8, 0, 4); E(subs_imm8, 2, 1); E(b_cond, "cn_z", "ne")
    A.L("cn_x"); E(movs_imm, 0, 0); E(pop_list, [4, 5, 6], pc=True)
    return A.done()


def code_ui(base, L, prev):
    """Part ui: c_crbtn (the outermost head of the button press), c_crled (patrev's LED slot)."""
    A = _A(base); E, imm32, bc = A.E, A.imm32, A.bc
    # ---- c_crbtn (ctrl, id): Clear + Note / Patterns / Mixer / FX / Projects = ask, then do
    A.L("c_crbtn")
    E(cmp_imm, 1, ID_PROJ); E(b_cond, "cb_g", "eq")
    E(cmp_imm, 1, ID_NOTE); E(b_cond, "cb_g", "eq")
    E(mov_reg, 2, 1); E(subs_imm8, 2, ID_PAT); E(cmp_imm, 2, 2); E(b_cond, "cb_g", "ls")
    E(b_w, prev["btn"])
    A.L("cb_g")
    E(push_list, [0, 1, 4, 5, 6, 7], lr=True); E(mov_reg, 4, 0); E(mov_reg, 5, 1)
    E(bl, L["c_pmheld"]); E(lsrs_imm, 0, 0, 1); E(b_cond, "cb_p", "cc")                     # Clear held
    E(bl, L["c_shift"]); E(cmp_imm, 0, 0); E(b_cond, "cb_p", "ne")                          # not Shift
    E(cmp_imm, 5, ID_NOTE); E(b_cond, "cb_a", "ne")
    E(bl, L["c_prctx"]); E(cmp_imm, 0, 0); E(b_cond, "cb_p", "ne"); E(movs_imm, 5, ID_NOTE)  # Note: only in a track view
    A.L("cb_a")
    imm32(7, CR); E(bl, L["c_prnow"]); E(mov_reg, 6, 0)
    E(ldrb_imm, 1, 7, 0); E(cmp_reg, 1, 5); E(b_cond, "cb_q", "ne")
    E(ldrb_imm, 1, 7, 1); E(eors_reg, 1, 5); E(cmp_imm, 1, CHK); E(b_cond, "cb_q", "ne")
    E(ldrh_imm, 1, 7, 2); E(subs_reg, 1, 6, 1); E(lsls_imm, 1, 1, 16); E(lsrs_imm, 1, 1, 16); E(cmp_imm, 1, LIFE); E(b_cond, "cb_q", "hs")
    E(movs_imm, 0, 0); E(strb_imm, 0, 7, 0)                                                 # confirmed
    E(cmp_imm, 5, ID_PAT); E(b_cond, "cb_1", "ne"); E(bl, L["c_crpat"]); E(b, "cb_r")
    A.L("cb_1"); E(cmp_imm, 5, ID_PROJ); E(b_cond, "cb_2", "ne"); E(bl, L["c_crprj"]); E(b, "cb_r")
    A.L("cb_2"); E(cmp_imm, 5, ID_NOTE); E(b_cond, "cb_3", "ne"); E(bl, L["c_crnote"]); E(b, "cb_r")
    A.L("cb_3"); E(bl, L["c_crmf"])
    A.L("cb_r"); E(cmp_imm, 0, 0); E(b_cond, "cb_x", "eq")
    E(bl, L["c_xlst"]); E(mov_reg, 7, 0); E(bl, L["c_prnow"]); E(cmp_imm, 0, 0); E(b_cond, "cb_n", "ne"); E(movs_imm, 0, 1)   # refused: Save red
    A.L("cb_n"); E(strh_imm, 0, 7, PR.O_FAIL); E(b, "cb_x")
    A.L("cb_q"); E(strb_imm, 5, 7, 0); E(movs_imm, 1, CHK); E(eors_reg, 1, 5); E(strb_imm, 1, 7, 1); E(strh_imm, 6, 7, 2)   # asked
    A.L("cb_x"); E(pop_list, [0, 1, 4, 5, 6, 7], pc=True)                                  # swallowed
    A.L("cb_p"); E(raw, popw([0, 1, 4, 5, 6, 7], lr=True)); E(b_w, prev["btn"])

    return A.done()


def code_led(base, L):
    """Part led: c_crled."""
    A = _A(base); E, imm32 = A.E, A.imm32
    # ---- c_crled (patrev's LED head, after the chain: r5 = the frame + 2 x 56): the button asked blinks white; clobbers r0-r3
    A.L("c_crled")
    E(push_list, [], lr=True)
    imm32(3, CR); E(ldrb_imm, 2, 3, 0); E(cmp_imm, 2, 0); E(b_cond, "cl_x", "eq")
    E(ldrb_imm, 0, 3, 1); E(eors_reg, 0, 2); E(cmp_imm, 0, CHK); E(b_cond, "cl_x", "ne")
    E(bl, L["c_prnow"]); E(ldrh_imm, 1, 3, 2); E(subs_reg, 1, 0, 1); E(lsls_imm, 1, 1, 16); E(lsrs_imm, 1, 1, 16); E(cmp_imm, 1, LIFE)
    E(b_cond, "cl_b", "lo")
    E(movs_imm, 0, 0); E(strb_imm, 0, 3, 0); E(b, "cl_x")                                   # expired
    A.L("cl_b")
    imm32(0, PK.HAL_TICK); E(ldr_imm, 0, 0, 0); E(lsls_imm, 0, 0, 24); E(lsrs_imm, 0, 0, 31)   # (ms >> 7) & 1
    E(movs_imm, 1, COLW); E(cmp_imm, 0, 0); E(b_cond, "cl_w", "eq"); E(movs_imm, 1, 0)
    A.L("cl_w"); E(lsls_imm, 2, 2, 1); E(adds_reg, 2, 2, 5); E(subs_imm8, 2, 2 * 56 - 64); E(strh_imm, 1, 2, 0)   # LED 32 + id
    A.L("cl_x"); E(pop_list, [], pc=True)
    return A.done()


def _lab(report, m, k): return int(report[m]["labels"][k], 16)


def _place(img, base_addr, code):
    import ct_fw
    img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code
    while len(img) % 4:
        img += bytes([0xFF])


class IO:
    @staticmethod
    def install(img, report, base_addr):
        L = dict(c_xlst=_lab(report, "xlanes", "c_xlst"), c_curpack=_lab(report, "packio", "c_curpack"))
        code, labels = code_io(base_addr, L)
        _place(img, base_addr, code)
        return labels, code, {}


class MF:
    @staticmethod
    def install(img, report, base_addr):
        L = dict(c_crrb=_lab(report, "clrload", "c_crrb"), c_crset=_lab(report, "clrload", "c_crset"))
        code, labels = code_mf(base_addr, L)
        _place(img, base_addr, code)
        return labels, code, {}


class ACT:
    @staticmethod
    def install(img, report, base_addr):
        L = dict(c_xlst=_lab(report, "xlanes", "c_xlst"), c_xlsum=_lab(report, "xlanes", "c_xlsum"), c_m2sum=_lab(report, "m2lanes", "c_m2sum"),
                 c_probj=_lab(report, "patrev", "c_probj"), c_prdo=_lab(report, "patrev", "c_prdo"), c_prctx=_lab(report, "patrev", "c_prctx"),
                 c_unsnap=_lab(report, "undo", "c_unsnap"), c_pcrule=_lab(report, "patchain", "c_pcrule"), c_crok=_lab(report, "clrload", "c_crok"))
        code, labels = code_act(base_addr, L)
        _place(img, base_addr, code)
        return labels, code, {}


class UI:
    @staticmethod
    def install(img, report, base_addr):
        import ct_fw
        import fxdiag as FD
        BASE = ct_fw.APP_BASE
        L = dict(c_pmheld=_lab(report, "patmut", "c_pmheld"), c_shift=_lab(report, "sc15", "c_shift"), c_prctx=_lab(report, "patrev", "c_prctx"),
                 c_prnow=_lab(report, "patrev", "c_prnow"), c_xlst=_lab(report, "xlanes", "c_xlst"),
                 c_crpat=_lab(report, "clrload_a", "c_crpat"), c_crprj=_lab(report, "clrload_a", "c_crprj"),
                 c_crnote=_lab(report, "clrload_a", "c_crnote"), c_crmf=_lab(report, "clrload_m", "c_crmf"))
        prev = dict(btn=MP.bw_target(img, MP.BTN_ENTRY, BASE))
        code, labels = code_ui(base_addr, L, prev)
        _place(img, base_addr, code)
        img[MP.BTN_ENTRY - BASE:MP.BTN_ENTRY - BASE + 4] = b_w(MP.BTN_ENTRY, labels["c_crbtn"])
        return labels, code, prev


class LED:
    @staticmethod
    def install(img, report, base_addr):
        import ct_fw
        BASE = ct_fw.APP_BASE
        code, labels = code_led(base_addr, dict(c_prnow=_lab(report, "patrev", "c_prnow")))
        _place(img, base_addr, code)
        slot = _lab(report, "patrev", "pl_cr")
        assert bytes(img[slot - BASE:slot - BASE + 4]) == h(0x4770) + h(0xBF00), "patrev without use_crled(): no pl_cr"
        img[slot - BASE:slot - BASE + 4] = b_w(slot, labels["c_crled"])
        return labels, code, {}


def add(img, report):
    """linein3.POST: the three parts in dead runs (io before act before ui: each knows the labels of the ones before)."""
    import deadruns
    assert PR.CRLED, "clrload needs patrev.use_crled()"
    deadruns.add(img, report, "clrload", IO)
    deadruns.add(img, report, "clrload_m", MF)
    import dspz
    dspz.add(img, report, "clrload_a", ACT)                     # (act: in dspz's first gap, 232 B; no dead run left that holds it)
    deadruns.add(img, report, "clrload_u", UI)
    deadruns.add(img, report, "clrload_l", LED)
    import thumb
    import build_shared_channels as sc
    for name in ("clrload", "clrload_m", "clrload_a", "clrload_u", "clrload_l"):    # no call left at outline's placeholders
        lst = " ".join(report[name]["listing"])
        assert not any(f"#{thumb.OUT_BASE + 4 * k:#x}" in lst for k in range(256)), name
