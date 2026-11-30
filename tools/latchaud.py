"""(2026-11-29; issue #26 of the public repository, ledlaux: «When Note Latch is enabled using Shift + Note, changing the preset turns Note Latch
off unexpectedly … when both Arpeggiator and Note Latch are enabled, changing presets works as expected») a fix: a latched note survives the
Preset view's patch audition.

The stock Preset view of Synth 1 / 2 (0x0804D242) plays an audition when a patch is picked (0x0804D438, 10 ms after the tap: the scale's tonic
around C3 through the view's own note interface [view + 0x10]; with a poly patch the chord root, + 3, + 7; the root at [view + 0x2C], 0 = none,
the chord flag at [view + 0x2D]) and stops it at the next pick (0x0804D29E) or when the Preset store says so (0x0804D314), both `bl 0x0804D504`.
The audition's note-on takes the synth's voice (a mono patch: the only one) and its note-off stops a latched note of the same number: the latch
(arpx: the track view still holds the note, its release ignored) stays set but nothing sounds, and the next press of the key just ends it.  With
the arpeggiator on, the arpeggio plays the latched notes again at its next step, so it looked fine.

c_lkaud, in place of both bls (r0 = the Preset view): the stock's audition-off, then, if an audition sounded and the track (Synth 1 / 2: the
view's byte + 0x24 = 0x68 + s) has its arpeggiator off, every latched note its track view still holds (arpx's latch bit, [view + 0x40 + pad])
is played again through the track view's note interface ([view + 0x18], slot 0: note, the pad's velocity [view + 0x60 + pad], pad): with a mono
patch all of them, with a poly one only those the audition used (root, + 3, + 7).  In emulation the audition sounds through the same note entry
(0x0801D38E) as the track view; whether the synth's own mono note stack would bring the note back by itself is not known (a second note-on of
a sounding mono note retriggers it).
"""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumb import (Asm, adds_imm8, adds_reg, b, b_cond, bl, blx_reg, cmp_imm, h, ldr_imm, ldrb_imm, ldrb_w, lsls_imm,  # noqa: E402
                   mov_reg, movs_imm, movt, movw, muls, raw, subs_imm8, tst_reg)
import arpx as X  # noqa: E402

AUD_OFF = 0x0804D504                                     # (preset view): the audition's note-offs, [view + 0x2C] cleared
SITES = (0x0804D29E, 0x0804D314)                         # its two calls (the next pick, the Preset store's listener)
P_ROOT, P_CHORD, P_TRACK = 0x2C, 0x2D, 0x24
TRACK0 = 0x68                                            # [preset view + 0x24] = 0x68 + s


def arm_code(base, L):
    a = Asm(base)
    E = a.emit
    def imm32(rd, v): E(movw, rd, v & 0xFFFF); E(movt, rd, (v >> 16) & 0xFFFF)
    a.label("c_lkaud")
    E(raw, X.pushw([4, 5, 6, 7, 8], lr=True))
    E(mov_reg, 4, 0); E(ldrb_w, 5, 4, P_ROOT); E(ldrb_w, 6, 4, P_CHORD); E(bl, AUD_OFF)
    E(cmp_imm, 5, 0); E(b_cond, "lk_x", "eq")                                          # no audition sounded
    E(ldrb_w, 7, 4, P_TRACK); E(subs_imm8, 7, TRACK0); E(cmp_imm, 7, 1); E(b_cond, "lk_x", "hi")
    E(mov_reg, 0, 7); E(bl, L["c_arpat"]); E(mov_reg, 1, 0); E(mov_reg, 0, 7); E(bl, L["c_arcfg"])
    E(lsls_imm, 0, 0, 24); E(b_cond, "lk_x", "mi")                                     # the arpeggiator on: it plays them again itself
    E(movw, 0, X.VIEW_SZ); E(muls, 0, 7); imm32(1, X.VIEW0); E(adds_reg, 4, 0, 1)      # r4 = the track view
    E(movs_imm, 0, 0); E(raw, h(0x4680))                                              # mov r8, r0: the pad
    a.label("lk_p")
    E(raw, h(0x4640)); E(adds_reg, 1, 4, 0); E(ldrb_w, 1, 1, 0x40)                   # mov r0, r8; r1 = the note the pad holds
    E(cmp_imm, 1, 0); E(b_cond, "lk_n", "eq")
    E(cmp_imm, 6, 0); E(b_cond, "lk_b", "eq")                                          # a mono patch: every latched note
    E(mov_reg, 2, 1); E(raw, h(0x1B52))                                               # subs r2, r2, r5: the note above the root
    E(cmp_imm, 2, 0); E(b_cond, "lk_b", "eq"); E(cmp_imm, 2, 3); E(b_cond, "lk_b", "eq"); E(cmp_imm, 2, 7); E(b_cond, "lk_n", "ne")
    a.label("lk_b")
    E(mov_reg, 0, 7); E(bl, L["c_ltbit"]); E(ldrb_imm, 2, 0, 0); E(tst_reg, 2, 1); E(b_cond, "lk_n", "eq")   # not latched
    E(raw, h(0x4643)); E(adds_reg, 0, 4, 3); E(ldrb_w, 1, 0, 0x40); E(ldrb_w, 2, 0, 0x60)   # r3 = pad, note, velocity
    E(ldr_imm, 0, 4, 0x18)                                                            # the track view's note interface
    E(raw, h(0xF8D0) + h(0xC000)); E(raw, h(0xF8DC) + h(0xC000)); E(raw, h(0x47E0))   # ldr.w ip, [r0]; ldr.w ip, [ip]; blx ip: slot 0
    a.label("lk_n")
    E(raw, h(0x4640)); E(adds_imm8, 0, 1); E(raw, h(0x4680)); E(cmp_imm, 0, 32); E(b_cond, "lk_p", "lo")
    a.label("lk_x")
    E(raw, h(0xE8BD) + h(0x81F0))                                                     # pop.w {r4-r8, pc}
    return a.assemble()


def install(img, report, base_addr):
    """The code at base_addr (the image's end or a dspz gap); both bls."""
    import ct_fw
    from thumb import bl as bl_enc
    BASE = ct_fw.APP_BASE
    lab = lambda m, k: int(report[m]["labels"][k], 16)
    L = dict(c_arpat=lab("arp", "c_arpat"), c_arcfg=lab("arp", "c_arcfg"), c_ltbit=lab("arpx", "c_ltbit"))
    for s_ in SITES:
        assert bytes(img[s_ - BASE:s_ - BASE + 4]) == bl_enc(s_, AUD_OFF), hex(s_)
    code, labels = arm_code(base_addr, L)
    if base_addr - BASE >= len(img):                                                   # the image's end
        img += bytes([0xFF]) * (base_addr - BASE - len(img)) + code
        while len(img) % 4:
            img += bytes([0xFF])
    else:                                                                              # dspz / deadruns: appended, they move it to base_addr
        img += code
    for s_ in SITES:
        img[s_ - BASE:s_ - BASE + 4] = bl_enc(s_, labels["c_lkaud"])
    return labels, code, {}


def append(img, report):
    """The RC builds (linein3.POST): appended at the image's end."""
    import ct_fw
    import build_shared_channels as sc
    labels, code, _ = install(img, report, (ct_fw.APP_BASE + len(img) + 3) & ~3)
    report["latchaud"] = dict(arm_start=hex(labels["c_lkaud"]), labels={k: hex(v) for k, v in labels.items()},
                              listing=sc.disasm(bytes(code), labels["c_lkaud"]))


def use():
    import linein3
    if append not in linein3.POST: linein3.POST.append(append)
