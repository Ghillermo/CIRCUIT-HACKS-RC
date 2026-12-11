"""R601SK test (knobhold.use_gmhold: knob hold for the global macro view).  The emulated firmware with the track handlers running
(emu_sc48_8.ET), everything through the controller's entries and the real LED task; RAM of knobhold and gmview filled with random bytes first.
What a knob turn reached: gmview's c_gmcall (a page 1 job), c_gmp2 (a page 2 job) or the stock's knob entry handing it to the view on the
screen (0x08033864: r0).  Erases: the stock's lane clears (0x0803D3B8 note tracks, 0x0803E52C drums; recorded and skipped) and every RAM write.
  * the chains: knob entry -> knobhold -> gmview -> blackbox; LED calls -> knobhold (outermost); xlanes -> blackbox; the re-send -> c_khrel;
  * a stale R601S block ("KHL1") resets;
  * knob hold on: page 1 -> every other view (each button, Setup, each way the view closes), page 1 -> page 2, page 2 -> every view, page 2 ->
    page 1: the knob keeps its page's job, nothing in the new view; after 1 s at rest: the screen; another knob: the screen at once;
  * the held knob's LED stays as it was while gmview draws the new page (the LED head outermost);
  * Clear pressed during a held macro turn: no lane clear on any linked track, no write that the same turn without Clear does not make;
    a deliberate Clear + knob (Clear first, after a rest): the erase as before; Clear during an ordinary held turn: as the previous build;
  * undo: what a Clear during a held macro turn does to undo's snapshot (reported);
  * a project load during a held turn: the next turn = the screen, no macro;
  * gmview's block unsigned during a held call: no fault, the block coherent after;
  * the macro view's selected knob after a held turn (reported);
  * knob hold off: the same jobs as the previous build (if given).

    python tools/emu_khgm.py BUILD.bin manifest.json [PREVIOUS.bin PREVIOUS_manifest.json]
"""
from __future__ import annotations
import gc, json, os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_LR, UC_ARM_REG_PC
import emu_sc48_8 as S
import emu_sc42_6 as X
import jumpseq as J
import gmview as G
import knobhold as KH
import pgmch as PG
import fxdiag as FD
import packio as PK
import mpatch as MP
import undo as UN

MGR = S.MGR
VIEW_AT = 0x08033864
DRUM_CLEAR = 0x0803E52C
BASE = 0x08010000
SHIFT_SAVE = 25
CLEAR, MIXER, PATTERNS, OCT_DN, OCT_UP = 23, 14, 13, 19, 20
VIEW_BTNS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 18, 21, 22, 26]


