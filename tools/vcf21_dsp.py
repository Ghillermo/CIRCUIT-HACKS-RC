"""SC20: VCF / VCA for the audio inputs of the MIDI tracks (DSP side, core 0).

One "voice" per MIDI track (MIDI 1 = audio input 1 or, with the Setup's reverb -> strip 3 flag, the reverb return; MIDI 2 = input 2 / the delay return):
  input -> VCF (bipolar: low-pass left, high-pass right, centre = off) -> drive + soft saturation -> VCA (ADSR envelope by the gate of the track, LFO tremolo, level)
Processed IN PLACE, before the mixer strips (level, pan, sends, side-chain, main volume all act after it), so the mixer, the delay and the reverb get the processed signal:
  P:$23C  jsr premix  -> jsr vpre : control for every active voice, then the line inputs (the Y ring, frames [in1, in2]) in place; ends with jmp premix (tail call, same stack depth)
  P:$D21  jsr fx_cap (SC17.5+; its last jmp $9F is patched to jmp vret) -> vret: the FX returns (Y:$880 reverb, Y:$9C0 delay, frames [L, R]) of the voices whose strip
          takes the return (X:$3A00 bit 0 / 1), in place; ends with jmp $9F (SC10 returns).  The synth sources (P:$9C3) and the fx_cap capture happen before: they hear the clean signal.
Voice block (48 words at X:$3B80 + 48 t, t = 0 / 1; absolute values from the ARM through the mailbox, as the drums):
  +0 mailbox (tag << 23 | code << 16 | value16), +1 last tag, +1 + code = the value of code 1..22:
  1 FILT (-64..63, +-2 = off)  2 RES (0..127)  3 ENVF (-64..63, envelope -> cutoff)  4 LFOF (LFO -> cutoff)  5 ATK  6 DEC  7 SUS  8 REL  9 DRIVE  10 LEVEL (127 = unity)
  11 LRATE  12 LFOV (tremolo depth)  13 LSHAPE (0 triangle, 1 square, 2 saw, 3 reverse saw)  14 KEY (note -> cutoff, -64..63)  15 VELE (velocity -> level)
  16 VMODE (0 open: the VCA does not use the envelope, 1 gate, 2 LFO only)  17 GATE (0 / 1)  18 NOTE  19 ACT (voice on)  20 VEL  21 TRIG (any value: restart the envelope)
"""
from __future__ import annotations
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dsp56 as D  # noqa: E402
import masterfx_dsp as G  # noqa: E402
import drums_dsp as D1  # noqa: E402

T, J, JCLR = G.T, G.J, G.JCLR
VB0, VBS = 0x3B80, 48
SAV = 0x3BE0                                   # register save area (16 words): X:$3BE0..$3BEF; $3BF0 = track counter
TCNT = 0x3BF0
FLAGS = 0x3A00                                 # X:$3A00 bit 0 reverb -> strip 3, bit 1 delay -> strip 4 (SC14.2+)
RING_PTR = 0xFFD                               # y:$FFD = first frame of the block
RET_BUF = (0x880, 0x9C0)                       # Y: reverb (MIDI 1), delay (MIDI 2); frames [L, R]
(MB, MBL) = (0, 1)
P_FILT, P_RES, P_ENVF, P_LFOF, P_ATK, P_DEC, P_SUS, P_REL, P_FXAMT, P_GAIN, P_LRATE, P_LFOV, P_FXTYPE, P_FXMOD, P_ENVA, P_FTYPE = range(2, 18)
GATE, NOTE, ACT, VEL, GNEW = 18, 19, 20, 21, 22
ENV, STG, PH, LV, GCUR, GINC, GT, FF, FQ, FMODE, DRVF, VCAON, LOW0, BAND0, LOW1, BAND1 = range(23, 39)
ATKINC, DKC, RKC, SUSF, GINIT, ACTP, GRUN = 39, 40, 41, 42, 43, 44, 45
FXP, FXB = 46, 47                                # FX parameter (threshold / fold point), FX bias (wavefold)
TILT = True                                     # SC21.1: False = no tilt EQ (filter types DJ, band-pass, notch only: FMODE 1..4)
FB = False                                      # SC21.1: feedback of the FX returns (see pmfb): the premix puts the previous block's capture (Y:$3AC0 reverb, Y:$3A80 delay, as
                                                # captured by linein3.fx_cap AFTER our voices processed the returns) into the ring of the inputs 1 / 2 instead of zeros
FBBUF = (0x3AC0, 0x3A80)                        # ring input 1 <- the reverb capture, input 2 <- the delay capture
FBSAVE = 0x3BF1                                 # X: r1 saved around pmfb
SLOPES = False                                  # SC21.4 (needs TILT = False): filter types 0 DJ, 1 LP 12 dB, 2 HP 12 dB, 3 band-pass, 4 notch, 5 LP 24 dB, 6 HP 24 dB (FMODE = the type; 5 / 6 = the
                                                # low-pass / high-pass SVF run twice, the second stage with its own state at X:$3800 + 48 t + 2 c)
S2BASE = 0x3800
BISEND = False                                  # SC22: envelope -> VCA (ENVA) and LFO -> VCA (LFOV) bipolar (-64..63, 0 = no send, negative = inverted); negative envelope send closes the VCA (T clamped at 0)
FXMORE = False                                  # SC22: FX types 4 ring mod, 5 comb, 6 chorus (the program may now reach P:$3FFF: the RAM is 16 K words, probed by SC21D); the register save area moves
                                                # to SAVX (the old SAV + 10 collided with RBUF once r2 was saved), the per-voice FX state is at X:FXS + 48 t, the buffers in Y
PLIMIT = 0x3800
SAVX = 0x38C0                                   # 32 words: the registers, then RMODE / TCH / RBUF at +28..+30
FXS = 0x3840                                    # X: per voice (48 apart): +0 ring sin, +1 ring cos, +2 comb write index, +3 chorus write index, +4 chorus LFO phase, +5 chorus delay (running),
                                                #    +6 chorus delay step, +7 chorus buffer base
CB, HB = 0x3400, 0x3600                         # Y: comb buffers (256 words per voice), chorus buffers (512 words per voice, 512-aligned)
CHORUS_DC, CHORUS_DEP = 0x466666, 0x2CCCCC      # chorus delay = DC + DEP * triangle, as a fraction of 512 samples
SINEFIX = False                                  # SC23.3 (OSC3): the sine is the parabola refined with 0.225 (P |P| - P): a clean sine instead of 5 % of harmonics
STGLIDE = False                                 # SC37.4: the sustain stage glides ENV towards SUS with the decay coefficient instead of setting it: switching the engine
                                                #   (VA-drum sets SUS to 0, the oscillator brings it back) or turning SUS with a held note no longer steps the VCA (a click)
GATEFIX = False                                 # SC23.5: a gate that is high while the envelope is idle starts the envelope (a lost trigger message cannot silence a held note)
TYPEZONE = False                                # SC23.6: the values of the FX type (code 13) and the filter type (code 16) are zones of 7 over 0..127: the mailbox keeps the zone (the type) in the slot of the
                                                # code and the position inside the zone (0..127) in FXMOD (FX) / KEYF (the key follow of the filter cutoff, X:OSB0 + 48 t + KEYF_OFF); code 14 (FXMOD) is ignored
CODE7 = False                                   # SC24: the mailbox codes are 7 bits (bits 16..22 of the word); the codes 32..39 land in the OSC2 block at X:OS2B0 + 48 t + (code - 32)
DUAL = False                                    # SC24: a second oscillator + the interactions (mix, FM, ring, sync, bitwise); ACT message value bit 8 = route, bit 9 = two oscillators (the mailbox
                                                # splits them: the ACT slot keeps 0..2, DFLAGS keeps bit 0 route, bit 1 dual); code 14 = NOTE2 (the note of the second oscillator)
ROUTE = False                                   # SC24: the chain order is chosen per voice by DFLAGS bit 0: 0 = VCA -> FX -> filter, 1 = filter -> VCA -> FX
OS2B0 = 0x3960                                  # X: the second oscillator block, 48 words per voice: +0 TUNE2 +1 FINE2 +2 WAVE2 +3 PW2 +4 MIX +5 BITSYNC zone +6 FM +7 RING +8 BITSYNC position +10 phase +11 signed increment
                                                #    +12 fold drive +13 saw slope +14 pulse threshold +15..18 weights +19 increment +20 direction +21 sync period +22 sync counter +23 sample +24 FM +25 MIX +26 BITSYNC +27 RING (scaled)
NOTE2_OFF, DFLAGS_OFF = 20, 21                  # words of the OSC1 block: the note of the second oscillator, the flags (bit 0 route, bit 1 dual)
VADRUM = False                                  # SC29: the VA-drum engine (inspired by other step-based percussive synthesizers), a variant of the oscillator source chosen per voice by DFLAGS bit 2
                                                # (the ACT message value bit 10): the VCA envelope is a one-shot (attack, then DEC down to 0; the gate length does not matter), two more decay envelopes
                                                # restart with every note: the pitch one (its decay = the SUS value) feeds ENVP, the filter one (its decay = the REL value) feeds ENVF; the LFO is a random
                                                # value per block (LFOP / LFOF / LFOV / LFOW / LFOM = noise amounts) and LRATE is the level of white noise added to the oscillator.  DFLAGS bit 3 (ACT
                                                # value bit 11): the velocity sets the start level of the two extra envelopes.  Words of the OSC1 block: +22 the filter envelope, +23 the pitch envelope
                                                # (both = ENV in the other engines, so the code that reads them is the same), +24 the noise generator, +25 the noise level
VD_EF, VD_EP, VD_NS, VD_NL = 22, 23, 24, 25
LCG_K, LCG_C = 0x0343FD, 0x269EC3               # the noise: s = (s x K + C) mod 2^24 (full period)
KEYF_OFF = 19                                   # word of the oscillator block that holds the key follow (the block uses +0..+18)
LFOSHAPE = False                                # SC43.9 (see use_lfoshape)
ACTFIX = False                                  # SC50.2 / RC4.05 (see use_actfix)
SAMPLER = False                                 # SC44 (see use_sampler)
SM_P, SM_F, SM_S, SM_L, SM_ON, SM_N = 40, 41, 44, 45, 46, 47   # (SAMPLER) words of the OSC1 block: position, fraction (1.23), start, length, playing, the new note's TRIG
SM_TAB, SM_CAP, SM_CAPLEN = 0x1D8D, 0xE80000, 0x3D09           # the pack's sample table (X: start, length, ...), the capture and its length


def use_sampler():
    """SC44 (the user, 2026-10-17: «drum tracks on MIDI tracks, but the pitch is controlled by the noteON, inspired by Circuit Rhythm» · «A, … sample
    selection mode overtakes the note expand view, and the available samples are the whole library … sample flipping» · «since samples are one-hit,
    the vca will default to full open during sample mode and back to normal on the other modes»): a sample source of the own engine, ACT = 3.
      * a new note (control(): the TRIG value, GNEW) restarts it: TRIG & $100 = that sample (TRIG & 63), else code 25 (the track's sample; < 0 =
        the capture); its start / length from the pack's sample table X:$1D8D + 4 N (core 0's, the stock drums'), the position 0;
      * every block (vpre, like the oscillator): the rate = TINC[clamp(NOTE + TUNE)] x 2^38 / TINC[60] = the ratio to note 60 in 9.15 (note 60 = the
        sample as recorded), 32 frames read from the external Y memory with linear interpolation into the ring (r4 / n4 / m4 linear; n4 is saved
        with the registers); the block that could pass the end (up to 64 frames a block) stops it (silence after);
      * the VCA: the envelope term of its target is 1.0 (gain, the envelope amount, the velocity and the tremolo as before): the one-shot opens it;
        the other sources as before."""
    global SAMPLER
    assert OSC3 and VADRUM and GRAN
    SAMPLER = True
N_LSHAPES = 6                                   # (LFOSHAPE) 0 reverse saw (as before), 1 saw, 2 triangle, 3 square, 4 sine, 5 sample & hold
LS_SLEW = False                                 # SC44.3 (use_lfoshape2): shape 6 = slewed sample & hold
SL_PREV = 26                                    # (LS_SLEW) the word of the OSC1 block with the last random value (words 26..39 are free)


def use_actfix():
    """SC50.2 / Beta 5.5 / RC4.05 (the user, 2026-11-01: «los modos turquesa, blanco y lavanda no hacen nada»): shapes 4, 5, 6 of the LFO set bit 15 of the ACT message, so the
    mailbox's value is negative (bipolar codes) and A2 = $FF; after `and #>3,a` the ACT slot was written from the whole accumulator, and the limiter saturated it to $800000: no engine.
    The slot is now written from A1.  Wrong since SC43.9: the tests looked at the LFO's value, never at the slot."""
    global ACTFIX
    ACTFIX = True


def use_lfoshape():
    """SC43.9 (the user, 2026-10-17: «add waveshapes to own synth's lfo»): the LFO of the own engine (one value LV a block per voice, from the phase
    PH += TLFO[LRATE]) had one shape, the reverse saw (LV = -PH).  The shape now comes with the ACT message (bits 13-15 of its value: the mailbox
    keeps bits 8-15 in DFLAGS, so DFLAGS bits 5-7; the other DFLAGS bits are only tested one by one): 0 the reverse saw (the same instructions as
    before), 1 saw (PH), 2 triangle (2 |PH| - 1), 3 square (+1 / -1 by the sign of PH), 4 sine (4 PH (1 - |PH|): the parabola, the limiter at the
    top), 5 sample & hold (a new value of the voice's noise generator, DFLAGS + 3, each time the phase wraps)."""
    global LFOSHAPE
    assert VADRUM and DUAL
    LFOSHAPE = True
LFOSYNC = False                                 # SC44.8 (see use_lfosync)
LFS_INC = 40                                    # (LFOSYNC) word of the OSC2 block (OS2B0 + 48 t + 40; the block uses +0..+23): the ARM's increment of the synced LFO


def use_lfosync():
    """SC44.8 (the user, 2026-10-19: «en los lfo rate, hazlo bipolar (manten 0 dim y lados bright) hacia la derecha, lfo libre, izquierda, lfo a tempo
    con sync en beat 1»): LRATE (code 11) bipolar -64..63: >= 0 = free, PH += TLFO[2 v]; < 0 = synced: PH += the increment the ARM keeps in
    OS2B0 + 48 t + LFS_INC (lfosync.py: from the tempo and the division, and the phase itself set from the sequencer's tick).  The VA-drum's noise
    level (the same knob) = v + 64."""
    global LFOSYNC
    LFOSYNC = True


SHSYNC = False                                  # SC46.1 (use_shsync)


def use_shsync():
    """SC46.1 (a fix of the beta; the user, 2026-10-24: «lfo s&h (random) no funciona»): the sample & hold shapes (5, and 6 slewed) take a new
    value when the phase wraps, seen as p < 0 and p - inc < -1; with the LFO synced (the left half of LRATE, lfosync.py) and the transport running
    the ARM sets the phase to exactly -1 ($800000) at every cycle's start, so p - inc = -1 and the value never changed.  Now p - inc <= -1."""
    global SHSYNC
    assert LFOSYNC
    SHSYNC = True


SUPERSAW = False                                # SC45.5 (use_supersaw)
WSKIP = False                                   # SC56.1 (use_wskip)


def use_wskip():
    """SC56.1 (the user, 2026-11-10: «build 1 and then 2», the CPU items): the oscillator computed all four waves every sample (sine, triangle, the
    supersaw's seven saws with their BLEP checks, the pulse with its two) and mixed them with the morph weights, of which at most two are not 0.  Now
    each wave tests its weight (+15..+18) first and is skipped at 0: the output is the same bit for bit (a mac by 0 adds nothing); the supersaw's six
    detuned phases only pause while its weight is 0 (they free-run, so nothing is heard).  The pulse's BLEP checks need the increment in x0, which the
    saw's part loaded: x0 is loaded again after it.  Cost: 3 instructions a wave and sample + 1 (the increment); 13 words of core 0."""
    global WSKIP
    assert SUPERSAW and BLEP
    WSKIP = True
SS_PH, SS_D, SS_W = 28, 35, 42                  # (SUPERSAW) words of each oscillator block: the six side phases (+28..+33), the detune steps D, 3 D, 6 D (+35..+37),
                                                # the side saws' weight (+42; OSC1: the sampler's words are +40, +41, +44..+47; OSC2: +40 is lfosync's)
SS_D1 = 0.0183                                  # the inner pair's detune at the knob's far right (x the increment); 3 D / 6 D = 0.055 / 0.11: the classic supersaw's spread


def use_supersaw():
    """SC45.5 (the user, 2026-10-20: «Cambia el control de sierra a normal-supersaw», all the knob's travel, 7 saws; «Implementa log/exp a la
    izquierda en triangular», exponential): SHAPE on the saw = s = (m + 1) / 2 (m = the shape, -1 .. 1: the knob's far left = a plain saw, its far
    right = the full supersaw; the envelope / LFO move it as before): six more saws at increment +- D, +- 3 D, +- 6 D (D = 0.0183 s x the
    increment; their phases kept in the block, the signed increment +11 so the soft sync's reversal follows), the centre saw at w (1 - s / 2) / 2,
    each side one at w s / 16 (w = the morph weight of the saw; the other waves are at +-0.5 too).  SHAPE on the triangle, left of the centre:
    t' = t - c / 2 x (1 - t^2), c = -m (exponential ramps: the peaks sharp, the valleys wide; c = 0 at the centre and right of it, where the
    wavefold works as before).  The saw's slope is gone (+13 = c / 2).  The four waves become a subroutine (OW = r4, called three times: the
    single oscillator, OSC2 and OSC1 of the dual one) to make room: one more level of the system stack inside the sample loop."""
    global SUPERSAW
    assert OSC3 and SINEFIX and DUAL
    SUPERSAW = True


FM = False                                      # SC45.6 (use_fm)
FMB0, FM_FLAG, FMS = 0x3E00, 27, 12             # (FM) the operator blocks at X:$3E00 + 48 t (the voices' stride; X:$3D00-$3FFF is free), the flag word of the OSC1 block, the operator stride
F_OUT, F_PH, F_R, F_AMP, F_K, F_M, F_NZ = 0, 1, 2, 3, 4, 5, 9                     # words of an operator block (F_NZ: operator 1's block only)


def use_fm():
    """SC45.6 (the user, 2026-10-21: «can we have FM as another variant for osc?», «4op, A/R with fixed sustain», «include some kick/noise
    percussive algos, some bell and some strings along with the typical algorithms»): a 4-operator FM variant of the oscillator, chosen by the ARM
    (fmeng.py): with the word FM_FLAG of the OSC1 block not 0 (the ARM writes it, only in the plain oscillator mode) the oscillator's samples are the
    FM voice's.  Each sample, for the operators 1..4 in their blocks (X:FMB0 + 48 t + 12 k): the phase += the oscillator's increment (OSC1 + 11:
    the note, TUNE / FINE, the pitch envelope and the vibrato as before) x R (the ratio / 16, from the ARM), the phase modulation 4 x sum(M_kj x
    OUT_j) (the routing matrix from the ARM: the algorithm; M_kk = feedback; the outputs of the previous sample for the operators not yet
    computed), OUT_k = AMP_k x sine (the parabola 4 u (1 - |u|)), the sample = sum(K_k x OUT_k) (the carriers' weights).  AMP_k (the operator's
    envelope x its level), R_k (with the algorithm's detune and the pitch drop) and the noise level (F_NZ, into VD_NL: the VA-drum's noise loop
    adds it) come from the ARM every millisecond: no envelope code here.  Two nested do loops (the system stack two levels deeper)."""
    global FM
    assert OSC3 and DUAL and VADRUM and SUPERSAW
    FM = True


SHORTIMM = False                                # SC46.6 (use_shortimm)
FMVCA = FMWIDE = FMCOMPACT = FMORDER = FMSINE = FMSMOOTH = FBAVG = False       # SC46.6 (use_fmvca ... use_fbavg)
NZ_OFF = 38                                     # (FMCOMPACT) the FM noise level: a word of the OSC1 block (34, 38 and 39 are free)
F_AS, F_O2, F_HC = 9, 10, 11                    # (FMSMOOTH / FBAVG) words of each operator block: the smoothed AMP, the output two samples back, half the feedback


def use_shortimm():
    """SC46.6: room on core 0 with nothing changed: in code()'s text lines the small immediates take their one-word forms (the same operand bit for
    bit): `add / sub / cmp / and / or / eor #>N,a|b` with 0 <= N <= 63 -> `#<N` (6 bits, zero-extended into D1); `move #>V,x0|x1|y0|y1|a|b` with
    V & $FFFF = 0 -> `move #$hh,D` (the fraction in the 8 MSBs, sign-extended, the rest 0: an integer such as #>1 keeps the long form); `move #>N,rn|nn`
    with N < 256 -> `move #N,D`.  Only e()'s lines: the lambdas (sized with 0 in the first pass) and the other modules keep theirs."""
    global SHORTIMM
    SHORTIMM = True


def use_fmvca():
    """SC46.6 (arreglo del FM): with the FM flag the VCA's envelope term is 1.0, as in the sample mode: the engine's envelope (the neutral REL 0 = 2 ms)
    cut the FM release about 2 ms after the note-off and the VCA opened only when the GATE message came (4-6 ms after the note): in FM the level is the
    operators' envelopes; the engine's ADSR shapes the filter and the pitch (and, with fmeng.use_bright, the brightness)."""
    global FMVCA
    assert FM and SAMPLER
    FMVCA = True


def use_fmwide():
    """SC46.6: R = ratio / 128 (the phase step x 128, was x 16): up to 128 x the note, the detune at full resolution (fmeng.use_wide writes it)."""
    global FMWIDE
    assert FM
    FMWIDE = True


def use_fmcompact():
    """SC46.6: the FM loop compacted (r2 walks the operators, r3 stays the OSC1 block, the four outputs read with parallel moves, the parabola
    4 (u - u |u|)); the noise level at OSC1 + NZ_OFF (operator 1's + 9 is free)."""
    global FMCOMPACT
    assert FM
    FMCOMPACT = True


def use_fmorder():
    """SC46.6: the operators computed 4 to 1: every modulator of every algorithm (a higher operator on a lower one) is the same sample's, as on the
    DX7 (the feedback stays one sample back): the timbre no longer changes along the keyboard."""
    global FMORDER
    assert FMCOMPACT
    FMORDER = True


def use_fmsine():
    """SC46.6: each operator's parabola P refined to 0.75 P + 0.25 P |P| (the 3rd harmonic from -28.6 to -47 dB, THD 3.8 % -> 0.5 %)."""
    global FMSINE
    assert FMCOMPACT
    FMSINE = True


def use_fmsmooth():
    """SC46.6: each operator's AMP smoothed sample by sample (one pole, 32 samples): no 1 kHz staircase from the ARM's 1 ms envelope steps."""
    global FMSMOOTH
    assert FMCOMPACT
    FMSMOOTH = True


def use_fbavg():
    """SC46.6: the feedback as on the DX7: the average of the last two outputs (M_kk / 2 x (y[n-1] + y[n-2])): a clean saw over a wider range."""
    global FBAVG
    assert FMCOMPACT
    FBAVG = True


POLY = False                                    # SC46.9 (use_poly)
PV_OFF = 38                                     # (POLY) the word of the OSC2 block (free in every mode) = the base of the track's voice records (0 = one voice)
PV_REC0, PV_RS, PV_N = 0x3E60, 28, 4            # the records: X:PV_REC0 + PV_RS x PV_N x t + PV_RS x v (written by the ARM's poly.py)
PV_NOTE, PV_TGT, PV_TRIG, PV_SEEN, PV_G, PV_TV = 21, 22, 23, 24, 25, 26    # a record: +0..19 = OSC1 + 28..47, +20 = OSC1 + 10 (exchanged), then these
PV_SCR = 0x3F40                                 # X: the ring's first sample
PV_TEMP, PV_SB = 0x33B0, 0x33D0                 # Y: one voice's left / right (32 words each)
POLY2 = False                                   # SC47.3 (use_poly2)
PV_Y0 = 0x3C00                                  # (POLY2) Y: each record's DSP-only extension at Y:PV_Y0 + (the record - PV_REC0) (free: never written, 2026-10-26 probe)
YX_EP, YX_ENV, YX_STG, YX_O2 = 0, 1, 2, 3       #   + 0 OSC1 + 23 (VA-drum pitch envelope, exchanged), + 1 / + 2 the VA-drum amplitude envelope and its stage,
                                                #   + 3..5 OSC2 + 10 / + 20 / + 22, + 6..11 OSC2 + 28..33 (exchanged: the second oscillator's phases, sync state)
PV_PC, PV_EFF = 0x3F41, 0x3F42                  # (POLY2) X: the VA-drum pitch envelope's coefficient this block; a voice's effective target
POLY3 = False                                   # SC47.4 (use_poly3)
PV_FMB = 27                                     # (POLY3) a record's word: the X address of the voice's four FM operator blocks (the ARM's; 0 = none)
FV0, FV_N = 0x3C00, 4                           # (POLY3) X: the FM voices' operator blocks, 48 words each (4 voices in all: free, the 2026-10-26 probe)
PV_R2 = 0x3F43                                  # (POLY3) X: the record pointer kept around a voice's body (the FM loop uses r2)
GLIDE = False                                   # SC47.5 (use_glide)
GO_OFF = 34                                     # (GLIDE) the OSC1 block's pitch offset (1 semitone = 65536): the glide's (one voice) / the unison's detune (a
                                                # voice: record word 6, exchanged); free with the oscillator (the sample mode's SM_L2: never read there)
GK_OFF, LN_OFF = 44, 45                         # (GLIDE) words of the OSC2 block (free): the glide's coefficient a block (the ARM's; 0 = off), the last note
GLIDE2 = False                                  # SC47.6 (use_glide2)
GT_OFF, JMP_OFF, JSN_OFF = 46, 47, 41           # (GLIDE2) words of the OSC2 block (free): the track's glide offset, the ARM's jump counter, the one seen
POLY6 = False                                   # SC47.6 (use_poly6)
FV_ADDRS = [0x3C00 + 48 * s_ for s_ in range(4)]    # (POLY3) the FM voices' operator blocks by slot (POLY6: six)


