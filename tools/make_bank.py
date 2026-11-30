"""The Hacks patch bank (the user, 2026-11-25: «prepara un banco de patches de alta calidad para los sintes custom, inclúyelos en la app sd y
enlázalos desde el instalador»): 64 own-synth patches of MIDI 1 / 2 laid out as one pack's 4 pages of custom-patch slots (pads 9-24 of the Preset
view, Octave for the pages), one category per row of 8:

    page 1  row 1 basses      row 2 leads          page 3  row 1 plucks / sequences   row 2 brass, strings, bells
    page 2  row 1 pads         row 2 keys / organs   page 4  row 1 drums (VA-drum)       row 2 effects and textures

    python tools/make_bank.py [OUT_DIR]          (default docs/bank/): NN_Name.ctm + README.md / LEEME.md

Built on tools/make_examples.py's format (engine, codes 1..34, LFO shape, page 4 / page 8 destinations, voice mode, one- / two-oscillator blocks,
FM block), and every patch also carries a **mod matrix** (modmx, padding + 64: "MX", 1, the 8 sources' positions, LFO 2 / envelope 2 / drum /
steps parameters, a check byte): velocity, per-note random drift, LFO 2, envelope 2, the pattern position or the step random where the sound
wants them (a patch with velocity in its matrix ignores Setup K1 / K2's global velocity).  The matrix's destination order (MX_DEST) is the same in
every build with the matrix (RC4 … Alpha 7.52): tools/emu_bank.py checks it against the firmware's table.  Values are those of the builds with the
OSC 2 ratio and the bipolar FM (Beta 5.27 / Alpha 7 on); on older builds the two-oscillator patches read their OSC 2 / FM knobs differently."""
from __future__ import annotations
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_examples as M  # noqa: E402
from make_examples import (FILT, RES, ENVF, LFOF, ATK, DEC, SUS, REL, FXAMT, GAIN, LRATE, LFOV, FXTYPE, ENVA, FTYPE,  # noqa: E402,F401
                           TUNE, FINE, WAVE, SHAPE, LFOP, ENVP, ENVW, LFOW, ENVM, LFOM, TUNE2, FINE2, WAVE2, SHAPE2, MIX, BITSYNC, FM, RING,
                           SINE, TRI, SAW, SQUARE, zone, ratio, patch, DJ, LP12, HP12, BP, NOTCH, LP24, HP24, SOFT, HARD, FOLD, WFOLD,
                           RINGFX, COMB, CHORUS, SYNC)

MX_AT, MX_LEN = 64, 24
MX_DEST = (5, 8, 15, 3, 1, 2, 11, 9, 7, 6, 12, 4, 16, 10, 13, 17, 20, 22, 23, 21, 24, 19, 26, 18, 31, 32, 25, 27, 30, 33, 28, 29, 34)  # modmx.dcode
SRC = ("vel", "note", "rnd", "lfo", "env", "drum", "pos", "step")   # K1..K8
SHP = {"tri": 0, "saw": 1, "square": 2, "sh": 3, "slew": 4}         # LFO 2's shapes (modmx V2)
DIVS = (4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768)   # lfosync.DIVS (ticks of 24 a quarter)
SYNCD = {"1/16": 6, "1/8": 12, "1/4": 24, "1/2": 48, "1bar": 96, "2bar": 192, "4bar": 384, "8bar": 768, "1/8T": 8, "1/4T": 16}
ATKZ = {0: 0, 30: 1, 150: 2, 600: 3}                                # envelope 2's attack zones (ms)


def lfo2(shape, rate):
    """LFO 2's parameter: shape x 32 + r; rate = a division of SYNCD (synced: r = 15 - DIVS.index) or a free rate in Hz (r 16..31)"""
    if isinstance(rate, str): r = 15 - DIVS.index(SYNCD[rate])
    else:
        k = min(range(1, 32, 2), key=lambda k: abs(0.05 * 400 ** (k / 31) - rate)); r = 16 + (k - 1) // 2
    return SHP[shape] * 32 + r


def dec_of(ms): return min(range(32), key=lambda d: abs(20 * 200 ** (d / 31) - ms))
def env2(atk_ms, dec_ms): return ATKZ[atk_ms] << 5 | dec_of(dec_ms)
def drum2(d, dec_ms): return (d - 1) << 5 | dec_of(dec_ms)
def steps2(n): return {1: 0, 2: 40, 4: 64, 8: 90, 16: 120}[n]


def step_of(amt):
    """modmx.use_zero: the zone's step s (0..15) whose amount 35 s >> 5 (of 16) is amt"""
    s = next(s for s in range(16) if (35 * s) >> 5 >= amt)
    assert 1 <= amt <= 16 and (35 * s) >> 5 == amt, amt
    return s


def mx_block(mx):
    """the matrix: {"vel": (code, amount 0..16), …, "lfo2": param, "env2": param, "drum2": param, "steps": param}"""
    pos = [0] * 8
    for i, k in enumerate(SRC):
        if k in mx:
            code, amt = mx[k]
            pos[i] = 1 + 16 * MX_DEST.index(code) + step_of(amt)
    par = (mx.get("lfo2", 24), mx.get("env2", env2(0, 400)), mx.get("drum2", drum2(1, 400)), mx.get("steps", 0))
    b = b"MX" + bytes([1]) + struct.pack("<8H", *pos) + bytes(par)
    return b + bytes([(0x5A + sum(b)) & 0xFF])


def bp(name, cat, mx=None, **kw):
    p = patch(name, cat, **kw)
    p["mx"] = mx or {}
    return p


# ---- the destinations of the families (page 4 = sequenceable, page 8 = Shift + pad 4)
D = M
LP24K, LP12K, BPK, HP24K, HP12K, NOTCHK = zone(LP24, 64), zone(LP12, 64), zone(BP, 64), zone(HP24, 64), zone(HP12, 64), zone(NOTCH, 64)
LP24T, LP12T = zone(LP24, 85), zone(LP12, 85)                           # the filter following the keys 1:1
FXS = lambda f=50: zone(SOFT, f)
FXH = lambda f=40: zone(HARD, f)
FXC = lambda f=70: zone(CHORUS, f)
FXF = lambda f=60: zone(FOLD, f)
FXR = lambda f=64: zone(RINGFX, f)
FXM = lambda f=64: zone(COMB, f)
DRIFT = ("rnd", (FINE, 1))                                              # a per-note random drift of the fine tune: the analogue feel
VBRT = lambda a=3: ("vel", (FILT, a))                                   # velocity -> brightness
VLVL = lambda a=4: ("vel", (ENVA, a))                                   # velocity -> level (Env > level at the base set lower)


def mxd(*pairs, **par):
    d = dict(pairs); d.update(par); return d