class H:
    """One emulated unit with the hooks and the gestures."""
    def __init__(self, img, man, seed=1):
        self.img, self.man = img, man
        R = man["report"]
        self.e = e = S.ET(img, man); self.uc = uc = e.uc
        self.gl = {k: int(v, 16) for k, v in R["gmview"]["labels"].items()}
        self.kl = {k: int(v, 16) for k, v in R["knobhold"]["labels"].items()}
        self.gmhold = "khgm" in R
        self.pentry = struct.unpack_from("<I", img, UN.CTRL_VT - BASE)[0] & ~1        # pad and button slots too (undo arms on Clear there)
        self.bentry = struct.unpack_from("<I", img, UN.CTRL_VT + 8 - BASE)[0] & ~1
        self.kentry = struct.unpack_from("<I", img, UN.CTRL_VT + 16 - BASE)[0] & ~1   # the controller's knob slot: undo's head first, as on the device
        rnd = random.Random(seed)                                   # the device does not clear RAM at power-up
        uc.mem_write(KH.KH, bytes(rnd.randrange(256) for _ in range(KH.SIZE)))
        uc.mem_write(G.GM, bytes(rnd.randrange(256) for _ in range(64)))
        self.t = 500000
        self.views, self.jobs, self.clears = [], [], []
        uc.hook_add(UC_HOOK_CODE, lambda u, a, s, d: self.views.append(u.reg_read(UC_ARM_REG_R0)), begin=VIEW_AT, end=VIEW_AT)
        uc.hook_add(UC_HOOK_CODE, lambda u, a, s, d: self.jobs.append("p1"), begin=self.gl["c_gmcall"], end=self.gl["c_gmcall"])
        if "c_gmp2" in self.gl:
            uc.hook_add(UC_HOOK_CODE, lambda u, a, s, d: self.jobs.append("p2"), begin=self.gl["c_gmp2"], end=self.gl["c_gmp2"])
        def lc(u, a, s_, d):
            self.clears.append((hex(a), hex(u.reg_read(UC_ARM_REG_R0)))); u.reg_write(UC_ARM_REG_PC, u.reg_read(UC_ARM_REG_LR) | 1)
        for f in (0x0803D3B8, DRUM_CLEAR): uc.hook_add(UC_HOOK_CODE, lc, begin=f, end=f)
        self.at(0)
        self.frame()                                                 # one LED frame: gmview / knobhold see their random blocks first

    def at(self, ms): self.t += ms; self.e.w32(J.HAL_TICK, self.t)
    def drain(self):
        e = self.e; r = e.r32(0x200069F4)
        for k in range(e.r8(r + 0x18)): self.uc.mem_write(e.r32(e.r32(e.r32(r + 0x14) + 4 * k) + 0x10), bytes(4))
    def press(self, b): self.drain(); self.e.call(self.bentry, MGR, b, maxins=20_000_000); self.at(20)
    def release(self, b): self.drain(); self.e.call(0x0803381A, MGR, b, maxins=20_000_000); self.at(20)
    def tap(self, b): self.press(b); self.release(b)
    def pad(self, p): self.drain(); self.e.call(self.pentry, MGR, p, 100, maxins=20_000_000); self.at(10); self.drain(); self.e.call(0x080332FE, MGR, p, maxins=20_000_000); self.at(10)
    def knob(self, k, d=1, gap=10):
        """-> 'p1' / 'p2' (a macro job), ('view', its address) (the stock's entry), None."""
        self.views.clear(); self.jobs.clear(); self.drain()
        self.e.call(self.kentry, MGR, k, d & 0xFFFFFFFF, maxins=40_000_000); self.at(gap)
        self.stock = bool(self.views)                                # the stock's entry reached too (a macro job must not)
        if self.jobs: return "p2" if "p2" in self.jobs else "p1"
        return ("view", self.views[-1]) if self.views else None
    def view(self): return self.e.r32(MGR + 0x6C)
    def mode(self):
        self.e.call(0x0803542C, self.e.r32(MGR + PG.MODE_STORE), 0, maxins=100_000); return self.e.r8(self.uc.reg_read(UC_ARM_REG_R0))
    def screen(self): return ("setup", 0) if self.mode() == PG.MODE_SETUP else ("view", self.view())
    def on(self): return self.e.r8(G.GM + G.O_ON)
    def page(self): return self.e.r8(G.GM + G.O_PG)
    def frame(self): return X.frame(self.e)
    def hold(self, on):
        e = self.e
        e.call(self.kl["c_khon"], maxins=1_000_000)
        if bool(self.uc.reg_read(UC_ARM_REG_R0)) == on: return
        m = e.r32(MGR + PG.MODE_STORE); v = self.view()
        e.set_p0(m, PG.MODE_SETUP); e.w32(MGR + 0x6C, 0); self.uc.mem_write(PG.SETUP_OBJ + PG.ADV_OFF, bytes(1))
        self.tap(KH.PRESET_BTN)
        e.set_p0(m, 0); e.w32(MGR + 0x6C, v)
        e.call(self.kl["c_khon"], maxins=1_000_000); assert bool(self.uc.reg_read(UC_ARM_REG_R0)) == on
    def leave_setup(self):
        if self.mode() == PG.MODE_SETUP: self.e.set_p0(self.e.r32(MGR + PG.MODE_STORE), 0)
    def open_gm(self, page=0):
        self.leave_setup()
        if not self.on(): self.press(MIXER); self.press(PATTERNS); self.release(PATTERNS); self.release(MIXER)
        assert self.on() == 1
        if self.page() != page: self.tap(OCT_UP if page else OCT_DN)
        assert self.page() == page
    def close_gm(self):
        if self.on(): self.tap(MIXER)
        self.leave_setup()
    def rest(self): self.at(5000)
    def undo_state(self):
        try: return bytes(self.uc.mem_read(UN.BUF, 12))
        except Exception: return b"(unmapped)"