def use_poly():
    """SC46.9 (the user, 2026-10-25: «Polifonía: todos los modos de MIDI, 4 voces si es posible. Voice stealing idealmente en la más antigua de su
    propio canal. En caso de vcavcf compartidos, nueva nota abre Gate de nuevo. Noteoff desactiva el pitch correspondiente y cierra Gate cuando no
    quedan pitchs activos»), phase 1: the oscillator (one oscillator: the morph, the supersaw) and the sample mode (and its stereo) with 4 voices per
    track; the envelope, the filter, the VCA and the effect stay the track's (one chain).  With OSC2 + PV_OFF not 0 (the ARM's poly.py writes the
    base of the track's 4 records there, only in those two modes) the channel's source runs once per voice instead of once:
      * the voice's own state (the oscillator's phase OSC1 + 10 and its six supersaw phases, the sample's start / length / position / stereo, OSC1
        + 28..47) is exchanged with its record around it (pvx: the same code both ways); the note is read at r2 + PV_NOTE (one voice: r2 = r6 - 2,
        X(NOTE); the voices: the record);
      * a new note = the record's TRIG word changed (a counter the ARM steps: TSEEN keeps the last one seen): TV goes to SM_N (the sample's TRIG
        value: 1 or $100 | a flip; the oscillator ignores it);
      * the voice renders into Y:PV_TEMP (and the stereo's right into Y:PV_SB), then is added to the ring (left) and to the side buffer (right; a
        mono voice adds its left there) x a gain that goes linearly over the block from G to the record's target (the ARM writes 0 or the
        velocity's level): a voice switched off or on fades over one block (0.67 ms); G = target = 0 = silent, skipped;
      * after the voices: the oscillator goes on at o3f; the sample to the stereo's mid / side (SR = WAVE > 0), the side filter and the granular's
        side buffer, as with one voice.
    The mono path is as before (the same output): the sample's body and the oscillator's loop become subroutines (smb / ovb), the stereo's right
    goes to r7 (the side buffer) and its mid / side after the body.  The note's pitch, the shape and the supersaw detune are computed per voice
    (osc0: osc_ctrl with the voice's note).  4 do levels deep at most in the oscillator (the system stack: do #4, jsr, do, jsr)."""
    global POLY
    assert OSCSUB and SMST2 and SUPERSAW and SAMPLER and SHORTIMM
    POLY = True


def use_poly2():
    """SC47.3 (the user, 2026-10-26: «add polyphony to the remaing voices»; «VA-drum: por voz»): the two oscillators and the VA-drum polyphonic too.
      * the records get a DSP-only extension in Y (PV_Y0, the same offset as the record; the ARM writes nothing there): the exchange (pvx) also
        swaps OSC1 + 23 (the VA-drum pitch envelope) and the second oscillator's state (OSC2 + 10 phase, + 20 direction, + 22 the sync counter,
        + 28..33 the supersaw phases); its increment, D and the shape are worked out per voice;
      * two oscillators: the voice's body = osc0 (OSC1, the voice's note), OSC2's control with the voice's note (n4 = 19, the direction's sign to
        + 11), then the two-oscillator loop (now a subroutine, dvb; one voice: jsr dvb);
      * the VA-drum: each voice its own pitch envelope (from the top, or its velocity with DFLAGS bit 3, x the block's coefficient TDEC[SUS]^2)
        and amplitude envelope (the track's attack increment, then x the decay coefficient down to 0: one-shot), its own noise (added to the voice
        before its gain); the voice's gain goes to target x envelope; the VCA's envelope term is 1.0 (as the sample and FM); the filter and its
        envelope stay the track's (one filter a track)."""
    global POLY2
    assert POLY and VADRUM and DUAL
    POLY2 = True


def use_glide():
    """SC47.5 (the user, 2026-10-26: «implementa portamento»; the voice modes retrig / legato / portamento / poly / unison on pad 32): the oscillator's
    pitch (osc_ctrl, both oscillators, so osc0 and with it FM, the supersaw's detune, the VA-drum) gets the OSC1 block's GO_OFF word added (65536 a
    semitone).  Each block (the oscillator modes, ACT = 2, before the voices): a new note moves the offset by (the last note - the note) << 16, then
    it is scaled by the coefficient the ARM writes at OSC2 + GK_OFF (exp(-block / tau); 0 = no glide: the offset stays 0): the pitch glides
    exponentially to the note.  In poly the word is exchanged with the voice records (record word 6): there it is the voice's own offset, the
    unison's detune (the ARM writes it; the track's copy goes back after the voices)."""
    global GLIDE
    assert OSC3 and OSCSUB and POLY
    GLIDE = True


def use_glide2():
    """SC47.6 (the user, 2026-10-26: «Add uni retrig, uni portamento and uni glide»): the glide also under the unison's voices.  The track's glide
    offset moves to OSC2 + GT_OFF (not exchanged with the records): osc_ctrl adds it and the OSC1 word (now only a voice's own offset: the unison's
    detune; cleared each block for the one voice).  The note it follows: the first record's (the unison's note) when the records are on, else the
    track's.  A note change with the ARM's jump counter (OSC2 + JMP_OFF) ahead of the one seen (OSC2 + JSN_OFF) jumps (the offset 0: the unison's
    glide only between held notes); else the offset moves by (the last - the note) << 16; then x GK, towards 0."""
    global GLIDE2
    assert GLIDE
    GLIDE2 = True


BLEP = False                                    # (use_blep)


def use_blep():
    """Study (2026-10-26, «Estudia cómo reducir el aliasing y el ruido»): 2-sample polyBLEP on the oscillator's discontinuous waves (needs SUPERSAW: the
    waves subroutine).  Every saw of the supersaw (the centre = the phase, the six sides) and the pulse's two edges: a check per sample (|u| + inc >= 1:
    the accumulator's extension flag) calls bs (short bscc es), which adds -sgn(u) w r^2 (r = (|u| + inc - 1) / inc, one 24-step division).  The pulse
    = the saw residuals of v = wrap(u - thr) at -w / 2 and of v + 1 at +w / 2.  Only a positive increment is corrected (OSC2 reversed by the soft sync
    stays naive)."""
    global BLEP
    assert SUPERSAW
    BLEP = True
    D.use_shortbs()


BLEP2 = False                                   # (use_blep2)
BLEP4 = False                                   # (use_blep4)
BS_SV = 0x5203                                  # (BLEP4) X of core 0: u kept around the residual (free: gentab.XT_TINC's note, $4700-$5FEF)
WTAA = False                                    # (use_wtaa)
INGAIN = None                                   # (use_ingain) X of core 0: the inputs' gain / 16 (0 = untouched)


def use_ingain(addr):
    """SC52.6 (the user, 2026-11-06: «Knob 3 en advanced setup: gain de las entradas externas»; ingain.py): at the head of vpre both inputs of
    the block (the Y ring, N frames [in1, in2]) x G with the accumulator's limiting: mpy by X:addr (G / 16), asl #4, stored.  X:addr = 0: skipped
    (the stock's samples, bit for bit)."""
    global INGAIN
    INGAIN = addr


def use_wtaa():
    """SC52.6 (the user, 2026-11-06: «Sigue habiendo bastante aliasing en wt»; measured: with SHAPE at 50 the levels keep everything below
    -88 dB, with the warp at either end -19 to -29 dB over the band): the warp bends the phase through the knee K with the slopes 0.5 / K and
    0.5 / (1 - K), so on the steep side the frames are read up to 1 / (2 min (K, 1 - K)) times faster than the increment says (x 10 at the
    ends) and the level chosen for the increment keeps harmonics that the bend carries past Nyquist.  Now the knee and the slopes are made
    first and the level is chosen for the increment x the steeper slope (x 16 max (S1, S2), limited to $7FFFFF): the steep side band-limited,
    the slow side duller in proportion.  SHAPE at 50 (K = 0.5): the same increment, the same level."""
    global WTAA
    assert WT
    WTAA = True


def use_blep2():
    """SC52.5 / RC4.08 (found in RYTHM's va0 and measured here, 2026-11-06; the user: «sí, extiéndelo a los otros modos de sinte si también les
    afecta el bug»): the pulse's rising edge.  The pulse is the sign of u - thr unwrapped (the width works), but use_blep corrected the rising edge
    with -v, v = wrap(u - thr): only at thr = 0 (50 %) is that at the edge, which sits where u wraps; elsewhere the edge stayed naive and a
    correction landed where nothing jumps (u = thr - 1).  Now the rising edge = the residual of -u (lim) at w / 2, before v is made; the value
    (+-0.5 x w) as w / 2 twice; the falling edge (wrap(v + 1)) as before.  Measured (note 96, below 8 kHz): width 20 / 80 from -22 to about
    -76 dB, 50 % unchanged.  The waves subroutine: every engine with the oscillator (one or two oscillators, VA-drum, poly, the wavetable's
    morph without a table)."""
    global BLEP2
    assert BLEP
    BLEP2 = True


def use_blep4():
    """SC52.7 (from RYTHM's RD43, tools/va0.py V3; the user, 2026-11-06: «Sí, pórtalo»): the 4-sample BLEP in place of the 2-sample polyBLEP, on the
    same edges (every saw of the supersaw, the pulse's two edges with use_blep2).  The check is |u| + 2 inc >= 1 (one more add x0,b); the residual
    is the integrated cubic B-spline's, without delay: the distance from the wrap x = (1 - |u|) / inc (q = (|u| + 2 inc - 1) / 2 inc, one 24-step
    division), far (1 <= x < 2) h = (2 - x)^4 / 24, near (x < 1) h = 1/2 - 2/3 x + 1/3 x^3 - 1/8 x^4 (Horner on x0 / y0 / b only: no free registers
    here); a += -sgn(u) 2 y1 h (2 h = 1 at the wrap, as r^2 = 1 before: the same scale).  u is kept in X:BS_SV; x0 comes back from the block's
    increment word (+ 11, OSC 1's effective one with OSC4), x1 and y1 untouched.  Measured in RYTHM (RD42 -> RD43, below 16 kHz): saw C4 / C7
    -49 / -40 -> -67 / -59 dB, pulse 80 -50 / -39 -> -68 / -56, supersaw -52 / -40 -> -67 / -56; about -2.5 dB at 10 kHz."""
    global BLEP4
    assert BLEP2
    BLEP4 = True


FMCAP = False                                   # (use_fmcap)


def use_fmcap():
    """SC55 (from RYTHM's RD44, tools/va0.py fmcap; the user, 2026-11-07: «el FM ha perdido volumen desde el antialiasing en las notas agudas»
    -> «Yes, port it»): OSC 1's effective increment under FM (OSC4: |its modulated phase's step|, the one its BLEP uses) held to 3 x its own
    increment.  Unlimited, a deep FM's step made almost every sample «within 2 increments of a wrap» and the BLEP corrected the whole ramp:
    measured on this firmware in dspemu (a saw under FM from a sine OSC 2 an octave up, FM 90, MIX 0, C7 against C4): RC4.08 / SC52.3 the
    fundamental +0.1 dB, the total -1.4; SC52.4-SC52.6 (OSC4) -2.8 / -5.5; SC52.7-SC54 (BLEP4) -4.3 / -6.8; a plain saw -0.1 in all.  3 x
    rather than 2 x: on RYTHM's model against a 16 x oversampled reference, 3 x keeps the error against it unchanged at every note (2 x gave
    the level back whole but 1-2 dB more error at C5).  Five instructions in the two-oscillator loop (after |the step|: a = 3 inc, b = min)."""
    global FMCAP
    assert OSC4
    FMCAP = True


OSC1X = False                                   # (use_osc1x)
SX_PH, SX_OFF = 39, 8                           # (OSC1X) OSC1's word of the sub's phase (per voice; OSC4's O1_PREV, unused with one oscillator); OM_T + 48 t
                                                #   + SX_OFF.. = the sub's base (0..127, the ARM's), LFO / env depths, level (the DSP's), then the noise's four


def use_osc1x():
    """SC52.8 (the user, 2026-11-07: «el modo 1 oscilador no debe incluir modos de interacción con el segundo ... debería tener funciones propias»;
    chosen: a sub-oscillator and noise, the knob = the amount, Shift = the envelope's depth, the spare knob = the LFO's): one oscillator only (the
    ARM writes zeros otherwise: oscmod.use_solo):
      * per block, before the VA-drum's branch: level = clamp(base / 128 + LV x LFO depth + ENV x env depth, 0, 1) / 2 for the sub (OM_T + 11) and
        the noise (OM_T + 15 and the noise level X:(r7 + 4), which the VA-drum's branch and FM overwrite as before; the other engines no longer
        zero it);
      * per sample, in the oscillator's loop (one voice and every poly voice): the sub's phase += the increment / 2 (OSC1 + SX_PH, per voice), its
        square with the edges over 1/32 of the period (the phase << 5, saturated), x level, added to the oscillator;
      * poly: every voice takes the noise call (pvz2 skips a level 0), not only the VA-drum's and FM's."""
    global OSC1X
    assert OSC4 and VADRUM and POLY2
    OSC1X = True


FOLDLIM = False                                 # (use_foldlim)
FOLD_K = 0x020000                               # (FOLDLIM) the extra fold drive / 8 allowed = FOLD_K / the increment (a one-word immediate: $hh0000)


def use_foldlim():
    """Study (2026-10-26, the user: «Ok a todo»: the wavefold's drive limited by the pitch, a -30 dB target): the fold drive / 8 = 0.125 + min(0.86 m,
    E) with E = FOLD_K / the increment (one 24-step division a block, only when FOLD_K < the increment): the extra drive halves an octave up; with
    FOLD_K = $20000 the drive at most x6.7 at note 72, x3.9 at 84, x2.4 at 96, x1.7 at 108 (no limit below about note 66); never below x1 (no fold)."""
    global FOLDLIM
    assert SUPERSAW
    FOLDLIM = True


def use_poly6():
    """SC47.6 (the user, 2026-10-26: «increase FM polyphony to six shared voices if possible»): six voice records a track (PV_N; X:$3E60 + 168 t +
    28 v, up to $3FAF; their DSP-only extensions in Y:$3C00..$3D4F), the scratch words moved after them (X:$3FE4..), six FM voices' operator blocks
    (X:$3C00 + 48 s for s 0..4, the sixth at $3FB4: free, the 2026-10-26 probe).  poly.use_v5 allows six FM voices to one track (3 + 3 with both)."""
    global POLY6, PV_N, PV_SCR, PV_PC, PV_EFF, PV_R2, FV_ADDRS
    assert POLY3
    POLY6 = True
    PV_N = 6
    PV_SCR, PV_PC, PV_EFF, PV_R2 = 0x3FE4, 0x3FE5, 0x3FE6, 0x3FE7
    FV_ADDRS = [0x3C00 + 48 * s_ for s_ in range(5)] + [0x3FB4]
    assert PV_REC0 + 2 * PV_RS * PV_N <= FV_ADDRS[5] and FV_ADDRS[5] + 48 <= PV_SCR


FMC1 = False                                    # SC51.4 (use_fmc1)
FC1_MARK = 0x5A0F5A                             # (FMC1) core 0 writes it into a slot's phases, smoothed AMPs and y[n - 2] after each block: another value = the ARM wrote


def use_fmc1():
    """SC51.4 (the user, 2026-11-04: «amplía el número de voces ahora»; granular_dsp.use_fmc1): the FM voices on DSP core 1.  The FM slots' operator
    blocks together at X:$4000 (free: S494D2): 12 poly voices (6 a track: poly.use_v10) at X:$4000 + 48 s and the two tracks' own after them
    (FMB0 = $4240).  Core 0's FM loop becomes a copy (fmb): the ARM's writes to a slot's state words (a phase, the smoothed AMP, y[n - 2]: a note's
    start) seen against FC1_MARK step a reset count (its + 36), its stamp (+ 12, = CNT) and age (+ 24: blocks in a row, to 2); the increment, the
    stamp, the reset count and the four operators' R, AMP, K, M1-M4, feedback's half go to the shared slot (granular_dsp.SHF + its offset); its
    32 samples come from OUTF[RDOFS] + the offset once its age is 2 (core 1 is two blocks behind), zeros before."""
    global FMC1, FV_ADDRS, FV0, FMB0
    assert POLY6 and FMCOMPACT and FMORDER and FMSINE and FMSMOOTH and FBAVG and FMWIDE
    FMC1 = True
    FV0 = 0x4000
    FV_ADDRS = [FV0 + 48 * s_ for s_ in range(12)]
    FMB0 = FV0 + 12 * 48


FM8 = False                                     # (use_fm8)
F8_M, F8_AS, F8_O2, F8_HC, F8_N = 5, 13, 14, 15, 64     # (FM8) an operator's words on core 0 (16 each): + 0 OUT, + 1 PH, + 2 R, + 3 AMP, + 4 K, + 5..12 M1-M8,
                                                #   + 13 AS, + 14 O2, + 15 HC; the slot's + 64 (operator 5's OUT) = N, the operators the algorithm uses (0 = 4)


def use_fm8():
    """The 8-operator FM (granular_dsp.use_fm8): a slot = 8 operators of 16 words on core 0 too, X:$4000 + 128 s (12 poly voices) and the tracks'
    own at FMB0 + 128 t ($4600, $4680: X $4000-$46FF, free on core 0 to $5FFF).  fmb: the reset check on the N operators, the stamp (+ 16), the age
    (+ 32), the reset count (+ 48) as before, then the shared slot = the increment, stamp, reset count, N, and for each of the N operators R, AMP, K,
    M1..M_N, HC at + 4 + 12 k (+ 11 = HC); N = 0 (a slot the ARM never gave one) = 4."""
    global FM8, FV_ADDRS, FMB0
    assert FMC1
    FM8 = True
    FV_ADDRS = [FV0 + 128 * s_ for s_ in range(12)]
    FMB0 = FV0 + 12 * 128


def use_poly3():
    """SC47.4 (the user, 2026-10-26: «add polyphony to the remaing voices»; «FM: 4 voces en total»): FM polyphonic too.  Each FM voice has its own
    four operator blocks (X:FV0 + 48 s, the ARM's slot s: the phases, outputs, smoothed AMP, y[n - 2] stay there, no exchange) which the ARM fills
    as the track's (R / AMP per voice, the routing K / M / HC copied); the record's PV_FMB = their address.  The voice's body = osc0 (its increment,
    the FM's base) + the FM loop (now a subroutine, fmb, entered with a = the blocks' address; one voice: the track's FMB0 + 48 t), then its noise
    (pvz2, at the level the FM loop copied from OSC1 + NZ_OFF: the record's + 10, the ARM's per voice).  r2 is kept around the body (PV_R2)."""
    global POLY3
    assert POLY2 and FM and FMCOMPACT and FMORDER
    POLY3 = True


SCALEMAC = False                                # SC46.9 (use_scalemac)


def use_scalemac():
    """SC46.9: room on core 0 with nothing changed (the FM study's reserve, «dsp-scale-by-mac»): v x $10410 (0..127 -> 0..$7FFFF0: the morph position, MIX,
    FM, RING, BITSYNC) was v << 16 + v << 10 + v << 4 in 8-9 words; now a = v << 16, x0 = a, mac x0,y1,a with y1 = $020800 (exact: (v << 16) x
    $020800 x 2 >> 24 = v << 10 + v << 4, a0 = 0).  -16 words."""
    global SCALEMAC
    assert OSC3
    SCALEMAC = True


OSCSUB = False                                  # SC46.7 (use_oscsub)


def use_oscsub():
    """SC46.7: room on core 0 with nothing changed (the FM study's reserve, «dsp-oscctrl-subroutine»): osc_ctrl (the oscillator's pitch, shape and
    morph weights, ~190 words) was expanded twice, for OSC1 and OSC2; now one subroutine with OW = r4 and the increment's slot at x:(r4+n4)
    (n4 = 11 / 19; m4 linear first): the caller loads the note into a.  -181 words, the same output (the SC45.5 wcall precedent)."""
    global OSCSUB
    assert OSC3
    OSCSUB = True


SMSTEREO = False                                # SC46.7 (use_smstereo)
SM_S2, SM_SR, SM_T0, SM_T1, SM_T2 = 28, 29, 30, 31, 32   # (SMSTEREO) words of the OSC1 block (the supersaw's, free in the sample mode): the right sample's start,
                                                #   stereo this note, the position / fraction at the block's start, the ring's pointer
SIDE0 = 0x3340                                  # (SMSTEREO) Y: the side of voice t at SIDE0 + 48 t (32 words); X: its filter's state (2 words) at the same address


def use_smstereo():
    """SC46.7 (the user, 2026-10-25: «haz midi 1_2 stereo»): the sample mode (ACT = 3) of MIDI 1 / 2 in stereo: with WAVE (OSC 1 page, K7: in the
    sample mode it did nothing) above 0 when a note starts, the track's sample N is the left and N + 1 (63 -> 0) the right (the pack's samples are
    mono: a stereo sample = two slots in a row; the length = the shorter of the two; the capture stays mono).  Each block the right is read with the
    left's positions (the same pitch), then mid / side: the mid (L + R) / 2 goes the track's way (the VCA, the effect, the filter, the mixer strip:
    level, pan, sends); the side (L - R) / 2 x the width (WAVE << 16) goes through the engine's filter too (its 12 dB stage, a state of its own) and
    into the granular's side buffer (granular_dsp.SOUT, its half RDOFS): core0_sides adds it before the master filter with the VCA gain and the track
    level (the granular's mid / side).  The filter becomes a subroutine (blk_filter) for that second call."""
    global SMSTEREO
    assert SAMPLER and SLOPES
    SMSTEREO = True


SMSWAP = False                                  # SC47 (use_smswap)


def use_smswap():
    """SC47 (the user, 2026-10-26, on Beta 3.26: «con wave a la derecha completamente, dos samples por los dos canales … puede que su rango no esté
    llegando a 127?»): measured on the whole core 0 (the mix arrays after smp_post, steady state, DC to Nyquist): the separation was right but the
    sides the other way round (the granular's sides are + right: a side (L - R) / 2 put the first sample on the RIGHT), and WAVE stops at 126 (the
    oscillator's morph), so the width topped at 0.98.  Now the side = -(L - R) / 2 x WAVE x $10410: the first sample on the left, 126 = the whole
    width.  (The negation is in the multiply, mpy -x0,y1: «mpy y1,x0» is not a legal pair and its long form takes x0 unsigned, so a negative width
    there came out positive.)"""
    global SMSWAP
    assert SMSTEREO
    SMSWAP = True


SMST2 = False                                   # SC46.8 (use_smstereo2)
SM_K, SM_L2, SM_FAR = 43, 34, 39                # (SMST2) words of the OSC1 block: the right's distance (the ARM writes it; free in every mode), the right's length,
                                                #   the furthest position of the block (the sample mode's)


def use_smstereo2():
    """SC46.8 (the user, 2026-10-25: «duración ajustada a sample más largo (pausar reproducción del corto al final para no pisar fuera)» · «shift+sample
    ya seleccionado, manteniendo la distancia en caso de que se cambie el primero»): the right sample = (N + K) & 63, K from OSC1 + SM_K (smst.py
    writes it: Shift + a sample in the picker); the note lasts as long as the longer of the two: each side's length is its own, a side whose block
    would pass its end plays silence from that block on (its reads are discarded), the note ends when both have."""
    global SMST2
    assert SMSTEREO
    SMST2 = True


import re as _re
_SI_ALU = _re.compile(r"^(add|sub|cmp|and|or|eor) #>(\$[0-9a-fA-F]+|\d+),(a|b)$")
_SI_MV = _re.compile(r"^move #>(\$[0-9a-fA-F]+|\d+),(x0|x1|y0|y1|a|b)$")
_SI_MR = _re.compile(r"^move #>(\$[0-9a-fA-F]+|\d+),([rn][0-7])$")


def short_imm(l):
    """(SHORTIMM) the one-word form of a text line, or the line itself"""
    num = lambda s: int(s[1:], 16) if s[0] == "$" else int(s)
    m = _SI_ALU.match(l)
    if m and 0 <= num(m.group(2)) <= 63: return "%s #<$%x,%s" % (m.group(1), num(m.group(2)), m.group(3))
    m = _SI_MV.match(l)
    if m and num(m.group(1)) <= 0xFFFFFF and num(m.group(1)) & 0xFFFF == 0: return "move #$%02x,%s" % (num(m.group(1)) >> 16, m.group(2))
    m = _SI_MR.match(l)
    if m and num(m.group(1)) < 256: return "move #%d,%s" % (num(m.group(1)), m.group(2))
    return l


def use_lfoshape2():
    """SC44.3 (the user, 2026-10-18: «add s&h (stepped random) and slewed s&h (glided random) as waveshapes»): shape 6 of the own engine's LFO =
    slewed sample & hold: when the phase wraps the old random value goes to OSC1 + SL_PREV and the voice's noise generator (DFLAGS + 3) gives a new
    one, as shape 5; every block LV = prev + (new - prev) x (p + 1) / 2: a straight glide from one random value to the next over the cycle."""
    global N_LSHAPES, LS_SLEW
    assert LFOSHAPE and SL_PREV - DFLAGS_OFF == 5
    N_LSHAPES, LS_SLEW = 7, True


GENTAB = False                                  # SC49.7 (gentab.py): TINC built at DSP start at GEN_TINC; the program keeps its top octave (TINC_S)
GEN_TINC = 0x3ECE                               # (GENTAB) 129 words, past the program's end (gentab.GEN_TINC)
XTABS = set()                                   # (gentab.use_xtab) the generated tables read from core 0's X instead of P (TINC, TLFO)
RATIO2 = False                                  # SC52.2 (use_ratio2)


def use_ratio2():
    """SC52.2 (the user, 2026-11-05: «haz que la afinación gruesa de osc2 haga ratios de osc1 y la fina, detune»): OSC 2's TUNE word (code 32) is
    in 1/256 semitone (the ARM sends 12 log2(ratio) x 256, vcf21.use_ratio2); at the OSC 2 call of the oscillator subroutine a = note + W / 256 - W
    (the fraction in a0), so the subroutine's 'add TUNE, asl #16' gives (note + W / 256) << 16 exactly.  FINE (1/128 semitone, +-50 cents) = the
    detune, as before."""
    global RATIO2
    assert OSCSUB and DUAL
    RATIO2 = True