BANK = [
    # ================================================================ page 1, row 1: basses
    bp("Round Mono", "bass", dual=True, vm=("legato", 0, 0), p4=D.D_BASS[0], ns=D.D_BASS[1],
       wave=SAW, shape=0, wave2=SQUARE, shape2=50, tune2=ratio(0.5), fine2=4, mix=48, ftype=LP24T, filt=-30, res=34, envf=34,
       atk=0, dec=52, sus=72, rel=20, fxtype=FXS(40), fxamt=22, enva=34,
       mx=mxd(VLVL(4), DRIFT, ("env", (ENVF, 2)), env2=env2(0, 180)),
       desc="A saw and a square an octave down into a key-following 24 dB low-pass: round, warm and even across the keyboard; velocity sets the level, a short second envelope adds a click of filter.",
       desc_es="Una sierra y una cuadrada una octava abajo por un paso bajo de 24 dB que sigue al teclado: redondo, cálido y parejo; la velocity da el nivel y una segunda envolvente corta añade un golpe de filtro."),
    bp("Squelch Acid", "bass", vm=("glide", 18, 0), lfo="square", p4=D.D_ACID[0], ns=D.D_ACID[1],
       wave=SAW, shape=0, ftype=LP24K, filt=-44, res=110, envf=46, atk=0, dec=30, sus=0, rel=8, fxtype=FXS(60), fxamt=52,
       mx=mxd(VBRT(4), ("step", (FILT, 2)), ("pos", (RES, 2)), steps=steps2(2)),
       desc="One saw, high resonance, short decay and glide on tied notes; velocity accents the filter, a random step value keeps the line moving and the pattern position winds the resonance up.",
       desc_es="Una sierra, mucha resonancia, decay corto y glide en las ligadas; la velocity acentúa el filtro, un valor al azar cada dos pasos mueve la línea y la posición del patrón sube la resonancia."),
    bp("Velvet Sub", "bass", vm=("legato", 0, 0), sub=(100, 0, 0), p4=D.D_BASS[0], ns=D.D_BASS[1],
       wave=TRI, shape=50, ftype=LP12K, filt=4, res=0, atk=4, dec=70, sus=118, rel=24, fxtype=FXS(30), fxamt=26, enva=40,
       mx=mxd(VLVL(3)),
       desc="A triangle with the sub-oscillator an octave below, soft saturation: a sub that stays clean in the low end and is still heard on small speakers.",
       desc_es="Un triángulo con el sub-oscilador una octava abajo y saturación suave: un sub limpio en el grave que se oye también en altavoces pequeños."),
    bp("Growl Reese", "bass", dual=True, lfo="slew", vm=("legato", 0, 0), p4=(FILT, RES, FINE2, LFOF, LRATE, FXAMT, ENVF, DEC), ns=(ATK, SUS, REL, SHAPE, MIX, FTYPE, FXTYPE, GAIN),
       wave=SAW, shape=0, wave2=SAW, shape2=0, fine2=26, mix=64, ftype=LP24K, filt=-14, res=36, envf=10, lfof=10, lrate=10,
       atk=0, dec=70, sus=110, rel=26, fxtype=FXH(36), fxamt=38,
       mx=mxd(("lfo", (FINE2, 2)), ("vel", (FILT, 3)), lfo2=lfo2("tri", 0.2)),
       desc="Two saws drifting against each other with a slow second LFO on the detune and a gliding random LFO on the filter, hard-clipped: the moving drum & bass Reese.",
       desc_es="Dos sierras que derivan entre sí, con un segundo LFO lento en el detune y un LFO aleatorio deslizado en el filtro, saturado: el Reese del drum & bass que se mueve."),
    bp("Pick Bass", "bass", vm=("retrig", 0, 0), sub=(50, 0, 0), p4=D.D_BASS[0], ns=D.D_BASS[1],
       wave=SQUARE, shape=30, ftype=LP24T, filt=-24, res=26, envf=36, atk=0, dec=34, sus=34, rel=12, fxtype=FXS(40), fxamt=20, enva=30,
       mx=mxd(VLVL(4), VBRT(3), DRIFT),
       desc="A narrow pulse with the sub, a fast filter pluck and the level and brightness on velocity: a played bass guitar feel for sequenced lines.",
       desc_es="Un pulso estrecho con el sub, un pellizco rápido de filtro y nivel y brillo por velocity: el tacto de un bajo tocado para líneas secuenciadas."),
    bp("Sync Funk Bass", "bass", dual=True, vm=("retrig", 0, 0), p4=D.D_SYNC[0], ns=D.D_SYNC[1],
       wave=SAW, shape=0, wave2=SAW, shape2=0, tune2=ratio(2), bitsync=zone(SYNC, 30), envw=0, mix=90, ftype=LP12T, filt=-6, res=20, envf=28,
       atk=0, dec=40, sus=50, rel=14, fxtype=FXS(50), fxamt=30,
       mx=mxd(("env", (BITSYNC, 4)), VBRT(3), env2=env2(0, 220)),
       desc="OSC 2 hard-synced to OSC 1, the sync swept down by a short second envelope on each note: the vocal, funky sync bass (velocity opens it).",
       desc_es="El OSC 2 sincronizado con el OSC 1 y la sincronía barrida por una segunda envolvente corta en cada nota: el bajo sync vocal y funky (la velocity lo abre)."),
    bp("FM Thump", "bass", dual=True, vm=("retrig", 0, 0), p4=(FM, FILT, DEC, ENVF, TUNE, FXAMT, RES, REL), ns=(TUNE2, ATK, SUS, ENVA, FINE2, MIX, SHAPE, GAIN),
       wave=SINE, wave2=SINE, tune2=ratio(1), fm=76, mix=0, dep=(0, 0, 0, 0, 0, 34), ftype=LP12K, filt=14, res=6, envf=14,
       atk=0, dec=46, sus=50, rel=16, fxtype=FXS(30), fxamt=18,
       mx=mxd(("vel", (FM, 3)), DRIFT),
       desc="A sine phase-modulated by a sine, the index falling with the envelope and rising with velocity: a tight, punchy digital bass that sits under a kick.",
       desc_es="Un seno modulado en fase por otro, con el índice que cae con la envolvente y sube con la velocity: un bajo digital apretado y con pegada que cabe bajo el bombo."),
    bp("Wob Machine", "bass", dual=True, lfo="sine", vm=("legato", 0, 0), p4=D.D_WOBBLE[0], ns=D.D_WOBBLE[1],
       wave=SAW, shape=40, wave2=SQUARE, tune2=ratio(0.5), mix=56, ftype=LP24K, filt=-34, res=74, lfof=46, lrate=-42,
       atk=0, dec=60, sus=127, rel=16, fxtype=FXH(44), fxamt=42,
       mx=mxd(("lfo", (FXAMT, 3)), ("step", (LRATE, 2)), lfo2=lfo2("square", "1/4"), steps=steps2(8)),
       desc="The tempo-synced LFO sweeps a resonant low-pass; LFO 2 pumps the drive in quarters and a random value every 8 steps changes the wobble's speed.",
       desc_es="El LFO sincronizado barre un paso bajo resonante; el LFO 2 bombea la saturación en negras y un valor al azar cada 8 pasos cambia la velocidad del wobble."),
    # ================================================================ page 1, row 2: leads
    bp("Glide Solo", "lead", dual=True, vm=("glide", 34, 0), lfo="tri", p4=D.D_LEAD[0], ns=D.D_LEAD[1],
       wave=SAW, shape=0, wave2=SAW, shape2=0, fine2=8, mix=64, ftype=LP24T, filt=6, res=28, envf=14, atk=2, dec=56, sus=104, rel=28,
       lrate=30, fxtype=FXS(40), fxamt=20,
       mx=mxd(("env", (LFOP, 2)), VBRT(3), DRIFT, env2=env2(600, 3000)),
       desc="Two saws a hair apart into a warm low-pass with glide; the vibrato fades in on held notes (second envelope with a slow attack) and velocity brightens: the classic monophonic solo.",
       desc_es="Dos sierras apenas separadas por un paso bajo cálido con glide; el vibrato entra solo en las notas largas (segunda envolvente con ataque lento) y la velocity da brillo: el solo monofónico clásico."),
    bp("Sync Scream", "lead", dual=True, vm=("legato", 0, 0), p4=D.D_SYNC[0], ns=D.D_SYNC[1],
       wave=SAW, shape=0, wave2=SAW, shape2=0, tune2=ratio(3), bitsync=zone(SYNC, 70), mix=100, ftype=LP12K, filt=34, res=12, envf=8,
       atk=0, dec=60, sus=110, rel=24, fxtype=FXH(30), fxamt=24,
       mx=mxd(("env", (BITSYNC, 5)), ("lfo", (LFOP, 1)), ("vel", (BITSYNC, 2)), env2=env2(0, 900), lfo2=lfo2("tri", 5.5)),
       desc="A hard-synced OSC 2 swept by the second envelope on every note, a light vibrato from LFO 2: the tearing lead that cuts through any mix.",
       desc_es="Un OSC 2 sincronizado que barre la segunda envolvente en cada nota, con un vibrato ligero del LFO 2: el solo rasgado que atraviesa cualquier mezcla."),
    bp("Hollow Square", "lead", vm=("legato", 0, 0), lfo="tri", sub=(30, 0, 0), p4=(SHAPE, FILT, LFOW, LRATE, RES, FXAMT, REL, LFOP), ns=(ATK, DEC, SUS, ENVW, ENVF, FTYPE, TUNE, GAIN),
       wave=SQUARE, shape=50, lfow=10, lrate=18, ftype=LP12T, filt=12, res=16, envf=8, atk=4, dec=60, sus=110, rel=26, fxtype=FXC(50), fxamt=30,
       mx=mxd(("vel", (SHAPE, 3)), DRIFT, ("lfo", (LFOP, 1)), lfo2=lfo2("tri", 5.0)),
       desc="A square with a slowly breathing width, chorus and a touch of sub: the hollow, woody lead; harder notes narrow the pulse.",
       desc_es="Una cuadrada con un ancho que respira despacio, chorus y algo de sub: el solo hueco y amaderado; las notas fuertes estrechan el pulso."),
    bp("Uplift Saw", "lead", vm=("poly", 0, 0), p4=D.D_LEAD[0], ns=D.D_LEAD[1],
       wave=SAW, shape=90, ftype=LP12K, filt=30, res=10, envf=10, atk=0, dec=60, sus=112, rel=46, fxtype=FXC(80), fxamt=46,
       mx=mxd(VBRT(3), ("pos", (FILT, 2))),
       desc="The seven-saw supersaw, chorus and a long tail: the trance lead; the filter opens over the pattern for builds.",
       desc_es="La supersaw de siete sierras con chorus y una cola larga: el solo de trance; el filtro se abre a lo largo del patrón para las subidas."),
    bp("Chip Arp Lead", "lead", vm=("retrig", 0, 0), lfo="square", p4=(SHAPE, FILT, LFOP, LRATE, TUNE, REL, FXAMT, DEC), ns=(ATK, SUS, ENVP, LFOW, FTYPE, RES, ENVF, GAIN),
       wave=SQUARE, shape=25, ftype=DJ, filt=0, atk=0, dec=40, sus=96, rel=8, fxtype=FXS(30), fxamt=10,
       mx=mxd(("step", (SHAPE, 4)), ("env", (ENVP, 1)), steps=steps2(1), env2=env2(0, 60)),
       desc="A 25 % pulse with no filter, a random width on every step and a tiny pitch blip on each note: the game console lead (good with the arpeggiator).",
       desc_es="Un pulso del 25 % sin filtro, un ancho al azar en cada paso y un pequeño golpe de tono en cada nota: el solo de consola (va bien con el arpegiador)."),
    bp("Hoover Rave", "lead", dual=True, vm=("uni always", 54, 110), p4=(TUNE, FILT, ENVP, FXAMT, FINE2, REL, RES, LRATE), ns=(ATK, DEC, SUS, SHAPE, MIX, ENVF, LFOP, GAIN),
       wave=SAW, shape=70, wave2=SAW, shape2=50, fine2=34, mix=64, envp=-12, ftype=LP12K, filt=42, res=8, atk=0, dec=40, sus=110, rel=34,
       fxtype=FXC(90), fxamt=64,
       mx=mxd(("env", (ENVP, 2)), env2=env2(0, 400)),
       desc="Detuned supersaws in unison that always slide, a dip of pitch on each note and a wide chorus: the rave hoover.",
       desc_es="Supersaws desafinadas en unísono que siempre deslizan, una caída de tono en cada nota y un chorus ancho: el hoover del rave."),
    bp("Flute Whistle", "lead", vm=("glide", 30, 0), lfo="sine", noise=(18, 0, 10), p4=D.D_LEAD[0], ns=D.D_LEAD[1],
       wave=SINE, shape=50, ftype=LP12T, filt=24, atk=16, dec=60, sus=118, rel=32, lrate=34, fxtype=FXC(40), fxamt=24,
       mx=mxd(("env", (LFOP, 2)), DRIFT, env2=env2(600, 4000)),
       desc="A sine with a breath of noise at the start, delayed vibrato and glide: a soft flute / whistle lead.",
       desc_es="Un seno con un soplo de ruido al empezar, vibrato retardado y glide: un solo suave de flauta / silbido."),
    bp("Fold Solo", "lead", vm=("legato", 0, 0), p4=(SHAPE, ENVW, FILT, LFOW, LRATE, FXAMT, REL, TUNE), ns=(ATK, DEC, SUS, RES, LFOP, ENVF, FXTYPE, GAIN),
       wave=SINE, shape=70, envw=-18, lfow=6, lrate=12, ftype=LP12K, filt=36, atk=0, dec=52, sus=96, rel=26, fxtype=FXF(40), fxamt=16,
       mx=mxd(("vel", (SHAPE, 4)), ("lfo", (SHAPE, 1)), lfo2=lfo2("slew", 1.0)),
       desc="A wavefolded sine: the fold closes with the envelope, opens with velocity and wanders with a gliding random LFO: the west-coast lead.",
       desc_es="Un seno plegado: el pliegue se cierra con la envolvente, se abre con la velocity y se pasea con un LFO aleatorio deslizado: el solo de la costa oeste."),
    # ================================================================ page 2, row 1: pads
    bp("Warm Analog Pad", "pad", dual=True, vm=("poly", 0, 0), lfo="tri", p4=D.D_PAD[0], ns=D.D_PAD[1],
       wave=SAW, shape=10, wave2=SAW, shape2=10, fine2=12, mix=64, ftype=LP24K, filt=-8, res=12, envf=10, lfof=6, lrate=10,
       atk=62, dec=80, sus=112, rel=78, fxtype=FXC(70), fxamt=56,
       mx=mxd(DRIFT, ("lfo", (FILT, 1)), lfo2=lfo2("tri", 0.12)),
       desc="Two detuned saws, a dark low-pass breathing with two slow LFOs, a slow swell and a long release: the warm polysynth pad.",
       desc_es="Dos sierras desafinadas, paso bajo oscuro que respira con dos LFO lentos, entrada lenta y release largo: el pad cálido de polifónico."),
    bp("Velvet Strings", "pad", vm=("poly", 0, 0), lfo="tri", p4=D.D_STRING[0], ns=D.D_STRING[1],
       wave=SAW, shape=40, ftype=LP12K, filt=22, res=0, atk=46, dec=70, sus=114, rel=64, fxtype=FXC(100), fxamt=92, lrate=20, lfop=1,
       mx=mxd(DRIFT, ("env", (FILT, 2)), env2=env2(600, 2500)),
       desc="A half-wide supersaw with a slow attack through a deep chorus, its filter blooming slowly on each chord: the string machine ensemble.",
       desc_es="Una supersaw a media anchura con ataque lento por un chorus profundo y el filtro que florece despacio en cada acorde: el conjunto de cuerdas."),
    bp("Pulse Dream", "pad", vm=("poly", 0, 0), lfo="tri", p4=D.D_PWM[0], ns=D.D_PWM[1],
       wave=SQUARE, shape=50, lfow=26, lrate=12, ftype=LP12K, filt=16, res=6, atk=52, dec=70, sus=112, rel=72, fxtype=FXC(70), fxamt=64,
       mx=mxd(("lfo", (LFOW, 1)), DRIFT, lfo2=lfo2("tri", 0.08)),
       desc="A square whose width two LFOs move at different speeds, with chorus: the lush pulse-width pad that never repeats itself.",
       desc_es="Una cuadrada cuyo ancho mueven dos LFO a distinta velocidad, con chorus: el pad de pulso modulado que nunca se repite."),
    bp("Glass Choir", "pad", dual=True, vm=("poly", 0, 0), lfo="sine", p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=TRI, wave2=SINE, tune2=ratio(2), fine2=6, mix=46, ring=30, ftype=BPK, filt=20, res=40, atk=56, dec=90, sus=100, rel=90,
       lrate=14, lfof=8, fxtype=FXC(80), fxamt=70,
       mx=mxd(("lfo", (RING, 2)), ("note", (FILT, 2)), lfo2=lfo2("tri", 0.1)),
       desc="A triangle and a sine an octave up through a resonant band-pass, with a slowly swaying ring modulation: an airy, vocal, glassy pad.",
       desc_es="Un triángulo y un seno a la octava por un paso banda resonante, con un ring que se mece despacio: un pad aireado, vocal y cristalino."),
    bp("Sweep Horizon", "pad", dual=True, vm=("poly", 0, 0), p4=(FILT, ENVF, ATK, DEC, RES, REL, FXAMT, LFOF), ns=(SUS, LRATE, LFOW, SHAPE, FINE2, MIX, LFOV, GAIN),
       wave=SAW, shape=30, wave2=SQUARE, fine2=10, mix=58, ftype=LP24K, filt=-46, res=62, envf=56, atk=90, dec=104, sus=64, rel=92,
       fxtype=FXC(70), fxamt=50,
       mx=mxd(("pos", (FILT, 3)), DRIFT),
       desc="A slow envelope sweeps a resonant low-pass open and shut on each chord, and the whole pattern lifts it further: the filter-sweep pad.",
       desc_es="Una envolvente lenta abre y cierra un paso bajo resonante en cada acorde y el patrón entero lo sube más: el pad de barrido de filtro."),
    bp("Dark Drone", "pad", dual=True, lfo="slew", vm=("poly", 0, 0), p4=(FILT, RES, LFOF, LRATE, FXAMT, FINE2, RING, REL), ns=(ATK, DEC, SUS, MIX, TUNE2, FXTYPE, LFOV, GAIN),
       wave=SAW, shape=0, wave2=SAW, tune2=ratio(0.5), fine2=18, mix=60, ring=16, ftype=LP24K, filt=-28, res=50, lfof=14, lrate=4,
       atk=80, dec=100, sus=127, rel=100, fxtype=FXM(60), fxamt=40,
       mx=mxd(("lfo", (RES, 2)), ("rnd", (FINE2, 2)), lfo2=lfo2("slew", 0.06)),
       desc="Saws an octave apart, a little ring modulation and a comb effect, the filter and resonance drifting with random slewed LFOs: a dark, evolving drone.",
       desc_es="Sierras a una octava, algo de ring y un efecto comb, con filtro y resonancia que derivan con LFO aleatorios deslizados: un drone oscuro que evoluciona."),
    bp("Wide Supersaw", "pad", vm=("poly", 0, 0), p4=D.D_PAD[0], ns=D.D_PAD[1],
       wave=SAW, shape=100, ftype=LP12K, filt=18, res=10, lfof=4, lrate=12, atk=36, dec=80, sus=120, rel=84, fxtype=FXC(110), fxamt=60,
       mx=mxd(("vel", (FILT, 2)), ("pos", (FILT, 2))),
       desc="The widest supersaw with a slow attack, long release and chorus: the euphoric pad; the filter opens over the pattern.",
       desc_es="La supersaw más ancha con ataque lento, release largo y chorus: el pad eufórico; el filtro se abre a lo largo del patrón."),
    bp("Shimmer Bed", "pad", dual=True, vm=("poly", 0, 0), lfo="sine", p4=D.D_PAD[0], ns=D.D_PAD[1],
       wave=SINE, wave2=TRI, tune2=ratio(4), fine2=8, mix=36, fm=70, ftype=HP12K, filt=-30, res=10, atk=70, dec=90, sus=100, rel=100,
       lrate=8, fxtype=FXC(100), fxamt=80,
       mx=mxd(("lfo", (FM, 2)), ("rnd", (FINE, 1)), lfo2=lfo2("tri", 0.15)),
       desc="A sine with a gentle FM from a triangle two octaves up, high-passed and chorused, the FM breathing slowly: a shimmering bed for ambient tracks.",
       desc_es="Un seno con una FM suave de un triángulo dos octavas arriba, con paso alto y chorus, la FM respirando despacio: un fondo brillante para temas ambient."),
    # ================================================================ page 2, row 2: keys and organs
    bp("Soft E-Piano", "keys", dual=True, vm=("poly", 0, 0), lfo="sine", p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SINE, wave2=SINE, tune2=ratio(1), fm=74, mix=0, dep=(0, 0, 0, 0, 0, 40), ftype=LP12K, filt=24, atk=0, dec=84, sus=20, rel=46,
       lrate=34, lfov=2, fxtype=FXC(60), fxamt=40, enva=30,
       mx=mxd(VLVL(4), ("vel", (FM, 3)), DRIFT),
       desc="Two sines in FM, the bell of the attack fading with the envelope, harder notes brighter and louder, a soft tremolo and chorus: the electric piano.",
       desc_es="Dos senos en FM, con la campana del ataque que se apaga con la envolvente, las notas fuertes más brillantes y altas, trémolo suave y chorus: el piano eléctrico."),
    bp("Tine Keys", "keys", dual=True, vm=("poly", 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SINE, wave2=SINE, tune2=ratio(14), fm=72, mix=0, dep=(0, 0, 0, 0, 0, 56), ftype=LP12K, filt=36, atk=0, dec=76, sus=14, rel=40,
       fxtype=FXC(40), fxamt=30, enva=30,
       mx=mxd(VLVL(4), ("vel", (FM, 4))),
       desc="A sine struck by a high ratio-14 modulator that decays fast: the metallic tine of an electric piano, harder with velocity.",
       desc_es="Un seno golpeado por un modulador agudo de ratio 14 que cae rápido: la lengüeta metálica de un piano eléctrico, más dura con la velocity."),
    bp("Drawbar Club", "keys", dual=True, vm=("poly", 0, 0), lfo="sine", p4=D.D_ORGAN[0], ns=D.D_ORGAN[1],
       wave=SINE, wave2=SINE, tune2=ratio(2), mix=58, ftype=DJ, filt=0, atk=2, dec=60, sus=127, rel=10, lrate=44, lfop=1, fxtype=FXS(50), fxamt=32,
       mx=mxd(("lfo", (LFOV, 1)), lfo2=lfo2("tri", 6.0)),
       desc="Fundamental and octave sines, a fast vibrato and a little tremolo into overdrive: the club organ (Mix = the drawbars, OSC 2 ratio = the footage).",
       desc_es="Senos de fundamental y octava, vibrato rápido y algo de trémolo con saturación: el órgano de club (Mezcla = los registros, Ratio OSC 2 = el pie)."),
    bp("Perc Organ", "keys", dual=True, vm=("poly", 0, 0), p4=D.D_ORGAN[0], ns=D.D_ORGAN[1],
       wave=SINE, wave2=SINE, tune2=ratio(3), mix=40, dep=(0, -30, 0, 0, 0, 0), ftype=DJ, filt=0, atk=0, dec=60, sus=127, rel=8,
       fxtype=FXS(40), fxamt=24,
       mx=mxd(("vel", (MIX, 2))),
       desc="A sine and its twelfth, the twelfth decaying after each note: the percussive organ click; velocity brings more of it.",
       desc_es="Un seno y su duodécima, que cae tras cada nota: el clic de percusión del órgano; la velocity trae más."),
    bp("Funky Clav", "keys", vm=("poly", 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SQUARE, shape=14, ftype=HP12K, filt=-22, res=24, envf=10, atk=0, dec=34, sus=10, rel=8, fxtype=FXS(40), fxamt=34, enva=28,
       mx=mxd(VLVL(4), ("vel", (FILT, 3))),
       desc="A very narrow pulse through a resonant high-pass with a short decay, level and bite on velocity: the funky clavinet.",
       desc_es="Un pulso muy estrecho por un paso alto resonante con decay corto, nivel y mordida por velocity: el clavinet funky."),
    bp("Toy Piano", "keys", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=TRI, wave2=SINE, tune2=ratio(4), ring=50, mix=30, ftype=LP12K, filt=40, atk=0, dec=56, sus=0, rel=40, fxtype=FXC(40), fxamt=26, enva=34,
       mx=mxd(VLVL(3), DRIFT),
       desc="A triangle with a ring-modulated sine two octaves up and a short decay: the small, slightly out-of-tune toy piano.",
       desc_es="Un triángulo con un seno en anillo dos octavas arriba y decay corto: el pequeño piano de juguete algo desafinado."),
    bp("Mellow Keys", "keys", vm=("poly", 0, 0), lfo="sine", p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=TRI, shape=60, ftype=LP12T, filt=-4, res=8, envf=26, atk=0, dec=70, sus=30, rel=44, lrate=30, lfov=2, fxtype=FXC(60), fxamt=46, enva=32,
       mx=mxd(VLVL(4), ("vel", (ENVF, 3)), DRIFT),
       desc="A rounded triangle with a soft filter pluck, tremolo and chorus, its brightness and level on velocity: mellow, Rhodes-like keys.",
       desc_es="Un triángulo redondeado con un pellizco suave de filtro, trémolo y chorus, brillo y nivel por velocity: teclas suaves al estilo Rhodes."),
    bp("Harpsichord", "keys", dual=True, vm=("poly", 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SQUARE, shape=20, wave2=SAW, tune2=ratio(2), fine2=4, mix=50, ftype=HP12K, filt=-34, res=10, atk=0, dec=60, sus=0, rel=30,
       fxtype=FXS(30), fxamt=20, enva=40,
       mx=mxd(VLVL(2)),
       desc="A narrow pulse and a saw an octave up through a high-pass with a plucked decay: the bright, jangling harpsichord.",
       desc_es="Un pulso estrecho y una sierra a la octava por un paso alto con decay pellizcado: el clave brillante."),
    # ================================================================ page 3, row 1: plucks and sequences
    bp("House Pluck", "pluck", vm=("poly", 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SAW, shape=30, ftype=LP12K, filt=-24, res=30, envf=46, atk=0, dec=28, sus=0, rel=28, fxtype=FXC(60), fxamt=34,
       mx=mxd(VBRT(3), ("step", (DEC, 2)), steps=steps2(1)),
       desc="A slightly wide supersaw whose filter snaps shut, a random decay on every step: the house / pop pluck that grooves by itself.",
       desc_es="Una supersaw algo abierta cuyo filtro se cierra de golpe, con un decay al azar en cada paso: el pluck de house / pop que se mueve solo."),
    bp("Arp Blip", "pluck", vm=("retrig", 0, 0), sub=(36, 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SQUARE, shape=40, ftype=LP24K, filt=-18, res=44, envf=38, atk=0, dec=24, sus=0, rel=12,
       mx=mxd(("pos", (FILT, 3)), VBRT(2)),
       desc="A short square with a resonant filter blip and the sub: made for the arpeggiator; the filter opens as the pattern runs.",
       desc_es="Una cuadrada corta con un golpe de filtro resonante y el sub: hecha para el arpegiador; el filtro se abre mientras avanza el patrón."),
    bp("Berlin Seq", "pluck", dual=True, vm=("retrig", 0, 0), p4=D.D_ACID[0], ns=D.D_ACID[1],
       wave=SAW, shape=0, wave2=SQUARE, tune2=ratio(0.5), fine2=6, mix=52, ftype=LP24K, filt=-30, res=50, envf=34, atk=0, dec=32, sus=16, rel=20,
       fxtype=FXS(40), fxamt=28,
       mx=mxd(("lfo", (FILT, 2)), ("step", (ENVF, 1)), lfo2=lfo2("tri", "4bar"), steps=steps2(1)),
       desc="A saw and a square an octave down, resonant and plucky; a slow 4-bar LFO sweeps the cutoff: the Berlin-school sequence.",
       desc_es="Una sierra y una cuadrada a la octava inferior, resonante y pellizcado; un LFO lento de 4 compases barre el corte: la secuencia de la escuela de Berlín."),
    bp("Glass Pluck", "pluck", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SINE, wave2=SINE, tune2=ratio(5), fm=80, mix=0, dep=(0, 0, 0, 0, 0, 50), ftype=LP12K, filt=40, atk=0, dec=40, sus=0, rel=46,
       fxtype=FXC(60), fxamt=40,
       mx=mxd(("vel", (FM, 3)), ("rnd", (FM, 1))),
       desc="A sine struck by a ratio-5 FM that decays at once: a glassy, marimba-like pluck that changes a little on every note.",
       desc_es="Un seno golpeado por una FM de ratio 5 que cae al instante: un pluck cristalino, como de marimba, que cambia un poco en cada nota."),
    bp("Kalimba", "pluck", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SINE, wave2=SINE, tune2=ratio(6), fm=72, mix=0, dep=(0, 0, 0, 0, 0, 60), ftype=LP12K, filt=30, atk=0, dec=52, sus=0, rel=52,
       fxtype=FXC(30), fxamt=20, enva=36,
       mx=mxd(VLVL(3), DRIFT),
       desc="A sine with a fast-decaying high FM click and a medium tail: the thumb piano.",
       desc_es="Un seno con un clic de FM agudo que cae rápido y una cola media: la kalimba."),
    bp("Dub Chord", "pluck", vm=("poly", 0, 0), p4=(FILT, DEC, RES, ENVF, FXAMT, SHAPE, REL, TUNE), ns=D.D_BRASS[1],
       wave=SAW, shape=60, ftype=BPK, filt=-6, res=40, envf=20, atk=0, dec=30, sus=0, rel=30, fxtype=FXM(70), fxamt=36,
       mx=mxd(("drum", (FILT, 2)), ("lfo", (FILT, 1)), drum2=drum2(1, 300), lfo2=lfo2("tri", "2bar")),
       desc="A supersaw stab through a resonant band-pass and a comb: the dub-techno chord (play it as a chord); Drum 1's hits open it.",
       desc_es="Un golpe de supersaw por un paso banda resonante y un comb: el acorde del dub techno (tócalo como acorde); los golpes del Drum 1 lo abren."),
    bp("Ping Pong", "pluck", vm=("retrig", 0, 0), sub=(20, 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=TRI, shape=50, ftype=LP12T, filt=10, res=20, envf=20, atk=0, dec=20, sus=0, rel=16, fxtype=FXS(30), fxamt=14,
       mx=mxd(("step", (FILT, 3)), steps=steps2(1)),
       desc="A short triangle blip whose brightness changes at random on every step: a bouncy sequence sound.",
       desc_es="Un golpe corto de triángulo cuyo brillo cambia al azar en cada paso: un sonido de secuencia saltarín."),
    bp("Pluck Harp", "pluck", dual=True, vm=("poly", 0, 0), p4=D.D_KEYS[0], ns=D.D_KEYS[1],
       wave=SAW, shape=10, wave2=TRI, tune2=ratio(2), mix=40, ftype=LP12T, filt=-12, res=14, envf=40, atk=0, dec=50, sus=0, rel=56,
       fxtype=FXC(50), fxamt=40, enva=34,
       mx=mxd(VLVL(3), ("vel", (ENVF, 3))),
       desc="A saw and a triangle an octave up with a long, soft plucked decay: a synth harp for arpeggiated chords.",
       desc_es="Una sierra y un triángulo a la octava con un decay pellizcado largo y suave: un arpa sintética para acordes arpegiados."),
    # ================================================================ page 3, row 2: brass, strings, bells
    bp("Synth Brass", "brass", dual=True, vm=("poly", 0, 0), lfo="tri", p4=D.D_BRASS[0], ns=D.D_BRASS[1],
       wave=SAW, shape=0, wave2=SAW, shape2=0, fine2=8, mix=64, ftype=LP24K, filt=-30, res=12, envf=42, atk=14, dec=56, sus=92, rel=30, lrate=30,
       fxtype=FXC(60), fxamt=30,
       mx=mxd(("vel", (ENVF, 3)), DRIFT, ("env", (LFOP, 1)), env2=env2(600, 4000)),
       desc="Two saws, the low-pass swelling with the attack, velocity on the swell and a late vibrato: the eighties synth brass.",
       desc_es="Dos sierras con el paso bajo que se abre con el ataque, la velocity en la apertura y un vibrato tardío: los metales sintéticos de los ochenta."),
    bp("Brass Stab", "brass", vm=("poly", 0, 0), p4=(FILT, DEC, RES, ENVF, FXAMT, SHAPE, REL, TUNE), ns=D.D_BRASS[1],
       wave=SAW, shape=70, ftype=LP12K, filt=20, res=20, envf=32, atk=4, dec=36, sus=0, rel=24, fxtype=FXC(50), fxamt=40,
       mx=mxd(VBRT(3), ("env", (ENVP, 1)), env2=env2(0, 60)),
       desc="A short, bright supersaw chord with a little pitch scoop: the brass / rave stab.",
       desc_es="Un acorde corto y brillante de supersaw con una pequeña caída de tono: el stab de metales / rave."),
    bp("Solo Cello", "brass", vm=("legato", 0, 0), lfo="sine", p4=D.D_STRING[0], ns=D.D_STRING[1],
       wave=SAW, shape=0, ftype=LP12T, filt=-8, res=10, envf=10, atk=30, dec=60, sus=110, rel=40, lrate=32, fxtype=FXC(30), fxamt=24,
       mx=mxd(("env", (LFOP, 2)), ("vel", (FILT, 2)), DRIFT, env2=env2(600, 4000)),
       desc="A single saw with a bowed attack, a vibrato that grows on held notes and legato: a solo cello / viola line.",
       desc_es="Una sola sierra con un ataque de arco, un vibrato que crece en las notas largas y legato: una línea de violonchelo / viola."),
    bp("Ensemble", "brass", dual=True, vm=("poly", 0, 0), lfo="tri", p4=D.D_STRING[0], ns=D.D_STRING[1],
       wave=SAW, shape=30, wave2=SAW, shape2=30, fine2=14, mix=64, ftype=LP12K, filt=14, atk=50, dec=70, sus=112, rel=70, fxtype=FXC(110), fxamt=100,
       mx=mxd(DRIFT, ("lfo", (FINE2, 1)), lfo2=lfo2("tri", 0.3)),
       desc="Two wide supersaws with a moving detune and the deepest chorus: the full string ensemble.",
       desc_es="Dos supersaws anchas con un detune que se mueve y el chorus más profundo: el conjunto de cuerdas completo."),
    bp("Tubular Bell", "bell", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SINE, wave2=SINE, tune2=ratio(3), ring=100, mix=36, ftype=LP12K, filt=46, atk=0, dec=100, sus=0, rel=96, fxtype=FXC(40), fxamt=30, enva=36,
       mx=mxd(VLVL(3), ("vel", (RING, 2))),
       desc="Two sines a ratio of 3 apart through the ring modulator with a long decay: a tubular / church bell.",
       desc_es="Dos senos a ratio 3 por el modulador en anillo con un decay largo: una campana tubular / de iglesia."),
    bp("Crystal Bell", "bell", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SINE, wave2=SINE, tune2=ratio(7), fm=84, mix=0, dep=(0, 0, 0, 0, 0, 30), ftype=LP12K, filt=50, atk=0, dec=96, sus=0, rel=90,
       fxtype=FXC(80), fxamt=50, enva=36,
       mx=mxd(VLVL(3), ("vel", (FM, 2))),
       desc="A sine modulated by a ratio-7 sine, the inharmonic shimmer fading slowly: a crystal / glockenspiel bell.",
       desc_es="Un seno modulado por otro de ratio 7, con el brillo inarmónico que se apaga despacio: una campana de cristal / glockenspiel."),
    bp("Gamelan", "bell", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=TRI, wave2=SINE, tune2=ratio(5), ring=80, fm=70, mix=40, ftype=LP12K, filt=36, atk=0, dec=84, sus=0, rel=80, fxtype=FXM(50), fxamt=30,
       mx=mxd(("rnd", (FINE, 1)), ("vel", (RING, 2))),
       desc="A triangle with a ratio-5 sine in ring and FM and a comb resonance: the gong-like metallophone of a gamelan.",
       desc_es="Un triángulo con un seno de ratio 5 en anillo y FM y una resonancia comb: el metalófono con aire de gong del gamelán."),
    bp("Music Box", "bell", vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SINE, shape=50, ftype=HP12K, filt=-20, atk=0, dec=60, sus=0, rel=50, fxtype=FXC(60), fxamt=40, tune=12, enva=40,
       mx=mxd(VLVL(2), DRIFT),
       desc="A pure sine an octave up, high-passed, with a short tine-like decay and chorus: the music box (play it high).",
       desc_es="Un seno puro una octava arriba, con paso alto, decay corto como una lengüeta y chorus: la caja de música (tócala aguda)."),
    # ================================================================ page 4, row 1: drums (VA-drum)
    bp("Deep Kick", "drum", engine="va-drum", vm=("poly", 0, 0), p4=D.D_DRUM[0], ns=D.D_DRUM[1],
       wave=SINE, tune=-26, envp=22, sus=30, dec=84, rel=18, lrate=-64, ftype=LP12K, filt=26, fxtype=FXS(50), fxamt=34,
       mx=mxd(("vel", (ENVP, 1))),
       desc="A sine with a falling pitch envelope, a long decay and saturation: the deep drum-machine kick (velocity = more punch).",
       desc_es="Un seno con envolvente de tono descendente, decay largo y saturación: el bombo profundo de caja de ritmos (velocity = más pegada)."),
    bp("Punch Kick", "drum", engine="va-drum", vm=("poly", 0, 0), p4=D.D_DRUM[0], ns=D.D_DRUM[1],
       wave=TRI, tune=-18, envp=28, sus=16, dec=50, rel=10, lrate=-50, ftype=LP12K, filt=36, fxtype=FXH(40), fxamt=40,
       mx=mxd(("vel", (FILT, 3))),
       desc="A triangle with a fast, steep pitch drop, a short body and a hard clip: a tight, punchy kick for techno.",
       desc_es="Un triángulo con una caída de tono rápida e intensa, cuerpo corto y saturación dura: un bombo apretado y con pegada para techno."),
    bp("Snare Crack", "drum", engine="va-drum", vm=("poly", 0, 0), p4=(LRATE, DEC, TUNE, ENVP, FILT, REL, ENVF, FXAMT), ns=D.D_DRUM[1],
       wave=TRI, tune=14, envp=11, sus=20, dec=40, rel=34, lrate=44, ftype=HP12K, filt=-36, envf=12, fxtype=FXH(40), fxamt=26,
       mx=mxd(("vel", (LRATE, 2)), ("rnd", (FINE, 2))),
       desc="A short triangle body and noise through a high-pass, more noise with velocity: an analogue snare (LFO speed = the noise level).",
       desc_es="Un cuerpo corto de triángulo y ruido por un paso alto, más ruido con la velocity: una caja analógica (Velocidad LFO = el nivel del ruido)."),
    bp("Clap Room", "drum", engine="va-drum", vm=("poly", 0, 0), p4=(LRATE, DEC, FILT, RES, REL, FXAMT, TUNE, ENVF), ns=D.D_DRUM[1],
       wave=TRI, tune=30, envp=0, sus=10, dec=34, rel=50, lrate=63, ftype=BPK, filt=10, res=34, fxtype=FXM(70), fxamt=40,
       mx=mxd(("rnd", (FILT, 1))),
       desc="Noise through a resonant band-pass with a comb for the room: a hand clap (Release = the room's size).",
       desc_es="Ruido por un paso banda resonante con un comb para la sala: una palmada (Release = el tamaño de la sala)."),
    bp("Closed Hat", "drum", engine="va-drum", vm=("poly", 0, 0), p4=(DEC, FILT, LRATE, RES, REL, TUNE, FXAMT, ENVF), ns=D.D_DRUM[1],
       wave=SQUARE, tune=38, sus=10, dec=16, rel=18, lrate=63, ftype=HP24K, filt=34, res=20, fxtype=FXH(30), fxamt=10,
       mx=mxd(("vel", (DEC, 2)), ("step", (FILT, 1)), steps=steps2(1)),
       desc="Noise and the metallic bank (six squares at inharmonic ratios) through a 24 dB high-pass with a very short decay: a closed hi-hat, a little different on each step.",
       desc_es="Ruido y el banco metálico (seis cuadradas a razones no armónicas) por un paso alto de 24 dB con un decay muy corto: un charles cerrado, algo distinto en cada paso."),
    bp("Open Hat", "drum", engine="va-drum", vm=("poly", 0, 0), p4=(DEC, FILT, LRATE, RES, REL, TUNE, FXAMT, ENVF), ns=D.D_DRUM[1],
       wave=SQUARE, tune=36, sus=10, dec=50, rel=44, lrate=63, ftype=HP24K, filt=30, res=24, fxtype=FXH(30), fxamt=12,
       mx=mxd(("vel", (DEC, 2))),
       desc="The hat with a longer decay and release: an open hi-hat (velocity opens it more).",
       desc_es="El charles con decay y release más largos: un charles abierto (la velocity lo abre más)."),
    bp("Electro Tom", "drum", engine="va-drum", vm=("poly", 0, 0), p4=D.D_DRUM[0], ns=D.D_DRUM[1],
       wave=SINE, tune=0, envp=15, sus=40, dec=54, lrate=-46, ftype=LP12K, filt=40, fxtype=FXS(30), fxamt=20,
       mx=mxd(("vel", (ENVP, 1))),
       desc="A tuned sine drum with a pitch drop: the electronic tom (play it on several notes for fills).",
       desc_es="Un tambor de seno afinado con caída de tono: el tom electrónico (tócalo en varias notas para los redobles)."),
    bp("Rim Cowbell", "drum", engine="va-drum", vm=("poly", 0, 0), p4=D.D_DRUM[0], ns=D.D_DRUM[1],
       wave=SQUARE, tune=24, envp=3, sus=10, dec=30, rel=20, lrate=-64, ftype=BPK, filt=20, res=50, fxtype=FXS(30), fxamt=20,
       mx=mxd(("vel", (FILT, 2))),
       desc="The metallic bank through a resonant band-pass with a short decay: a cowbell / rimshot.",
       desc_es="El banco metálico por un paso banda resonante con decay corto: un cencerro / rimshot."),
    # ================================================================ page 4, row 2: effects and textures
    bp("Laser Zap", "fx", engine="va-drum", vm=("poly", 0, 0), p4=D.D_FX[0], ns=D.D_FX[1],
       wave=SAW, tune=26, envp=32, sus=36, dec=46, lrate=-64, ftype=LP12K, filt=50, res=44, fxtype=FXC(50), fxamt=30,
       mx=mxd(("rnd", (ENVP, 1))),
       desc="A saw that falls several octaves in an instant, a different depth on each hit: the laser zap.",
       desc_es="Una sierra que cae varias octavas en un instante, con una profundidad distinta en cada golpe: el disparo láser."),
    bp("Riser", "fx", vm=("poly", 0, 0), lfo="tri", noise=(80, 0, 0), p4=(FILT, LFOF, LRATE, RES, ATK, REL, FXAMT, ENVF), ns=(DEC, SUS, FTYPE, FXTYPE, LFOV, SHAPE, WAVE, GAIN),
       wave=SAW, shape=80, ftype=BPK, filt=-30, res=60, atk=100, dec=100, sus=127, rel=80, fxtype=FXC(60), fxamt=50,
       mx=mxd(("pos", (FILT, 8)), ("env", (TUNE, 2)), env2=env2(600, 4000)),
       desc="Noise and a supersaw through a resonant band-pass that rises with the pattern position: hold a note over a build-up.",
       desc_es="Ruido y una supersaw por un paso banda resonante que sube con la posición del patrón: mantén una nota durante una subida."),
    bp("Wind Sweep", "fx", vm=("poly", 0, 0), lfo="tri", noise=(110, 0, 0), p4=(FILT, LFOF, LRATE, RES, ATK, REL, FXAMT, ENVF), ns=(DEC, SUS, FTYPE, FXTYPE, LFOV, SHAPE, WAVE, GAIN),
       wave=SINE, ftype=BPK, filt=-10, res=80, lfof=40, lrate=6, atk=80, dec=90, sus=127, rel=90, enva=63, fxtype=FXC(60), fxamt=40,
       mx=mxd(("lfo", (RES, 2)), lfo2=lfo2("slew", 0.2)),
       desc="Noise through a resonant band-pass swept by a slow LFO, the resonance gusting at random: wind.",
       desc_es="Ruido por un paso banda resonante barrido por un LFO lento, con la resonancia en ráfagas al azar: viento."),
    bp("Sci-Fi Burble", "fx", dual=True, lfo="sh", vm=("poly", 0, 0), p4=(LRATE, LFOP, FM, FILT, RES, FXAMT, RING, TUNE), ns=(ATK, DEC, SUS, REL, TUNE2, MIX, LFOF, GAIN),
       wave=SINE, wave2=SQUARE, tune2=ratio(7), fm=90, ring=40, mix=30, lrate=40, lfop=20, ftype=LP12K, filt=30, res=40, lfof=20,
       atk=0, dec=60, sus=110, rel=40, fxtype=FXM(60), fxamt=40,
       mx=mxd(("lfo", (FM, 3)), lfo2=lfo2("sh", "1/16")),
       desc="FM and ring between a sine and a square, the pitch and the FM jumping at random in 16ths: the computer-bank burble of old sci-fi.",
       desc_es="FM y ring entre un seno y una cuadrada, con el tono y la FM saltando al azar en semicorcheas: el borboteo de ordenador de la ciencia ficción antigua."),
    bp("Metal Hit", "fx", dual=True, vm=("poly", 0, 0), p4=D.D_BELL[0], ns=D.D_BELL[1],
       wave=SQUARE, wave2=SQUARE, tune2=ratio(11), fine2=20, ring=110, mix=40, ftype=HP12K, filt=-10, res=30, atk=0, dec=60, sus=0, rel=70,
       fxtype=FXM(80), fxamt=50,
       mx=mxd(("rnd", (FINE2, 2)), ("vel", (FILT, 3))),
       desc="Two squares far apart through the ring modulator and a comb: a clanging metal hit / industrial percussion.",
       desc_es="Dos cuadradas muy separadas por el modulador en anillo y un comb: un golpe metálico / percusión industrial."),
    bp("Bit Crunch", "fx", dual=True, vm=("retrig", 0, 0), p4=(BITSYNC, FILT, ENVF, FXAMT, TUNE, RES, DEC, REL), ns=(ENVW, SHAPE, TUNE2, FINE2, MIX, ATK, SUS, GAIN),
       wave=SQUARE, shape=40, wave2=SAW, tune2=ratio(3), bitsync=zone(4, 60), mix=80, ftype=LP12K, filt=24, res=20, envf=16,
       atk=0, dec=40, sus=70, rel=20, fxtype=FXH(70), fxamt=60,
       mx=mxd(("step", (BITSYNC, 3)), steps=steps2(2)),
       desc="The two oscillators combined bitwise and hard-clipped, the bitwise mode changing every two steps: a crunchy, digital lead / FX.",
       desc_es="Los dos osciladores combinados bit a bit y saturados, con el modo bit a bit que cambia cada dos pasos: un sonido digital y crujiente."),
    bp("Drum Ducked Pad", "fx", dual=True, vm=("poly", 0, 0), p4=D.D_PAD[0], ns=D.D_PAD[1],
       wave=SAW, shape=60, wave2=SAW, fine2=10, mix=64, ftype=LP12K, filt=-30, res=20, atk=20, dec=80, sus=120, rel=60, fxtype=FXC(80), fxamt=60,
       mx=mxd(("drum", (FILT, 6)), drum2=drum2(1, 400)),
       desc="A dark supersaw pad whose filter opens on every hit of Drum 1 and closes again: the pumping, kick-driven pad.",
       desc_es="Un pad oscuro de supersaw cuyo filtro se abre en cada golpe del Drum 1 y se vuelve a cerrar: el pad que bombea con el bombo."),
    bp("Tape Wobble", "fx", vm=("poly", 0, 0), lfo="sine", p4=D.D_PAD[0], ns=D.D_PAD[1],
       wave=TRI, shape=50, ftype=LP12K, filt=4, res=4, atk=20, dec=80, sus=110, rel=60, lrate=6, lfop=4, fxtype=FXS(60), fxamt=40,
       mx=mxd(("lfo", (FINE, 2)), ("rnd", (FINE, 1)), lfo2=lfo2("slew", 0.5)),
       desc="A soft triangle with slow and random pitch wow and flutter and tape-like saturation: the worn, lo-fi keys of a cassette.",
       desc_es="Un triángulo suave con el lloro y el trémolo de tono de una cinta, lentos y al azar, y saturación de cinta: las teclas gastadas lo-fi de un casete."),
]


def build(p):
    b = bytearray(M.build(p))
    b[MX_AT:MX_AT + MX_LEN] = mx_block(p["mx"])
    return bytes(b)


def readme(rows, es):
    T = (lambda e, s: s) if es else (lambda e, s: e)
    N = M.NAMES_ES if es else M.NAMES
    SN = dict(vel=T("velocity", "velocity"), note=T("note", "nota"), rnd=T("random", "azar"), lfo="LFO 2", env=T("envelope 2", "envolvente 2"),
              drum=T("drum hit", "golpe de drum"), pos=T("pattern position", "posición del patrón"), step=T("step random", "azar por pasos"))
    rowname = [T(x, y) for x, y in (("Basses", "Bajos"), ("Leads", "Solos"), ("Pads", "Pads"), ("Keys and organs", "Teclas y órganos"),
                                     ("Plucks and sequences", "Plucks y secuencias"), ("Brass, strings, bells", "Metales, cuerdas, campanas"),
                                     ("Drums (VA-drum)", "Percusión (VA-drum)"), ("Effects and textures", "Efectos y texturas"))]
    out = [f"# {T('The Hacks patch bank (own synth of MIDI 1 / 2)', 'El banco de patches Hacks (sinte propio de MIDI 1 / 2)')}", "",
           T("64 patches made by `tools/make_bank.py`, laid out as the 4 pages of a pack's custom-patch slots (MIDI 1 / 2 Preset view, pads 9-24, "
             "Octave for the pages): one category per row of 8. Install them with the card app "
             "([app.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html), **Patches** tab → **Starter sounds…** → *Hacks bank*): into one, "
             "several or all the packs of a card, replacing the slots in use, skipping them or only into free slots. Each patch sets its engine, "
             "its values, the 8 knobs of **page 4** (sequenceable) and of **Shift + pad 4**, its voice mode and a **mod matrix** (pad 6) with velocity, "
             "per-note drift, LFO 2, envelope 2, the pattern position or the step random where the sound wants them. Made for Beta 5.27 / Alpha 7 "
             "and later (the OSC 2 ratio and the bipolar FM); on RC builds the two-oscillator patches read OSC 2 / FM differently.",
             "64 patches hechos por `tools/make_bank.py`, ordenados como las 4 páginas de huecos de parches custom de un pack (vista Preset de MIDI 1 / 2, "
             "pads 9-24, Octave para las páginas): una categoría por fila de 8. Instálalos con la app de la tarjeta "
             "([app.html](https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html), pestaña **Parches** → **Sonidos de partida…** → *Banco Hacks*): en uno, "
             "varios o todos los packs de una tarjeta, sustituyendo los huecos ocupados, saltándolos o solo en los huecos libres. Cada patch pone su "
             "motor, sus valores, los 8 knobs de la **página 4** (secuenciables) y de **Shift + pad 4**, su modo de voz y una **matriz de modulación** "
             "(pad 6) con velocity, deriva por nota, LFO 2, envolvente 2, la posición del patrón o el azar por pasos donde el sonido lo pide. Pensados "
             "para la Beta 5.27 / Alpha 7 y posteriores (el ratio del OSC 2 y la FM bipolar); en las RC los patches de dos osciladores leen OSC 2 / FM "
             "de otra manera."), "",
           T("A patch with velocity in its matrix ignores the global velocity of Setup K1 / K2.",
             "Un patch con velocity en la matriz ignora la velocity global de Setup K1 / K2."), "",
           T("The VA-drum patches (row 1 of page 4, the Laser Zap) are tuned for Alpha 7.55 and later, whose VA-drum pitch envelope reaches twice as "
             "far: on earlier builds their pitch sweep is half as deep. The hats and the cowbell use the metallic source there (WAVE's square end); "
             "before, a plain square.",
             "Los patches VA-drum (fila 1 de la página 4, el Laser Zap) están afinados para la Alpha 7.55 y posteriores, cuya envolvente de tono del "
             "VA-drum llega el doble de lejos: en las anteriores su barrido de tono es la mitad. Los charles y el cencerro usan allí la fuente "
             "metálica (el extremo cuadrado de WAVE); antes, una cuadrada."), ""]
    for r in range(8):
        out += [f"## {T('Page', 'Página')} {r // 2 + 1} · {T('row', 'fila')} {r % 2 + 1}: {rowname[r]}", "",
                f"| {T('Slot', 'Hueco')} | {T('Patch', 'Patch')} | {T('Engine', 'Motor')} | {T('Matrix', 'Matriz')} | {T('Page 4 (K1-K8)', 'Página 4 (K1-K8)')} | {T('Sound', 'Sonido')} |",
                "|---|---|---|---|---|---|"]
        for i in range(8 * r, 8 * r + 8):
            fn, p = rows[i]
            eng = {"osc": T("2 osc", "2 osc") if p["dual"] else T("oscillator", "oscilador"), "va-drum": "VA-drum"}[p["engine"]]
            mxs = ", ".join(f"{SN[k]} → {N[p['mx'][k][0]]}" for k in SRC if k in p["mx"])
            out.append(f"| {i + 1:02d} | [{p['name']}]({fn}) | {eng} | {mxs} | {', '.join(N[c] for c in p['p4'])} | {p['desc_es'] if es else p['desc']} |")
        out.append("")
    return "\n".join(out)


def main(out_dir="docs/bank"):
    assert len(BANK) == 64, len(BANK)
    assert len({p["name"] for p in BANK}) == 64
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.ctm"): f.unlink()
    rows = []
    for i, p in enumerate(BANK):
        assert len(p["name"]) <= M.NAME_LEN and p["name"].isascii(), p["name"]
        fn = f"{i + 1:02d}_{p['name'].replace(' ', '_').replace('.', '').replace('/', '-')}.ctm"
        (out / fn).write_bytes(build(p))
        rows.append((fn, p))
    (out / "README.md").write_text(readme(rows, False), encoding="utf-8")
    (out / "LEEME.md").write_text(readme(rows, True), encoding="utf-8")
    print(f"{len(rows)} bank patches in {out}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