def closers():
    """(name, gesture) for every way to leave the macro view (or its page) from the screen it is on."""
    out = [(f"button {b}", (lambda b: lambda h: h.tap(b))(b)) for b in VIEW_BTNS]
    out += [("Mixer tapped", lambda h: h.tap(MIXER)), ("Patterns tapped", lambda h: h.tap(PATTERNS)),
            ("Mixer held + Patterns", lambda h: (h.press(MIXER), h.press(PATTERNS), h.release(PATTERNS), h.release(MIXER))),
            ("Patterns held + Mixer", lambda h: (h.press(PATTERNS), h.press(MIXER), h.release(MIXER), h.release(PATTERNS))),
            ("Setup (Shift + Save)", lambda h: (h.e.shift(True), h.tap(SHIFT_SAVE), h.e.shift(False)))]
    return out


def chains(img, man, check):
    R = man["report"]
    kl = {k: int(v, 16) for k, v in R["knobhold"]["labels"].items()}
    gl = {k: int(v, 16) for k, v in R["gmview"]["labels"].items()}
    bb = {k: int(v, 16) for k, v in R["blackbox"]["labels"].items()}
    from thumb import b_w
    entry = MP.bw_target(img, 0x08033848, BASE)
    check(entry == kl["c_khknob"], f"the knob entry -> knobhold ({entry:#x})")
    def calls_from(lo, hi, t, enc):
        return [a for a in range(lo, hi - 3, 2) if img[a - BASE:a - BASE + 4] == enc(a, t)]
    from thumb import bl
    k_lo, k_hi = (int(x, 16) for x in R["dspz"]["blocks"]["knobhold"])
    g_lo, g_hi = (int(x, 16) for x in R["dspz"]["blocks"]["gmview"])
    check(len(calls_from(k_lo, k_hi, gl["c_gmknob"], bl)) == 1 and len(calls_from(k_lo, k_hi, gl["c_gmknob"], b_w)) == 1,
          "knobhold's held call and its pass -> gmview")
    check(len(calls_from(g_lo, g_hi, bb["c_bbin5"], b_w)) == 1 and not calls_from(g_lo, g_hi, kl["c_khknob"], b_w), "gmview's pass -> blackbox")
    led = [FD.bl_target(img, c, BASE) for c in PK.LED_CALLS]
    check(all(x == kl["c_khled"] for x in led), f"the LED task's calls -> knobhold ({[hex(x) for x in led]})")
    check(len(calls_from(k_lo, k_hi, int(R["khgm"]["led_outer"], 16), bl)) == 1, "knobhold's LED head -> the former outermost head")
    xl = int(R["khgm"]["led_caller"], 16)
    check(img[xl - BASE:xl - BASE + 4] == b_w(xl, bb["c_bbled"]), "xlanes' LED head -> blackbox (knobhold no longer in the middle)")
    # the re-send chain reaches c_khrel
    t, seen = FD.bl_target(img, KH.RESEND_CALL, BASE), []
    heads = {}
    for v in R.values():
        if isinstance(v, dict) and isinstance(v.get("prev"), dict) and "resend" in v["prev"]:
            for lb, a in v["labels"].items():
                heads[int(a, 16)] = int(v["prev"]["resend"], 16)
    while t in heads and t not in seen: seen.append(t); t = heads[t]
    check(kl["c_khrel"] in seen, f"the load's re-send chain passes c_khrel ({[hex(x) for x in seen]})")