OSC4 = False                                    # SC52.4 (use_osc4)
OM_T = 0x5400                                   # (OSC4) X of core 0, a track's words at OM_T + 48 t (= r6 + OM_T - VB0): + 0 / 1 LFO / env -> MIX, + 2 / 3 -> RING,
                                                #   + 4 / 5 -> FM (the ARM's, -64..63), + 6 OSC 1 -> OSC 2 (the DSP's, a block)
O1_PREV, BW_S, PM_PREV, INC_SV = 39, 40, 41, 44  # (OSC4) words of the OSC1 block (per voice: poly exchanges + 28..47; the sample's only, free in this mode):
                                                #   OSC 1's last output, the bitwise term's smoothed value, OSC 1's last modulated phase, the increment kept


def use_osc4():
    """SC52.4 (the user, 2026-11-06: «Al usar las interacciones de onda (fm, sync, bitwise...) se produce bastante ruido»; chosen: the hard sync,
    the polyBLEP with FM, the FM curve, the bitwise smoothing; K5 = «Centro: 0. Derecha: osc2>osc1 ... hasta 50/50. Izquierda: lo opuesto»; OSC 1's
    page: LFO / env -> FM, RING, MIX), two oscillators:
      * the hard sync (zone 1 of BITSYNC): when OSC 1 wraps, OSC 2 starts again at -1 + the fraction of the sample since the wrap x its increment
        (no jitter); the zone's position = OSC 2 up 0..31.75 semitones (the classic sweep); the soft sync (the slave reversed every N cycles: half
        and sixth subharmonics off the note) is gone, so is the reversed increment (the polyBLEP saw it negative and did nothing);
      * FM (code 33, 64 = the centre): p = (FM - 64) / 64 + LFO / env x their depths (OM_T + 4 / 5), saturated to +-1, t = |p|: up to 0.5 the
        main direction 4 t^2 (the curve: finer low amounts), then main 1.5 - t and the other t - 0.5 (50 / 50 at the end); p > 0:
        OSC 2 -> OSC 1 (OS2 + 24, as before), p < 0: OSC 1 -> OSC 2 (OM_T + 6: OSC 2's phase + 8 x it x OSC 1's last sample);
      * MIX / RING + their LFO / env depths, clamped 0..1;
      * OSC 1's polyBLEP with the effective increment |phase - its last modulated phase| (FM moved the phase: the nominal one corrected the wrong
        samples), the increment word kept around the call;
      * the bitwise term (bitwise - base) through a one-pole low-pass (k = 1/2, about 5 kHz);
      * OSC 2's note in poly: the voices' OSC 2 call now takes RATIO2's transform too (it added the 1/256-semitone TUNE as semitones: OSC 2 at
        the top with any ratio but 1)."""
    global OSC4
    assert DUAL and OSCSUB and RATIO2 and POLY2 and SUPERSAW and BLEP and SCALEMAC
    OSC4 = True


WT = False                                      # (use_wavetable)
WT_N, WT_B = 39, 43                             # (WT) words of the OSC2 block (free in every mode), the ARM's: the table's frames (0 = the oscillator), its Y base
WT_A, WT_B2, WT_W, WT_K, WT_S1, WT_S2 = 28, 29, 30, 31, 32, 33   # (WT) words of each oscillator block (the supersaw's phases: no supersaw in the
                                                # wavetable): frame A's address at the level, frame B's, B's weight, the warp's knee, its two slopes / 16
WT_F, WT_RS, WT_WS = 0x5200, 0x5201, 0x5202     # (WT) X of core 0: the voice's frames (0 = the waves), r4 and the weight kept around a sample
WT_FRAME, WT_LEVEL = 0x4800, 0x400              # (WT) a frame = 18 levels of 1024 words (the Nova tables' layout); level L keeps WT_H[L] harmonics
WT_H = (256, 256, 256, 192, 128, 96, 64, 48, 32, 24, 16, 12, 8, 6, 4, 3, 2, 1)


def use_wavetable():
    """The wavetable engine (the user, 2026-11-05: «Select wavetables in engine mode. Knob layout on osc1 and osc2 views»; one table per patch,
    up to 9 frames, both oscillators, each its own position): the oscillator (ACT = 2) with the ARM's OSC2 + WT_N = the frames of the track's
    table at Y:OSC2 + WT_B (external, 1024-aligned; frame f level L at + f $4800 + L $400, the Nova tables' layout).  Per block (osc_ctrl, each
    oscillator): the morph position q (WAVE + LFO / env -> morph, as the waves' morph) x (frames - 1) = i + f: frame i, frame i + 1 at weight f;
    the level = the first from 2 whose harmonics stay under Nyquist at the increment (inc <= 2^23 / WT_H[L]); the shape s = (m + 1) / 2 (SHAPE +
    env / LFO -> shape, the supersaw's word) -> the warp's knee K = 0.95 - 0.9 s and its slopes 1/32 / K, 1/32 / (1 - K).  Per sample (the head
    of the waves' subroutine): u = (phase + 1) / 2 bent through (K, 0.5), the two frames read with linear interpolation (m4 = $3FF: the frame's
    1024 words wrap), mixed by f, half scale (the waves' level).  Needs SUPERSAW (the waves' subroutine and its shape word) and gentab.use_xtab."""
    global WT
    assert SUPERSAW and DUAL and OSCSUB and XTABS
    WT = True
GRAN = False                                    # SC36: the granular engine of DSP core 1 (granular_dsp): DFLAGS bit 4 (ACT bit 12) = this voice plays OUT instead of the oscillator; GNEW counted for core 1
GATEREL = False                                  # SC23.3: release 0 = a ~2 ms release (a basic gate); see use_gaterel
GATE_RKC = None                                  # set by use_gaterel: the release coefficient per block
VFF = False                                     # SC22: the chain is VCA -> FX -> filter (False: filter -> FX -> VCA as SC20..SC21.4)
OSC = False                                     # SC22.1: oscillator source (ACT = 2): the track's ring input is replaced by an oscillator (sine / triangle / saw / pulse) at the pitch of NOTE + TUNE
                                                # (+ fine + vibrato), then the usual chain.  Mailbox codes 22..26 (TUNE, FINE, WAVE, PW, LFOP) land in the second block at X:OSB0 + 48 t + (code - 22)
OSB0 = 0x3900                                   # +0 TUNE (-64..63 semitones), +1 FINE (-64..63, +-53 cents), +2 WAVE (0 sine, 1 triangle, 2 saw, 3 pulse), +3 PW (0..127, 64 = 50 %), +4 LFOP (vibrato depth,
                                                #    -64..63, +-1 semitone), +5 phase (24 bit, one cycle = 2^24), +6 increment of the block
OSC_AMP_NOTE = "oscillator level 0.5 (0x400000)"
OSC2 = False                                    # SC22.2: oscillator v2 (mathematical oscillators): the pitch in semitones (1 semitone = 65536) = NOTE + TUNE + FINE / 128 + ENVP x ENV x 24 + LFOP x LV x 6, interpolated
                                                # between the table steps; the shape m = (PW - 64) / 64 + ENVW x ENV + LFOW x LV (saturating at +-1) is, per waveform: sine / triangle: wavefold (m <= 0: none, m = 1: the
                                                # drive is x7.9 and the signal folds back); saw: the slope of the ramp (m = 0 straight, m = 1 parabolic r^2, m = -1 logarithmic 2 r - r^2); pulse: the pulse width (m = 0: 50 %).
                                                # Block words: +0 TUNE +1 FINE +2 WAVE +3 PW +4 LFOP +5 ENVP +6 ENVW +7 LFOW +8 phase +9 increment +10 shape parameter (fold drive / m / threshold, computed per block)
OSC3 = False                                    # SC22.3: oscillator v3: the WAVE value (0..126) is a continuous morph position over sine (0) - triangle (42) - saw (84) - square (126) that the envelope (ENVM) and the LFO
                                                # (LFOM) move; the four waves are computed and mixed with tent weights; the shape parameter (PW 0..100, 50 = centre) acts on every wave as in OSC2.  Block words: +0 TUNE
                                                # +1 FINE +2 WAVE +3 PW +4 LFOP +5 ENVP +6 ENVW +7 LFOW +8 ENVM +9 LFOM +10 phase +11 increment +12 fold drive +13 saw slope +14 pulse threshold +15..18 weights of the four waves
O_PH, O_INC = 5, 6                              # the phase and the increment words of the oscillator block (8 / 9 with OSC2, 10 / 11 with OSC3)


def use_sinefix():
    global SINEFIX
    SINEFIX = True


def use_typezones():
    global TYPEZONE
    assert OSC3
    TYPEZONE = True


def use_dual():
    """SC24: second oscillator, interactions, per-voice chain order, 7-bit mailbox codes (needs use_osc3 and use_typezones)."""
    global CODE7, DUAL, ROUTE
    assert OSC3 and TYPEZONE
    CODE7 = DUAL = ROUTE = True


def use_vadrum():
    """SC29: the VA-drum engine (needs use_dual)."""
    global VADRUM
    assert DUAL
    VADRUM = True


VDPERC = False                                  # Alpha 7.55 (use_vdperc)
VD_CK = 40                                      # (VDPERC) the OSC2 block's word (free in every mode: no code, no ARM writes it) with the click's level
MT_W, MT_I, MT_PH = 34, 35, 28                  # (VDPERC) OSC2 block words, free with one oscillator: the metallic weight / 3, 4 x OSC1's increment, the six
                                                #   phases (OSC2's supersaw phases: poly already exchanges them per voice through the Y extension)
MT_R = (1.0, 1.4827, 1.8003, 2.5460, 2.6303, 3.8967)   # (VDPERC) the six squares' ratios (the classic analogue cymbal / hi-hat oscillator bank)


def use_vdperc():
    """Alpha 7.55 (the user, 2026-11-29: «I want the VA-drum to allow more percussive sounds: kicks, hats, snares»; chose «Fuente metálica»,
    «Bombo: barrido y clic», metallic on «WAVE's square end», the click by «Velocity», the sweep «Double, re-tune the bank»):
      * the pitch envelope reaches twice as far in the VA-drum (about 4 octaves): modterm(5)'s scale is 0x300000 and the other engines put ENV / 2
        in OSC1 + 23 (VD_EP), so the oscillator's envelope -> pitch is as before;
      * a click at each hit, from the velocity: a new note sets the click level (OS2 + VD_CK) = (velocity / 128)^2; each block of a VA-drum the
        noise level gets it and it falls to 0.45 (a burst of about 2 ms, through the track's filter like the noise);
      * the metallic source: with the VA-drum and one oscillator, the square's morph weight goes to six squares at fixed inharmonic ratios
        (MT_R) of the note's increment, added per sample after the four waves (WAVE's square end = metallic; sine, triangle, saw as before);
        phases at OS2 + 28..33, 4 x the increment at OS2 + 35, the weight / 3 at OS2 + 34 (0 = off)."""
    global VDPERC
    VDPERC = True                                # (the chain switches VADRUM / POLY2 / OSCSUB on later: checked where the code is made)


def use_stglide():
    global STGLIDE
    STGLIDE = True


def use_gatefix():
    global GATEFIX
    GATEFIX = True


def use_gaterel(tau=0.002):
    """SC23.3: with REL = 0 the VCA release is a ~2 ms exponential (a basic gate) instead of the 40 ms the table gives for the shortest setting."""
    global GATEREL, GATE_RKC
    GATEREL = True
    GATE_RKC = q24(math.exp(-D1.NFR / (D1.FS * tau)))


def use_osc2():
    global OSC, OSC2, O_PH, O_INC
    OSC, OSC2, O_PH, O_INC = True, True, 8, 9


def use_osc3():
    global OSC, OSC2, OSC3, O_PH, O_INC
    OSC, OSC2, OSC3, O_PH, O_INC = True, True, True, 10, 11
KEYK = 32                                       # key tracking to the cutoff, fixed (table steps per 128 note units)
N_CODES = 21
QK, Q0 = D1.QK, D1.Q0
q24 = D1.q24


