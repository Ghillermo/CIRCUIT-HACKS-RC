"""(Alpha 7.59) Drum sample colours from a tag in the sample's file name (the user, 2026-11-30: «add a property to display the color of a sample
… stored in the start/end of the sample name's string»; chosen: the Drum Preset view and the sample-flip steps; «SD cards reads block the device»).

The tag: the two characters before the extension, `NN_Name~K.wav`; the letter (any case) is the category:
    K kick, S snare, C clap, H closed hat, O open hat, T tom, P perc, Y cymbal, X FX, M bass / melodic, V vocal.

No card read: the stock keeps the PCM folder's on-disk names in RAM (S758D on the device, 2026-11-30: the loaded pack's names right after
power-on and after a pack load, without opening a drum view): the folder object 0x2000F2A8 (vtable 0x0805B708), [+ 0xC] = 64 entries of 40 B
(the slot byte, then the name, 32 B).  The table follows the storage task's current pack ([[0x20006914]] byte 0): while that is not the
loaded pack (packio's c_curpack; a cross-pack copy, the app reading another pack) no sample has a colour.  RAM CA = 0x2004FBD8 (8 B, after
packsave's 0x2004FBC0..0x2004FBD7): + 0 the step painter's view, + 4 the LED head's LR.

  * Drum Preset view (vtable 0x0805ABBC): the stock paints the other samples once (the view's constructor fills its buffer) and repaints
    only the selected one, so the colour goes on the tracks' container's LED buffer (slot 7 of 0x0805A62C), rebuilt from the views every
    frame: with a drum's Preset view on screen (track 4..7, [cont + 0x18C] = 0, not chromatic), pad p = sample p + 32 x page; a pad in the
    stock's colour (palette[[view + 0x26] + 1] for the selected sample, + 2 for the others) of a tagged sample = its category's dim colour,
    the selected one white.
  * Drum step views: the step painter 0x0804E66E (view, step) takes for a plain hit [pal + 4], with a sample flip (flag bit 8 of [view + 0x6C +
    2 step]) [pal + 0xC] (rose 0x5F): its head stores the view (c_scfh); at 0x0804E728 c_scfl reads the flip (the view's store [+ 0xC], params
    24.., as the stock at 0x0804E954) and a tagged sample = its category's bright colour.
Parts: in dead runs (as clrload: linein3.POST, after outline, assembled with thumb.OUTLINE = None)."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, adds_reg, b, b_cond, b_w, bl, cmp_imm, cmp_reg, h, ldr_imm, ldrb_imm, ldrb_reg, ldrh_imm, ldrh_reg,  # noqa: E402
                   lsls_imm, lsrs_imm, mov_reg, movs_imm, movt, movw, muls, orrs_reg, ands_reg, pop_list, push_list, raw, str_imm, strb_imm,
                   strb_reg, strh_imm, subs_imm8, subs_reg, tst_reg, ldrb_w, str_sp, ldr_sp, sub_sp_imm, add_sp_imm)
import packio as PK  # noqa: E402

CA = 0x2004FBD8
O_VIEW, O_LR = 0, 4
assert CA + 8 <= 0x2004FC00
CONT, CONT_VT, CONT_SUB = 0x20040DB8, 0x0805A62C, 0x18C
SEL_TRACK = 0x0805011E                                      # (container) -> the selected track
DPV_VT, DPV0 = 0x0805ABBC, 0x8C                             # the drums' Preset views: [cont + 0x8C + 4 (track - 4)]
PAL = 0x08056464
CHROMA = 0x51                                               # build_sc08: bit 0 = the chromatic view
FOLDER, FOLDER_VT = 0x2000F2A8, 0x0805B708
CUR_PACK_PTR = 0x20006914
PARAM_GET = 0x0803542C
COLW = 0x01
S128 = False                                   # (Beta 7.60, use_s128) 128 samples


def use_s128():
    """Beta 7.60 (s128): 128 samples (the PCM folder's table moved whole to the ITCM, the same 40-byte slots): the sample's number 0..127."""
    global S128
    S128 = True


LETTERS = "kschotpyxmv"
#            -     K     S     C     H     O     T     P     Y     X     M     V
BRIGHT = [0x00, 0x53, 0x2D, 0x45, 0x4D, 0x12, 0x32, 0x17, 0x09, 0x49, 0x5D, 0x29]
DIM = [0x00, 0x54, 0x2E, 0x46, 0x4E, 0x0E, 0x38, 0x18, 0x0F, 0x4A, 0x5E, 0x2A]
STEP_STOCK = {0x13, 0x14, 0x5F}                             # a drum step view's plain hit, empty step, flip
ANIM = {int(x, 16) for x in "03 04 05 06 10 11 15 16 19 1A 1B 1C 1D 27 28 2F 30 39 3A 42 43 47 48 4B 4C 4F 50 56 57 58 59 5A 5B 61 62".split()}
assert not (set(BRIGHT + DIM) & ANIM) and not (set(BRIGHT) & STEP_STOCK) and len(LETTERS) + 1 == len(BRIGHT) == len(DIM)

PV_A, PV_A_OLD = 0x0804DB12, bytes.fromhex("31f81700")       # ldrh.w r0, [r1, r7, lsl #1]  (0x0804DAEC: r5 view, r4 pad, r6 page, r7 index)
PV_B, PV_B_OLD = 0x0804DB72, bytes.fromhex("31f81000")       # ldrh.w r0, [r1, r0, lsl #1]  (0x0804DB20: r4 view, r5 sample)
FH, FH_OLD = 0x0804E66E, bytes.fromhex("38b50546")           # push {r3, r4, r5, lr}; mov r5, r0
FL, FL_OLD = 0x0804E728, bytes.fromhex("d20554bf9a889a89")   # lsls r2, #23; ite pl; ldrhpl r2, [r3, #4]; ldrhmi r2, [r3, #12]
FL_BACK = 0x0804E730                                         # strh.w r2, [r0, r1, lsl #1]


def tag_of(name: str) -> int:
    """The category of a file name (the firmware's rule): 0 = none."""
    n = name[:32].split("\0")[0]
    if len(n) < 6 or n[-4] != "." or n[-6] != "~": return 0
    c = n[-5].lower()
    return LETTERS.index(c) + 1 if c in LETTERS else 0


class _A:
    def __init__(self, base):
        self.a = Asm(base)
    def E(self, *x, **kw): self.a.emit(*x, **kw)
    def L(self, n): self.a.label(n)
    def done(self):                                    # (linein3.POST: after outline.install, so nothing folded into its placeholders)
        import thumb
        saved, thumb.OUTLINE = thumb.OUTLINE, None
        try: return self.a.assemble()
        finally: thumb.OUTLINE = saved
    def imm32(self, rd, v): self.E(movw, rd, v & 0xFFFF); self.E(movt, rd, (v >> 16) & 0xFFFF)


BX_LR = h(0x4770)


def code_data(base, L):
    """data: the letters, the bright and the dim colours (12 B each)."""
    A = _A(base)
    A.E(raw, (LETTERS + "\0").encode() + bytes(BRIGHT) + bytes(DIM))
    code, labels = A.done()
    labels.update(sc_let=base, sc_br=base + 12, sc_dm=base + 24)
    return code, labels


def code_name(base, L):
    """name: c_scname(r1 = a name, 32 B) -> r0 = its category (0 none); r1-r3 clobbered (the letter's lookup in c_sclet)."""
    A = _A(base); E = A.E
    A.L("c_scname"); E(movs_imm, 0, 0)
    A.L("sn_l"); E(ldrb_reg, 2, 1, 0); E(cmp_imm, 2, 0); E(b_cond, "sn_e", "eq"); E(adds_imm8, 0, 1); E(cmp_imm, 0, 32); E(b_cond, "sn_l", "lo")
    A.L("sn_e"); E(subs_imm8, 0, 6); E(b_cond, "sn_no", "lt")                             # r0 = its length - 6
    E(adds_reg, 1, 1, 0)                                                                  # r1 = "~K.wav"
    E(ldrb_imm, 2, 1, 2); E(cmp_imm, 2, ord(".")); E(b_cond, "sn_no", "ne")
    E(ldrb_imm, 2, 1, 0); E(cmp_imm, 2, ord("~")); E(b_cond, "sn_no", "ne")
    E(ldrb_imm, 2, 1, 1); E(b_w, L["c_sclet"])
    A.L("sn_no"); E(movs_imm, 0, 0); E(raw, BX_LR)
    return A.done()


def code_let(base, L):
    """let: c_sclet(r2 = the letter) -> r0 = its category (0 none); r1-r3 clobbered."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_sclet"); E(movs_imm, 0, 0x20); E(orrs_reg, 2, 0)                              # lower case
    imm32(1, L["sc_let"]); E(movs_imm, 3, 0)
    A.L("sl_f"); E(ldrb_reg, 0, 1, 3); E(adds_imm8, 3, 1); E(cmp_imm, 0, 0); E(b_cond, "sl_z", "eq"); E(cmp_reg, 0, 2); E(b_cond, "sl_f", "ne")
    E(mov_reg, 0, 3)
    A.L("sl_z"); E(raw, BX_LR)
    return A.done()


def code_cat(base, L):
    """cat: c_sccat(r0 = sample) -> r0 = its category (0 none, or the names are another pack's); r1-r3 clobbered."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_sccat")
    E(push_list, [4], lr=True)
    sh = 25 if S128 else 26; E(lsls_imm, 4, 0, sh); E(lsrs_imm, 4, 4, sh)                 # r4 = the sample (0..63; S128 0..127)
    E(bl, L["c_curpack"])                                                                 # r0 = the loaded pack
    imm32(1, CUR_PACK_PTR); E(ldr_imm, 1, 1, 0); E(ldrb_imm, 1, 1, 0); E(cmp_reg, 0, 1); E(b_cond, "sc_z", "ne")   # the names: another pack's
    imm32(1, FOLDER + 0xC); E(ldr_imm, 1, 1, 0); E(movs_imm, 0, 40); E(muls, 0, 4); E(adds_reg, 1, 1, 0); E(adds_imm8, 1, 1)   # r1 = the name
    E(bl, L["c_scname"]); E(pop_list, [4], pc=True)
    A.L("sc_z"); E(movs_imm, 0, 0); E(pop_list, [4], pc=True)
    return A.done()


def code_led(base, L, prev):
    """led: c_scled, the tracks' container's slot 7 (this -> its LED buffer): the chain first, with nothing on the stack (LR in RAM); then,
    with a drum's Preset view on screen (track 4..7, [cont + 0x18C] = 0, not chromatic), c_scpads over its pads."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scled")
    imm32(1, CONT); E(cmp_reg, 0, 1); E(b_cond, "sl_t", "eq"); E(b_w, prev)              # (another object: the chain, untouched)
    A.L("sl_t")
    imm32(1, CA); E(raw, h(0xF8C1) + h(0xE000 | O_LR))                                   # str.w lr, [r1, #O_LR]
    E(bl, prev)
    E(push_list, [0, 4, 5, 6, 7]); E(mov_reg, 5, 0)                                      # r5 = the buffer
    imm32(4, CONT); E(mov_reg, 0, 4); E(bl, SEL_TRACK); E(subs_imm8, 0, 4); E(cmp_imm, 0, 4); E(b_cond, "sl_x", "hs")
    E(ldrb_w, 2, 4, CONT_SUB); E(cmp_imm, 2, 0); E(b_cond, "sl_x", "ne")                 # the Preset submode
    E(lsls_imm, 0, 0, 2); E(adds_reg, 0, 0, 4); E(adds_imm8, 0, DPV0); E(ldr_imm, 4, 0, 0)   # r4 = the drum's Preset view
    E(ldrb_w, 1, 4, CHROMA); E(lsls_imm, 1, 1, 31); E(b_cond, "sl_x", "mi")              # the chromatic view
    E(bl, L["c_scpads"])
    A.L("sl_x"); E(pop_list, [0, 4, 5, 6, 7])
    imm32(1, CA); E(ldr_imm, 1, 1, O_LR); E(raw, h(0x4708))                              # bx r1
    return A.done()


def code_pads(base, L):
    """pads: c_scpads(r4 = the view, r5 = the buffer): r6 = sample = 32 x page + pad, from pad 31 down; r4 := the selected sample,
    r7 := &palette[[view + 0x26]]; each pad by c_scpad.  r0-r7 clobbered (the caller keeps r4-r7)."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scpads")
    E(push_list, [], lr=True)
    E(ldrh_imm, 7, 4, 0x26); E(lsls_imm, 7, 7, 1); imm32(0, PAL); E(adds_reg, 7, 7, 0)
    E(ldr_imm, 0, 4, 0x20); E(movs_imm, 1, 0); E(bl, PARAM_GET); E(ldrb_imm, 6, 0, 0); E(lsls_imm, 6, 6, 5); E(adds_imm8, 6, 31)
    E(ldr_imm, 0, 4, 0x2C); E(movs_imm, 1, 0); E(bl, PARAM_GET); E(ldrb_imm, 4, 0, 0)
    A.L("sp_l"); E(bl, L["c_scpad"]); E(lsls_imm, 0, 6, 27); E(b_cond, "sp_x", "eq"); E(subs_imm8, 6, 1); E(b, "sp_l")
    A.L("sp_x"); E(pop_list, [], pc=True)
    return A.done()


def code_pad(base, L):
    """pad: c_scpad (r4 = the selected sample, r5 = the buffer, r6 = the sample, r7 = &palette[base]): a pad still in the stock's colour
    (+ 1 selected, + 2 the others) of a tagged sample = white / its dim colour; r0-r3 clobbered."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scpad")
    E(push_list, [], lr=True)
    E(movs_imm, 2, 4); E(cmp_reg, 6, 4); E(b_cond, "sq_o", "ne"); E(movs_imm, 2, 2)
    A.L("sq_o"); E(ldrh_reg, 2, 7, 2)
    E(lsls_imm, 3, 6, 27); E(lsrs_imm, 3, 3, 26); E(ldrh_reg, 1, 5, 3); E(cmp_reg, 1, 2); E(b_cond, "sq_x", "ne")
    E(mov_reg, 0, 6); E(bl, L["c_sccat"]); E(cmp_imm, 0, 0); E(b_cond, "sq_x", "eq")
    E(movs_imm, 1, COLW); E(cmp_reg, 6, 4); E(b_cond, "sq_w", "eq")
    imm32(1, L["sc_dm"]); E(ldrb_reg, 1, 1, 0)
    A.L("sq_w"); E(lsls_imm, 3, 6, 27); E(lsrs_imm, 3, 3, 26); E(raw, h(0x52E9))         # strh r1, [r5, r3]
    A.L("sq_x"); E(pop_list, [], pc=True)
    return A.done()


def code_fh(base, L):
    """fh: c_scfh, the step painter's head: its view kept (r3 is scratch at its entry)."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scfh"); imm32(3, CA); E(str_imm, 0, 3, O_VIEW); E(raw, FH_OLD); E(b_w, FH + 4)
    return A.done()


def code_fla(base, L):
    """fla: c_scfl (r0 = the buffer, r1 = the step, r2 = the flags, r3 = the palette; r4 / r5 free): no flip = the stock's; else the flip's
    sample (the view's store [+ 0xC], parameter 24 + step / 4, as the stock at 0x0804E954) to flb."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scfl")
    E(lsls_imm, 4, 2, 23); E(b_cond, "fa_f", "mi")
    E(ldrh_imm, 2, 3, 4); E(b_w, FL_BACK)
    A.L("fa_f")
    E(push_list, [0, 1, 3]); E(mov_reg, 4, 1)
    imm32(0, CA); E(ldr_imm, 0, 0, O_VIEW); E(ldr_imm, 0, 0, 0xC)
    E(lsrs_imm, 1, 4, 2); E(adds_imm8, 1, 24); E(bl, PARAM_GET)
    E(movs_imm, 1, 3); E(ands_reg, 1, 4); E(ldrb_reg, 0, 0, 1)                            # the flip's sample (0xFF none)
    E(b_w, L["c_scfl2"])
    return A.done()


def code_flb(base, L):
    """flb: c_scfl2 (r0 = the flip's sample; r0, r1, r3 on the stack): a tagged sample = its bright colour, else the stock's flip colour."""
    A = _A(base); E, imm32 = A.E, A.imm32
    A.L("c_scfl2")
    E(cmp_imm, 0, 64); E(b_cond, "fb_s", "hs")
    E(bl, L["c_sccat"]); E(cmp_imm, 0, 0); E(b_cond, "fb_s", "eq")
    imm32(1, L["sc_br"]); E(ldrb_reg, 2, 1, 0); E(pop_list, [0, 1, 3]); E(b_w, FL_BACK)
    A.L("fb_s"); E(pop_list, [0, 1, 3]); E(ldrh_imm, 2, 3, 0xC); E(b_w, FL_BACK)
    return A.done()


def _lab(report, m, k): return int(report[m]["labels"][k], 16)


def _place(img, base_addr, code):
    import ct_fw
    img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code
    while len(img) % 4:
        img += bytes([0xFF])


def _patch(img, at, old, new):
    import ct_fw
    o = at - ct_fw.APP_BASE
    assert bytes(img[o:o + len(old)]) == old, f"{at:#x}: not the stock's bytes"
    img[o:o + len(new)] = new


def _part(fn, deps, patches=()):
    """deps: label -> the part holding it; patches: (address, the stock's bytes, label, 'bl' / 'bw', nops after) written at install."""
    class P:
        @staticmethod
        def install(img, report, base_addr):
            L = {k: _lab(report, m, k) for k, m in deps.items()}
            code, labels = fn(base_addr, L)
            _place(img, base_addr, code)
            for at, old, lab, kind, pad in patches:
                _patch(img, at, old, (bl if kind == "bl" else b_w)(at, labels[lab]) + h(0xBF00) * pad)
            return labels, code, {}
    return P


class LED:
    @staticmethod
    def install(img, report, base_addr):
        import ct_fw
        import struct
        BASE = ct_fw.APP_BASE
        prev = struct.unpack_from("<I", img, CONT_VT + 28 - BASE)[0] & ~1
        code, labels = code_led(base_addr, dict(c_scpads=_lab(report, "smpcol_s", "c_scpads")), prev)
        _place(img, base_addr, code)
        struct.pack_into("<I", img, CONT_VT + 28 - BASE, labels["c_scled"] | 1)
        return labels, code, dict(led=prev)


def _end(img, report, name, mod):
    """A part at the end of the image (below emu_sc05.STOP = 0x0807FFFC)."""
    import ct_fw
    import build_shared_channels as sc
    at = ct_fw.APP_BASE + ((len(img) + 3) & ~3)
    labels, code, prev = mod.install(img, report, at)
    assert len(img) <= 0x6FFFC, f"{name}: {len(img) - 0x6FFFC} B over the end"
    report[name] = dict(arm_start=hex(at), labels={k: hex(v) for k, v in labels.items()}, prev={k: hex(v) for k, v in (prev or {}).items()},
                        listing=sc.disasm(bytes(code), at), end=True)
    return labels


PARTS = (  # (name, module, where); each after the parts it calls
    ("smpcol_d", _part(code_data, {}), "run"),
    ("smpcol_t", _part(code_let, {"sc_let": "smpcol_d"}), "run"),
    ("smpcol_n", _part(code_name, {"c_sclet": "smpcol_t"}), "run"),
    ("smpcol", _part(code_cat, {"c_curpack": "packio", "c_scname": "smpcol_n"}), "run"),
    ("smpcol_q", _part(code_pad, {"c_sccat": "smpcol", "sc_dm": "smpcol_d"}), "run"),
    ("smpcol_s", _part(code_pads, {"c_scpad": "smpcol_q"}), "end"),
    ("smpcol_l", LED, "end"),
    ("smpcol_h", _part(code_fh, {}, ((FH, FH_OLD, "c_scfh", "bw", 0),)), "run"),
    ("smpcol_b", _part(code_flb, {"c_sccat": "smpcol", "sc_br": "smpcol_d"}), "run"),
    ("smpcol_a", _part(code_fla, {"c_scfl2": "smpcol_b"}, ((FL, FL_OLD, "c_scfl", "bw", 2),)), "run"),
)
NAMES = tuple(p[0] for p in PARTS)


def add(img, report):
    """linein3.POST: the parts in dead runs and at the end of the image, each after the ones whose labels it needs."""
    import deadruns
    import thumb
    for name, mod, where in PARTS:
        if where == "end": _end(img, report, name, mod)
        else: deadruns.add(img, report, name, mod)
    for name in NAMES:
        lst = " ".join(report[name]["listing"])
        assert not any(f"#{thumb.OUT_BASE + 4 * k:#x}" in lst for k in range(256)), name