def main(a):
    img, man = Path(a[0]).read_bytes(), json.loads(Path(a[1]).read_text())
    prev = (Path(a[2]).read_bytes(), json.loads(Path(a[3]).read_text())) if len(a) > 3 else None
    fails = 0
    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    def note(m): print("note: " + m)
    assert "khgm" in man["report"], "not a knobhold.use_gmhold build"
    KH.use_gmhold() if not KH.GMHOLD else None
    chains(img, man, check)

    # ---- a stale R601S block resets
    h = H(img, man)
    h.uc.mem_write(KH.KH, struct.pack("<I", 0x314C484B))
    for k in range(8): h.uc.mem_write(KH.KH + KH.O_KN + 32 * k, struct.pack("<I", h.t) + b"\x01\x00\x00\x00")
    h.hold(True); h.tap(14); mix = h.view(); h.tap(15); fx = h.view()
    j = h.knob(0)
    check(j == ("view", fx) and h.e.r32(KH.KH) == KH.SIG, f"a stale KHL1 block (knobs 'taken'): reset, the first turn = the screen ({j})")
    del h; gc.collect()

    h = H(img, man, seed=2)
    h.hold(True)
    # links: page 1 K1 -> Synth 1's main knob; page 2 K1's column row 1 (Synth 1's K5)
    h.open_gm(0); h.knob(0); h.pad(0); h.open_gm(1); h.pad(0); h.open_gm(0); h.close_gm()
    check(h.e.r8(G.GM + G.O_M + 0) & 1 and h.e.r8(G.GM + G.O_MX) & 1, "links: K1 page 1 -> Synth 1, page 2 grid K1 row 1 lit")

    def case(page, gesture, name):
        h.rest(); h.open_gm(page)
        j0 = h.knob(0)
        h.at(300); gesture(h)
        scr, on, pg = h.screen(), h.on(), h.page()
        j1 = h.knob(0); s1 = h.stock
        h.at(900); j2 = h.knob(0); s2 = h.stock
        want = f"p{page + 1}"
        held_ok = j0 == want and j1 == want and j2 == want and not s1 and not s2
        def is_screen(j): return isinstance(j, tuple) and (j[1] == scr[1] or (scr[0] == "setup" and j[1] == PG.SETUP_OBJ))
        jk = h.knob(1)                                               # K2, untouched for long: the screen at once (no links: None in the view)
        k2_ok = jk is None if on else is_screen(jk)
        h.at(1001); j3 = h.knob(0)
        rest_ok = j3 == f"p{pg + 1}" if on else is_screen(j3)
        check(held_ok and k2_ok and rest_ok,
              f"page {page + 1} -> {name}: held {j0}/{j1}/{j2} (screen {scr[0]} {scr[1]:#x}, view on {on}, page {pg + 1}); "
              f"K2 {jk if not isinstance(jk, tuple) else hex(jk[1])}; after 1 s {j3 if not isinstance(j3, tuple) else hex(j3[1])}")
        h.close_gm()

    for name, g in closers(): case(0, g, name)
    case(0, lambda h: h.tap(OCT_UP), "page 2 (Octave up)")
    for name, g in closers(): case(1, g, name)
    case(1, lambda h: h.tap(OCT_DN), "page 1 (Octave down)")

    # ---- the held knob's LED while gmview draws the other page (K3: no links on page 1, its track's colour on page 2: the two differ)
    h.rest(); h.open_gm(0); h.knob(2); f1 = h.frame()
    h.at(300); h.tap(OCT_UP); h.knob(2); f2 = h.frame()
    h.at(1001); h.knob(2); f3 = h.frame()
    check(f1[62] != f3[62] and f2[62] == f1[62] and f2[61] == f3[61],
          f"K3's LED: page 1's while held over page 2 ({f2[62]:#x} = {f1[62]:#x}), page 2's after a rest ({f3[62]:#x}); K2 page 2's ({f2[61]:#x})")
    h.close_gm()

    # ---- the selected knob after a held turn (reported)
    h.rest(); h.open_gm(0); h.knob(2); h.rest(); h.knob(0); h.at(300); h.tap(0); h.knob(0); h.rest(); h.open_gm(0)
    note(f"selected macro knob after a held K1 turn over Synth 1's view: K{h.e.r8(G.GM + G.O_LAST) + 1} (K1 = the knob turned last)")
    h.close_gm()
    del h; gc.collect()

    # ---- Clear: K3 linked to Synth 1, MIDI 1, Drum 1 (page 1)
    def clear_run(img_, man_, held_macro, clear_first=False, seed=3, track_view=False):
        h = H(img_, man_, seed=seed); h.hold(True)
        if track_view: h.tap(0)
        else:
            h.open_gm(0); h.knob(2)
            for p in (0, 2, 4): h.pad(p)
        h.rest()
        writes = {}
        hw = None
        if clear_first: h.press(CLEAR)
        else: h.knob(2, -1)
        if held_macro is not None and not clear_first:
            h.at(100)
            if held_macro: h.press(CLEAR)
        und0 = h.undo_state()
        h.clears.clear()
        def wr(u, acc, ad, sz, v, d):                                # the value before the first write: net changes only
            for i in range(sz):
                if ad + i not in writes: writes[ad + i] = u.mem_read(ad + i, 1)[0]
        hw = h.uc.hook_add(UC_HOOK_MEM_WRITE, wr, begin=0x20000000, end=0x2004FFFF)
        for _ in range(50): h.knob(2, -1)
        h.uc.hook_del(hw)
        writes = {a_: v_ for a_, v_ in writes.items() if h.uc.mem_read(a_, 1)[0] != v_}
        und1 = h.undo_state()
        cl = list(h.clears)
        del h; gc.collect()
        return cl, writes, (und0, und1)

    c_no, w_no, _ = clear_run(img, man, False)
    c_cl, w_cl, und = clear_run(img, man, True)
    extra = sorted(a_ for a_ in w_cl if a_ not in w_no and not KH.KH <= a_ < KH.KH + KH.SIZE)   # knobhold's own block records Clear
    check(not c_no, f"a held macro K3 turn, no Clear: no lane clear ({c_no})")
    check(not c_cl, f"Clear pressed during the held macro turn: no lane clear on Synth 1, MIDI 1, Drum 1 ({c_cl})")
    check(not extra, f"  … and no RAM change that the turn without Clear does not make ({[hex(x) for x in extra[:12]]})")
    c_de, _, _ = clear_run(img, man, None, clear_first=True)
    check(len(c_de) == 3, f"a deliberate Clear + K3 (Clear first): the erase as before, on the three tracks ({c_de})")
    note(f"undo's snapshot (sig, key, arm) before / after Clear during a held macro turn over the macro view: {und[0].hex()} / {und[1].hex()}")

    # Clear during a held turn that switched from the macro view to Synth 1's view: what undo does (reported)
    h = H(img, man, seed=4); h.hold(True)
    h.open_gm(0); h.knob(2)
    for p in (0, 2, 4): h.pad(p)
    h.rest(); h.knob(2, -1); h.at(200); h.tap(0)
    u0 = h.undo_state(); h.press(CLEAR); u1 = h.undo_state(); h.clears.clear()
    for _ in range(50): h.knob(2, -1)
    u2 = h.undo_state()
    check(not h.clears, f"held macro K3, Synth 1's view, Clear: no lane clear ({h.clears})")
    note(f"undo there: before Clear {u0.hex()}, after the press {u1.hex()}, after the turn {u2.hex()} "
         f"({'a snapshot was taken (the previous undo replaced)' if u2 != u1 else 'unchanged'})")
    del h; gc.collect()

    # ---- a project load during a held turn
    h = H(img, man, seed=5); h.hold(True)
    h.open_gm(0); h.knob(0); h.pad(0); h.rest()
    j0 = h.knob(0)
    # what a load does to these two: c_khrel and gmview's c_gmload, each with the rest of the re-send chain skipped
    for f, p in ((h.kl["c_khrel"], int(man["report"]["knobhold"]["prev"]["resend"], 16)), (h.gl["c_gmload"], int(man["report"]["gmview"]["prev"]["resend"], 16))):
        hk = h.uc.hook_add(UC_HOOK_CODE, lambda u, a_, s_, d: u.reg_write(UC_ARM_REG_PC, u.reg_read(UC_ARM_REG_LR) | 1), begin=p, end=p)
        h.e.call(f, maxins=5_000_000); h.uc.hook_del(hk)
    scr = h.screen(); h.at(100); j1 = h.knob(0)
    check(j0 == "p1" and not h.on() and j1 == ("view", scr[1]),
          f"a load during a held macro turn: the view closed, the next turn = the screen, no macro ({j0} -> {j1}, screen {scr[1]:#x})")
    del h; gc.collect()

    # ---- gmview's block unsigned during a held call
    h = H(img, man, seed=6); h.hold(True)
    h.open_gm(0); h.knob(0); h.pad(0); h.rest(); h.knob(0); h.at(200); h.tap(15)
    gsig = h.e.r32(G.GM + G.O_SIG)                                   # the build's signature (GMV4), not this process's constant
    h.uc.mem_write(G.GM + G.O_SIG, b"\0\0\0\0")
    try:
        j = h.knob(0); ok = True
    except Exception as ex:
        j, ok = repr(ex), False
    sig = h.e.r32(G.GM + G.O_SIG)
    check(ok and sig == gsig and h.on() in (0, 1) and h.page() in (0, 1),
          f"gmview's block unsigned during a held call: no fault ({j}), signed after, on {h.on()}, page {h.page()}")
    del h; gc.collect()

    # ---- knob hold off, and an ordinary held turn with Clear: as the previous build
    def off_run(img_, man_):
        h = H(img_, man_, seed=7); h.hold(False)
        h.open_gm(0); h.knob(0); h.pad(0); h.open_gm(1); h.pad(0); h.close_gm()
        out = []
        for page in (0, 1):
            for b in (15, 0, MIXER):
                h.rest(); h.open_gm(page); a_ = h.knob(0); h.at(300); h.tap(b); s_ = h.screen(); b_ = h.knob(0)
                out.append((page, b, a_, b_ if b_ in ("p1", "p2", None) else (b_[0], b_[1] == s_[1])))
                h.close_gm()
        del h; gc.collect()
        return out
    o_sk = off_run(img, man)
    check(all(x[3] in (None,) or (isinstance(x[3], tuple) and x[3][1]) for x in o_sk), f"knob hold off: after a switch the knob = the screen ({o_sk})")
    c_ord, _, _ = clear_run(img, man, True, track_view=True)
    if prev:
        o_pv = off_run(*prev)
        check(o_pv == o_sk, f"knob hold off: the same as the previous build ({o_pv})")
        c_ordp, _, _ = clear_run(*prev, True, track_view=True)
        check([c[0] for c in c_ord] == [c[0] for c in c_ordp], f"an ordinary held turn (Synth 1's view) + Clear: as the previous build ({c_ord} / {c_ordp})")
    else:
        note(f"an ordinary held turn + Clear: {c_ord}")
    print(f"{man.get('marker', '?')} KHGM RESULT: {'ALL PASS' if not fails else f'{fails} FAIL'}")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
