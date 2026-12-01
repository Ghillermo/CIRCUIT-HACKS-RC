"""Beta 7.60 (the user, 2026-11-30 / 12-01: «extend the storage to 128 samples or more (without changing the 18 MB limit)»; «Macros 2 lanes:
1 value/step» to make room): 128 samples per pack (docs/NOTAS.md, «Beta 7.60»).

Nothing on the heap changes size (every stock object after the folder tables sits at a fixed address our modules use):
  * the PCM folder (0x2000F2A8, 64 slots of 40 B on the heap at 0x2000F2C8; slot i's address = [folder + 0xC] + 40 i everywhere): c_s128mig, in
    place of m2lanes' call to the power-up DSP send (dspz's window in the ITCM is free afterwards), copies its 64 slots to the ITCM ITAB = 0x2C00
    (128 x 40 B, to 0x4000), empties slots 64..127 with the stock's slot initialiser (and slot 0's owner at + 0x24), moves its presence map's bits
    to BITS (16 B) with count 128 and points the folder at ITAB; m2lanes shrinks to 4 KB (use_half: one value a step) in 0x2000-0x2BFF + the old
    heap table (use_split).  20-byte slots (T760B / C) broke the boot: the owner loop writes + 0x24 of every slot;
  * the pack load to the DSP (0x08049A1C): 128 samples (0x08049A6E) and its progress count;
  * the session listener (0x0803051C): a drum's sample applied up to 127; the drum sample's four parameter rows (group 0x10, 0x08058FA0 + 56 d):
    max 63 -> 127 (the stock's setter 0x0803BC1E clamps to it: B760D4);
  * the DSP's sample table moved to X:$4700 (512 words: 128 x 4; free in core 0): the stock's two `add #>$1d8d,a` (P:$1CC0 the load order,
    P:$20D0 the drum voice) and our modules' constant (granular_dsp / sampler_dsp SAMPLE_TAB, vcf21_dsp.SM_TAB, packio.TAB) -> use() before the
    build, patch_dsp() through dspz.install;
  * the drums' Preset view: 4 pages of 32: its six «sample >= 32» tests = sample >> 5 / sample & 31, its pager (vtable 0x08059ECC): the page
    from the sample = sample >> 5, Octave down / up = the next / the page before within 0..3, each LED lit while it has a page to go to;
  * the drums' Note view (sequencer): its sample choice of 16 a page, 4 -> 8 pages (0x080436B8, 0x0804FA2E), its two LEDs from the stock's
    4-entry tables with page >> 1 (B760D5: no Octave down past page 4 there).
RAM BITS = 0x20044E60 (16 B; 0x20044E58-0x20044FF7 above the heap's limit: never written in two snapshots, no module's)."""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import Asm, b_cond, bl, cmp_imm, cmp_reg, ldr_imm, mov_reg, movs_imm, movt, movw, pop_list, push_list, str_imm, strb_imm, adds_imm8, subs_imm8, raw, h  # noqa: E402

BASE = 0x08010000
NEW_TAB = 0x4700
OLD_TAB = 0x1D8D
PCM_OBJ = 0x2000F2A8
BITS = 0x20044E60                                     # (B760D2 with 0x2004FBE0, 1 KB below the top of RAM, did not boot: the stack at power-up)
CTOR, ELEM_INIT, ELEM_FN, MEMZERO = 0x0803ADF0, 0x08024274, 0x0805BCE9, 0x0801A7E4
FOLDER_CALL = 0x0802642E
PAGER_VT = 0x08059ECC
NOP = h(0xBF00)


def H(*w): return b"".join(h(x) for x in w)


def lsls(rd, rm, n): return H((n << 6) | (rm << 3) | rd)
def lsrs(rd, rm, n): return H(0x0800 | (n << 6) | (rm << 3) | rd)


# (address, old bytes, new bytes): the stock, in place
def _addw_lsl2(old):                                  # add.w rd, rn, rm, lsl #3 -> lsl #2 (imm2 = bits 7:6 of the 2nd halfword)
    h1, h2 = struct.unpack("<HH", old); assert (h2 >> 6) & 3 == 3 and (h2 >> 12) & 7 == 0, old.hex()
    return struct.pack("<HH", h1, (h2 & ~0xC0) | (2 << 6))