def code(base, tabs, premix, ret_old):
    tinc = GEN_TINC if GENTAB else "TINC"                                         # (GENTAB) the generated table's fixed address
    ts = "x" if "TINC" in XTABS else "p"                                          # (gentab.use_xtab) TINC in X
    """tabs: P addresses of TATK, TDEC, TLFO, TF (drums2_dsp); premix / ret_old: where vpre / vret continue (SC10's premix, the old operand of the P:$D21 chain)."""
    a = D.Asm(base)
    L = a.label
    def e(*lines):
        for l in lines: a.emit(T(short_imm(l) if SHORTIMM else l))
    def X(off): return "x:(r6+$%x)" % off
    def ld_tab(name, idx_reg, dst):           # dst = TABLE[idx_reg] (idx_reg is a or b, clobbered; uses r0)
        e("add #>$%x,%s" % (tabs[name], idx_reg), "move %s,r0" % idx_reg); a.emit(D.NOP); e("move %s:(r0),%s" % ("x" if name in XTABS else "p", dst))
    def ld(addr, reg): e("move x:>$%x,%s" % (addr, reg))
    def st(reg, addr): e("move %s,x:>$%x" % (reg, addr))

    # ================================================================ control of one voice (r6 = block); falls through; clobbers a, b, x0, x1, y0, y1, r0, r7
    def mailbox(p):
        # ---- mailbox
        e("move %s,x0" % X(MB), "move %s,a" % X(MBL), "eor x0,a", "move a1,x1")
        a.emit(JCLR(23, "x1"), p + "mbd")
        e("move x0,%s" % X(MBL), "move x0,a", "lsr #16,a", "and #>$%x,a" % (0x7f if CODE7 else 0x1f), "move a1,y1", "move y1,a", "tst a"); a.emit(J("eq"), p + "mbd")
        e("cmp #>%d,a" % (39 if CODE7 else 31 if OSC3 else 29 if OSC2 else 26 if OSC else N_CODES)); a.emit(J("gt"), p + "mbd")
        if DUAL:                                                                  # code 14 (the dead FXMOD slot of the ARM table) = the note of the second oscillator
            e("cmp #>14,a"); a.emit(J("ne"), p + "n14")
            e("move r6,b", "sub #>%d,b" % (VB0 - OSB0 - NOTE2_OFF)); a.emit(J("al"), p + "mj")
            L(p + "n14")
        elif TYPEZONE: e("cmp #>14,a"); a.emit(J("eq"), p + "mbd")                # FXMOD comes from the FX type now
        if OSC:
            e("cmp #>21,a"); a.emit(J("gt"), p + "mo")
            e("move r6,b", "add a,b", "add #>1,b"); a.emit(J("al"), p + "mj")
            L(p + "mo")
            if CODE7: e("cmp #>31,a"); a.emit(J("gt"), p + "m2")
            e("move r6,b", "add a,b", "sub #>%d,b" % (VB0 - OSB0 + 22))
            if CODE7: a.emit(J("al"), p + "mj"); L(p + "m2"); e("move r6,b", "add a,b", "sub #>%d,b" % (VB0 - OS2B0 + 32))
            L(p + "mj"); e("move b,r7"); a.emit(D.NOP)
        else:
            e("move r6,b", "add a,b", "add #>1,b", "move b,r7"); a.emit(D.NOP)
        e("move x0,a", "and #>$ffff,a", "move a1,y0", "move y0,a", "cmp #>$8000,a"); a.emit(J("lt"), p + "pos")
        e("sub #>$10000,a")
        L(p + "pos"); e("move a,x:(r7)")
        if TYPEZONE:
            e("move y1,b", "cmp #>13,b"); a.emit(J("eq"), p + "z13")
            e("cmp #>16,b"); a.emit(J("eq"), p + "z16")
            if DUAL:
                e("cmp #>19,b"); a.emit(J("eq"), p + "z19")
                e("cmp #>37,b"); a.emit(J("eq"), p + "z37")
            a.emit(J("al"), p + "mbd")
            for zc_ in (13, 16) + ((37,) if DUAL else ()):                        # a = the value p (0..127): zone t = 7 p >> 7 -> the slot of the code, position f = 7 p & 127
                L(p + "z%d" % zc_)
                e("move a1,b", "asl #3,a,a", "sub b,a", "move a1,y0", "lsr #7,a", "move a,x:(r7)", "move y0,a", "and #>$7f,a")
                if zc_ == 13: e("move a,x:(r7+1)")
                elif zc_ == 37: e("move a,x:(r7+3)")                              # BITSYNC: the zone in the slot (+5), the position at +8
                else:
                    e("move r6,b", "sub #>%d,b" % (VB0 - OSB0 - KEYF_OFF), "move b,r0"); a.emit(D.NOP)
                    e("move a,x:(r0)")
                a.emit(J("al"), p + "mbd")
            if DUAL:                                                              # ACT: the value = act | route << 8 | dual << 9 -> the ACT slot keeps act, DFLAGS keeps the two flags
                L(p + "z19")
                e("move a1,y0", "and #>3,a", "move a1,x:(r7)" if ACTFIX else "move a,x:(r7)", "move y0,a", "lsr #8,a", "and #>%d,a" % (255 if LFOSHAPE else 31 if GRAN else 15 if VADRUM else 3), "move a1,y0")
                e("move r6,b", "sub #>%d,b" % (VB0 - OSB0 - DFLAGS_OFF), "move b,r0"); a.emit(D.NOP)
                e("move y0,a", "move a,x:(r0)")
                a.emit(J("al"), p + "mbd")
        L(p + "mbd")

    subs = []                                                                     # (OSCSUB) subroutines emitted after vpre's end

    def control(p):
        # ---- voice switched on: restart
        e("move %s,a" % X(ACTP), "tst a"); a.emit(J("ne"), p + "ao")
        e("move #>1,x0", "move x0,%s" % X(ACTP), "move x0,%s" % X(GINIT), "move #>0,x0", "move x0,%s" % X(ENV), "move x0,%s" % X(STG))
        L(p + "ao")
        # ---- envelope
        if VADRUM: e("move r6,a", "sub #>%d,a" % (VB0 - OSB0 - DFLAGS_OFF), "move a,r7"); a.emit(D.NOP)       # r7 = DFLAGS (+1 the filter envelope, +2 the pitch envelope, +3 the noise, +4 its level)
        if GATEFIX:
            e("move %s,a" % X(GATE), "tst a"); a.emit(J("eq"), p + "gf")
            e("move %s,a" % X(STG), "tst a"); a.emit(J("ne"), p + "gf")
            e("move #>1,x0", "move x0,%s" % X(GNEW))
            L(p + "gf")
        e("move %s,a" % X(GNEW), "tst a"); a.emit(J("eq"), p + "ng")
        if SAMPLER:                                                              # (SAMPLER) the TRIG value for the sample (r7 = DFLAGS), in the sample mode only
            e("move %s,b" % X(ACT), "cmp #>3,b"); a.emit(J("ne"), p + "nsn")
            e("move a,x:(r7+%d)" % (SM_N - DFLAGS_OFF))
            L(p + "nsn")
        if VADRUM:                                                               # a new note: the two extra envelopes start from the top (DFLAGS bit 3: from the velocity)
            if VDPERC: e("move %s,a" % X(VEL), "asl #16,a,a", "move a,x0", "mpy x0,x0,a", "move a,x:(r7+%d)" % (OS2B0 - OSB0 + VD_CK - DFLAGS_OFF))   # (VDPERC) the click
            e("move #>$7fffff,x0", "move x:(r7),a", "and #>8,a"); a.emit(J("eq"), p + "vt")
            e("move %s,a" % X(VEL), "asl #16,a,a", "move a,x0")
            L(p + "vt"); e("move x0,x:(r7+1)", "move x0,x:(r7+2)")
        e("move #>0,x0", "move x0,%s" % X(GNEW), "move %s,a" % X(P_ATK), "tst a"); a.emit(J("ne"), p + "ga")
        e("move #>$7fffff,x0", "move x0,%s" % X(ENV), "move #>2,x0", "move x0,%s" % X(STG)); a.emit(J("al"), p + "ng")
        L(p + "ga"); e("move #>0,x0", "move x0,%s" % X(ENV), "move #>1,x0", "move x0,%s" % X(STG))
        L(p + "ng")
        if VADRUM: e("move x:(r7),a", "and #>4,a"); a.emit(J("ne"), p + "go")    # VA-drum: a one-shot, the end of the gate does nothing
        e("move %s,a" % X(GATE), "tst a"); a.emit(J("ne"), p + "go")            # gate off: stages 1..3 -> release
        e("move %s,a" % X(STG), "tst a"); a.emit(J("eq"), p + "go"); e("cmp #>4,a"); a.emit(J("ge"), p + "go")
        e("move #>4,x0", "move x0,%s" % X(STG))
        L(p + "go")
        e("move %s,b" % X(P_ATK), "asr b", "move #>63,a", "sub b,a"); ld_tab("TATK", "a", "x0"); e("move x0,%s" % X(ATKINC))
        e("move %s,b" % X(P_DEC), "asr b", "add #>64,b"); ld_tab("TDEC", "b", "x0"); e("move x0,%s" % X(DKC))
        e("move %s,b" % X(P_REL), "asr b", "add #>64,b"); ld_tab("TDEC", "b", "x0"); e("move x0,%s" % X(RKC))
        if GATEREL:                                                              # REL = 0: a plain gate, the release lasts ~2 ms (instead of the 40 ms of the table)
            e("move %s,a" % X(P_REL), "tst a"); a.emit(J("ne"), p + "rk")
            e("move #>$%x,x0" % GATE_RKC, "move x0,%s" % X(RKC))
            L(p + "rk")
        e("move %s,a" % X(P_SUS), "asl #16,a,a", "move a,%s" % X(SUSF))
        if VADRUM:                                                               # VA-drum: the VCA envelope decays to 0 (the SUS value is the decay of the pitch envelope)
            e("move x:(r7),a", "and #>4,a"); a.emit(J("eq"), p + "vs")
            e("clr a", "move a,%s" % X(SUSF))
            L(p + "vs")
        e("move %s,a" % X(STG), "tst a"); a.emit(J("eq"), p + "e0")
        e("cmp #>1,a"); a.emit(J("eq"), p + "e1"); e("cmp #>2,a"); a.emit(J("eq"), p + "e2"); e("cmp #>3,a"); a.emit(J("eq"), p + ("e2" if STGLIDE else "e3"))
        # 4 release: ENV *= RKC; below 1/256: idle
        e("move %s,x0" % X(ENV), "move %s,y0" % X(RKC), "mpy y0,x0,a", "move a,%s" % X(ENV), "cmp #>$8000,a"); a.emit(J("ge"), p + "ee")
        L(p + "e0"); e("move #>0,x0", "move x0,%s" % X(ENV), "move x0,%s" % X(STG)); a.emit(J("al"), p + "ee")
        L(p + "e1")                                                              # attack: ENV += ATKINC
        e("move %s,a" % X(ENV), "move %s,x0" % X(ATKINC), "add x0,a", "cmp #>$7fffff,a"); a.emit(J("lt"), p + "e1s")
        e("move #>$7fffff,a", "move #>2,x0", "move x0,%s" % X(STG))
        L(p + "e1s"); e("move a,%s" % X(ENV)); a.emit(J("al"), p + "ee")
        L(p + "e2")                                                              # decay: ENV = SUS + (ENV - SUS) * DKC
        e("move %s,x0" % X(SUSF), "move %s,a" % X(ENV), "sub x0,a", "move a,y1", "move %s,y0" % X(DKC), "mpy y1,y0,a", "add x0,a", "move a,%s" % X(ENV))
        if STGLIDE:                                                              # sustain (3): the same glide, no stage change
            e("move %s,a" % X(STG), "cmp #>3,a"); a.emit(J("eq"), p + "ee")
            e("move %s,a" % X(ENV), "sub x0,a", "cmp #>$2000,a"); a.emit(J("gt"), p + "ee")
            e("move #>3,x0", "move x0,%s" % X(STG))
        else:
            e("move %s,a" % X(ENV), "sub x0,a", "cmp #>$2000,a"); a.emit(J("gt"), p + "ee")
            e("move x0,%s" % X(ENV), "move #>3,x0", "move x0,%s" % X(STG)); a.emit(J("al"), p + "ee")
            L(p + "e3"); e("move %s,x0" % X(SUSF), "move x0,%s" % X(ENV))
        L(p + "ee")
        # ---- LFO (reverse sawtooth only): PH += TLFO[LRATE]; LV = -PH
        if LFOSYNC:                                                               # < 0: the ARM's increment; >= 0: TLFO[2 v]
            e("move %s,a" % X(P_LRATE), "tst a"); a.emit(J("ge"), p + "lfr")
            e("move r6,b", "sub #>%d,b" % (VB0 - OS2B0 - LFS_INC), "move b,r0"); a.emit(D.NOP); e("move x:(r0),x0"); a.emit(J("al"), p + "lfi")
            L(p + "lfr"); e("asl a"); ld_tab("TLFO", "a", "x0")
            L(p + "lfi")
        else:
            e("move %s,a" % X(P_LRATE)); ld_tab("TLFO", "a", "x0")
        if LFOSHAPE:                                                              # the shape from DFLAGS bits 5-7 (r7 = DFLAGS)
            e("move %s,a" % X(PH), "add x0,a", "move a1,%s" % X(PH))
            e("move x:(r7),b", "lsr #5,b", "and #>7,b", "tst b"); a.emit(J("eq"), p + "l0")
            e("move %s,a" % X(PH))                                                # the wrapped phase p
            for k in range(1, N_LSHAPES):
                e("cmp #>%d,b" % k); a.emit(J("eq"), p + "l%d" % k)
            a.emit(J("al"), p + "l0")
            L(p + "l1"); a.emit(J("al"), p + "lw")                                # saw: p
            L(p + "l2"); e("abs a", "sub #>$400000,a", "asl a"); a.emit(J("al"), p + "lw")             # triangle: 2 |p| - 1
            L(p + "l3"); e("move #>$800000,b", "move #>$7fffff,x0", "tst a", "tge x0,a", "tlt b,a"); a.emit(J("al"), p + "lw")   # square (x0, y0, b: dead here)
            L(p + "l4"); e("move a1,x0", "abs a", "move #>$7fffff,b", "sub a,b", "move b1,y0", "mpy y0,x0,a", "asl #2,a,a"); a.emit(J("al"), p + "lw")   # sine
            L(p + "l5")                                                           # sample & hold: a new value when the phase wraps (p < 0 and p - inc < -1)
            e("tst a"); a.emit(J("ge"), p + "le")
            e("sub x0,a", "cmp #>$800000,a"); a.emit(J("gt" if SHSYNC else "ge"), p + "le")
            e("move x:(r7+3),x0", "move #>$%x,y0" % LCG_K, "mpy y0,x0,a", "asr a", "move a0,b", "add #>$%x,b" % LCG_C, "move b1,x:(r7+3)", "move b1,a")
            a.emit(J("al"), p + "lw")
            if LS_SLEW:
                L(p + "l6")                                                       # slewed sample & hold: y1 = p; at a wrap prev = the old value, a new one
                e("move a,y1", "tst a"); a.emit(J("ge"), p + "l6v")
                e("sub x0,a", "cmp #>$800000,a"); a.emit(J("gt" if SHSYNC else "ge"), p + "l6v")
                e("move x:(r7+3),x0", "move x0,x:(r7+%d)" % (SL_PREV - DFLAGS_OFF), "move #>$%x,y0" % LCG_K, "mpy y0,x0,a", "asr a", "move a0,b", "add #>$%x,b" % LCG_C, "move b1,x:(r7+3)")
                L(p + "l6v")                                                      # LV = prev + (new - prev) x (p + 1) / 2 (the halves keep it in range)
                e("move y1,a", "asr a", "add #>$400000,a", "move a1,x0")
                e("move x:(r7+3),b", "asr b", "move x:(r7+%d),a" % (SL_PREV - DFLAGS_OFF), "asr a", "sub a,b", "move b1,y0")
                e("mpy y0,x0,a", "asl a", "move x:(r7+%d),x1" % (SL_PREV - DFLAGS_OFF), "add x1,a")
                a.emit(J("al"), p + "lw")
            L(p + "l0"); e("neg a")                                               # the reverse saw: as before (from the unwrapped sum)
            L(p + "lw"); e("move a,%s" % X(LV))
            L(p + "le")
        else:
            e("move %s,a" % X(PH), "add x0,a", "move a1,%s" % X(PH), "neg a", "move a,%s" % X(LV))
        if OSC1X:                                                                # (OSC1X) the sub's level, the noise's (a: the noise level for X:(r7 + 4))
            e("move r6,a", "add #>$%x,a" % (OM_T - VB0 + SX_OFF), "move a,r0"); a.emit(D.NOP)
            a.emit(lambda t: [0x0BF080, t], "om_sx"); a.emit(lambda t: [0x0BF080, t], "om_sx")
            e("move a,x:(r7+4)")
        if VADRUM:
            e("move x:(r7),a", "and #>4,a"); a.emit(J("ne"), p + "vd")
            if VDPERC:                                                           # (VDPERC) the pitch's ENV / 2 (the scale doubled)
                e("move %s,b" % X(ENV), "move b,x:(r7+1)", "asr b", "move b,x:(r7+2)")
                if not OSC1X: e("move #>0,x0", "move x0,x:(r7+4)")
                a.emit(J("al"), p + "vx2")
            elif OSC1X: e("move %s,x0" % X(ENV), "move x0,x:(r7+1)", "move x0,x:(r7+2)"); a.emit(J("al"), p + "vx2")
            else: e("move %s,x0" % X(ENV), "move x0,x:(r7+1)", "move x0,x:(r7+2)", "move #>0,x0", "move x0,x:(r7+4)"); a.emit(J("al"), p + "vx2")    # the other engines: one envelope for everything, no noise
            L(p + "vd")
            for par, off in ((P_SUS, 2), (P_REL, 1)):                            # the decays of the pitch and the filter envelopes
                e("move %s,b" % X(par), "asr b", "add #>64,b"); ld_tab("TDEC", "b", "x0"); e("mpy x0,x0,a", "move a,x0", "move x:(r7+%d),y0" % off, "mpy y0,x0,a", "move a,x:(r7+%d)" % off)   # (the coefficient squared: twice as fast as the VCA table, 20 ms at 0)
            e("move %s,a" % X(P_LRATE), *(("add #>64,a",) if LFOSYNC else ()), "asl #15,a,a", "move a,x:(r7+4)")        # the noise level (LRATE 127 = 0.5, the level of the oscillator; LFOSYNC: v + 64)
            if VDPERC:                                                           # (VDPERC) + the click, which falls to 0.45 each block
                ck = "x:(r7+%d)" % (OS2B0 - OSB0 + VD_CK - DFLAGS_OFF)
                e("move %s,x0" % ck, "add x0,a", "move a,x:(r7+4)", "move #>$39999a,y0", "mpy y0,x0,b", "move b,%s" % ck)
            e("move x:(r7+3),x0", "move #>$%x,y0" % LCG_K, "mpy y0,x0,a", "asr a", "move a0,b", "add #>$%x,b" % LCG_C, "move b1,x:(r7+3)", "move b1,%s" % X(LV))   # LV = a random value per block
            L(p + "vx2")
        # ---- filter: type 0 (DJ) = FILT bipolar, low-pass left / high-pass right, centre off; types 1 band-pass, 2 notch, 3 tilt EQ: FILT = the cutoff (tilt: the direction),
        #      + ENVF * ENV + LFOF * LV + the key tracking (in table steps), table TF[0..63]
        e("move %s,x0" % X(P_ENVF), "move %s,y0" % ("x:(r7+1)" if VADRUM else X(ENV)), "mpy y0,x0,b")
        e("move %s,x0" % X(P_LFOF), "move %s,y0" % X(LV), "mac y0,x0,b")
        if DUAL:                                                                 # two oscillators: the key follow takes the mean of the two notes
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0 - KEYF_OFF), "move a,r0"); a.emit(D.NOP)
            e("move x:(r0+2),a", "and #>2,a"); a.emit(J("eq"), p + "kn1")
            e("move %s,a" % X(NOTE), "move x:(r0+1),x0", "add x0,a", "asr a"); a.emit(J("al"), p + "kn2")
            L(p + "kn1"); e("move %s,a" % X(NOTE))
            L(p + "kn2"); e("sub #>60,a", "asl #16,a,a", "move a,y0")
            e("move x:(r0),x0", "mac y0,x0,b")
        elif TYPEZONE:                                                           # the key follow (0..127) of the filter type's zone replaces the fixed KEYK
            e("move %s,a" % X(NOTE), "sub #>60,a", "asl #16,a,a", "move a,y0")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0 - KEYF_OFF), "move a,r0"); a.emit(D.NOP)
            e("move x:(r0),x0", "mac y0,x0,b")
        else:
            e("move %s,a" % X(NOTE), "sub #>60,a", "asl #16,a,a", "move a,y0", "move #>%d,x0" % KEYK, "mac y0,x0,b")
        e("move %s,a" % X(P_FTYPE), "tst a"); a.emit(J("ne"), p + "ft")
        e("move %s,a" % X(P_FILT), "cmp #>2,a"); a.emit(J("gt"), p + "hp")
        e("cmp #>$fffffe,a"); a.emit(J("lt"), p + "lp")
        # centre: no filter unless a modulation depth is set
        e("move %s,a" % X(P_ENVF), "tst a"); a.emit(J("ne"), p + "cm")
        e("move %s,a" % X(P_LFOF), "tst a"); a.emit(J("ne"), p + "cm")
        e("move #>0,x0", "move x0,%s" % X(FMODE)); a.emit(J("al"), p + "fq")
        L(p + "cm"); e("move #>1,x0", "move x0,%s" % X(FMODE), "move #>$3f,a"); a.emit(J("al"), p + "fi")
        L(p + "lp"); e("move #>1,x0", "move x0,%s" % X(FMODE), "move %s,a" % X(P_FILT), "add #>$40,a"); a.emit(J("al"), p + "fi")
        L(p + "hp"); e("move #>2,x0", "move x0,%s" % X(FMODE), "move %s,a" % X(P_FILT)); a.emit(J("al"), p + "fi")
        L(p + "ft")                                                              # types 1..3: FMODE = type + 2 (3 band-pass, 4 notch, 5 tilt, 6 tilt the other way)
        if TILT:
            e("add #>2,a", "move a1,x0", "move x0,%s" % X(FMODE), "cmp #>5,a"); a.emit(J("ne"), p + "fb")
            e("move %s,a" % X(P_FILT), "tst a"); a.emit(J("lt"), p + "tb")
            e("move #>6,x0", "move x0,%s" % X(FMODE))
            L(p + "tb"); e("move #>32,a"); a.emit(J("al"), p + "fi")
        elif SLOPES:
            e("move a1,x0", "move x0,%s" % X(FMODE))                             # FMODE = the filter type (1 LP12, 2 HP12, 3 BP, 4 notch, 5 LP24, 6 HP24)
        else:
            e("add #>2,a", "move a1,x0", "move x0,%s" % X(FMODE))
        L(p + "fb"); e("move %s,a" % X(P_FILT), "add #>64,a", "asr a")
        L(p + "fi")
        e("add b,a", "tst a"); a.emit(J("ge"), p + "i2"); e("move #>0,a")
        L(p + "i2"); e("cmp #>$3f,a"); a.emit(J("le"), p + "i3"); e("move #>$3f,a")
        L(p + "i3"); ld_tab("TF", "a", "x0"); e("move x0,%s" % X(FF))
        e("move %s,a" % X(P_RES), "asl #16,a,a", "move a,x0", "move #>$%x,y0" % QK, "mpy y0,x0,b")
        e("move #>$%x,a" % q24(Q0), "sub b,a", "move a,%s" % X(FQ))
        L(p + "fq")
        # ---- FX amount (0 = off) and its parameter: threshold = 0.25 + 0.75 * mod (soft: ceiling, hard: clip level, fold: fold point); wavefold: fold point 0.5, bias (mod - 64) / 128
        e("move %s,a" % X(P_FXAMT), "asl #16,a,a", "move a,%s" % X(DRVF))
        e("move %s,a" % X(P_FXTYPE), "cmp #>3,a"); a.emit(J("ne"), p + "fp1")
        e("move %s,a" % X(P_FXMOD), "sub #>64,a", "asl #16,a,a", "move a,%s" % X(FXB), "move #>$400000,x0", "move x0,%s" % X(FXP)); a.emit(J("al"), p + "fp9")
        L(p + "fp1")
        e("move #>0,x0", "move x0,%s" % X(FXB), "move %s,a" % X(P_FXMOD), "asl #16,a,a", "move a,b", "asr b", "asr #2,a,a", "add b,a", "add #>$200000,a", "move a,%s" % X(FXP))
        L(p + "fp9")
        # ---- VCA target T (unity = $100000, full scale = x8): GAIN < 64: GAIN / 64, above: 1 .. 7.9 (+18 dB); + ENVA * ENV * velocity; * tremolo
        e("move %s,a" % X(P_GAIN), "cmp #>64,a"); a.emit(J("ge"), p + "gh")
        e("asl #14,a,a"); a.emit(J("al"), p + "gx")
        L(p + "gh"); e("sub #>64,a", "move a,b", "asl #3,a,a", "sub b,a", "asl #14,a,a", "add #>$100000,a")
        L(p + "gx")                                                              # a = T0 (kept in a: the next lines use b, x0, y0 only)
        if SAMPLER:                                                              # the sample: the envelope term at 1.0 (the VCA open for the one-shot)
            e("move %s,b" % X(P_ENVA), "asl #%d,b,b" % (17 if BISEND else 16), "move b,x0", "move %s,b" % X(ACT), "move #>$7fffff,y0", "cmp #>3,b"); a.emit(J("eq"), p + "vso")
            if FMVCA: e("move x:(r7+%d),b" % (FM_FLAG - DFLAGS_OFF), "tst b"); a.emit(J("ne"), p + "vso")      # (FMVCA) FM: open too (r7 = DFLAGS)
            if POLY2:                                                                 # (POLY2) the VA-drum in poly: open (each voice its envelope)
                e("move x:(r7),b", "and #>4,b"); a.emit(J("eq"), p + "vsp")
                e("move x:(r7+%d),b" % (OS2B0 + PV_OFF - OSB0 - DFLAGS_OFF), "tst b"); a.emit(J("ne"), p + "vso")
                L(p + "vsp")
            e("move %s,y0" % X(ENV))
            L(p + "vso"); e("mpy x0,y0,b")
        else:
            e("move %s,b" % X(P_ENVA), "asl #%d,b,b" % (17 if BISEND else 16), "move b,x0", "move %s,y0" % X(ENV), "mpy x0,y0,b")
        e("move b,x0", "move %s,b" % X(VEL), "asl #16,b,b", "move b,y0", "mpy x0,y0,b")
        if BISEND:
            e("asr #3,b,b", "add b,a", "tst a"); a.emit(J("ge"), p + "tp"); e("clr a")
            L(p + "tp"); e("move a,x1")
            e("move %s,a" % X(P_LFOV), "tst a"); a.emit(J("eq"), p + "nt")                                              # tremolo: * (1 - |depth| * (1 - LV') / 2), LV' = LV (depth > 0) or -LV (depth < 0)
            e("move %s,b" % X(LV)); a.emit(J("ge"), p + "ts"); e("neg a", "neg b")
            L(p + "ts"); e("asl #17,a,a", "move a,y0", "move #>$7fffff,a", "sub b,a", "asr a", "move a,x0", "mpy y0,x0,a")
        else:
            e("asr #3,b,b", "add b,a", "move a,x1")
            e("move %s,a" % X(P_LFOV), "tst a"); a.emit(J("eq"), p + "nt")                                              # tremolo: * (1 - depth * (1 - LV) / 2)
            e("asl #16,a,a", "move a,y0", "move #>$7fffff,a", "move %s,b" % X(LV), "sub b,a", "asr a", "move a,x0", "mpy y0,x0,a")
        e("move #>$7fffff,b", "sub a,b", "move b,y0", "mpy x1,y0,a", "move a,x1")
        L(p + "nt")
        e("move x1,%s" % X(GT))
        # VCAON: the VCA stage runs unless GAIN = 64 with no envelope amount and no tremolo
        e("move %s,a" % X(P_ENVA), "tst a"); a.emit(J("ne"), p + "von")
        e("move %s,a" % X(P_LFOV), "tst a"); a.emit(J("ne"), p + "von")
        e("move %s,a" % X(P_GAIN), "cmp #>64,a"); a.emit(J("ne"), p + "von")
        e("move #>0,x0", "move x0,%s" % X(VCAON), "move #>$100000,x0", "move x0,%s" % X(GT), "move x0,%s" % X(GCUR)); a.emit(J("al"), p + "vx")
        L(p + "von"); e("move #>1,x0", "move x0,%s" % X(VCAON))
        L(p + "vx")
        e("move %s,a" % X(GINIT), "tst a"); a.emit(J("eq"), p + "gi")
        e("move %s,x0" % X(GT), "move x0,%s" % X(GCUR), "move #>0,x0", "move x0,%s" % X(GINIT))
        L(p + "gi")
        e("move %s,a" % X(GT), "move %s,x0" % X(GCUR), "sub x0,a", "asr #5,a,a", "move a,%s" % X(GINC))
        if OSC3:
            # ---- oscillator v3: the pitch (as OSC2), the shape parameters of the three families, the morph weights of the four waves
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "oi")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            if GLIDE2:                                                                # the glide (GLIDE2): the track's offset in OSC2 + GT_OFF
                G2 = OS2B0 - OSB0
                e("move #0,x0", "move x0,x:(r3+%d)" % GO_OFF)                           # one voice: no own offset
                e("move x:(r3+%d),a" % (G2 + PV_OFF), "tst a"); a.emit(J("eq"), p + "gnm")   # the records on: the first one's note (the unison's)
                e("move a1,r4"); a.emit(D.NOP); e("move x:(r4+%d),a" % PV_NOTE); a.emit(J("al"), p + "gnn")
                L(p + "gnm"); e("move %s,a" % X(NOTE))
                L(p + "gnn"); e("move x:(r3+%d),x0" % (G2 + LN_OFF), "move a,x:(r3+%d)" % (G2 + LN_OFF), "sub x0,a"); a.emit(J("eq"), p + "gls")
                e("move x:(r3+%d),b" % (G2 + JMP_OFF), "move x:(r3+%d),x0" % (G2 + JSN_OFF), "cmp x0,b"); a.emit(J("eq"), p + "glg")
                e("move b,x:(r3+%d)" % (G2 + JSN_OFF), "clr b"); a.emit(J("al"), p + "glm")          # a jump: the offset 0
                L(p + "glg"); e("asl #16,a,a", "move x:(r3+%d),b" % (G2 + GT_OFF), "sub a,b")
                L(p + "glm"); e("move b,x0"); a.emit(J("al"), p + "glk")
                L(p + "gls"); e("move x:(r3+%d),x0" % (G2 + GT_OFF))
                L(p + "glk"); e("move x:(r3+%d),y0" % (G2 + GK_OFF), "mpy y0,x0,b", "tst b"); a.emit(J("ge"), p + "glp")
                e("add #>1,b")
                L(p + "glp"); e("move b,x:(r3+%d)" % (G2 + GT_OFF))
            elif GLIDE:                                                               # the glide: GO = (GO - (the note - the last) << 16) x GK
                G2 = OS2B0 - OSB0
                e("move %s,a" % X(NOTE), "move x:(r3+%d),x0" % (G2 + LN_OFF), "move a,x:(r3+%d)" % (G2 + LN_OFF), "sub x0,a", "asl #16,a,a")
                e("move x:(r3+%d),b" % GO_OFF, "sub a,b", "move b,x0", "move x:(r3+%d),y0" % (G2 + GK_OFF), "mpy y0,x0,b", "tst b"); a.emit(J("ge"), p + "glp")
                e("add #>1,b")                                                            # (towards 0: the floor of a negative would stay a few units flat)
                L(p + "glp"); e("move b,x:(r3+%d)" % GO_OFF)
            def modterm(off, src, scale):                                             # the modulation depths are the OSC1 block's (shared by both oscillators)
                e("move x:(r3+%d),b" % off, "asl #17,b,b", "move b,x0", "move %s,y0" % src, "mpy y0,x0,b")
                if scale != 0x7fffff: e("move b,x0", "move #>$%x,y0" % scale, "mpy y0,x0,b")
            def ox(OW, k): return "x:(%s+n4)" % OW if k == "n4" else "x:(%s)" % OW if k == 0 else "x:(%s+%d)" % (OW, k)
            def osc_ctrl(OW, note, lab, inc_off):                                       # OW = the block of the oscillator (r3 = OSC1, r4 = OSC2), note = the operand of its note
                if note: e("move %s,a" % note)                                           # (OSCSUB: the caller loads it)
                e("move %s,x0" % ox(OW, 0), "add x0,a", "asl #16,a,a")
                if GLIDE: e("move x:(r3+%d),x0" % GO_OFF, "add x0,a")                     # the glide / the unison's detune (OSC1's word for both oscillators)
                if GLIDE2: e("move x:(r3+%d),x0" % (OS2B0 - OSB0 + GT_OFF), "add x0,a")    # (GLIDE2) the track's glide
                e("move %s,b" % ox(OW, 1), "asl #9,b,b", "add b,a")
                modterm(5, "x:(r3+%d)" % VD_EP if VADRUM else X(ENV), 0x300000 if VDPERC else 0x180000); e("add b,a")
                modterm(4, X(LV), 0x060000); e("add b,a")
                e("tst a"); a.emit(J("ge"), p + "s1" + lab); e("clr a")
                L(p + "s1" + lab); e("cmp #>$7effff,a"); a.emit(J("le"), p + "s2" + lab); e("move #>$7effff,a")
                L(p + "s2" + lab); e("move a1,x1", "move x1,b", "asr #16,b,b")
                e("move x1,a", "and #>$ffff,a", "asl #7,a,a", "move a,y1")
                a.emit(lambda x: T("add #>$%x,b" % x), tinc); e("move b,r0"); a.emit(D.NOP); e("move %s:(r0)+,x0" % ts, "move %s:(r0),y0" % ts)
                e("move y0,a", "sub x0,a", "move a,y0", "mpy y1,y0,a", "move x0,b", "add a,b", "move b1,%s" % ox(OW, inc_off))
                # the shape m = (PW - 50) / 50 + ENVW x ENV + LFOW x LV (saturating); fold drive / 8 = 0.125 + 0.86 max(m, 0); saw slope m; pulse threshold 0.94 m
                e("move %s,a" % ox(OW, 3), "sub #>50,a", "asl #17,a,a", "move a,x0", "move #>$51eb85,y0", "mpy y0,x0,a", "asl a")
                modterm(6, X(ENV), 0x7fffff); e("add b,a")
                modterm(7, X(LV), 0x7fffff); e("add b,a")
                e("move a,x0", "tst a"); a.emit(J("ge"), p + "w0" + lab); e("clr a")
                L(p + "w0" + lab); e("move a,y1", "move #>$6e147b,y0", "mpy y1,y0,b")
                if FOLDLIM:                                                           # the extra drive at most FOLD_K / the increment (keeps x0 = m)
                    e("move %s,y1" % ox(OW, inc_off), "move #>$%x,a" % FOLD_K, "cmp y1,a"); a.emit(J("ge"), p + "fl" + lab)
                    e("andi #$fe,ccr", "rep #24", "div y1,a", "move a0,a", "cmp a,b", "tgt a,b")
                    L(p + "fl" + lab)
                e("move #>$100000,a", "add b,a", "move a,%s" % ox(OW, 12))
                if not SUPERSAW: e("move x0,%s" % ox(OW, 13), "move #>$7851ec,y0", "mpy y0,x0,b", "move b,%s" % ox(OW, 14))
                else:
                    e("move #>$7851ec,y0", "mpy y0,x0,b", "move b,%s" % ox(OW, 14))                     # the pulse threshold 0.94 m
                    e("move x0,b", "neg b", "tst b"); a.emit(J("ge"), p + "tc" + lab); e("clr b")
                    L(p + "tc" + lab); e("asr b", "move b,%s" % ox(OW, 13))                             # the triangle's curve c / 2 = max(-m, 0) / 2
                    e("move x0,b", "asr b", "add #>$400000,b", "move b,%s" % ox(OW, SS_W))            # s = (m + 1) / 2 (kept in +42 until the weights)
                    e("move b,y0", "move %s,x0" % ox(OW, inc_off), "mpy y0,x0,b", "move b,x0", "move #>$%x,y0" % int(round(SS_D1 * (1 << 23))), "mpy y0,x0,b")
                    e("move b,%s" % ox(OW, SS_D), "move b,a", "asl a", "add b,a", "move a,%s" % ox(OW, SS_D + 1), "asl a", "move a,%s" % ox(OW, SS_D + 2))   # D, 3 D, 6 D
                # the morph position q = WAVE x 0x10410 (126 -> 0x7ffffc) + ENVM x ENV + LFOM x LV, clamped to 0..1; 3 q = i + f: the weights (1 - f) of wave i and f of wave i + 1
                if SCALEMAC: e("move #>$20800,y1", "move %s,a" % ox(OW, 2), "asl #16,a,a", "move a,x0", "mac x0,y1,a")
                else: e("move %s,a" % ox(OW, 2), "asl #16,a,a", "move %s,b" % ox(OW, 2), "asl #10,b,b", "add b,a", "move %s,b" % ox(OW, 2), "asl #4,b,b", "add b,a")
                modterm(8, X(ENV), 0x7fffff); e("add b,a")
                modterm(9, X(LV), 0x7fffff); e("add b,a")
                e("tst a"); a.emit(J("ge"), p + "m1" + lab); e("clr a")
                L(p + "m1" + lab); e("cmp #>$7fffff,a"); a.emit(J("le"), p + "m2" + lab); e("move #>$7fffff,a")
                L(p + "m2" + lab)
                if WT:                                                                # the track's table: frames, level, the warp
                    W2 = OS2B0 - OSB0
                    e("move x:(r3+%d),b" % (W2 + WT_N), "move b,x:>$%x" % WT_F, "tst b"); a.emit(J("eq"), p + "nw" + lab)
                    def knee():
                        e("move %s,x0" % ox(OW, SS_W), "move #>$733333,y0", "mpy y0,x0,a", "move #>$79999a,b", "sub a,b", "move b1,%s" % ox(OW, WT_K))   # K
                        e("move b1,x0", "move #>$040000,a", "andi #$fe,ccr", "rep #24", "div x0,a", "move a0,%s" % ox(OW, WT_S1))
                        e("move #>$7fffff,a", "sub x0,a", "move a1,x0", "move #>$040000,a", "andi #$fe,ccr", "rep #24", "div x0,a", "move a0,%s" % ox(OW, WT_S2))
                    if WTAA:                                                     # (WTAA) the knee first; the level's increment = inc x 16 max (S1, S2)
                        e("move a,%s" % ox(OW, WT_W))                            # (q kept in the weight's word)
                        knee()
                        e("move a0,x0", "move %s,b" % ox(OW, WT_S1), "cmp x0,b"); a.emit(J("ge"), p + "aa" + lab)
                        e("move x0,b")
                        L(p + "aa" + lab); e("move b1,x0", "move %s,y0" % ox(OW, inc_off), "mpy y0,x0,a", "asl #4,a,a", "move a,%s" % ox(OW, WT_A))   # (limited)
                        e("move %s,a" % ox(OW, WT_W), "move x:(r3+%d),b" % (W2 + WT_N))
                    e("sub #>1,b", "move a,x0", "move b1,y0", "mpy y0,x0,a")                        # a1 = i, a0 = 2 f (q (n - 1))
                    e("move a0,b", "lsr #1,b", "move b1,%s" % ox(OW, WT_W))                          # frame i + 1's weight
                    e("move a1,b", "move b1,y1", "asl #11,b,b", "move b1,x0", "asl #3,b,b", "add x0,b")   # i x $4800
                    e("move x:(r3+%d),x0" % (W2 + WT_B), "add x0,b", "add #>$%x,b" % (2 * WT_LEVEL), "move %s,a" % ox(OW, WT_A if WTAA else inc_off))
                    a.emit(lambda t: [0x60F400, t + 2 if isinstance(t, int) else 0], "wt_tab"); a.emit(D.NOP)     # move #>wtt + 2,r0
                    L(p + "lv" + lab); e("move p:(r0)+,x0", "cmp x0,a"); a.emit(J("le"), p + "lvd" + lab)
                    e("add #>$%x,b" % WT_LEVEL); a.emit(J("al"), p + "lv" + lab)
                    L(p + "lvd" + lab); e("move b1,%s" % ox(OW, WT_A), "move y1,a", "cmp y0,a"); a.emit(J("ge"), p + "wl" + lab)
                    e("add #>$%x,b" % WT_FRAME)
                    L(p + "wl" + lab); e("move b1,%s" % ox(OW, WT_B2))
                    if not WTAA: knee()
                    a.emit(J("al"), p + "we" + lab)
                    L(p + "nw" + lab)
                e("asr #2,a,a", "tfr a,b", "asl a", "add b,a")              # a = 3 q / 4 (22 bits)
                e("move a1,b", "and #>$1fffff,b", "asl #2,b,b", "move b1,y1", "asr #21,a,b")        # y1 = f (23 bit), b1 = i
                e("clr a", "move a,%s" % ox(OW, 15), "move a,%s" % ox(OW, 16), "move a,%s" % ox(OW, 17), "move a,%s" % ox(OW, 18))
                e("move %s,a" % OW, "add #>15,a", "add b,a", "move a,r0"); a.emit(D.NOP)
                e("move #>$7fffff,a", "move y1,x0", "sub x0,a", "move a,x:(r0)+", "move y1,x:(r0)")
                if SUPERSAW:                                                              # the saw's weight w: the centre w (1 - s / 2) / 2, each side w s / 16
                    e("move %s,x0" % ox(OW, SS_W), "move %s,y0" % ox(OW, 17), "mpy y0,x0,b", "move y0,a", "asr b", "sub b,a", "asr a", "move a,%s" % ox(OW, 17),
                      "asr #3,b,b", "move b,%s" % ox(OW, SS_W))
                if WT: L(p + "we" + lab)
                if VDPERC:                                                            # (VDPERC) the VA-drum with one oscillator: the square's weight -> the metallic bank
                    M2 = OS2B0 - OSB0
                    e("move x:(r3+%d),b" % DFLAGS_OFF, "and #>6,b", "cmp #>4,b"); a.emit(J("ne"), p + "mtn" + lab)
                    if WT: e("move x:>$%x,b" % WT_F, "tst b"); a.emit(J("ne"), p + "mtn" + lab)
                    e("move %s,x0" % ox(OW, 18), "move #>$2aaaab,y0", "mpy y0,x0,b", "move b,x:(r3+%d)" % (M2 + MT_W), "clr b", "move b,%s" % ox(OW, 18))
                    e("move %s,b" % ox(OW, inc_off), "asl #2,b,b", "move b,x:(r3+%d)" % (M2 + MT_I)); a.emit(J("al"), p + "mtx" + lab)
                    L(p + "mtn" + lab); e("clr b", "move b,x:(r3+%d)" % (M2 + MT_W))
                    L(p + "mtx" + lab)
            if OSC4 and not any(getattr(f_, "om", 0) for f_ in subs):
                def om_subs():
                    L("om_mm")                                                        # a += LFO x x:(r0)+ + env x x:(r0)+ (depths -64..63 = +-1); clobbers b, x0, y0
                    for src in (X(LV), X(ENV)): e("move x:(r0)+,b", "asl #17,b,b", "move b,x0", "move %s,y0" % src, "mpy y0,x0,b", "add b,a")
                    a.emit(D.RTS)
                    L("om_n2")                                                        # a = OSC 2's note -> + TUNE's ratio (RATIO2), + the sync sweep
                    e("asl #16,a,a", "move x:(r4),b", "asl #8,b,b", "add b,a", "asl #8,b,b", "sub b,a", "asr #16,a,a")
                    e("move x:(r4+5),b", "cmp #>1,b"); a.emit(J("ne"), "om_n2x")
                    e("move x:(r4+8),b", "asr #2,b,b", "add b,a")                         # position / 4 semitones
                    L("om_n2x"); a.emit(D.RTS)
                    if OSC1X:
                        L("om_sx")                                                    # r0 -> [base, LFO, env, level]: level = clamp(base / 128 + the mods, 0, 1) / 2 (a too); r0 + 4
                        e("move x:(r0)+,a", "asl #16,a,a"); a.emit(lambda t: [0x0BF080, t], "om_mm")
                        e("clr b", "tst a", "tlt b,a", "asr a", "move a,x:(r0)+"); a.emit(D.RTS)
                om_subs.om = 1
                subs.append(om_subs)
            if OSCSUB and POLY:                                                       # (POLY) the set-up in the subroutine too: osc0 = OSC1 with the note at r2 + PV_NOTE
                e("lua (r6-%d),r2" % (PV_NOTE - NOTE)); a.emit(lambda t: [0x0BF080, t], p + "osc0")          # one voice: r2 + PV_NOTE = X(NOTE)
                subs.append(lambda: (L(p + "osc0"), e("move #>$ffffff,m4", "move r3,r4", "move #11,n4", "move x:(r2+%d),a" % PV_NOTE),
                                     L(p + "osc"), osc_ctrl("r4", None, "", "n4"), a.emit(D.RTS)))
            elif OSCSUB:                                                              # one subroutine: OW = r4, the increment at x:(r4+n4)
                e("move #>$ffffff,m4", "move r3,r4", "move #11,n4", "move %s,a" % X(NOTE)); a.emit(lambda t: [0x0BF080, t], p + "osc")
                subs.append(lambda: (L(p + "osc"), osc_ctrl("r4", None, "", "n4"), a.emit(D.RTS)))
            else: osc_ctrl("r3", X(NOTE), "", 11)
            if DUAL:                                                                  # the second oscillator: its pitch (own note, tune, fine; the shared vibrato / envelope), shape, morph, and the interaction amounts
                e("move x:(r3+%d),a" % DFLAGS_OFF, "and #>2,a"); a.emit(J("eq"), p + "oi")
                e("move r6,a", "sub #>%d,a" % (VB0 - OS2B0), "move a,r4"); a.emit(D.NOP)
                if OSCSUB:
                    e("move #19,n4", "move x:(r3+%d),a" % NOTE2_OFF)
                    if OSC4: a.emit(lambda t: [0x0BF080, t], "om_n2")
                    elif RATIO2: e("asl #16,a,a", "move x:(r4),b", "asl #8,b,b", "add b,a", "asl #8,b,b", "sub b,a", "asr #16,a,a")   # note + W / 256 - W (the ratio)
                    a.emit(lambda t: [0x0BF080, t], p + "osc")
                else: osc_ctrl("r4", "x:(r3+%d)" % NOTE2_OFF, "b", 19)
                if OSC4:                                                              # (OSC4) no reversed increment; the amounts with their LFO / env
                    e("move x:(r4+19),a", "move a,x:(r4+11)")
                    e("move r6,a", "add #>$%x,a" % (OM_T - VB0), "move a,r0", "move #>$20800,y1"); a.emit(D.NOP)
                    for srcoff, dstoff in ((4, 25), (7, 27)):                             # MIX, RING: + LFO / env, 0..1
                        e("move x:(r4+%d),a" % srcoff, "asl #16,a,a", "move a,x0", "mac x0,y1,a"); a.emit(lambda t: [0x0BF080, t], "om_mm")
                        e("clr b", "tst a", "tlt b,a", "move a,x:(r4+%d)" % dstoff)
                    e("move x:(r4+8),a", "asl #16,a,a", "move a,x0", "mac x0,y1,a", "move a,x:(r4+26)")      # the BITSYNC position
                    e("move x:(r4+6),a", "sub #>64,a", "asl #17,a,a"); a.emit(lambda t: [0x0BF080, t], "om_mm")   # FM: -1..1 + LFO / env
                    e("move a,x0", "move x0,b", "abs b", "move #>$400000,y0", "cmp y0,b"); a.emit(J("gt"), p + "omh")
                    e("asl b", "move b,y0", "mpy y0,y0,b", "clr a"); a.emit(J("al"), p + "oms")     # main 4 t^2, the other 0
                    L(p + "omh"); e("move b,a", "sub y0,a", "move #>$7fffff,b", "sub a,b")          # main 1.5 - t, the other t - 0.5
                    L(p + "oms"); e("move a,y0", "move x0,a", "tst a", "move y0,a"); a.emit(J("ge"), p + "omt")
                    e("move b,a", "move y0,b")                                                      # p < 0: OSC 1 -> OSC 2 the main one
                    L(p + "omt"); e("move b,x:(r4+24)", "move a,x:(r0)")
                else:
                    e("move x:(r4+20),a", "tst a"); a.emit(J("eq"), p + "i2p")                  # the signed increment: the direction flag (soft sync) reverses it
                    e("move x:(r4+19),a", "neg a", "move a,x:(r4+11)"); a.emit(J("al"), p + "i2d")
                    L(p + "i2p"); e("move x:(r4+19),a", "move a,x:(r4+11)")
                    L(p + "i2d")
                    if SCALEMAC: e("move #>$20800,y1")
                    for srcoff, dstoff in ((4, 25), (6, 24), (7, 27), (8, 26)):                  # MIX, FM, RING, BITSYNC position: 0..127 -> 0..0x7ffff0
                        if SCALEMAC: e("move x:(r4+%d),a" % srcoff, "asl #16,a,a", "move a,x0", "mac x0,y1,a", "move a,x:(r4+%d)" % dstoff)
                        else: e("move x:(r4+%d),a" % srcoff, "asl #16,a,a", "move x:(r4+%d),b" % srcoff, "asl #10,b,b", "add b,a", "move x:(r4+%d),b" % srcoff, "asl #4,b,b", "add b,a", "move a,x:(r4+%d)" % dstoff)
                    e("move x:(r4+8),a", "lsr #4,a", "add #>1,a", "move a,x:(r4+21)")              # the sync period: every 1 .. 8 master cycles
            L(p + "oi")
        elif OSC2:
            # ---- oscillator v2: the pitch in semitones (1 semitone = 65536), the wave shape c; both per block
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "oi")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            def modterm(off, src, scale):                                        # b = depth (-64..63) x source x scale (24 bit fractions)
                e("move x:(r3+%d),b" % off, "asl #17,b,b", "move b,x0", "move %s,y0" % src, "mpy y0,x0,b")                  # (y0, x0): the other order is a long form that treats y0 as unsigned
                if scale != 0x7fffff: e("move b,x0", "move #>$%x,y0" % scale, "mpy y0,x0,b")
            e("move %s,a" % X(NOTE), "move x:(r3),x0", "add x0,a", "asl #16,a,a")
            e("move x:(r3+1),b", "asl #9,b,b", "add b,a")
            modterm(5, X(ENV), 0x180000); e("add b,a")                           # envelope -> pitch: +-24 semitones
            modterm(4, X(LV), 0x060000); e("add b,a")                            # LFO -> pitch: +-6 semitones
            e("tst a"); a.emit(J("ge"), p + "s1"); e("clr a")
            L(p + "s1"); e("cmp #>$7effff,a"); a.emit(J("le"), p + "s2"); e("move #>$7effff,a")
            L(p + "s2"); e("move a1,x1", "move x1,b", "asr #16,b,b")              # b = the note index
            e("move x1,a", "and #>$ffff,a", "asl #7,a,a", "move a,y1")           # y1 = the fraction (23 bit)
            a.emit(lambda x: T("add #>$%x,b" % x), tinc); e("move b,r0"); a.emit(D.NOP); e("move %s:(r0)+,x0" % ts, "move %s:(r0),y0" % ts)
            e("move y0,a", "sub x0,a", "move a,y0", "mpy y1,y0,a", "move x0,b", "add a,b", "move b1,x:(r3+9)")
            # the shape m (24 bit fraction, saturating) and what each waveform needs from it: sine / triangle: the fold drive / 8 = 0.125 + 0.86 max(m, 0); saw: m; pulse: the threshold 0.94 m
            e("move x:(r3+3),a", "sub #>64,a", "asl #17,a,a")
            modterm(6, X(ENV), 0x7fffff); e("add b,a")
            modterm(7, X(LV), 0x7fffff); e("add b,a")
            e("move a,x0", "move x:(r3+2),b", "cmp #>2,b"); a.emit(J("eq"), p + "w2"); a.emit(J("gt"), p + "w3")
            e("move x0,a", "tst a"); a.emit(J("ge"), p + "w0"); e("clr a")
            L(p + "w0"); e("move a,x0", "move #>$6e147b,y0", "mpy x0,y0,b", "move #>$100000,a", "add b,a", "move a,x:(r3+10)"); a.emit(J("al"), p + "oi")
            L(p + "w3"); e("move #>$7851ec,y0", "mpy x0,y0,b", "move b,x:(r3+10)"); a.emit(J("al"), p + "oi")
            L(p + "w2"); e("move x0,x:(r3+10)")
            L(p + "oi")
        elif OSC:
            # ---- oscillator increment: TINC[clamp(NOTE + TUNE)] * (1 + fine / 32 + vibrato / 16): fine = FINE (-64..63) / 64 * 1/32, vibrato = LFOP / 64 * LV / 16
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "oi")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            e("move %s,a" % X(NOTE), "move x:(r3),x0", "add x0,a", "tst a"); a.emit(J("ge"), p + "o1"); e("clr a")
            L(p + "o1"); e("cmp #>127,a"); a.emit(J("le"), p + "o2"); e("move #>127,a")
            L(p + "o2"); a.emit(lambda x: T("add #>$%x,a" % x), tinc); e("move a,r0"); a.emit(D.NOP); e("move %s:(r0),x1" % ts)
            e("move x:(r3+1),a", "asl #17,a,a", "move a,y0", "mpy x1,y0,b", "asr #5,b,b")
            e("move x:(r3+4),a", "asl #17,a,a", "move a,y0", "move %s,x0" % X(LV), "mpy x0,y0,a", "move a,y0", "mpy x1,y0,a", "asr #4,a,a", "add a,b")
            e("move x1,a", "add b,a", "move a1,x:(r3+6)")
            L(p + "oi")

    # ================================================================ one channel in place: r0 = first sample, n0 = 2, r6 = block, r7 = filter state (LOW, BAND)
    def channel(p, sp):
        def sm_finish():                                                          # (SMSTEREO) mid (L + R) / 2 to the ring, side (L - R) / 2 x the width, its filter, to the granular
            if POLY: e("move x:(r3+%d),a" % SM_SR, "tst a"); a.emit(J("eq"), p + "smd")
            e("move r1,r4", "move #2,n4", "move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r0", "move x:(r3+2),a", "asl #16,a,a")
            if SMSWAP: e("move a,x0", "move #>$20800,y1", "mac x0,y1,a")              # (SMSWAP) the width WAVE x $10410 (126 = all of it)
            e("move a,x0")
            a.emit(D.do_x, 0x3A, p + "smm")                                       # mid (L + R) / 2 to the ring, side (L - R) / 2 x the width
            e("move y:(r4),a", "move y:(r0),y0", "tfr a,b", "add y0,a", "sub y0,b", "asr a", "asr b", "move a,y:(r4)+n4", "move b,y1",
              "mpy -x0,y1,b" if SMSWAP else "mpy y1,x0,b")                         # (SMSWAP) negated: the granular's sides are + right
            L(p + "smm"); e("move b,y:(r0)+")
            e("move %s,a" % X(FMODE), "tst a"); a.emit(J("eq"), p + "smf")      # the engine's filter on the side too (its 12 dB stage, its own state)
            e("move r1,x:(r3+%d)" % SM_T2, "move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r0", "move a1,r7", "move #1,n0", "move #1,r2")
            a.emit(lambda t: [0x0BF080, t], p + "ps")
            e("move x:(r3+%d),r1" % SM_T2, "move #2,n0")
            if not POLY: e("move r6,a", "add #>%d,a" % LOW0, "move a,r7")         # (POLY: at smd)
            L(p + "smf")                                                          # the side to the granular's buffer (the half core 0 reads this block)
            import granular_dsp as GD
            e("move #>$%x,b" % GD.SOUT, "move #>$%x,x0" % (GD.SOUT + 32), "move r6,a", "cmp #>$%x,a" % VB0, "tne x0,b", "move x:>$%x,x0" % GD.RDOFS, "add x0,b",
              "move b1,r4", "move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r0")
            a.emit(D.do_x, 0x3A, p + "smo")
            e("move y:(r0)+,x0")
            L(p + "smo"); e("move x0,x:(r4)+")
        if OSC3:
            # ---- oscillator v3 (vpre only, ACT = 2): the four waves of the shape family mixed with the morph weights; the phase lives in the block (X + 10)
            e("move x:>$%x,a" % RMODE, "tst a"); a.emit(J("ne"), p + "nosc")
            if SAMPLER:                                                           # ---- the sample (ACT = 3)
                y0k = int(round((1 << 38) / int(round(440 * 2 ** ((60 - 69) / 12) / 48000 * (1 << 24)))))
                e("move %s,a" % X(ACT), "cmp #>3,a"); a.emit(J("ne"), p + "nsm")
                e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
                e("move r0,r1")
                if POLY:                                                                  # the voices (pvl); one voice: the body (smb), then the stereo's finishing
                    e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                    e("lua (r6-%d),r2" % (PV_NOTE - NOTE), "move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r7")   # the note at r2 + PV_NOTE; the right's target: the side buffer
                    a.emit(lambda t: [0x0BF080, t], p + "smb")
                    L(p + "smfin"); sm_finish()
                    L(p + "smd"); e("move r6,a", "add #>%d,a" % LOW0, "move a,r7", "move r1,r0"); a.emit(J("al"), p + "nosc")
                    L(p + "smb")
                e("move x:(r3+%d),a" % SM_N, "tst a"); a.emit(J("eq"), p + "smr")            # a new note: which sample, from its start
                e("move #>0,x0", "move x0,x:(r3+%d)" % SM_N, "move a1,b", "and #>$100,b"); a.emit(J("ne"), p + "smx")
                e("move x:(r3+8),a")                                                         # code 25: the track's sample
                L(p + "smx"); e("tst a"); a.emit(J("lt"), p + "smc")
                if SMSTEREO:                                                              # the left N, and with WAVE > 0 the right N + 1 (the shorter length)
                    e("and #>63,a", "move a1,y1", "asl #2,a,a", "add #>$%x,a" % SM_TAB, "move a1,r4"); a.emit(D.NOP)
                    e("move x:(r4)+,x0", "move x:(r4),a", "move x0,x:(r3+%d)" % SM_S, "move a1,x:(r3+%d)" % SM_L, "move #>0,x0", "move x0,x:(r3+%d)" % SM_SR)
                    e("move x:(r3+2),b", "tst b"); a.emit(J("eq"), p + "smt")
                    if SMST2:                                                             # the right = N + K (the ARM's distance), its own length
                        e("move y1,b", "move x:(r3+%d),x0" % SM_K, "add x0,b", "and #>63,b", "asl #2,b,b", "add #>$%x,b" % SM_TAB, "move b1,r4"); a.emit(D.NOP)
                        e("move x:(r4)+,x0", "move x0,x:(r3+%d)" % SM_S2, "move x:(r4),b", "move b1,x:(r3+%d)" % SM_L2,
                          "move #>1,x0", "move x0,x:(r3+%d)" % SM_SR); a.emit(J("al"), p + "smt")
                    else:
                        e("move y1,b", "add #>1,b", "and #>63,b", "asl #2,b,b", "add #>$%x,b" % SM_TAB, "move b1,r4"); a.emit(D.NOP)
                        e("move x:(r4)+,x0", "move x0,x:(r3+%d)" % SM_S2, "move x:(r4),b", "cmp a,b", "tgt a,b", "move b1,x:(r3+%d)" % SM_L,
                          "move #>1,x0", "move x0,x:(r3+%d)" % SM_SR); a.emit(J("al"), p + "smt")
                    L(p + "smc"); e("move #>$%x,x0" % SM_CAP, "move x:>$%x,a" % SM_CAPLEN, "move x0,x:(r3+%d)" % SM_S, "move a1,x:(r3+%d)" % SM_L,
                                    "move #>0,x0", "move x0,x:(r3+%d)" % SM_SR)
                    L(p + "smt")
                    e("move #>0,x0", "move x0,x:(r3+%d)" % SM_P, "move x0,x:(r3+%d)" % SM_F, "move #>1,x0", "move x0,x:(r3+%d)" % SM_ON)
                else:
                    e("and #>63,a", "asl #2,a,a", "add #>$%x,a" % SM_TAB, "move a1,r4"); a.emit(D.NOP)
                    e("move x:(r4)+,x0", "move x:(r4),a"); a.emit(J("al"), p + "sms")
                    L(p + "smc"); e("move #>$%x,x0" % SM_CAP, "move x:>$%x,a" % SM_CAPLEN)
                    L(p + "sms")
                    e("move x0,x:(r3+%d)" % SM_S, "move a1,x:(r3+%d)" % SM_L, "move #>0,x0", "move x0,x:(r3+%d)" % SM_P, "move x0,x:(r3+%d)" % SM_F,
                      "move #>1,x0", "move x0,x:(r3+%d)" % SM_ON)
                L(p + "smr")
                e("move x:(r3+%d),a" % SM_ON, "tst a"); a.emit(J("eq"), p + "smz")
                e("move %s,a" % ("x:(r2+%d)" % PV_NOTE if POLY else X(NOTE)), "move x:(r3),x0", "add x0,a", "tst a"); a.emit(J("ge"), p + "sm1"); e("clr a")
                L(p + "sm1"); e("cmp #>127,a"); a.emit(J("le"), p + "sm2"); e("move #>127,a")
                L(p + "sm2"); a.emit(lambda x: T("add #>$%x,a" % x), tinc); e("move a,r4"); a.emit(D.NOP); e("move %s:(r4),x0" % ts)
                e("move #>$%x,y0" % y0k, "mpy y0,x0,a")                                     # a1 = the ratio in 9.15
                e("move a1,b", "asr #15,b,b", "move b1,n4", "and #>$7fff,a", "asl #8,a,a", "move a1,y1")   # n4 = its integer part, y1 = the fraction (1.23)
                if SMST2:                                                                 # the furthest position of the block: the left's end, then (stereo) the right's
                    e("move n4,b", "add #>1,b", "asl #6,b,b", "move x:(r3+%d),x0" % SM_P, "add x0,b", "add #>1,b", "move b,x:(r3+%d)" % SM_FAR,
                      "move x:(r3+%d),x0" % SM_L, "cmp x0,b"); a.emit(J("lt"), p + "smg")
                    e("move x:(r3+%d),a" % SM_SR, "tst a"); a.emit(J("eq"), p + "sme")
                    e("move x:(r3+%d),x0" % SM_L2, "cmp x0,b"); a.emit(J("ge"), p + "sme")
                    L(p + "smg")
                else:
                    e("move n4,b", "add #>1,b", "asl #6,b,b", "move x:(r3+%d),x0" % SM_P, "add x0,b", "add #>1,b", "move x:(r3+%d),x0" % SM_L, "cmp x0,b"); a.emit(J("ge"), p + "sme")
                e("move x:(r3+%d),b" % SM_S, "move x:(r3+%d),x0" % SM_P, "add x0,b", "move b1,r4", "move #>$ffffff,m4", "move x:(r3+%d),x1" % SM_F)
                if SMSTEREO: e("move x0,x:(r3+%d)" % SM_T0, "move x1,x:(r3+%d)" % SM_T1)
                def smloop(dst, lab, nl):                                                 # 32 samples interpolated from r4 (x1 the fraction, n4 / y1 the step)
                    a.emit(D.do_x, 0x3A, p + lab)
                    e("move y:(r4)+,a", "move y:(r4)-,b", "sub a,b", "move b,y0", "move x1,x0", "mac y0,x0,a", "move a,%s" % dst, "move x1,b", "add y1,b")
                    a.emit(lambda t: T("jclr #23,b1,$%x" % t), p + nl)
                    e("bclr #23,b1", "move (r4)+")
                    L(p + nl); e("move b1,x1")
                    L(p + lab); e("move (r4)+n4")
                smloop("%s:(r0)+n0" % sp, "sml", "smn")
                e("move r4,b", "move x:(r3+%d),x0" % SM_S, "sub x0,b", "move b1,x:(r3+%d)" % SM_P, "move x1,x:(r3+%d)" % SM_F)
                if SMST2:                                                                 # the left past its end: silence (the right still plays)
                    e("move x:(r3+%d),b" % SM_FAR, "move x:(r3+%d),x0" % SM_L, "cmp x0,b"); a.emit(J("lt"), p + "slk")
                    e("clr a", "move r1,r0")
                    a.emit(D.do_x, 0x3A, p + "slz")
                    L(p + "slz"); e("move a,%s:(r0)+n0" % sp)
                    L(p + "slk")
                if SMSTEREO:
                    e("move x:(r3+%d),a" % SM_SR, "tst a"); a.emit(J("eq"), p + ("smd2" if POLY else "smd"))
                    if POLY: e("move r7,r0")                                              # the right's target (one voice: the side buffer; the voices: PV_SB)
                    else: e("move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r0")
                    e("move x:(r3+%d),b" % SM_S2, "move x:(r3+%d),x0" % SM_T0, "add x0,b", "move b1,r4", "move x:(r3+%d),x1" % SM_T1)
                    smloop("y:(r0)+", "smq", "smqn")                                      # the right into the side buffer
                    if SMST2:                                                             # the right past its end: silence
                        e("move x:(r3+%d),b" % SM_FAR, "move x:(r3+%d),x0" % SM_L2, "cmp x0,b"); a.emit(J("lt"), p + "srk")
                        e("clr a", "lua (r0-32),r0")
                        a.emit(D.do_x, 0x3A, p + "srz")
                        L(p + "srz"); e("move a,y:(r0)+")
                        L(p + "srk")
                    if POLY: L(p + "smd2")
                    else: sm_finish(); L(p + "smd")
                if POLY: e("move r1,r0"); a.emit(D.RTS)
                else: e("move r1,r0"); a.emit(J("al"), p + "nosc")
                L(p + "sme"); e("move #>0,x0", "move x0,x:(r3+%d)" % SM_ON)
                L(p + "smz"); e("clr a")
                if POLY: e("move a,x:(r3+%d)" % SM_SR)                                    # (silent: no stereo finishing)
                a.emit(D.do_x, 0x3A, p + "smzl")
                L(p + "smzl"); e("move a,%s:(r0)+n0" % sp)
                if POLY: e("move r1,r0"); a.emit(D.RTS)
                else: e("move r1,r0"); a.emit(J("al"), p + "nosc")
                L(p + "nsm")
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "nosc")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            e("move r0,r1")
            if GRAN:                                                              # granular: the samples core 1 made (a block of the 2-block delay)
                import granular_dsp as GD
                e("move x:(r3+%d),a" % DFLAGS_OFF, "and #>16,a"); a.emit(J("eq"), p + "ngr")
                e("move x:>$%x,a" % TCNT, "asl #5,a,a", "move x:>$%x,x0" % GD.RDOFS, "add x0,a", "add #>$%x,a" % GD.OUT, "move a1,r4", "move #>$ffffff,m4")
                a.emit(D.do_x, 0x3A, p + "gre")
                e("move x:(r4)+,a")
                L(p + "gre"); e("move a,%s:(r0)+n0" % sp)
                e("move r1,r0"); a.emit(J("al"), p + "nosc")
                L(p + "ngr")
            if FM: e("move x:(r3+%d),a" % FM_FLAG, "tst a"); a.emit(J("ne"), p + "fm")
            if DUAL: e("move x:(r3+%d),a" % DFLAGS_OFF, "and #>2,a"); a.emit(J("ne"), p + "dual")
            def fold():                                                           # b = p (4 g s) -> (1 - 2 |wrap(p - 0.5)|) / 2; x0 is the scratch (x1 keeps the phase)
                e("move b1,x0", "move x0,b", "sub #>$400000,b", "move b1,x0", "move x0,b", "abs b", "asl b", "neg b", "add #>$7fffff,b", "asr b")
            def waves(OW):                                                        # the phase is in x1: a += the four waves of the oscillator whose block is OW (a is clear)
                def wsk(off, k):                                                  # (WSKIP) the wave at weight 0: skipped
                    if WSKIP: e("move x:(%s+%d),b" % (OW, off), "tst b"); a.emit(J("eq"), p + "wk%d%s" % (k, OW))
                def wsl(k):
                    if WSKIP: L(p + "wk%d%s" % (k, OW))
                wsk(15, 0)
                if SINEFIX:                                                       # P = 4 u (1 - |u|) refined to P (0.775 + 0.225 |P|) (THD 5 % -> 0.1 %), then the drive: p = 4 gh s
                    e("move x1,b", "abs b", "move b,y0", "move #>$7fffff,b", "sub y0,b", "move b,y0", "mpy x1,y0,b", "asl #2,b,b", "move b,y1", "move y1,b", "abs b", "move b,y0", "mpy y1,y0,b",
                      "move b1,y0", "move #>$1ccccd,x0", "mpy y0,x0,b", "move #>$633333,x0", "mac x0,y1,b", "move b,y1", "move x:(%s+12),x0" % OW, "mpy x0,y1,b", "asl #2,b,b"); fold()
                else:
                    e("move x1,b", "abs b", "move b,y0", "move #>$7fffff,b", "sub y0,b", "move b,y0", "mpy x1,y0,b", "move b,y1", "move x:(%s+12),x0" % OW, "mpy x0,y1,b", "asl #4,b,b"); fold()
                e("move b1,y1", "move x:(%s+15),y0" % OW, "mac y1,y0,a")                  # 0 sine (wavefold)
                wsl(0); wsk(16, 1)
                e("move x1,b", "abs b", "asl b", "sub #>$7fffff,b")
                if SUPERSAW:                                                              # t' = t - c / 2 (1 - t^2): the exponential ramps left of the centre
                    e("move b,y1", "move b,y0", "mpy y0,y0,b", "move b,x0", "move #>$7fffff,b", "sub x0,b", "move b,x0", "move x:(%s+13),y0" % OW, "mpy y0,x0,b",
                      "move b,x0", "move y1,b", "sub x0,b")
                e("move b,y1", "move x:(%s+12),x0" % OW, "mpy x0,y1,b", "asl #2,b,b"); fold()
                e("move b1,y1", "move x:(%s+16),y0" % OW, "mac y1,y0,a")                  # 1 triangle (wavefold)
                wsl(1); wsk(17, 2)
                if not SUPERSAW:
                    e("move x1,b", "asr b", "add #>$400000,b", "move b,y0", "mpy y0,y0,b", "sub y0,b", "move b,y1", "move x:(%s+13),x0" % OW, "mpy x0,y1,b", "add y0,b", "sub #>$400000,b")
                    e("move b1,y1", "move x:(%s+17),y0" % OW, "mac y1,y0,a")              # 2 saw (slope)
                elif BLEP:                                                                # 2 the supersaw with the polyBLEP: y0 = the phase, y1 = the weight, x0 = the increment
                    def chk():                                                            # bses: |u| + inc >= 1 (BLEP4: |u| + 2 inc)
                        e("move y0,b", "abs b", "add x0,b", *(["add x0,b"] if BLEP4 else [])); a.emit(lambda t: [0x0BF0AD, t], p + "bs")
                    e("move x:(%s+11),x0" % OW, "move x1,y0", "move x:(%s+17),y1" % OW, "mac y1,y0,a"); chk()
                    e("move x:(%s+%d),y1" % (OW, SS_W))
                    for k in range(6):
                        e("move x:(%s+%d),b" % (OW, SS_PH + k), "add x0,b", "move x:(%s+%d),y0" % (OW, SS_D + k // 2), "add y0,b" if k % 2 == 0 else "sub y0,b",
                          "move b1,x:(%s+%d)" % (OW, SS_PH + k), "move b1,y0", "mac y1,y0,a"); chk()
                    if WSKIP: wsl(2); e("move x:(%s+11),x0" % OW); wsk(18, 3)              # (the pulse's checks: x0 = the increment)
                else:                                                                     # 2 the supersaw: the centre (the phase) and six detuned ones
                    e("move x1,y1", "move x:(%s+17),y0" % OW, "mac y1,y0,a", "move x:(%s+%d),y1" % (OW, SS_W), "move x:(%s+11),x0" % OW)
                    for k in range(6):
                        e("move x:(%s+%d),b" % (OW, SS_PH + k), "add x0,b", "move x:(%s+%d),y0" % (OW, SS_D + k // 2), "add y0,b" if k % 2 == 0 else "sub y0,b",
                          "move b1,x:(%s+%d)" % (OW, SS_PH + k), "move b1,y0", "mac y1,y0,a")
                if BLEP2:                                                                 # (BLEP2) the rising edge where u wraps: -u (lim) at +w / 2
                    e("move x:(%s+18),y0" % OW, "move y0,b", "asr b", "move b,y1", "move x1,b", "neg b", "move b,y0"); chk()
                    e("move x:(%s+14),y0" % OW, "move x1,b", "sub y0,b", "move b1,x1", "asr #23,b,b", "and #>$800000,b", "eor #>$c00000,b")
                    e("move b1,y0", "mac y1,y0,a", "mac y1,y0,a")                                  # +-0.5 x w
                    e("bchg #23,x1", "move x1,y0"); chk()                                           # the falling edge, as before
                    wsl(3)
                elif BLEP:                                                                # 3 pulse: v = wrap(u - thr) in x1 (the phase is not needed any more)
                    e("move x:(%s+14),y0" % OW, "move x1,b", "sub y0,b", "move b1,x1", "asr #23,b,b", "and #>$800000,b", "eor #>$c00000,b")
                    e("move b1,y1", "move x:(%s+18),y0" % OW, "mac y1,y0,a")
                    e("move y0,b", "asr b", "move b,y1", "move x1,b", "neg b", "move b,y0"); chk()   # -v at +w / 2 = v at -w / 2 (the jump up; the move limits +1.0)
                    e("bchg #23,x1", "move x1,y0"); chk()                                           # wrap(v + 1) (the sign bit flipped) at +w / 2 (the jump down)
                else:
                    e("move x:(%s+14),y0" % OW, "move x1,b", "sub y0,b", "asr #23,b,b", "and #>$800000,b", "eor #>$c00000,b")
                    e("move b1,y1", "move x:(%s+18),y0" % OW, "mac y1,y0,a")                  # 3 pulse (width)
            def wcall(OW):                                                        # (SUPERSAW) the four waves as a subroutine with OW = r4
                if not SUPERSAW: waves(OW); return
                if OW == "r3": e("move r4,n4", "move r3,r4")
                a.emit(lambda t: [0x0BF080, t], p + "wv")
                if OW == "r3": e("move n4,r4")
            if POLY:                                                              # the voices (pvl); one voice: the loop (ovb)
                e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                a.emit(lambda t: [0x0BF080, t], p + "ovb"); a.emit(J("al"), p + "o3f")
                L(p + "ovb")
            if SUPERSAW: e("move r3,r4")
            a.emit(D.do_x, 0x3A, p + "o3e")
            e("move x:(r3+11),x0", "move x:(r3+10),a", "add x0,a", "move a1,x:(r3+10)", "move a1,x1", "clr a")
            if SUPERSAW: a.emit(lambda t: [0x0BF080, t], p + "wv")
            else: waves("r3")
            if VDPERC:                                                            # (VDPERC) the metallic bank: six squares, +-0.5 x the weight / 3 each
                assert VADRUM and POLY2 and OSCSUB and SUPERSAW
                M2 = OS2B0 - OSB0
                e("move x:(r3+%d),y1" % (M2 + MT_W), "move y1,b", "tst b"); a.emit(J("eq"), p + "mts")
                e("move x:(r3+%d),x0" % (M2 + MT_I))
                for k, r in enumerate(MT_R):
                    ph = "x:(r3+%d)" % (M2 + MT_PH + k)
                    e("move %s,b" % ph, "move #>$%x,y0" % min(0x7fffff, int(round(r / 4 * (1 << 23)))), "mac y0,x0,b", "move b1,%s" % ph,
                      "move b1,b", "asr #23,b,b", "and #>$800000,b", "eor #>$c00000,b", "move b1,y0", "mac y1,y0,a")
                L(p + "mts")
            if OSC1X:                                                             # (OSC1X) the sub: its phase at half the increment, a square with soft edges, x level
                e("move x:(r3+11),b", "asr b", "move x:(r3+%d),y0" % SX_PH, "add y0,b", "move b1,x:(r3+%d)" % SX_PH,
                  "move b1,b", "asl #5,b,b", "move b,y0", "move x:(r6+$%x),x0" % (OM_T - VB0 + SX_OFF + 3), "mpy y0,x0,b", "add b,a")
            L(p + "o3e"); e("move a,%s:(r0)+n0" % sp)
            if POLY: a.emit(D.RTS)
            if DUAL:
                if not POLY: a.emit(J("al"), p + "o3f")
                if SUPERSAW:
                    L(p + "wv")
                    if WT: e("move x:>$%x,b" % WT_F, "tst b"); a.emit(J("ne"), p + "wtv")
                    waves("r4"); a.emit(D.RTS)
                if WT:                                                                    # ---- the wavetable sample (OW = r4, x1 = the phase): a += it
                    L(p + "wtv"); e("move x1,b", "asr b", "add #>$400000,b", "move x:(r4+%d),x0" % WT_K, "cmp x0,b"); a.emit(J("ge"), p + "wt2")
                    e("move b1,y0", "move x:(r4+%d),x0" % WT_S1, "mpy y0,x0,b", "asl #4,b,b"); a.emit(J("al"), p + "wt3")
                    L(p + "wt2"); e("sub x0,b", "move b1,y0", "move x:(r4+%d),x0" % WT_S2, "mpy y0,x0,b", "asl #4,b,b", "add #>$400000,b")
                    L(p + "wt3"); e("move b,x1", "move x1,b", "lsr #13,b", "move b1,x0")                           # u' (limited below 1), the index
                    e("move x1,b", "and #>$1fff,b", "asl #10,b,b", "move b1,y1")                                     # y1 = the fraction
                    e("move x:(r4+%d),y0" % WT_W, "move y0,x:>$%x" % WT_WS)
                    e("move x:(r4+%d),b" % WT_B2, "add x0,b", "move b1,x1", "move x:(r4+%d),b" % WT_A, "add x0,b")
                    e("move r4,x:>$%x" % WT_RS, "move #>$3ff,m4", "move b1,r4"); a.emit(D.NOP)
                    e("move y:(r4)+,x0", "move y:(r4),b", "sub x0,b", "move b,y0", "move x0,b", "mac y1,y0,b")      # frame i
                    e("move x1,r4", "move b,x1"); a.emit(D.NOP)
                    e("move y:(r4)+,x0", "move y:(r4),b", "sub x0,b", "move b,y0", "move x0,b", "mac y1,y0,b")      # frame i + 1
                    e("sub x1,b", "move b,y0", "move x:>$%x,x0" % WT_WS, "mpy y0,x0,b", "add x1,b", "asr b", "add b,a")
                    e("move x:>$%x,r4" % WT_RS, "move #>$ffffff,m4"); a.emit(D.RTS)
                    L("wt_tab"); [a.emit([min(0x7fffff, (1 << 23) // h_)]) for h_ in WT_H]                 # the levels' increment limits (data)
                if BLEP4:                                                                 # bs (BLEP4): a += -sgn(u) 2 y1 h (b = |u| + 2 inc >= 1, x0 = inc, y0 = u)
                    L(p + "bs"); e("move y0,x:>$%x" % BS_SV, "asr b", "sub #>$400000,b", "move b1,b", "andi #$fe,ccr", "rep #24", "div x0,b", "move b0,x0")   # q
                    e("move #>$400000,b", "cmp x0,b"); a.emit(J("le"), p + "b4n")
                    e("move x0,b", "asl b", "move b,x0", "mpy x0,x0,b", "move b,x0", "mpy x0,x0,b", "move b,x0", "move #>$55555,y0", "mpy y0,x0,b")   # far: t = 2 q, t^4 / 24
                    a.emit(J("al"), p + "b4a")
                    L(p + "b4n"); e("move x0,b", "asl b", "bclr #23,b1", "neg b", "add #>$7fffff,b", "move b,x0")    # near: x = 2 - 2 q
                    e("move #>$f00000,y0", "move #>$2aaaab,b", "mac y0,x0,b", "move b,y0", "mpy y0,x0,b", "move b,y0",      # ((-x / 8 + 1/3) x) x
                      "move #>$aaaaab,b", "mac y0,x0,b", "move b,y0", "move #>$400000,b", "mac y0,x0,b")                     # (.. - 2/3) x + 1/2
                    L(p + "b4a"); e("move b,y0", "move x:>$%x,b" % BS_SV, "tst b", "move x:(r4+11),x0"); a.emit(J("lt"), p + "b4d")
                    e("mpy -y1,y0,b", "asl b", "add b,a"); a.emit(D.RTS)
                    L(p + "b4d"); e("mpy y1,y0,b", "asl b", "add b,a"); a.emit(D.RTS)
                elif BLEP:                                                                # bs: a += -sgn(y0) y1 r^2, r = (b - 1) / x0 (b = |u| + inc >= 1); keeps x0, x1, y1
                    L(p + "bs"); e("bclr #23,b1", "andi #$fe,ccr", "rep #24", "div x0,b", "btst #23,y0", "move b0,y0", "mpy y0,y0,b", "move b,y0")
                    a.emit(lambda t: [0x0AF0A8, t], p + "bln"); e("mac -y1,y0,a"); a.emit(D.RTS)       # jcs: u < 0
                    L(p + "bln"); e("mac y1,y0,a"); a.emit(D.RTS)
                if FM and FMCOMPACT and FMC1 and FM8:                                 # ---- (FM8) the FM voice on core 1, N of 8 operators
                    import granular_dsp as GD
                    S8 = 16
                    L(p + "fm")
                    e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                    e("move r6,b", "move #>$%x,x0" % VB0, "sub x0,b", "move #>$%x,a" % FMB0, "move #>$%x,x1" % (FMB0 + 8 * S8), "tst b", "tne x1,a")   # the track's: FMB0 + 128 t
                    a.emit(lambda t: [0x0BF080, t], p + "fmb"); a.emit(J("al"), p + "o3f")
                    L(p + "fmb")                                                      # a = the slot's operator blocks (X), r0 / n0 = the output
                    e("move a,r2", "move a,r4", "move #>$ffffff,m2", "move #>$ffffff,m4", "move #>$%x,x0" % FC1_MARK, "clr b", "move #>1,y1", "move #%d,n2" % S8)
                    e("move x:(r2+%d),a" % F8_N, "move #>4,x1", "tst a", "teq x1,a", "move a1,x1")      # x1 = N
                    a.emit(lambda t: T("do x1,$%x" % (t + 1)), p + "c1r")             # the ARM wrote a state word?  then marked again
                    e("move x:(r2+%d),a" % F_PH, "cmp x0,a", "tne y1,b", "move x:(r2+%d),a" % F8_AS, "cmp x0,a", "tne y1,b", "move x:(r2+%d),a" % F8_O2, "cmp x0,a", "tne y1,b",
                      "move x0,x:(r2+%d)" % F_PH, "move x0,x:(r2+%d)" % F8_AS, "move x0,x:(r2+%d)" % F8_O2)
                    L(p + "c1r"); e("move (r2)+n2")
                    e("move r4,r2", "tst b"); a.emit(J("eq"), p + "c1n")
                    e("move x:(r2+%d),a" % (3 * S8), "add #1,a", "move a1,x:(r2+%d)" % (3 * S8))
                    L(p + "c1n")                                                      # the stamp (+ 16) and the age (+ 32)
                    e("move x:>$%x,b" % GD.CNT, "move x:(r2+%d),a" % S8, "add #1,a", "cmp b,a", "move b1,x:(r2+%d)" % S8, "move x:(r2+%d),a" % (2 * S8))
                    a.emit(J("eq"), p + "c1i"); e("clr a"); a.emit(J("al"), p + "c1w")
                    L(p + "c1i"); e("cmp #2,a"); a.emit(J("ge"), p + "c1w"); e("add #1,a")
                    L(p + "c1w"); e("move a1,x:(r2+%d)" % (2 * S8))
                    e("move r2,a", "add #>$%x,a" % ((GD.SHF - FV0) & 0xFFFFFF), "move a1,r4")       # the shared slot: increment, stamp, resets, N, the parameters
                    e("move x:(r3+11),x0", "move x0,x:(r4)+", "move x:(r2+%d),x0" % S8, "move x0,x:(r4)+", "move x:(r2+%d),x0" % (3 * S8), "move x0,x:(r4)+",
                      "move x1,x:(r4)+")
                    e("move x1,a", "add #3,a", "move a1,y0", "move #>10,a", "sub x1,a", "move a1,n2", "move #>8,a", "sub x1,a", "move a1,n4", "lua (r2+%d),r2" % F_R)                                  # (r2 = base + 16 N + 2 after)
                    a.emit(lambda t: T("do x1,$%x" % (t + 1)), p + "c1o")             # N operators: R, AMP, K, M1..M_N; then HC at + 11
                    a.emit(lambda t: T("do y0,$%x" % (t + 1)), p + "c1p")
                    e("move x:(r2)+,x0"); L(p + "c1p"); e("move x0,x:(r4)+")
                    e("move (r2)+n2", "move (r4)+n4", "move x:(r2)+,x0", "move x0,x:(r4)+")
                    L(p + "c1o"); e("lua (r2+%d),r2" % F_R)
                    e("move r2,a", "move x1,b", "asl #4,b,b", "add #%d,b" % F_R, "sub b,a", "move a1,r2")                                  # back to the slot's start
                    e("move x:(r2+%d),a" % (2 * S8))
                    e("cmp #2,a"); a.emit(J("lt"), p + "c1z")
                    e("move r2,a", "add #>$%x,a" % ((GD.OUTF - FV0) & 0xFFFFFF), "move x:>$%x,b" % GD.RDOFS, "tst b"); a.emit(J("eq"), p + "c1q")
                    e("add #>$%x,a" % (GD.FNS * GD.FBS))
                    L(p + "c1q"); e("move a1,r4"); a.emit(D.NOP)
                    a.emit(D.do_x, 0x3A, p + "c1s")
                    e("move x:(r4)+,b")
                    L(p + "c1s"); e("move b,%s:(r0)+n0" % sp)
                    a.emit(J("al"), p + "c1f")
                    L(p + "c1z"); e("clr b")
                    a.emit(D.do_x, 0x3A, p + "c1y")
                    L(p + "c1y"); e("move b,%s:(r0)+n0" % sp)
                    L(p + "c1f"); e("move x:(r3+%d),x0" % NZ_OFF, "move x0,x:(r3+%d)" % VD_NL)
                    a.emit(D.RTS)
                elif FM and FMCOMPACT and FMC1:                                       # ---- (SC51.4) the FM voice on core 1: copy its slot, take its samples
                    import granular_dsp as GD
                    L(p + "fm")
                    e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                    e("move r6,a", "add #>$%x,a" % (FMB0 - VB0)); a.emit(lambda t: [0x0BF080, t], p + "fmb"); a.emit(J("al"), p + "o3f")
                    L(p + "fmb")                                                      # a = the slot's operator blocks (X), r0 / n0 = the output
                    e("move a,r2", "move #>$ffffff,m2", "move #>$ffffff,m4", "move #>$%x,x0" % FC1_MARK, "clr b", "move #>1,y1", "move #%d,n2" % FMS)
                    a.emit(lambda t: [0x060480, t], p + "c1r")                        # do #4: the ARM wrote a state word?  then marked again
                    e("move x:(r2+%d),a" % F_PH, "cmp x0,a", "tne y1,b", "move x:(r2+%d),a" % F_AS, "cmp x0,a", "tne y1,b", "move x:(r2+%d),a" % F_O2, "cmp x0,a", "tne y1,b",
                      "move x0,x:(r2+%d)" % F_PH, "move x0,x:(r2+%d)" % F_AS, "move x0,x:(r2+%d)" % F_O2)
                    L(p + "c1r"); e("move (r2)+n2")
                    e("lua (r2-%d),r2" % (4 * FMS), "tst b"); a.emit(J("eq"), p + "c1n")
                    e("move x:(r2+%d),a" % (3 * FMS), "add #1,a", "move a1,x:(r2+%d)" % (3 * FMS))
                    L(p + "c1n")                                                      # the stamp (+ 12) and the age (+ 24)
                    e("move x:>$%x,b" % GD.CNT, "move x:(r2+%d),a" % FMS, "add #1,a", "cmp b,a", "move b1,x:(r2+%d)" % FMS, "move x:(r2+%d),a" % (2 * FMS))
                    a.emit(J("eq"), p + "c1i"); e("clr a"); a.emit(J("al"), p + "c1w")
                    L(p + "c1i"); e("cmp #2,a"); a.emit(J("ge"), p + "c1w"); e("add #1,a")
                    L(p + "c1w"); e("move a1,x:(r2+%d)" % (2 * FMS))
                    e("move r2,a", "add #>$%x,a" % ((GD.SHF - FV0) & 0xFFFFFF), "move a1,r4")       # the shared slot: increment, stamp, resets, the parameters
                    e("move x:(r3+11),x0", "move x0,x:(r4)+", "move x:(r2+%d),x0" % FMS, "move x0,x:(r4)+", "move x:(r2+%d),x0" % (3 * FMS), "move x0,x:(r4)+")
                    e("lua (r2+%d),r2" % F_R)
                    a.emit(lambda t: [0x060480, t], p + "c1o")                        # do #4
                    a.emit(lambda t: [0x060780, t], p + "c1p")                        # do #7: R, AMP, K, M1-M4
                    e("move x:(r2)+,x0"); L(p + "c1p"); e("move x0,x:(r4)+")
                    e("move (r2)+", "move (r2)+", "move x:(r2)+,x0", "move x0,x:(r4)+")      # the feedback's half
                    L(p + "c1o"); e("lua (r2+%d),r2" % F_R)
                    e("lua (r2-%d),r2" % (4 * FMS + F_R), "move x:(r2+%d),a" % (2 * FMS))
                    e("cmp #2,a"); a.emit(J("lt"), p + "c1z")
                    e("move r2,a", "add #>$%x,a" % ((GD.OUTF - FV0) & 0xFFFFFF), "move x:>$%x,b" % GD.RDOFS, "tst b"); a.emit(J("eq"), p + "c1q")
                    e("add #>$%x,a" % (GD.FNS * GD.FBS))
                    L(p + "c1q"); e("move a1,r4"); a.emit(D.NOP)
                    a.emit(D.do_x, 0x3A, p + "c1s")
                    e("move x:(r4)+,b")
                    L(p + "c1s"); e("move b,%s:(r0)+n0" % sp)
                    a.emit(J("al"), p + "c1f")
                    L(p + "c1z"); e("clr b")
                    a.emit(D.do_x, 0x3A, p + "c1y")
                    L(p + "c1y"); e("move b,%s:(r0)+n0" % sp)
                    L(p + "c1f"); e("move x:(r3+%d),x0" % NZ_OFF, "move x0,x:(r3+%d)" % VD_NL)
                    a.emit(D.RTS)
                elif FM and FMCOMPACT:                                                # ---- the FM voice, compact (r2 = the operator, r4 / n4 = the outputs, r3 = OSC1)
                    L(p + "fm")
                    if POLY3:                                                         # the voices (pvl); one voice: fmb with the track's operator blocks
                        e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                        e("move r6,a", "add #>$%x,a" % (FMB0 - VB0)); a.emit(lambda t: [0x0BF080, t], p + "fmb"); a.emit(J("al"), p + "o3f")
                        L(p + "fmb"); e("move a,r4", "move #>$ffffff,m4", "move #>$ffffff,m2", "move #%d,n4" % FMS)
                    else:
                        e("move r6,a", "add #>$%x,a" % (FMB0 - VB0), "move a,r4", "move #>$ffffff,m4", "move #>$ffffff,m2", "move #%d,n4" % FMS)
                    if FMORDER: e("lua (r4+%d),r2" % (3 * FMS))                           # operator 4 first
                    else: e("move a,r2")
                    e("move x:(r3+11),y1")
                    a.emit(D.do_x, 0x3A, p + "fms")
                    e("clr b")
                    a.emit(lambda t: [0x060480, t], p + "fmo")                         # do #4 (the operators)
                    amp = F_AMP
                    if FMSMOOTH:                                                      # the AMP the ARM wrote, smoothed: s += (AMP - s) / 32
                        e("move x:(r2+%d),a" % F_AMP, "move x:(r2+%d),x0" % F_AS, "sub x0,a", "asr #5,a,a", "add x0,a", "move a,x:(r2+%d)" % F_AS); amp = F_AS
                    e("move x:(r2+%d),x0" % F_R, "mpy x0,y1,a", "asl #%d,a,a" % (7 if FMWIDE else 4), "move x:(r2+%d),x0" % F_PH, "add x0,a",
                      "move a1,x:(r2+%d)" % F_PH, "move a1,x1")
                    e("move x:(r2+%d),x0" % F_M, "move x:(r4)+n4,y0")
                    a.emit([0x46CCD0])                                                 # mpy y0,x0,a x:(r4)+n4,y0
                    e("move x:(r2+%d),x0" % (F_M + 1)); a.emit([0x46CCD2])            # mac y0,x0,a x:(r4)+n4,y0
                    e("move x:(r2+%d),x0" % (F_M + 2)); a.emit([0x46CCD2])
                    e("move x:(r2+%d),x0" % (F_M + 3), "mac y0,x0,a", "lua (r4-%d),r4" % (4 * FMS))
                    if FBAVG: e("move x:(r2+%d),x0" % F_HC, "move x:(r2+%d),y0" % F_O2, "mac y0,x0,a")     # + M_kk / 2 x y[n-2]
                    e("asl #2,a,a", "add x1,a", "move a1,x1")                          # u = the phase + 4 x the modulation
                    e("move x1,a", "abs a", "move a,y0", "mpy -x1,y0,a", "add x1,a", "asl #2,a,a")      # P = 4 (u - u |u|)
                    if FMSINE: e("abs a a,x0", "move a,y0", "mpy y0,x0,a", "sub x0,a", "asr #2,a,a", "add x0,a", "move a,x0")    # 0.75 P + 0.25 P |P|
                    else: e("move a,x0")
                    e("move x:(r2+%d),y0" % amp)
                    if FBAVG: a.emit([0x45E2D0])                                        # mpy y0,x0,a x:(r2),x1 (x1 = y[n-1])
                    else: e("mpy y0,x0,a")
                    a.emit([0x182200])                                                 # move a,x:(r2) a,y0
                    if FBAVG: e("move x1,x:(r2+%d)" % F_O2)
                    e("move x:(r2+%d),x0" % F_K, "lua (r2%+d),r2" % (-FMS if FMORDER else FMS))
                    L(p + "fmo"); e("mac y0,x0,b")
                    e("lua (r2%+d),r2" % (4 * FMS if FMORDER else -4 * FMS))
                    L(p + "fms"); e("move b,%s:(r0)+n0" % sp)
                    e("move x:(r3+%d),x0" % NZ_OFF, "move x0,x:(r3+%d)" % VD_NL)
                    if POLY3: a.emit(D.RTS)
                    else: a.emit(J("al"), p + "o3f")
                elif FM:                                                              # ---- the FM voice (r2 = its operator blocks, y1 = the base increment, r4 / n4 = the outputs)
                    L(p + "fm")
                    e("move r6,a", "add #>$%x,a" % (FMB0 - VB0), "move a,r2", "move #%d,n4" % FMS, "move x:(r3+11),y1", "move #>$ffffff,m4")
                    a.emit(D.do_x, 0x3A, p + "fms")
                    e("move r2,r3", "clr b")
                    a.emit(lambda t: [0x060480, t], p + "fmo")                     # do #4 (the operators)
                    e("move x:(r3+%d),x0" % F_R, "mpy x0,y1,a", "asl #%d,a,a" % (7 if FMWIDE else 4), "move x:(r3+%d),x0" % F_PH, "add x0,a", "move a1,x:(r3+%d)" % F_PH, "move a1,x1", "move r2,r4", "clr a")
                    for j in range(4): e("move x:(r3+%d),x0" % (F_M + j), "move x:(r4)+n4,y0", "mac y0,x0,a")
                    e("asl #2,a,a", "add x1,a", "move a1,x1")                      # u = the phase + 4 x the modulation
                    e("move x1,a", "abs a", "move a,y0", "move #>$7fffff,a", "sub y0,a", "move a,y0", "mpy x1,y0,a", "asl #2,a,a")      # 4 u (1 - |u|)
                    e("move a,x0", "move x:(r3+%d),y0" % F_AMP, "mpy y0,x0,a", "move a,x:(r3)", "move a,x0", "move x:(r3+%d),y0" % F_K, "lua (r3+%d),r3" % FMS)
                    L(p + "fmo"); e("mac y0,x0,b")
                    L(p + "fms"); e("move b,%s:(r0)+n0" % sp)
                    e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3", "move x:(r2+%d),x0" % F_NZ, "move x0,x:(r3+%d)" % VD_NL)
                    a.emit(J("al"), p + "o3f")
                # ---- two oscillators: OSC2 (the FM modulator and the slave of the soft sync) first, then OSC1 (phase modulated by OSC2), then the interactions
                L(p + "dual")
                if POLY2:                                                         # the voices (pvl); one voice: the loop (dvb)
                    e("move x:(r6-%d),a" % (VB0 - OS2B0 - PV_OFF), "tst a", "move a1,r2"); a.emit(J("ne"), "pvl")
                    a.emit(lambda t: [0x0BF080, t], p + "dvb"); a.emit(J("al"), p + "o3f")
                    L(p + "dvb")
                e("move r6,a", "sub #>%d,a" % (VB0 - OS2B0), "move a,r4"); a.emit(D.NOP)
                a.emit(D.do_x, 0x3A, p + "d3e")
                if OSC4:                                                          # OSC 1's phase first (the sync), OSC 2 (+ OSC 1 -> OSC 2), OSC 1 (+ OSC 2 -> OSC 1)
                    e("move x:(r3+10),y1", "move x:(r3+11),x0", "move y1,a", "add x0,a", "move a1,x:(r3+10)", "move a1,y0")
                    e("move x:(r4+10),b", "move x:(r4+11),x1", "add x1,b", "move y0,a", "cmp y1,a"); a.emit(J("ge"), p + "hs")
                    e("move x:(r4+5),a", "cmp #>1,a"); a.emit(J("ne"), p + "hs")
                    e("bchg #23,y0", "move y0,a", "andi #$fe,ccr", "rep #24", "div x0,a", "move a0,y0", "mpy x1,y0,b", "move b,y0", "bchg #23,y0", "move y0,b")   # -1 + q inc2
                    L(p + "hs")
                    e("move b1,x:(r4+10)", "move x:(r6+$%x),x0" % (OM_T - VB0 + 6), "move x:(r3+%d),y0" % O1_PREV, "mpy y0,x0,a", "asl #3,a,a", "add b,a", "move a1,x1", "clr a")
                    wcall("r4")
                    e("move a,x:(r4+23)", "move x:(r3+10),x1")
                    e("move x:(r4+23),y0", "move x:(r4+24),x0", "mpy y0,x0,b", "asl #3,b,b", "move x1,a", "add b,a", "move a1,x1")
                    e("move x:(r3+%d),y0" % PM_PREV, "move x1,x:(r3+%d)" % PM_PREV, "move x1,b", "sub y0,b", "move b1,y0", "move y0,b", "abs b")   # |the phase's step|
                    e("move x:(r3+11),y0")
                    if FMCAP: e("move y0,a", "asl #1,a,a", "add y0,a", "cmp a,b", "tgt a,b")     # (fmcap) at most 3 x OSC 1's increment
                    e("move y0,x:(r3+%d)" % INC_SV, "move b,x:(r3+11)", "clr a")
                    wcall("r3")
                    e("move x:(r3+%d),y0" % INC_SV, "move y0,x:(r3+11)", "move a,x1", "move x1,x:(r3+%d)" % O1_PREV, "move x:(r4+23),y0")
                else:
                    e("move x:(r4+11),x0", "move x:(r4+10),a", "add x0,a", "move a1,x:(r4+10)", "move a1,x1", "clr a")
                    wcall("r4")
                    e("move a,x:(r4+23)")                                              # o2
                    e("move x:(r3+10),y1", "move x:(r3+11),x0", "move y1,a", "add x0,a", "move a1,x:(r3+10)", "move a1,x1")
                if not OSC4:
                    e("move x1,a", "cmp y1,a"); a.emit(J("ge"), p + "ns")              # OSC1 wrapped (the new phase is below the old one): a master cycle
                    e("move x:(r4+5),a", "cmp #>1,a"); a.emit(J("ne"), p + "ns")        # only in the sync zone
                    e("move x:(r4+22),a", "add #>1,a", "move x:(r4+21),x0", "cmp x0,a"); a.emit(J("lt"), p + "sk")
                    e("move x:(r4+11),a", "neg a", "move a,x:(r4+11)", "move x:(r4+20),a", "eor #>1,a", "move a,x:(r4+20)", "clr a")      # every N cycles: the slave runs the other way
                    L(p + "sk"); e("move a,x:(r4+22)")
                    L(p + "ns")
                    e("move x:(r4+23),y0", "move x:(r4+24),x0", "mpy y0,x0,b", "asl #3,b,b", "move x1,a", "add b,a", "move a1,x1", "clr a")      # FM: the phase of OSC1 + 8 x FM x o2
                    wcall("r3")
                    e("move a,x1", "move x:(r4+23),y0")                                # x1 = o1, y0 = o2
                e("move y0,b", "sub x1,b", "move b,y1", "move x:(r4+25),x0", "mpy x0,y1,b", "move x1,a", "add b,a")                   # mix = o1 + MIX (o2 - o1)
                e("move x:(r4+7),b", "tst b"); a.emit(J("eq"), p + "nr")
                e("move x:(r4+23),x0", "mpy x1,x0,b", "asl #1,b,b", "sub a,b", "move b,y1", "move x:(r4+27),x0", "mpy x0,y1,b", "add b,a")   # ring: mix += RING (2 o1 o2 - mix)
                L(p + "nr")
                e("move x:(r4+5),b", "cmp #>2,b"); a.emit(J("lt"), p + "nb")        # the bitwise zones 2 xor, 3 or, 4 nor, 5 and, 6 nand
                e("move a,y1", "move x1,a", "move x:(r4+23),x0")
                e("cmp #>3,b"); a.emit(J("lt"), p + "bx"); a.emit(J("eq"), p + "bo")
                e("cmp #>4,b"); a.emit(J("eq"), p + "bn")
                e("cmp #>5,b"); a.emit(J("eq"), p + "ba")
                e("and x0,a", "not a"); a.emit(J("al"), p + "bd")
                L(p + "bx"); e("eor x0,a"); a.emit(J("al"), p + "bd")
                L(p + "bo"); e("or x0,a"); a.emit(J("al"), p + "bd")
                L(p + "bn"); e("or x0,a", "not a"); a.emit(J("al"), p + "bd")
                L(p + "ba"); e("and x0,a")
                L(p + "bd"); e("move a1,x0")
                e("move x0,a", "move y1,b", "sub b,a")
                if OSC4: e("move x:(r3+%d),b" % BW_S, "sub b,a", "asr a", "add b,a", "move a,x:(r3+%d)" % BW_S)        # (OSC4) s += (d - s) / 2
                e("move a,x0", "move x:(r4+26),y0", "mpy y0,x0,a", "move y1,b", "add b,a")            # result = base + w (bitwise - base)
                L(p + "nb")
                L(p + "d3e"); e("move a,%s:(r0)+n0" % sp)
                if POLY2: a.emit(D.RTS)
                L(p + "o3f")
            e("move r1,r0")
            if VADRUM:                                                            # the noise: one generator step per sample, added at its level
                e("move x:(r3+%d),a" % VD_NL, "tst a"); a.emit(J("eq"), p + "nosc")
                e("move a,y1", "move x:(r3+%d),x0" % VD_NS, "move #>$%x,y0" % LCG_K, "move #>$%x,x1" % LCG_C)
                a.emit(D.do_x, 0x3A, p + "nze")
                e("mpy y0,x0,a", "asr a", "move a0,b", "add x1,b", "move b1,x0", "move %s:(r0),a" % sp, "mac x0,y1,a")
                L(p + "nze"); e("move a,%s:(r0)+n0" % sp)
                e("move x0,x:(r3+%d)" % VD_NS, "move r1,r0")
            L(p + "nosc")
        elif OSC2:
            # ---- oscillator v2 (vpre only, ACT = 2): level 0.5; r2 = the shape parameter of the block
            e("move x:>$%x,a" % RMODE, "tst a"); a.emit(J("ne"), p + "nosc")
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "nosc")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            e("move r0,r1", "move x:(r3+9),x0", "move x:(r3+2),b", "move x:(r3+8),a", "move x:(r3+10),r2"); a.emit(D.NOP)
            def fold():                                                           # b = the signal s (+-1) is already scaled: p = 4 gh s wrapped to +-1 (the 24 bit wrap does the modulo 2), out = (1 - 2 |wrap(p - 0.5)|) / 2
                e("move b1,x1", "move x1,b", "sub #>$400000,b", "move b1,x1", "move x1,b", "abs b", "asl b", "neg b", "add #>$7fffff,b", "asr b")
            e("cmp #>2,b"); a.emit(J("lt"), p + "ow01"); a.emit(J("eq"), p + "ow2")
            e("move r2,y0", "move #>$c00000,y1")                                  # 3 pulse: +0.5 while the phase is below the threshold, else -0.5
            a.emit(D.do_x, 0x3A, p + "o3e")
            e("add x0,a", "move a1,x1", "move x1,b", "cmp y0,b", "move #>$400000,b", "tge y1,b")
            L(p + "o3e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow2")                                                          # 2 saw with the slope m: r = (u + 1) / 2, out = r + m (r^2 - r) - 0.5
            e("move r2,x1")
            a.emit(D.do_x, 0x3A, p + "o2e")
            e("add x0,a", "move a1,y1", "move y1,b", "asr b", "add #>$400000,b", "move b,y0", "mpy y0,y0,b", "sub y0,b", "move b,y1", "mpy y1,x1,b", "add y0,b", "sub #>$400000,b")
            L(p + "o2e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow01")
            e("tst b"); a.emit(J("ne"), p + "ow1")
            a.emit(D.do_x, 0x3A, p + "o0e")                                       # 0 sine, wavefolded: s = 4 u (1 - |u|), drive 8 gh = r2 x 8
            e("add x0,a", "move a1,x1", "move x1,b", "abs b", "move b,y0", "move #>$7fffff,b", "sub y0,b", "move b,y0", "mpy x1,y0,b")
            e("move b,y1", "move r2,x1", "mpy y1,x1,b", "asl #4,b,b"); fold()
            L(p + "o0e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow1")                                                          # 1 triangle, wavefolded: s = 2 |u| - 1
            a.emit(D.do_x, 0x3A, p + "o1e")
            e("add x0,a", "move a1,x1", "move x1,b", "abs b", "asl b", "sub #>$7fffff,b", "move b,y1", "move r2,x1", "mpy y1,x1,b", "asl #2,b,b"); fold()
            L(p + "o1e"); e("move b1,%s:(r0)+n0" % sp)
            L(p + "od"); e("move a1,x:(r3+8)", "move r1,r0")
            L(p + "nosc")
        elif OSC:
            # ---- oscillator source (vpre only, ACT = 2): the ring samples of this input are replaced by the oscillator (level 0.5), the phase carried in the block
            e("move x:>$%x,a" % RMODE, "tst a"); a.emit(J("ne"), p + "nosc")
            e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("ne"), p + "nosc")
            e("move r6,a", "sub #>%d,a" % (VB0 - OSB0), "move a,r3"); a.emit(D.NOP)
            e("move r0,r1", "move x:(r3+6),x0", "move x:(r3+2),b", "move x:(r3+5),a")
            e("cmp #>2,b"); a.emit(J("lt"), p + "ow01"); a.emit(J("eq"), p + "ow2")
            # 3 pulse: +0.5 while the phase is below the threshold (PW - 64) << 16, else -0.5
            e("move x:(r3+3),b", "sub #>64,b", "asl #16,b,b", "move b,y0", "move #>$c00000,y1")
            a.emit(D.do_x, 0x3A, p + "o3e")
            e("add x0,a", "move a1,x1", "move x1,b", "cmp y0,b", "move #>$400000,b", "tge y1,b")
            L(p + "o3e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow2")                                                          # 2 saw: phase / 2
            a.emit(D.do_x, 0x3A, p + "o2e")
            e("add x0,a", "move a1,x1", "move x1,b", "asr b")
            L(p + "o2e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow01")
            e("tst b"); a.emit(J("ne"), p + "ow1")
            # 0 sine: 2 x (1 - |x|) (the parabola 4 x (1 - |x|) at level 0.5)
            a.emit(D.do_x, 0x3A, p + "o0e")
            e("add x0,a", "move a1,x1", "move x1,b", "abs b", "move b,y0", "move #>$7fffff,b", "sub y0,b", "move b,y0", "mpy x1,y0,b", "asl b")
            L(p + "o0e"); e("move b1,%s:(r0)+n0" % sp)
            a.emit(J("al"), p + "od")
            L(p + "ow1")                                                          # 1 triangle: |phase| - 0.5
            a.emit(D.do_x, 0x3A, p + "o1e")
            e("add x0,a", "move a1,x1", "move x1,b", "abs b", "sub #>$400000,b")
            L(p + "o1e"); e("move b1,%s:(r0)+n0" % sp)
            L(p + "od"); e("move a1,x:(r3+5)", "move r1,r0")
            L(p + "nosc")
        def blk_vca():
            # ---- VCA: ramped gain; the stored sample is x * T * 8 (limited)
            e("move %s,a" % X(VCAON), "tst a"); a.emit(J("eq"), p + "nv")
            e(*(("move r0,r1",) if VFF else ()), "move %s,x0" % X(GCUR), "move x0,%s" % X(GRUN))
            a.emit(D.do_x, 0x3A, p + "ce")
            e("move %s,a" % X(GRUN), "move %s,x1" % X(GINC), "add x1,a", "move a,%s" % X(GRUN), "move a,y1", "move %s:(r0),x0" % sp, "mpy x0,y1,b", "asl #3,b,b")
            L(p + "ce"); e("move b,%s:(r0)+n0" % sp)
            e("move r1,r0")
            L(p + "nv")
            # ---- GAIN above the middle: soft saturation of the output
            e("move %s,a" % X(P_GAIN), "cmp #>64,a"); a.emit(J("le"), p + "done")
            if VFF: e("move r0,r1")
            a.emit(D.do_x, 0x3A, p + "se")
            e("move %s:(r0),x0" % sp, "mpy x0,x0,b", "move b,y0", "mpy x0,y0,b", "move x0,a", "sub b,a", "asr a", "add x0,a")
            L(p + "se"); e("move a,%s:(r0)+n0" % sp)
            if VFF: e("move r1,r0")
            L(p + "done")
        def blk_fx():
            e("move r0,r1", "move %s,a" % X(DRVF), "tst a"); a.emit(J("eq"), p + "nf")
            if FXMORE:
                e("move %s,a" % X(P_FXTYPE), "cmp #>4,a"); a.emit(J("lt"), p + "fx0")
                e("move r6,a", "sub #>%d,a" % (VB0 - FXS), "move a,r3"); a.emit(D.NOP)             # r3 = this voice's FX state
                e("move %s,a" % X(P_FXTYPE), "cmp #>5,a"); a.emit(J("eq"), p + "cb"); a.emit(J("gt"), p + "ch")
                # ---- 4 ring mod: a magic-circle oscillator (s += k c; c -= k s, k = TF[FXMOD / 2]) times the input, mixed by the amount: out = x * (1 + m (s - 1))
                e("move x:(r3+1),a", "tst a"); a.emit(J("ne"), p + "rm1"); e("move #>$600000,x0", "move x0,x:(r3+1)")
                L(p + "rm1")
                e("move %s,a" % X(P_FXMOD), "asr a"); ld_tab("TF", "a", "x0"); e("move r1,r0", "move %s,y0" % X(DRVF))
                a.emit(D.do_x, 0x3A, p + "rme")
                e("move x:(r3+1),b", "move x:(r3),a", "move b,y1", "mac x0,y1,a", "move a,x:(r3)", "move a,y1", "mac -x0,y1,b", "move b,x:(r3+1)")
                e("move y1,a", "sub #>$7fffff,a", "asr a", "move a,y1", "mpy y1,y0,a", "asl a", "add #>$7fffff,a", "move a,y1", "move %s:(r0),x1" % sp, "mpy y1,x1,a")
                L(p + "rme"); e("move a,%s:(r0)+n0" % sp)
                a.emit(J("al"), p + "fxr")
                # ---- 5 comb: out = (1 - g) x + g y[n - D], g = 0.875 amount, D = 255 - 2 FXMOD samples (a 256-word circular buffer of the OUTPUT, base CB + 256 t)
                L(p + "cb")
                e("move %s,a" % X(P_FXMOD), "asl #1,a,a", "move #>255,b", "sub a,b")                 # b = D
                ld(TCNT, "a"); e("asl #8,a,a", "add #>%d,a" % CB, "move a,x1", "move a,x:(r3+7)")     # x1 = the base (kept at +7: the loop overwrites x1)
                e("move x:(r3+2),a", "add x1,a", "move a,r2")
                e("move x:(r3+2),a", "sub b,a", "add #>$100,a", "and #>$ff,a", "add x1,a", "move a,r4"); a.emit(D.NOP)
                e("move #>$ff,m2", "move #>$ff,m4")
                e("move %s,a" % X(DRVF), "asr #3,a,b", "sub b,a", "move a,y0", "move #>$7fffff,a", "sub y0,a", "move a,x0")
                a.emit(D.do_x, 0x3A, p + "cbe")
                e("move y:(r4)+,y1", "move %s:(r0),x1" % sp, "mpy x1,x0,a", "mac y1,y0,a", "move a,%s:(r0)+n0" % sp)
                L(p + "cbe"); e("move a,y:(r2)+")
                e("move x:(r3+7),x1", "move r2,a", "sub x1,a", "move a,x:(r3+2)")
                a.emit(J("al"), p + "fxr")
                # ---- 6 chorus: a 512-word circular buffer of the INPUT (base HB + 512 t); the delay = DC + DEP * triangle (a reverse-sawtooth-free triangle LFO, rate TLFO[FXMOD] per block), ramped
                #      linearly over the block, read with linear interpolation; out = x + m ((wet - x) / 2) * 2 / 2 (m = the amount)
                L(p + "ch")
                e("move %s,a" % X(P_FXMOD)); ld_tab("TLFO", "a", "x0"); e("move r1,r0")
                e("move x:(r3+4),a", "add x0,a", "move a1,x:(r3+4)", "move x:(r3+4),a", "abs a", "asl a", "add #>$800000,a", "move a,y1")
                e("move #>$%x,x0" % CHORUS_DEP, "mpy x0,y1,a", "add #>$%x,a" % CHORUS_DC, "move a,x1")                     # x1 = the delay at the end of the block
                e("move x:(r3+5),a", "tst a"); a.emit(J("ne"), p + "ch1"); e("move x1,x:(r3+5)")                          # first block: no ramp
                L(p + "ch1")
                e("move x1,a", "move x:(r3+5),x0", "sub x0,a", "asr #5,a,a", "move a,x:(r3+6)")
                ld(TCNT, "a"); e("asl #9,a,a", "add #>%d,a" % HB, "move a,x:(r3+7)")
                e("move x:(r3+3),a", "move x:(r3+7),x0", "add x0,a", "move a,r2"); a.emit(D.NOP)
                e("move #>$1ff,m2", "move #>$1ff,m4")
                a.emit(D.do_x, 0x3A, p + "che")
                e("move x:(r3+5),a", "move x:(r3+6),x0", "add x0,a", "move a1,x:(r3+5)")
                e("asr #14,a,b", "move b1,x0")                                              # x0 = the integer part of the delay (samples)
                e("move x:(r3+5),a", "and #>$3fff,a", "asl #9,a,a", "move a,y1")           # y1 = the fraction (24 bit)
                e("move r2,a", "sub x0,a", "and #>$1ff,a", "move x:(r3+7),x0", "add x0,a", "move a,r4"); a.emit(D.NOP)
                e("move y:(r4)-,x1", "move y:(r4),x0")                                      # x1 = y[w - Di], x0 = y[w - Di - 1]
                e("move x0,a", "sub x1,a", "asr a", "move a,y0", "mpy y1,y0,a", "asl a", "add x1,a", "move a,y0")     # y0 = the interpolated wet sample
                e("move %s:(r0),x0" % sp, "move x0,y:(r2)+")                               # the input into the buffer
                e("move y0,a", "sub x0,a", "asr a", "move a,y0", "move %s,y1" % X(DRVF), "mpy y1,y0,a", "add x0,a")
                L(p + "che"); e("move a,%s:(r0)+n0" % sp)
                e("move x:(r3+7),x0", "move r2,a", "sub x0,a", "move a,x:(r3+3)")
                a.emit(J("al"), p + "fxr")
                L(p + "fx0")
            # ---- FX: u = x * (1 + 16 amount) limited; types 0 soft (ceiling + cubic), 1 hard (ceiling), 2 fold, 3 wavefold (bias, fold at 0.5)
            a.emit(D.do_x, 0x3A, p + "fe")
            e("move %s:(r0),x0" % sp, "move %s,y0" % X(DRVF), "mpy x0,y0,b", "asl #4,b,b", "add x0,b", "move b,x0")
            e("move %s,a" % X(P_FXTYPE), "cmp #>2,a"); a.emit(J("ge"), p + "fold")
            e("move x0,a", "move %s,b" % X(FXP), "cmp b,a", "tgt b,a", "neg b", "cmp b,a", "tlt b,a", "move a,x0")
            e("move %s,a" % X(P_FXTYPE), "tst a"); a.emit(J("ne"), p + "fe")
            e("mpy x0,x0,b", "move b,y0", "mpy x0,y0,b", "move x0,a", "sub b,a", "asr a", "add x0,a", "move a,x0"); a.emit(J("al"), p + "fe")
            L(p + "fold")
            e("move x0,a", "move %s,b" % X(FXB), "add b,a", "move %s,b" % X(FXP), "sub b,a"); a.emit(J("le"), p + "fl")
            e("neg a", "add b,a"); a.emit(J("al"), p + "fd")
            L(p + "fl"); e("add b,a", "neg b", "cmp b,a"); a.emit(J("ge"), p + "fd")
            e("neg a", "add b,a", "add b,a")
            L(p + "fd"); e("move a,x0")
            L(p + "fe"); e("move x0,%s:(r0)+n0" % sp)
            L(p + "fxr"); e("move r1,r0")
            L(p + "nf")
        def blk_filter():
            # ---- filter (after the FX)
            e("move %s,a" % X(FMODE), "tst a"); a.emit(J("eq"), p + "p2")
            if SLOPES: e("move #0,r2")                                                # r2 = 0: first stage
            L(p + "ps")
            e("move r0,r1", "move x:(r7),a", "move x:(r7+1),x0", "move %s,y0" % X(FF), "move %s,y1" % X(FQ), "move %s,b" % X(FMODE), "cmp #>2,b")
            a.emit(J("eq"), p + "hp")
            if SLOPES: e("cmp #>6,b"); a.emit(J("eq"), p + "hp")
            for m, name in ((3, "bp"), (4, "nt"), (5, "tb"), (6, "tt"))[:4 if TILT else 2]:
                e("cmp #>%d,b" % m); a.emit(J("eq"), p + name)
            tails = (("lp", ("tfr a,b", "asl b")), ("hp", ("move x1,b", "asl b")), ("bp", ("move x0,b", "asl b")), ("nt", ("tfr a,b", "add x1,b", "asl b")),
                     ("tb", ("move x1,b", "asr b", "add a,b", "asl b")), ("tt", ("tfr a,b", "asr b", "add x1,b", "asl b")))
            if not TILT: tails = tails[:4]
            for k, (name, tail) in enumerate(tails):
                if name != "lp": L(p + name)
                a.emit(D.do_x, 0x3A, p + "e_" + name)
                e("mac y0,x0,a")
                e("move %s:(r0),b" % sp, "asr b", "sub a,b", "mac -x0,y1,b", "mac -x0,y1,b", "move b,x1")
                e("tfr x0,b", "mac x1,y0,b", "move b,x0")
                e(*tail)
                L(p + "e_" + name); e("move b,%s:(r0)+n0" % sp)
                if k < len(tails) - 1: a.emit(J("al"), p + "pe")
            L(p + "pe")
            e("move a,x:(r7)", "move x0,x:(r7+1)", "move r1,r0")
            if SLOPES:                                                               # 24 dB: the same SVF again over the block, its own state (r2 != 0 = second stage done)
                e("move %s,a" % X(FMODE), "cmp #>5,a"); a.emit(J("lt"), p + "p2")
                e("move r2,a", "tst a"); a.emit(J("ne"), p + "p2")
                e("move r7,a", "sub #>$%x,a" % (VB0 + LOW0 - S2BASE), "move a,r2"); a.emit(D.NOP); e("move r2,r7"); a.emit(D.NOP); a.emit(J("al"), p + "ps")
            L(p + "p2")
        def fcall():                                                              # (SMSTEREO) the filter is a subroutine (the side calls it too)
            if SMSTEREO: a.emit(lambda t: [0x0BF080, t], p + "vfilt")
            else: blk_filter()
        if ROUTE:                                                                 # per voice (DFLAGS bit 0): 0 = VCA, FX, filter; 1 = filter, VCA, FX
            def rt_test(target):
                e("move r6,a", "sub #>%d,a" % (VB0 - OSB0 - DFLAGS_OFF), "move a,r4"); a.emit(D.NOP)
                e("move x:(r4),a", "and #>1,a"); a.emit(J("ne"), target)
            rt_test(p + "rtf")
            L(p + "rtv"); blk_vca(); blk_fx()
            rt_test(p + "rtx")
            L(p + "rtf"); fcall()
            rt_test(p + "rtv")
            L(p + "rtx")
        elif VFF: blk_vca(); blk_fx(); fcall()
        else: fcall(); blk_fx(); blk_vca()
        return blk_filter

    REGS = ["x0", "x1", "y0", "y1", "r0", "r1", "r6", "r7", "n0", "m0"] + (["r2"] if SLOPES else []) + (["r3", "r4", "m2", "m4"] if FXMORE else []) + (["n4"] if SAMPLER else [])
    SAVB = SAVX if FXMORE else SAV
    def save_regs():
        for i, r in enumerate(REGS): e("move %s,x:>$%x" % (r, SAVB + i))
    def restore_regs():
        for i, r in enumerate(REGS): e("move x:>$%x,%s" % (SAVB + i, r))

    RMODE, TCH, RBUF = (SAVX + 28, SAVX + 29, SAVX + 30) if FXMORE else (SAV + 12, SAV + 11, SAV + 10)      # 0 ring (vpre) / 1 return (vret), channel of the return, its first sample
    # ================================================================ vpre (from P:$23C): control of the active voices + the line inputs in place
    L("vpre")
    save_regs()
    e("move #>$ffff,m0", "move #>2,n0", "move #>0,x0", "move x0,x:>$%x" % TCNT, "move #>$%x,r6" % VB0); a.emit(D.NOP)
    if INGAIN:                                                                    # (INGAIN) the inputs x G, limited
        e("move x:>$%x,b" % INGAIN, "tst b"); a.emit(J("eq"), "vp_ng")
        e("move b1,y0", "move y:>$%x,r0" % RING_PTR); a.emit(D.NOP)
        a.emit(D.do_x, 0x3A, "vp_ge")
        e("move y:(r0),x0", "mpy y0,x0,a", "asl #4,a,a", "move a,y:(r0)+", "move y:(r0),x0", "mpy y0,x0,a", "asl #4,a,a")
        L("vp_ge"); e("move a,y:(r0)+")
        L("vp_ng")
    L("vp_loop")
    mailbox("vm_")
    if GRAN:                                                                      # a new note for core 1: GNEW added into its voice state (same stride)
        import granular_dsp as GD
        e("move %s,x0" % X(GNEW), "move x:(r6+$%x),a" % (GD.VS0 + GD.V_GC - VB0), "add x0,a", "move a1,x:(r6+$%x)" % (GD.VS0 + GD.V_GC - VB0))
    e("move %s,a" % X(ACT), "tst a"); a.emit(J("ne"), "vp_on")
    e("move #>0,x0", "move x0,%s" % X(ACTP)); a.emit(J("al"), "vp_next")
    L("vp_on")
    control("vc_")
    if OSC: e("move %s,a" % X(ACT), "cmp #>2,a"); a.emit(J("eq"), "vp_ring")                  # the oscillator replaces the input: always the ring
    if SAMPLER: e("cmp #>3,a"); a.emit(J("eq"), "vp_ring")                                     # so does the sample
    e("move x:>$%x,a" % FLAGS, "move a1,x1")
    ld(TCNT, "b"); e("tst b"); a.emit(J("ne"), "vp_t1")
    a.emit(JCLR(0, "x1"), "vp_ring"); a.emit(J("al"), "vp_next")                 # the reverb return takes strip 3: vret does this voice
    L("vp_t1")
    a.emit(JCLR(1, "x1"), "vp_ring"); a.emit(J("al"), "vp_next")
    L("vp_ring")
    e("move y:>$%x,r0" % RING_PTR); a.emit(D.NOP)
    ld(TCNT, "a"); e("tst a"); a.emit(J("eq"), "vp_r0"); e("move (r0)+")
    L("vp_r0")
    e("move r6,a", "add #>%d,a" % LOW0, "move a,r7", "move #>0,x0", "move x0,x:>$%x" % RMODE); a.emit(D.NOP)
    a.emit(J("al"), "vchan")
    L("vp_cont")
    e("move %s,x0" % X(GT), "move x0,%s" % X(GCUR))
    L("vp_next")
    ld(TCNT, "a"); e("add #>1,a"); st("a", TCNT)
    e("move r6,a", "add #>%d,a" % VBS, "move a,r6", "cmp #>%d,a" % (VB0 + 2 * VBS)); a.emit(D.NOP); a.emit(J("lt"), "vp_loop")
    restore_regs()
    if FB: a.emit(J("al"), "pmfb")
    else: a.emit(D.jmp(premix))
    for sub in subs: sub()

    # ================================================================ vret (from the end of fx_cap, P:$D21 chain): the FX returns of the voices whose strip takes them
    L("vret")
    save_regs()
    e("move #>$ffff,m0", "move #>2,n0", "move #>0,x0", "move x0,x:>$%x" % TCNT, "move #>$%x,r6" % VB0); a.emit(D.NOP)
    L("vq_loop")
    e("move %s,a" % X(ACT), "tst a"); a.emit(J("eq"), "vq_next")
    if OSC: e("cmp #>2,a"); a.emit(J("eq"), "vq_next")
    e("move x:>$%x,a" % FLAGS, "move a1,x1")
    ld(TCNT, "b"); e("tst b"); a.emit(J("ne"), "vq_t1")
    a.emit(JCLR(0, "x1"), "vq_next"); e("move #>$%x,r0" % RET_BUF[0]); a.emit(J("al"), "vq_go")
    L("vq_t1")
    a.emit(JCLR(1, "x1"), "vq_next"); e("move #>$%x,r0" % RET_BUF[1])
    L("vq_go")
    a.emit(D.NOP)
    e("move r0,x:>$%x" % RBUF, "move #>0,x0", "move x0,x:>$%x" % TCH, "move #>1,x0", "move x0,x:>$%x" % RMODE)
    e("move r6,a", "add #>%d,a" % LOW0, "move a,r7"); a.emit(D.NOP)
    a.emit(J("al"), "vchan")
    L("vq_cont")
    ld(TCH, "a"); e("tst a"); a.emit(J("ne"), "vq_done")
    e("move #>1,x0", "move x0,x:>$%x" % TCH, "move x:>$%x,r0" % RBUF); a.emit(D.NOP); e("move (r0)+")
    e("move r6,a", "add #>%d,a" % LOW1, "move a,r7"); a.emit(D.NOP)
    a.emit(J("al"), "vchan")
    L("vq_done")
    e("move %s,x0" % X(GT), "move x0,%s" % X(GCUR))
    L("vq_next")
    ld(TCNT, "a"); e("add #>1,a"); st("a", TCNT)
    e("move r6,a", "add #>%d,a" % VBS, "move a,r6", "cmp #>%d,a" % (VB0 + 2 * VBS)); a.emit(D.NOP); a.emit(J("lt"), "vq_loop")
    restore_regs()
    a.emit(D.jmp(ret_old))

    # ================================================================ the channel (shared): r0 = first sample, n0 = 2, r6 = block, r7 = filter state; back to vpre / vret by RMODE
    L("vchan")
    filt = channel("vc2_", "y")
    ld(RMODE, "a"); e("tst a"); a.emit(J("eq"), "vp_cont"); a.emit(J("al"), "vq_cont")
    if SMSTEREO: L("vc2_vfilt"); filt(); a.emit(D.RTS)
    if POLY:
        # ================================================================ pvl: the voices of a track (r2 = its records, r3 = OSC1, r0 = r1 = the ring's first sample, n0 = 2)
        do_n = lambda n: (lambda t: [0x060080 | n << 8, t])
        L("pvl")
        if POLY2:                                                                 # the VA-drum: this block's pitch-envelope coefficient (as the track's)
            e("move x:(r3+%d),b" % DFLAGS_OFF, "and #>4,b"); a.emit(J("eq"), "pvp0")
            e("move %s,b" % X(P_SUS), "asr b", "add #>64,b"); ld_tab("TDEC", "b", "x0"); e("mpy x0,x0,a", "move a,x:>$%x" % PV_PC, "move r1,r0")
            L("pvp0")
        e("move r1,x:>$%x" % PV_SCR, "move m0,x0", "move x0,m4", "move x0,m2")   # (m0 = $ffff: linear here)
        e("move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r4", "clr a")
        a.emit(D.do_x, 0x3A, "pvz")                                               # the ring (the left) and the side buffer (the right) from 0
        e("move a,y:(r0)+n0")
        L("pvz"); e("move a,y:(r4)+")
        e("move #1,n0")
        a.emit(do_n(PV_N), "pve")
        a.emit(lambda t: [0x0BF080, t], "pvx")                                    # the voice's state in
        e("move x:(r2+%d),a" % PV_TRIG, "move x:(r2+%d),x0" % PV_SEEN, "cmp x0,a"); a.emit(J("eq"), "pvt")
        e("move a,x:(r2+%d)" % PV_SEEN, "move x:(r2+%d),x0" % PV_TV, "move x0,x:(r3+%d)" % SM_N)      # a new note: the sample's TRIG value
        if POLY2:                                                                 # the VA-drum: the voice's envelopes from the top
            e("move x:(r3+%d),b" % DFLAGS_OFF, "and #>4,b"); a.emit(J("eq"), "pvt")
            e("move r2,b", "sub #>$%x,b" % (PV_REC0 - PV_Y0), "move b1,r0", "move #>$7fffff,x0", "move x:(r3+%d),b" % DFLAGS_OFF, "and #>8,b"); a.emit(J("eq"), "pvi1")
            e("move x:(r2+%d),x0" % PV_TGT)                                       # (DFLAGS bit 3: from the velocity)
            L("pvi1"); e("move x0,x:(r3+%d)" % VD_EP, "move %s,b" % X(P_ATK), "move #>$7fffff,x0", "move #>2,y0", "tst b"); a.emit(J("eq"), "pvi2")
            e("move #>0,x0", "move #>1,y0")                                       # (#> : integers, not the short fraction form)
            L("pvi2"); e("move x0,y:(r0+%d)" % YX_ENV, "move y0,y:(r0+%d)" % YX_STG)
        L("pvt")
        if POLY2:                                                                 # the VA-drum: the envelopes' step; the effective target = target x amplitude
            e("move x:(r2+%d),x0" % PV_TGT, "move x:(r3+%d),b" % DFLAGS_OFF, "and #>4,b"); a.emit(J("eq"), "pvn")
            e("move r2,b", "sub #>$%x,b" % (PV_REC0 - PV_Y0), "move b1,r0", "move x:(r3+%d),x0" % VD_EP, "move x:>$%x,y0" % PV_PC, "mpy y0,x0,a", "move a,x:(r3+%d)" % VD_EP)
            e("move y:(r0+%d),a" % YX_STG, "cmp #>1,a"); a.emit(J("ne"), "pvdk")
            e("move y:(r0+%d),a" % YX_ENV, "move %s,x0" % X(ATKINC), "add x0,a", "cmp #>$7fffff,a"); a.emit(J("lt"), "pvat")
            e("move #>$7fffff,a", "move #>2,x0", "move x0,y:(r0+%d)" % YX_STG)
            L("pvat"); e("move a,y:(r0+%d)" % YX_ENV); a.emit(J("al"), "pvev")
            L("pvdk"); e("move y:(r0+%d),x0" % YX_ENV, "move %s,y0" % X(DKC), "mpy y0,x0,a", "move a,y:(r0+%d)" % YX_ENV)
            L("pvev"); e("move y:(r0+%d),x0" % YX_ENV, "move x:(r2+%d),y0" % PV_TGT, "mpy y0,x0,a", "move a,x0")
            L("pvn"); e("move x0,x:>$%x" % PV_EFF)
            e("move x:(r2+%d),a" % PV_G, "add x0,a"); a.emit(J("eq"), "pvs")      # silent: skipped
        else:
            e("move x:(r2+%d),a" % PV_G, "move x:(r2+%d),x0" % PV_TGT, "add x0,a"); a.emit(J("eq"), "pvs")  # silent: skipped
        e("move #>$%x,r0" % PV_TEMP, "move r0,r1", "lua (r0+%d),r7" % (PV_SB - PV_TEMP))
        if POLY3: e("move r2,x:>$%x" % PV_R2)
        a.emit(lambda t: [0x0BF080, t], "pvb")
        if POLY3: e("move x:>$%x,r2" % PV_R2)
        e("move r1,r0")
        if POLY2:                                                                 # the VA-drum (POLY3: and FM): the voice's noise, before its gain
            if OSC1X: a.emit(lambda t: [0x0BF080, t], "pvz2"); e("move r1,r0")    # (OSC1X) every voice (pvz2 skips level 0)
            else:
                e("move x:(r3+%d),b" % DFLAGS_OFF, "and #>4,b")
                if POLY3: a.emit(J("ne"), "pvzc"); e("move x:(r3+%d),b" % FM_FLAG, "tst b")
                a.emit(J("eq"), "pvnz")
                if POLY3: L("pvzc")
                a.emit(lambda t: [0x0BF080, t], "pvz2"); e("move r1,r0")
                L("pvnz")
            e("move x:(r2+%d),b" % PV_G, "move x:>$%x,a" % PV_EFF, "move a,x:(r2+%d)" % PV_G, "sub b,a", "asr #5,a,a", "move a,y1")   # the gain G -> the effective target
        else:
            e("move x:(r2+%d),b" % PV_G, "move x:(r2+%d),a" % PV_TGT, "move a,x:(r2+%d)" % PV_G, "sub b,a", "asr #5,a,a", "move a,y1")   # the gain G -> the target over the block
        e("move x:(r3+%d),a" % SM_SR, "tst a", "teq x0,a r0,r7")                  # no right (the oscillator, a mono sample): the left again
        e("move x:>$%x,r4" % PV_SCR, "move #2,n4", "move r6,a", "sub #>$%x,a" % (VB0 - SIDE0), "move a1,r1")
        a.emit(D.do_x, 0x3A, "pvm")
        e("add y1,b", "move b,x1", "move y:(r0)+,x0", "move y:(r4),a", "mac x1,x0,a", "move a,y:(r4)+n4", "move y:(r7)+,x0", "move y:(r1),a", "mac x1,x0,a")
        L("pvm"); e("move a,y:(r1)+")
        L("pvs")
        a.emit(lambda t: [0x0BF080, t], "pvx")                                    # the voice's state out
        e("lua (r2+%d),r2" % PV_RS)
        L("pve"); a.emit(D.NOP)
        e("move x:>$%x,r1" % PV_SCR, "move #2,n0")
        e("move %s,a" % X(ACT), "cmp #>3,a"); a.emit(J("ne"), "vc2_smd")          # the oscillator: on (smd: r7, r0 = r1; no VA-drum noise here)
        e("move x:(r3+2),a", "move a,x:(r3+%d)" % SM_SR); a.emit(J("al"), "vc2_smfin")      # the sample: the stereo's finishing with WAVE > 0
        L("pvb")                                                                  # the body of one voice: the sample (smb) or the oscillator (osc0, ovb)
        e("move %s,a" % X(ACT), "cmp #>3,a"); a.emit(J("eq"), "vc2_smb")
        if POLY3:                                                                 # an FM voice: its increment (osc0), then the FM loop on its own operator blocks
            e("move x:(r3+%d),a" % FM_FLAG, "tst a"); a.emit(J("eq"), "pvbf")
            e("move x:(r2+%d),a" % PV_FMB, "tst a"); a.emit(J("eq"), "pvbf")      # no blocks yet (the ARM writes them at the start / refresh): the oscillator
            a.emit(lambda t: [0x0BF080, t], "vc_osc0")
            e("move x:(r2+%d),a" % PV_FMB, "move r1,r0"); a.emit(J("al"), "vc2_fmb")
            L("pvbf")
        a.emit(lambda t: [0x0BF080, t], "vc_osc0")
        if POLY2:                                                                 # two oscillators: OSC2 with the voice's note too, then their loop
            e("move x:(r3+%d),a" % DFLAGS_OFF, "and #>2,a"); a.emit(J("eq"), "pvbo")
            e("move r6,a", "sub #>%d,a" % (VB0 - OS2B0), "move a,r4", "move #19,n4", "move x:(r2+%d),a" % PV_NOTE)
            if OSC4: a.emit(lambda t: [0x0BF080, t], "om_n2")                     # (OSC4) RATIO2's transform + the sync sweep here too
            a.emit(lambda t: [0x0BF080, t], "vc_osc")
            if OSC4: e("move x:(r4+19),a")
            else:
                e("move x:(r4+19),a", "move x:(r4+20),b", "tst b"); a.emit(J("eq"), "pvb2"); e("neg a")
                L("pvb2")
            e("move a,x:(r4+11)", "move r1,r0"); a.emit(J("al"), "vc2_dvb")
            L("pvbo")
        e("move r1,r0"); a.emit(J("al"), "vc2_ovb")          # (osc_ctrl takes r0)
        if POLY2:                                                                 # the VA-drum noise of a voice (r0 = its buffer, n0 = 1, r3 = OSC1): as the track's
            L("pvz2")
            e("move x:(r3+%d),a" % VD_NL, "tst a"); a.emit(J("eq"), "pvzx")
            e("move a,y1", "move x:(r3+%d),x0" % VD_NS, "move #>$%x,y0" % LCG_K, "move #>$%x,x1" % LCG_C)
            a.emit(D.do_x, 0x3A, "pvze")
            e("mpy y0,x0,a", "asr a", "move a0,b", "add x1,b", "move b1,x0", "move y:(r0),a", "mac x0,y1,a")
            L("pvze"); e("move a,y:(r0)+n0")
            e("move x0,x:(r3+%d)" % VD_NS)
            L("pvzx"); a.emit(D.RTS)
        L("pvx")                                                                  # exchange OSC1 + 28..47 and + 10 with the record at r2
        e("lua (r3+28),r4", "move r2,r0")
        a.emit(do_n(20), "pvxe")
        e("move x:(r4),x0", "move x:(r0),y0", "move x0,x:(r0)+")
        L("pvxe"); e("move y0,x:(r4)+")
        e("move x:(r3+10),x0", "move x:(r0),y0", "move x0,x:(r0)", "move y0,x:(r3+10)")
        if POLY2:                                                                 # the extension in Y: OSC1 + 23, OSC2 + 10 / + 20 / + 22, OSC2 + 28..33
            e("move r2,a", "sub #>$%x,a" % (PV_REC0 - PV_Y0), "move a1,r0", "move r3,a", "add #>$%x,a" % (OS2B0 - OSB0), "move a1,r4")
            e("move x:(r3+%d),x0" % VD_EP, "move y:(r0),y0", "move x0,y:(r0)+", "move y0,x:(r3+%d)" % VD_EP)
            e("lua (r0+%d),r0" % (YX_O2 - 1))
            for xo in (10, 20, 22):
                e("move x:(r4+%d),x0" % xo, "move y:(r0),y0", "move x0,y:(r0)+", "move y0,x:(r4+%d)" % xo)
            e("lua (r4+28),r4")
            a.emit(do_n(6), "pvye")
            e("move x:(r4),x0", "move y:(r0),y0", "move x0,y:(r0)+")
            L("pvye"); e("move y0,x:(r4)+")
        a.emit(D.RTS)
    if FB:
        # ================================================================ pmfb: SC10's premix with feedback (vpre ends here; its rts returns to the caller of P:$23C)
        # SC10: with the Setup flag (X:$3A00 bit 0 reverb -> strip 3 = input 1, bit 1 delay -> strip 4 = input 2) the ring samples of that input are zeroed (the strip would hear the
        # ADC); here they get the capture of the previous block instead (mono, x $3a words, at the level of a line input): the strip's sends feed the FX again = feedback.  The
        # capture is taken after vret, so the filter / FX / VCA of the voice are in the loop.  r5 = the first ring frame on exit (as SC10), r1 is restored.
        L("pmfb")
        e("move x:>$3a00,a", "move r1,x:>$%x" % FBSAVE)
        a.emit(D.jclr_a1, 0, "pf_in2")
        e("move y:>$ffd,r5", "move #>$%x,r1" % FBBUF[0])
        a.emit(D.do_x, 0x3A, "pf_l1")
        e("move y:(r1)+,b", "move b,y:(r5)+")
        L("pf_l1"); e("move (r5)+")
        L("pf_in2")
        a.emit(D.jclr_a1, 1, "pf_done")
        e("move y:>$ffd,r5", "move #>$%x,r1" % FBBUF[1])
        e("move (r5)+")
        a.emit(D.do_x, 0x3A, "pf_l2")
        e("move y:(r1)+,b", "move b,y:(r5)+")
        L("pf_l2"); e("move (r5)+")
        L("pf_done")
        e("move x:>$%x,r1" % FBSAVE, "move y:>$ffd,r5")
        a.emit(D.RTS)
    if OSC:
        ns = range(129 if OSC2 else 128)
        if GENTAB:                                                                # (GENTAB) the top octave only: gentab halves it down at DSP start
            assert OSC2; L("TINC_S"); ns = range(117, 129)
        else:
            L("TINC")                                                             # phase increment per sample (one cycle = 2^24) of MIDI note n at 48 kHz
        for n in ns: a.emit([int(round(440 * 2 ** ((n - 69) / 12) / 48000 * (1 << 24))) & 0xFFFFFF])
    return a.assemble()


def install_dsp(s16):
    """Before building: the code is appended to the (wrapped) SC16 DSP code, after the drums; sc_init clears the new memory (X:$3B80..$3BFF)."""
    import drums2_dsp as DD
    prev = s16.dsp_code
    def wrapped(base):
        w, l = prev(base)
        tabs = {k: l[k] for k in ("TATK", "TDEC", "TLFO", "TF")}
        if DD.COMPACT:
            tabs["TDEC"] -= 64                                                   # the compact TDEC starts at the old index 64
        w2, l2 = code(base + len(w), tabs, PREMIX, l["fx_cap"] if FB else RET_OLD)
        return w + w2, {**l, **l2}
    s16.dsp_code = wrapped
    s16.CLR_N = max(s16.CLR_N, 0x3C00 - s16.CLR_FROM)


PREMIX, RET_OLD = 0x87, 0x9F                   # SC10's premix (its dsp label) and the operand the P:$D21 chain ends with


def patch_dsp(img, report):
    """After building: P:$23C jsr premix -> jsr vpre; the final jmp $9F of fx_cap -> jmp vret."""
    import linein2 as L2
    dl = {k: int(v, 16) for k, v in report["sc16"]["dsp_labels"].items()}
    assert int(report["sc10"]["dsp_labels"]["premix"], 16) == PREMIX
    L2.patch_p(img, 0x23C, [0x0BF080, PREMIX], [0x0BF080, dl["vpre"]])
    import struct
    if FB:                                                                        # P:$D21 jsr fx_cap -> jsr vret (vret ends with jmp fx_cap: the capture sees the processed returns)
        L2.patch_p(img, 0xD21, [0x0BF080, dl["fx_cap"]], [0x0BF080, dl["vret"]])
    else:
        tab = struct.unpack_from("<I", img, 0x08029700 - 0x08010000)[0]           # fx_cap lives above the original program: only the relocated block has it
        o = tab - 0x08010000 + 6 + 3 * (dl["fc_jmp"] + 1)
        assert int.from_bytes(img[o:o + 3], "big") == RET_OLD, hex(int.from_bytes(img[o:o + 3], "big"))
        img[o:o + 3] = dl["vret"].to_bytes(3, "big")
    assert dl["vret"] + 0 < PLIMIT and dl["vchan"] < PLIMIT