PATCHES = [
    (0x08049A46, H(0x2240), H(0x2280)), (0x08049A54, H(0x2240), H(0x2280)),   # the pack load's progress count
    (0x08049A6E, H(0x2E40), H(0x2E80)),                                   # the pack load: 128 samples
    (0x0803051C, H(0x2D40), H(0x2D80)),                                   # the session listener: a drum's sample < 128
    # the drum sample's parameter rows (group 0x10; u16 byte, kind, -, min, max, -, MIDI CC 8 / 18 / 44 / 50): max 63 -> 127 (B760D4: a sample
    # >= 64 was clamped to 63 by the stock's setter 0x0803BC1E)
    *((a + 4, bytes([0x00, 0x3F]), bytes([0x00, 0x7F])) for a in (0x08058FA0, 0x08058FD8, 0x08059010, 0x08059048)),
    # the drums' Preset view: «>= 32» = page 1 -> sample >> 5 (0..3), the pad = sample & 31
    (0x0804DA5E, H(0x2D20, 0xBFAC, 0x2020, 0x2000, 0x1A28), lsls(0, 5, 27) + lsrs(0, 0, 27) + NOP * 2 + H(0xBF00)),
    (0x0804DAF0, H(0x2C20), lsrs(6, 4, 5)), (0x0804DAF8, H(0xBFAC, 0x2601, 0x2600), NOP * 3),
    (0x0804DB26, H(0x2D20), lsrs(6, 5, 5)), (0x0804DB2A, H(0xBFAC, 0x2601, 0x2600), NOP * 3),
    (0x0804DD5C, H(0x2920, 0xBFAC, 0x2401, 0x2400), lsrs(4, 1, 5) + NOP * 3),
    (0x0804DD94, H(0x2C20, 0xBFAC, 0x2701, 0x2700), lsrs(7, 4, 5) + NOP * 3),
    (0x0804DDD8, H(0x2C20, 0xBFAC, 0x2701, 0x2700), lsrs(7, 4, 5) + NOP * 3),
    # its pager: the page from the sample (sample >> 5, at most 3); the up LED dim on the last page
    (0x0804F962, H(0x2820), lsrs(1, 0, 5)), (0x0804F96A, H(0xBFAC, 0x2101, 0x2100), H(0x2903, 0xD900, 0x2103)),
    (0x0804F986, H(0x2800, 0xBF0C), H(0x2803, 0xBF14)),                   # LED Octave down (the next page): lit unless on the last page
    (0x0804F9A4, H(0x2801, 0xBF0C), H(0x2800, 0xBF14)),                   # LED Octave up (the page before): lit unless on the first page
]


def _nled():
    """The drum Note view's sample pager (16 a page, 0x0804FAC0 = its two Octave LEDs from 4-entry tables at 0x0804FB24 / 0x0804FB2C):
    rewritten in place with the index page >> 1 (8 pages -> the stock's 4 states)."""
    from thumb import bl as bl_
    import struct as st
    code = H(0xB510, 0x4604, 0x6920, 0x2100) + bl_(0x0804FAC8, 0x0803542C) + H(0x7802, 0x0852, 0x0052, 0x4B0D, 0xA113, 0x5A88, 0x0040, 0x5A18,
             0x6861, 0x6809, 0x8008, 0xA112, 0x5A88, 0x0040, 0x5A18, 0x6861, 0x6809, 0x8048, 0xBD10)
    return code + NOP * ((62 - len(code)) // 2)


_STOCK = None
def _stock(a, n):
    global _STOCK
    if _STOCK is None: _STOCK = (Path(__file__).resolve().parents[1] / "stock/circuittracks-firmware-4486-STOCK.bin").read_bytes()
    return _STOCK[a - BASE:a - BASE + n]


PATCHES += [
    # the drum Note view (sequencer): its sample pages of 16, 4 -> 8 (B760D5 on the device: no Octave down past page 4 there)
    (0x080436B8, H(0x2804), H(0x2807)),                                   # the view's Octave down: page < 4 -> < 7
    (0x0804FA2E, H(0x2A03), H(0x2A07)),                                   # the pager's next page: page < 3 -> < 7
    (0x0804FAC0, _stock(0x0804FAC0, 62), _nled()),                        # its LEDs
]
GROUP = ["load"] * 8 + ["view"] * (len(PATCHES) - 8)   # (the boot hunt, 2026-12-01: a build with only some groups)
ONLY = None                                                               # None = all; else a set of "names", "load", "view", "dsp"
ITAB = 0x2C00                                                             # the PCM folder's table in the ITCM: 128 x 40 B, to 0x4000
OLDTAB = 0x2000F2C8                                                       # its stock table on the heap (64 x 40 B; m2lanes' last 4 blocks)
FOLDER_VT = 0x0805B708
SEND = 0x08029260                                                         # the power-up DSP send (m2lanes' c_m2boot calls it first)


def use():
    """Before the build: m2lanes in 4 KB (one value a step; 12 blocks in the ITCM 0x2000-0x2BFF, 4 on the stock's PCM table); our DSP modules'
    sample table at NEW_TAB."""
    if ONLY is None or "names" in ONLY:
        import m2lanes
        if not m2lanes.HALF: m2lanes.use_half(); m2lanes.use_split(12, OLDTAB)
    if ONLY is not None and "dsp" not in ONLY: return
    import granular_dsp, sampler_dsp, vcf21_dsp, packio
    granular_dsp.SAMPLE_TAB = sampler_dsp.SAMPLE_TAB = vcf21_dsp.SM_TAB = packio.TAB = NEW_TAB
    import inspect
    names = list(inspect.signature(sampler_dsp.code).parameters)
    d = list(sampler_dsp.code.__defaults__); k = names.index("stab") - (len(names) - len(d)); d[k] = NEW_TAB
    sampler_dsp.code.__defaults__ = tuple(d)                                   # (its default was read at import: the capture's order 4)
    import dspz
    if getattr(dspz, "_s128", False): return
    orig = dspz.install

    def install(img, report):
        patch_dsp(img)
        return orig(img, report)
    dspz.install, dspz._s128 = install, True


def patch_dsp(img):
    """The stock's two `add #>$1d8d,a` -> X:NEW_TAB (the relocated core-0 block and the original one)."""
    tab = struct.unpack_from("<I", img, 0x08029700 - BASE)[0]                 # the relocated core-0 block (the original copy is reused since `hole`)
    for p in (0x1CC0, 0x20D0):
        o = tab - BASE + 6 + 3 * p
        cur = [int.from_bytes(img[o + 3 * i:o + 3 * i + 3], "big") for i in range(2)]
        assert cur == [0x0140C0, OLD_TAB], (hex(p), [hex(x) for x in cur])
        img[o + 3:o + 6] = NEW_TAB.to_bytes(3, "big")


def _mig(part):
    """c_s128mig (in place of m2lanes' c_m2boot's bl to the power-up DSP send, r0 = 0), in four pieces chained by b.w (the dead runs are small):
    the send (dspz's window in the ITCM is free afterwards), then the PCM folder (when built: its vtable) moved: (2) its 64 slots copied to ITAB,
    (3) slots 64..127 emptied by the stock's slot initialiser (index 0xFF) with slot 0's owner at + 0x24, (4) its presence map's bits in BITS
    (the 8 B copied, the rest zero) and count 128, its table pointer = ITAB.  r4 = the folder, r6 = ITAB."""
    from thumb import b_w
    def fn(base, L=None):
        a = Asm(base); E = a.emit
        def imm32(rd, v): E(movw, rd, v & 0xFFFF); E(movt, rd, v >> 16)
        if part == 1:
            a.label("c_s128mig")
            E(push_list, [4, 5, 6, 7], lr=True); E(bl, SEND)
            imm32(4, PCM_OBJ); E(ldr_imm, 0, 4, 0); imm32(1, FOLDER_VT); E(cmp_reg, 0, 1); E(b_cond, "mg_x", "ne"); E(b_w, L["c_s128m2"])
            a.label("mg_x"); E(pop_list, [4, 5, 6, 7], pc=True)
        elif part == 2:
            a.label("c_s128m2")
            E(ldr_imm, 1, 4, 12); E(movw, 6, ITAB); E(mov_reg, 0, 6); E(movw, 2, 640)
            a.label("mg_c"); E(ldr_imm, 3, 1, 0); E(str_imm, 3, 0, 0); E(adds_imm8, 0, 4); E(adds_imm8, 1, 4); E(subs_imm8, 2, 1); E(b_cond, "mg_c", "ne")
            E(b_w, L["c_s128m3"])
        elif part == 3:
            a.label("c_s128m3")                                                    # (r0 = ITAB + 2560)
            imm32(1, ELEM_FN); E(movs_imm, 2, 40); E(movs_imm, 3, 64); E(bl, ELEM_INIT)
            E(ldr_imm, 7, 6, 0x24); E(movw, 0, ITAB + 2560 + 0x24); E(movs_imm, 2, 64)
            a.label("mg_o"); E(str_imm, 7, 0, 0); E(adds_imm8, 0, 40); E(subs_imm8, 2, 1); E(b_cond, "mg_o", "ne")
            E(b_w, L["c_s128m4"])
        else:
            a.label("c_s128m4")
            E(ldr_imm, 0, 4, 8); E(ldr_imm, 1, 0, 0); imm32(2, BITS)
            E(ldr_imm, 3, 1, 0); E(str_imm, 3, 2, 0); E(ldr_imm, 3, 1, 4); E(str_imm, 3, 2, 4); E(movs_imm, 3, 0); E(str_imm, 3, 2, 8); E(str_imm, 3, 2, 12)
            E(str_imm, 2, 0, 0); E(movs_imm, 3, 128); E(strb_imm, 3, 0, 4)
            E(str_imm, 6, 4, 12)
            E(pop_list, [4, 5, 6, 7], pc=True)
        return a.assemble()
    return fn


def code_pg(base, L=None):
    a = Asm(base); E = a.emit
    a.label("c_s128up"); E(raw, H(0x1C48)); E(cmp_imm, 0, 3); E(b_cond, "su_x", "ls"); E(movs_imm, 0, 3)      # adds r0, r1, #1
    a.label("su_x"); E(raw, H(0x4770))
    a.label("c_s128dn"); E(raw, H(0x1E48)); E(b_cond, "sd_x", "ge"); E(movs_imm, 0, 0)                        # subs r0, r1, #1
    a.label("sd_x"); E(raw, H(0x4770))
    return a.assemble()


def _part(fn, deps=()):
    class P:
        @staticmethod
        def install(img, report, base_addr):
            import ct_fw
            code_, labels = fn(base_addr, {k: int(report[m]["labels"][k], 16) for k, m in deps})
            img += bytes([0xFF]) * (base_addr - ct_fw.APP_BASE - len(img)) + code_
            while len(img) % 4: img += bytes([0xFF])
            return labels, code_, {}
    return P


def add(img, report):
    """linein3.POST: the stock patches, the two pieces in dead runs, the folder call and the pager's slots."""
    import deadruns
    from thumb import bl as bl_enc
    on = lambda g: ONLY is None or g in ONLY
    for (at, old, new), g in zip(PATCHES, GROUP):
        if not on(g): continue
        o = at - BASE; assert bytes(img[o:o + len(old)]) == old and len(old) == len(new), (hex(at), bytes(img[o:o + len(old)]).hex(), old.hex())
        img[o:o + len(new)] = new
    if on("names"):
        import fxdiag as FD
        deadruns.add(img, report, "s128m4", _part(_mig(4)))
        deadruns.add(img, report, "s128m3", _part(_mig(3), (("c_s128m4", "s128m4"),)))
        deadruns.add(img, report, "s128m2", _part(_mig(2), (("c_s128m3", "s128m3"),)))
        deadruns.add(img, report, "s128", _part(_mig(1), (("c_s128m2", "s128m2"),)))
        at = int(report["m2lanes"]["labels"]["c_m2boot"], 16) + 2
        assert FD.bl_target(img, at, BASE) == SEND, hex(FD.bl_target(img, at, BASE))
        img[at - BASE:at - BASE + 4] = bl_enc(at, int(report["s128"]["labels"]["c_s128mig"], 16))
    if not on("view"): return
    deadruns.add(img, report, "s128pg", _part(code_pg))
    for slot, lab in ((0x38, "c_s128up"), (0x3C, "c_s128dn")):
        o = PAGER_VT + slot - BASE; assert struct.unpack_from("<I", img, o)[0] in (0x0804F9C5, 0x0804F9C9), hex(struct.unpack_from("<I", img, o)[0])
        struct.pack_into("<I", img, o, int(report["s128pg"]["labels"][lab], 16) | 1)
