"""tools/rc_uploader.html: a web page that takes the OFFICIAL Circuit Tracks firmware from the user, patches it in the browser and sends it (no Novation code inside).

    python tools/make_rc_uploader.py [VERSION ...]          (default: A7.37 A7PROT B5.56 R422 R422S (2026-11-23: Alpha 7.37, Synth 1 / 2's section pages, Macros 2, macro slots); until then: A7.27 A7PROT B5.56 R422 R422S (2026-11-22: Alpha 7.27 and RC4.22, the song pointer on time, Easy Start really off); until then: A7.22 A7PROT B5.56 R421 R421S (2026-11-21: Alpha 7.22, Clear + track / Shift + Preset swapped, no USB drive mode); until then: A7.18 A7PROT B5.56 R421 R421S (2026-11-20: Alpha 7.18, the macro view's level / reverb / delay rows); until then: A7.16 A7PROT B5.56 R421 R421S (2026-11-20: RC4.21 + Alpha 7.16, the chain crash fix + the global macro view); until then: A7.14 A7PROT B5.56 R420 R420S (2026-11-20: RC4.20 + Alpha 7.14, the CC 27 / NRPN 1:27 crash); until then: A7.13 A7PROT B5.56 R419 R419S (2026-11-20: RC4.19 + Alpha 7.13); until then: A7.09 A7PROT B5.56 R417 R417S (2026-11-19: RC4.17); until RC4.17: A7.09 A7PROT B5.56 R416 R416S (2026-11-19: 7.09 = the FM algorithm list on pad 8); until 7.09: A7.08b A7PROT B5.56 R416 R416S (2026-11-19: 7.08b = the sample steps yellow); until 7.08b: A7.08 A7PROT B5.56 R416 R416S (2026-11-19: Alpha 7.08 with the alpha notice); until Alpha 7.08: A7PROT A7.04 B5.56 R416 R416S (2026-11-19: + the A7PROT prototype); until A7PROT: A7.04 B5.56 R416 R416S (2026-11-18: the last alpha, the published beta, the last RC); until Alpha 7.04: A7.01 B5.56 R411 R411S B5.51 B5.48 B5.41; until Alpha 7.01: ALPHA7 B5.56 R411 R411S B5.51 B5.48 B5.41; until 2026-11-17: B5.56 R411 R411S B5.51 B5.48 B5.41; until 2026-11-13 (Beta 5.56): B5.51 R411 R411S B5.48 B5.41; until 2026-11-12 (Beta 5.51): B5.48 R411 R411S B5.41; until 2026-11-11 (Beta 5.48): B5.41 R411 R411S; until 2026-11-09 (RC4.11): B5.40 R410 R410S B5.38; until 2026-11-08 (Beta 5.40): B5.38 R410 R410S; until 2026-11-08 (RC4.10): B5.33 R408 R408S B5.32 B5.29 B5.28 (the user, 2026-11-07: «pon antes la última beta, rc debajo»); until 2026-11-07 (Beta 5.33): R408 R408S B5.32 B5.29 B5.28; until 2026-11-07 (Beta 5.32): R408 R408S B5.29 B5.28; until 2026-11-06 (Beta 5.29): R408 R408S B5.28; until 2026-11-06: R407 R407S B5.25 B5.16 B5.12 B5.11 B5.10 B5.9; until 2026-11-03: R407 R407S B5.11 B5.10 B5.9 R405 R405S B5.6 B5.4 R402 R402S B5.0 RC4 RC4S R211 R211S B3.41 B3.41S R210 R210S B3.37 B3.37S B3.36 B3.36S B3.35 R209 R209S R208 R208S R206 R206S R205 R205S R204 R204S R202 R202S R201 R201S RC2 RC2S RC0.9 RC0.9S; needs firmware/<dir>/*.bin and stock/*.bin of a full checkout)
Each version becomes a patch against the official image: COPY (offset, length) from the user's official image, or ADD (our bytes).  The matching is greedy
on 8-byte keys, so an ADD run never holds 8 or more consecutive bytes that also occur in the official image: the page carries only our own work.  The page:
  1. reads the official .syx (Components: https://components.novationmusic.com/api/v2/firmwares/168/file) or its .bin, checks its SHA-256;
  2. applies the patch of the chosen version, checks the SHA-256 of the result against the published one, encodes the update (same format as ct_fw.encode) and
     checks the SHA-256 of that .syx against the published one too;
  3. sends it with the pull protocol of Components (the code of tools/ct_uploader.html).  "Oficial" sends the official file untouched (to go back).
The page's link «Buscar versiones nuevas» (the user, 2026-11-01: «Add a link to the installer to be able to check for new builds and install them») reads builds/index.json
from the public pages (publish_rc writes it from this page's PATCHES and DESC) and adds to the list, ready to send, the versions the page does not carry.
"""
from __future__ import annotations
import base64
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import ct_fw  # noqa: E402
from verify_builds import BUILDS  # noqa: E402
import dspz  # noqa: E402

MIN = 8

def make_patch(src: bytes, dst: bytes):
    idx = {}
    for i in range(len(src) - MIN + 1):
        idx.setdefault(src[i:i + MIN], []).append(i)
    ops, lit, i, last = [], bytearray(), 0, -1
    def flush():
        if lit: ops.append([1, base64.b64encode(bytes(lit)).decode()]); lit.clear()
    while i < len(dst):
        best_len, best_off = 0, -1
        cands = []
        if last >= 0: cands.append(last)                      # the copy goes on where the previous one ended
        if i < len(src): cands.append(i)                      # the same place
        cands += idx.get(dst[i:i + MIN], [])[:64]
        for o in cands:
            if o < 0 or o >= len(src) or src[o:o + MIN] != dst[i:i + MIN]: continue
            n = MIN
            while i + n < len(dst) and o + n < len(src) and src[o + n] == dst[i + n]: n += 1
            if n > best_len: best_len, best_off = n, o
        if best_len >= MIN:
            flush(); ops.append([0, best_off, best_len]); i += best_len; last = best_off + best_len
        else:
            lit.append(dst[i]); i += 1; last = -1
    flush()
    return ops


def apply(src: bytes, ops):
    out = bytearray()
    for op in ops:
        out += src[op[1]:op[1] + op[2]] if op[0] == 0 else base64.b64decode(op[1])
    return bytes(out)


def dz_split(img: bytes, man):
    """SC50.8 / Beta 5.11 on (tools/dspz.py): the DSP programs are packed in the image, and packed they would be Novation's DSP code shipped as our bytes.  The patch
    goes to the image with the programs unpacked in place (copied from the official one as before); the page packs them itself (dzPack, the same LZSS as
    dspz._pack, byte for byte) and then writes `post`, our own bytes inside the freed area (the unpacker).  Returns (unpacked image, dz, post) or (img, None, None)."""
    rep = man.get("report", {}).get("dspz")
    if not rep:
        return img, None, None
    u, v, dz = bytearray(img), None, []
    for k in ("core0", "core1"):
        o = int(rep[k]["block"], 16) - dspz.BASE
        raw = dspz.block_at(img, o + dspz.BASE)
        assert len(raw) == rep[k]["raw"]
        f2 = bytes(img[o:o + 4]) == dspz.MAGIC2                                     # (SC56 on) the range-coded format: the page's dzPack2
        u[o:o + len(raw)] = raw
        dz.append([o, len(raw)] + ([2] if f2 else []))
    v = bytearray(u)
    for o, n, *f in dz:
        blob = dspz.pack(bytes(u[o:o + n]), v2=bool(f))
        v[o:o + len(blob)] = blob; v[o + len(blob):o + n] = bytes([0xFF]) * (n - len(blob))
    post, i = [], 0
    while i < len(img):
        if v[i] != img[i]:
            j = i
            while j < len(img) and v[j] != img[j]: j += 1
            post.append([i, base64.b64encode(bytes(img[i:j])).decode()]); v[i:j] = img[i:j]; i = j
        else:
            i += 1
    assert bytes(v) == img
    # 2026-11-05 (Beta 5.25): since SC51.4 core 1's block is longer than the stock one (dspz.OVERRIDE), so unpacked it covers ~2.6 KB of our own ARM
    # code past the old block, which `post` writes back: the old bound (freed + 1024) no longer holds.  What matters is where post's bytes are: never
    # in the stock part of the image (Novation's ARM code, below MOD_START) and never inside the packed programs (Novation's DSP code).
    blobs = [(o, o + len(dspz.pack(bytes(u[o:o + n]), v2=bool(f)))) for o, n, *f in dz]
    for i0, b64 in post:
        j0 = i0 + len(base64.b64decode(b64))
        assert i0 + dspz.BASE >= 0x0805CDDC, f"post at {i0 + dspz.BASE:#x}: in the stock image"
        assert all(j0 <= lo or i0 >= hi for lo, hi in blobs), f"post at {i0 + dspz.BASE:#x}: inside a packed DSP program"
    return bytes(u), dz, post


def main(versions, out="tools/rc_uploader.html"):
    stock = (ROOT / "stock/circuittracks-firmware-4486-STOCK.bin").read_bytes()
    assert hashlib.sha256(stock).hexdigest() == ct_fw.STOCK_4486["image_sha256"]
    dirs = {json.loads((ROOT / "firmware" / d / "manifest.json").read_text()).get("marker", d): d for d, _, _ in BUILDS if (ROOT / "firmware" / d / "manifest.json").exists()}
    patches = {}
    for v in versions:
        d = dirs[v]; man = json.loads((ROOT / "firmware" / d / "manifest.json").read_text())
        img = next((ROOT / "firmware" / d).glob("*.bin")).read_bytes()
        u, dz, post = dz_split(img, man)
        ops = make_patch(stock, u)
        assert apply(stock, ops) == u
        lit = sum(len(base64.b64decode(o[1])) for o in ops if o[0] == 1) + sum(len(base64.b64decode(x[1])) for x in post or [])
        assert hashlib.sha256(ct_fw.encode(img)).hexdigest() == man["syx_sha256"]
        patches[v] = dict(dir=d, image_sha256=man["image_sha256"], syx_sha256=man["syx_sha256"], size=len(img), ops=ops)
        if dz:
            patches[v].update(dz=dz, post=post)
        print(f"{v}: {len(ops)} ops, {lit} bytes of our own, {len(img) - lit} copied from the official image")
    page = TEMPLATE.replace("__PATCHES__", json.dumps(patches, separators=(",", ":"))).replace("__STOCK_SYX__", ct_fw.STOCK_4486["syx_sha256"]) \
        .replace("__STOCK_IMG__", ct_fw.STOCK_4486["image_sha256"]).replace("__VERSIONS__", ", ".join(versions)) \
        .replace("__SAFER__", next((v for v in versions if v.endswith("S")), versions[0]))
    (ROOT / out).write_text(page, encoding="utf-8", newline="")
    print(out, len(page), "bytes")


DESC = {"R404": ("RC4.04 — la versión candidata 4.04: RC4.02 + el guardado diferido como interruptor (Advanced Setup, pad 22; de fábrica, el guardado del original) + el Nudge mueve el contenido del tramo y deja quietos el primer y el último paso + con Record y el modo 2 solo se escribe la pista de la vista",
                 "RC4.04 — release candidate 4.04: RC4.02 + the delayed save as a switch (Advanced Setup, pad 22; by default, the original's save) + the Nudge moves the content of the range and leaves the first and last steps where they are + with Record and mode 2 only the view's track is written"),
        "R404S": ("RC4.04S — versión más segura: RC4.04, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC4.04S — safer build: RC4.04, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R407": ("RC4.07 — la versión candidata 4.07: RC4.05 + arreglos (el arpegio en una pista silenciada, notas comunes de dos acordes, la cuenta atrás con un reloj externo, rollers y arpegio de drums parados al tempo del proyecto, LEDs de Sidechain); sin probar en el aparato",
                 "RC4.07 — release candidate 4.07: RC4.05 + fixes (the arpeggio on a muted track, notes shared by two chords, the count-in with an external clock, rollers and the drums' arpeggio at the project's tempo when stopped, Sidechain LEDs); not tested on the device"),
        "R407S": ("RC4.07S — versión más segura: RC4.07, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC4.07S — safer build: RC4.07, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B5.11": ("Beta 5.11 — beta (= SC50.8): Beta 5.10 con los programas del DSP comprimidos en el firmware (unos 22 KB libres para funciones futuras); nada cambia en el uso; sin probar en el aparato",
                 "Beta 5.11 — beta (= SC50.8): Beta 5.10 with the DSP programs stored compressed in the firmware (about 22 KB free for future features); nothing changes in use; not tested on the device"),
        "B5.10": ("Beta 5.10 — beta (= SC50.7): Beta 5.9 con los pads del random-mutate de los drums rehechos: pad 25 velocity, pad 26 repetición en el 4.º micropaso, pad 27 repeticiones en el 3.º y el 6.º, pad 32 adelanta o retrasa el paso dentro de sí; sin probar en el aparato",
                 "Beta 5.10 — beta (= SC50.7): Beta 5.9 with the drums' random-mutate pads redone: pad 25 velocity, pad 26 a repeat on the 4th micro step, pad 27 repeats on the 3rd and the 6th, pad 32 moves the step earlier or later inside itself; not tested on the device"),
        "B5.9": ("Beta 5.9 — beta (= SC50.6): Beta 5.6 + RC4.07 + acorde inverso en el pad 16 de la pantalla de acordes + solo en el Mixer + rollers de drums en el random-mutate + destello de Clear con el clic a 0; sin probar en el aparato",
                 "Beta 5.9 — beta (= SC50.6): Beta 5.6 + RC4.07 + inverse chord on pad 16 of the chord screen + solo in the Mixer + drum rollers in the random-mutate + Clear flashing with the click at 0; not tested on the device"),
        "R405": ("RC4.05 — la versión candidata 4.05: RC4.02 + arreglos (las formas de LFO seno, sample & hold y sample & hold suavizado, que callaban el motor; el guardado diferido como interruptor; el Nudge que mueve el contenido del tramo; Record solo en la pista de la vista; el pad 23 de la fila de motores); sin probar en el aparato",
                 "RC4.05 — release candidate 4.05: RC4.02 + fixes (the sine, sample & hold and slewed sample & hold LFO shapes, which silenced the engine; the delayed save as a switch; the Nudge moving the content of the range; Record only on the view's track; pad 23 of the engine row); not tested on the device"),
        "R405S": ("RC4.05S — versión más segura: RC4.05, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC4.05S — safer build: RC4.05, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B5.6": ("Beta 5.6 — beta (= SC50.3): Beta 5.4 + RC4.05 + saltos con escucha parado, pad 27 que parpadea, saltos o motor, solo 32 pasos + filtro, VCA, efecto de fábrica + knobs de tipos más lentos + pads 17 y 25 del random-mutate en blanco; sin probar en el aparato",
                 "Beta 5.6 — beta (= SC50.3): Beta 5.4 + RC4.05 + jumps heard while stopped, pad 27 blinking, jumps or an engine, only 32 steps + filter, VCA, effect by default + slower type knobs + random-mutate pads 17 and 25 in white; not tested on the device"),
        "B5.4": ("Beta 5.4 — beta (= SC50.1): Beta 5.0 + los arreglos de RC4.04 (el guardado diferido como interruptor, el Nudge que mueve el contenido del tramo, Record solo en la pista de la vista) + con Shift, el botón de cada pista destella en blanco con cada nota + Jankó rediseñado + random-mutate rediseñado en notas y drums, con el factor en Octave + sweep entre dos pasos de automatización + secuenciador de saltos de MIDI 1 / 2 + la resonancia del filtro master en el brillo de Octave; sin probar en el aparato",
                 "Beta 5.4 — beta (= SC50.1): Beta 5.0 + the RC4.04 fixes (the delayed save as a switch, the Nudge moving the content of the range, Record only on the view's track) + with Shift, each track's button flashes white on every note + Jankó redesigned + random-mutate redesigned on notes and drums, with the factor on Octave + a sweep between two automation steps + the jump sequencer of MIDI 1 / 2 + the master filter's resonance in the brightness of Octave; not tested on the device"),
        "B5.3": ("Beta 5.3 — beta (= SC50): Beta 5.0 + RC4.04 + con Shift, el botón de cada pista destella en blanco con cada nota + Jankó rediseñado + random-mutate rediseñado en notas y drums + sweep entre dos pasos de automatización + secuenciador de saltos de MIDI 1 / 2; sin probar en el aparato",
                 "Beta 5.3 — beta (= SC50): Beta 5.0 + RC4.04 + with Shift, each track's button flashes white on every note + Jankó redesigned + random-mutate redesigned on notes and drums + a sweep between two automation steps + a MIDI 1 / 2 jump sequencer; not tested on the device"),
        "R402": ("RC4.02 — la versión candidata 4.02: RC4 + arreglos (los pads cromáticos de los drums graban golpe y tono en su paso; el guardado del proyecto espera al stop; la envolvente de Digitise; el paso marcado vuelve a los valores del proyecto; el editor de CC con el sinte propio, issue #15); sin probar en el aparato",
                 "RC4.02 — release candidate 4.02: RC4 + fixes (the drums' chromatic pads record hit and pitch on their step; the project save waits for stop; Digitise's envelope; a marked step goes back to the project's values; the CC editor with the own synth, issue #15); not tested on the device"),
        "R402S": ("RC4.02S — versión más segura: RC4.02, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC4.02S — safer build: RC4.02, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B5.0": ("Beta 5.0 — beta (= SC49.7): RC4.02 + carril extra de los drums con bloqueos de estado y rampas, vista de automatización de los drums (escuchar, marcar, borrar), la foto (Record + paso) en todas las pistas, Shift + Preset = el sonido del proyecto, Shift = las pistas que suenan; sin probar en el aparato",
                 "Beta 5.0 — beta (= SC49.7): RC4.02 + the drums' extra lane with state locks and ramps, the drums' automation view (preview, mark, erase), the snapshot (Record + step) on every track, Shift + Preset = the project's sound, Shift = the tracks that sound; not tested on the device"),
        "RC4": ("RC4 — la versión candidata 4 (= SC48.6): RC2.11 + todo lo de las betas hasta la 3.43 (polifonía y modos de voz con limitador de voces, FM, Jankó, pantalla de acordes, granular estéreo, LFO a tempo, 128 patches propios…); el limitador probado en el aparato",
                "RC4 — release candidate 4 (= SC48.6): RC2.11 + everything from the betas up to 3.43 (polyphony and voice modes with a voice limiter, FM, Jankó, chord screen, stereo granular, tempo-synced LFOs, 128 own patches…); the limiter tried on the device"),
        "RC4S": ("RC4S — versión más segura: RC4, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                 "RC4S — safer build: RC4, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R211": ("RC2.11 — la versión candidata 2.11: RC2.10 + un arreglo (el editor de CC de las pistas MIDI ya no deja knobs muertos al descartar un cambio; al guardar sale a la vista Preset)",
                 "RC2.11 — release candidate 2.11: RC2.10 + a fix (the CC editor of the MIDI tracks no longer leaves dead knobs when a change is discarded; saving goes back to the Preset view)"),
        "R211S": ("RC2.11S — versión más segura: RC2.11, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.11S — safer build: RC2.11, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.41": ("Beta 3.41 — beta (= SC48.4): la Beta 3.37 + el arreglo de RC2.11, metrónomo solo en el cue, Jankó nuevo, 128 patches del sinte propio, knobs no secuenciables (Shift + pad 4), modificadores del arpegio, Nudge nuevo, dobles pulsaciones = atajos con Shift, páginas de knobs mantenidas, latch con notas en cian y Shift + paso, acordes que cambian al momento y su latch; sin probar en el aparato",
                  "Beta 3.41 — beta (= SC48.4): Beta 3.37 + the RC2.11 fix, metronome on the cue only, new Jankó, 128 own-synth patches, non-sequenceable knobs (Shift + pad 4), arpeggio modifiers, new Nudge, double presses = Shift shortcuts, held knob pages, latch with cyan notes and Shift + step, chords that change at once and their latch; not tested on the device"),
        "B3.41S": ("Beta 3.41S — versión más segura de la beta: Beta 3.41, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                   "Beta 3.41S — safer build of the beta: Beta 3.41, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R210": ("RC2.10 — la versión candidata 2.10: RC2.09 + un arreglo (el arpegiador con el transporte parado sigue el tempo del proyecto)",
                 "RC2.10 — release candidate 2.10: RC2.09 + a fix (the arpeggiator with the transport stopped follows the project's tempo)"),
        "R210S": ("RC2.10S — versión más segura: RC2.10, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.10S — safer build: RC2.10, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R209": ("RC2.09 — la versión candidata 2.09: RC2.08 + un arreglo (el inicio del sample de los drums recorre todo el sample)",
                 "RC2.09 — release candidate 2.09: RC2.08 + a fix (the drums' sample start covers the whole sample)"),
        "R209S": ("RC2.09S — versión más segura: RC2.09, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.09S — safer build: RC2.09, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.36": ("Beta 3.36 — beta (= SC47.9): la Beta 3.35 + pareja estéreo de drums (Drum 1 + 2 / 3 + 4: un sample en estéreo con anchura) y notas automáticas en el selector de samples del sinte propio (un paso con flip recibe la última nota tocada); sin probar en el aparato",
                  "Beta 3.36 — beta (= SC47.9): Beta 3.35 + stereo drum pairs (Drum 1 + 2 / 3 + 4: one sample in stereo with width) and automatic notes in the own synth's sample picker (a step given a flip gets the last played note); not tested on the device"),
        "B3.37": ("Beta 3.37 — beta (= SC48): la Beta 3.36 + sonidos de partida del FM (pad 8), curva de velocity (Advanced Setup K1), MIDI 1 / 2 dos veces = Preset, el teclado externo al arpegiador en el Note de Setup, Note con el step-drummer, efectos por defecto en el secuenciador de efectos, escucha previa en el cue y arreglos (el crackling del FM en poly, la nota del selector de samples); sin probar en el aparato",
                  "Beta 3.37 — beta (= SC48): Beta 3.36 + FM starter sounds (pad 8), velocity curve (Advanced Setup K1), MIDI 1 / 2 twice = Preset, the external keyboard to the arpeggiator on Setup's Note, Note with the step-drummer, default effects in the FX sequencer, cue preview and fixes (the FM crackle in poly, the sample picker's note); not tested on the device"),
        "B3.37S": ("Beta 3.37S — versión más segura de la beta: Beta 3.37, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                   "Beta 3.37S — safer build of the beta: Beta 3.37, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.36S": ("Beta 3.36S — versión más segura de la beta: Beta 3.36, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                   "Beta 3.36S — safer build of the beta: Beta 3.36, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.35": ("Beta 3.35 — beta (= SC47.8): RC2.10 + lo de la Beta 3.34 + menos aliasing en el oscilador del sinte propio (PolyBLEP en la sierra, la supersaw y la cuadrada; el wavefold limitado en las notas agudas); probada en el aparato",
                  "Beta 3.35 — beta (= SC47.8): RC2.10 + what Beta 3.34 has + less aliasing in the own synth's oscillator (PolyBLEP on the saw, the supersaw and the square; the wavefold limited on high notes); tested on the device"),
        "B3.34": ("Beta 3.34 — beta (= SC47.7): RC2.09 + polifonía del sinte propio de MIDI 1 / 2 (todos los motores salvo el granular), modo de voz en el pad 32 (retrigger, legato, glide, unísonos, poly), FM mejorado, modo muestra en estéreo y el arpegiador con el paso mantenido, el teclado externo y el latch; sin probar en el aparato",
                  "Beta 3.34 — beta (= SC47.7): RC2.09 + polyphony for the MIDI 1 / 2 own synth (every engine but the granular), voice mode on pad 32 (retrigger, legato, glide, unisons, poly), improved FM, sample mode in stereo and the arpeggiator with the held step, the external keyboard and latch; not tested on the device"),
        "B3.33": ("Beta 3.33 — beta (= SC47.6): la Beta 3.32 + uni retrig, uni portamento y uni glide en el modo de voz, y 6 voces FM compartidas entre MIDI 1 y MIDI 2; sin probar en el aparato",
                  "Beta 3.33 — beta (= SC47.6): Beta 3.32 + uni retrig, uni portamento and uni glide in the voice mode, and 6 FM voices shared by MIDI 1 and MIDI 2; not tested on the device"),
        "B3.32": ("Beta 3.32 — beta (= SC47.5): la Beta 3.31 + modo de voz en el pad 32 de MIDI 1 / 2 (retrigger, legato, portamento, poly, unísono) y el arreglo del reloj inestable con FM poly; sin probar en el aparato",
                  "Beta 3.32 — beta (= SC47.5): Beta 3.31 + the voice mode on pad 32 of MIDI 1 / 2 (retrigger, legato, portamento, poly, unison) and the fix of the clock unstable with FM poly; not tested on the device"),
        "B3.31": ("Beta 3.31 — beta (= SC47.4): la Beta 3.30 + polifonía también en FM (4 voces FM entre MIDI 1 y MIDI 2, cada nota con sus operadores y su release); sin probar en el aparato",
                  "Beta 3.31 — beta (= SC47.4): Beta 3.30 + polyphony in FM too (4 FM voices between MIDI 1 and MIDI 2, each note with its own operators and release); not tested on the device"),
        "B3.30": ("Beta 3.30 — beta (= SC47.3): la Beta 3.29 + polifonía también con dos osciladores y en el VA-drum (cada golpe con su envolvente); sin probar en el aparato",
                  "Beta 3.30 — beta (= SC47.3): Beta 3.29 + polyphony with two oscillators and in the VA-drum too (each hit its own envelope); not tested on the device"),
        "B3.29": ("Beta 3.29 — beta (= SC47.2): la Beta 3.28 + el paso mantenido y un teclado externo (Advanced Setup pad 22) por el arpegiador, Shift + tecla = latch, y el arreglo de RC2.10; sin probar en el aparato",
                  "Beta 3.29 — beta (= SC47.2): Beta 3.28 + the held step and an external keyboard (Advanced Setup pad 22) through the arpeggiator, Shift + a key = latch, and RC2.10's fix; not tested on the device"),
        "B3.28": ("Beta 3.28 — beta (= SC47.1): la Beta 3.27 + un arreglo: el estéreo (modo muestra y granular) salía casi mono; sin probar en el aparato",
                  "Beta 3.28 — beta (= SC47.1): Beta 3.27 + a fix: the stereo (sample mode and granular) came out nearly mono; not tested on the device"),
        "B3.27": ("Beta 3.27 — beta (= SC47): la Beta 3.26 + polifonía del sinte propio de MIDI 1 / 2 (oscilador y modo muestra, 4 voces; Shift + pad 29); sin probar en el aparato",
                  "Beta 3.27 — beta (= SC47): Beta 3.26 + polyphony of the own synth of MIDI 1 / 2 (oscillator and sample mode, 4 voices; Shift + pad 29); not tested on the device"),
        "B3.26": ("Beta 3.26 — beta (= SC46.9): la Beta 3.25 + dos arreglos: la introducción manual de notas en MIDI 1 / 2 (no iba hasta pulsar Record) y el FM con clics tras instalar sin apagar; sin probar en el aparato",
                  "Beta 3.26 — beta (= SC46.9): Beta 3.25 + two fixes: manual note input on MIDI 1 / 2 (dead until Record was pressed) and the FM clicking after an install without a power cycle; not tested on the device"),
        "B3.25": ("Beta 3.25 — beta (= SC46.8): RC2.09 + lo de la Beta 3.24 (el motor FM mejorado, el modo muestra estéreo…) + el segundo sample del estéreo en el selector y la duración del más largo; sin probar en el aparato",
                  "Beta 3.25 — beta (= SC46.8): RC2.09 + what Beta 3.24 has (the improved FM engine, the stereo sample mode…) + the stereo's second sample in the picker and the longer length; not tested on the device"),
        "B3.24": ("Beta 3.24 — beta (= SC46.7): RC2.09 + lo de la Beta 3.23 (el motor FM mejorado…) + el modo muestra de MIDI 1 / 2 en estéreo; sin probar en el aparato",
                  "Beta 3.24 — beta (= SC46.7): RC2.09 + what Beta 3.23 has (the improved FM engine…) + the MIDI 1 / 2 sample mode in stereo; not tested on the device"),
        "B3.23": ("Beta 3.23 — beta (= SC46.6): RC2.09 + lo de la Beta 3.22 + el motor FM mejorado (arreglos, brillo, voces por algoritmo, algoritmos en los pads, desafinación fina) + Shift + pad de patch sin escucha; sin probar en el aparato",
                  "Beta 3.23 — beta (= SC46.6): RC2.09 + what Beta 3.22 has + the improved FM engine (fixes, brightness, a voice per algorithm, the algorithms on the pads, fine detune) + Shift + a patch pad without the audition; not tested on the device"),
        "B3.22": ("Beta 3.22 — beta (= SC46.5): RC2.09 + lo de la Beta 3.21 + el K7 de los drums a la izquierda = scan del inicio; sin probar en el aparato",
                  "Beta 3.22 — beta (= SC46.5): RC2.09 + what Beta 3.21 has + the drums' K7 to the left = start scan; not tested on the device"),
        "R208": ("RC2.08 — la versión candidata 2.08: RC2.06 + dos arreglos (la longitud fija de la vista Micro Step; un teclado externo toca el sinte propio de MIDI 1 / 2)",
                 "RC2.08 — release candidate 2.08: RC2.06 + two fixes (the Micro Step view's fixed length; an external keyboard plays the MIDI 1 / 2 own synth)"),
        "R208S": ("RC2.08S — versión más segura: RC2.08, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.08S — safer build: RC2.08, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.21": ("Beta 3.21 — beta (= SC46.4): RC2.08 + lo de la Beta 3.20 (modo GM de los drums, Jankó, pantalla de acordes…) + el DIN In mezclado en la salida USB; sin probar en el aparato",
                  "Beta 3.21 — beta (= SC46.4): RC2.08 + what Beta 3.20 has (GM mode of the drums, Jankó, chord screen…) + the DIN In merged into the USB out; not tested on the device"),
        "B3.20": ("Beta 3.20 — beta (= SC46.3): RC2.08 + lo de la Beta 3.17 + modo General MIDI de los drums, disposición Jankó, pantalla de acordes y el S&H del LFO a tempo arreglado; sin probar en el aparato",
                  "Beta 3.20 — beta (= SC46.3): RC2.08 + what Beta 3.17 has + General MIDI mode of the drums, Jankó layout, chord screen and the synced LFO's S&H fixed; not tested on the device"),
        "R206": ("RC2.06 — la versión candidata 2.06: RC2.05 + un arreglo (dos pads de la misma nota mantenidos a la vez ya no dejan la nota colgada)",
                 "RC2.06 — release candidate 2.06: RC2.05 + a fix (two pads of the same note held together no longer leave the note hanging)"),
        "R206S": ("RC2.06S — versión más segura: RC2.06, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.06S — safer build: RC2.06, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.15": ("Beta 3.15 — beta (= SC45.8): RC2.06 + lo de la Beta 3.14 (FM de 4 operadores…) + en el teclado partido, un botón de pista mantenido = sus knobs; sin probar en el aparato",
                  "Beta 3.15 — beta (= SC45.8): RC2.06 + what Beta 3.14 has (4-operator FM…) + on the split keyboard, a track button held = its knobs; not tested on the device"),
        "B3.17": ("Beta 3.17 — beta (= SC46): RC2.06 + lo de la Beta 3.15 + el sinte propio de MIDI 1 / 2 guardado con el proyecto + los destinos de la página 4 en los pads; sin probar en el aparato",
                  "Beta 3.17 — beta (= SC46): RC2.06 + what Beta 3.15 has + the MIDI 1 / 2 own synth saved with the project + the page 4 destinations on the pads; not tested on the device"),
        "R205": ("RC2.05 — la versión candidata 2.05: RC2.04 + un arreglo (cambiar la escala propia con el transporte en marcha ya no cuelga el aparato)",
                 "RC2.05 — release candidate 2.05: RC2.04 + a fix (changing the custom scale with the transport running no longer hangs the device)"),
        "R205S": ("RC2.05S — versión más segura: RC2.05, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.05S — safer build: RC2.05, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.14": ("Beta 3.14 — beta (= SC45.7): RC2.05 + lo de la Beta 3.12 + FM de 4 operadores en el sinte propio de MIDI 1 / 2 (16 algoritmos: clásicos, percusivos, campanas, cuerdas), sin probar en el aparato",
                  "Beta 3.14 — beta (= SC45.7): RC2.05 + what Beta 3.12 has + 4-operator FM in the MIDI 1 / 2 own synth (16 algorithms: classic, percussive, bells, strings), not tested on the device"),
        "R204": ("RC2.04 — la versión candidata 2.04: RC2.02 + arreglos (la cuenta atrás al tempo del proyecto, notas grabadas de más de 16 pasos sin cortar, sample mantenido + paso en el selector de samples)",
                 "RC2.04 — release candidate 2.04: RC2.02 + fixes (the count-in at the project tempo, recorded notes longer than 16 steps not cut, held sample + step in the sample picker)"),
        "R204S": ("RC2.04S — versión más segura: RC2.04, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.04S — safer build: RC2.04, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R202": ("RC2.02 — la versión candidata 2.02 (= SC44.3): RC2.01 + matriz de modulación del sinte propio de MIDI 1 / 2, teclado partido con cualquier par de pistas de notas, LFO con triángulo por defecto y sample & hold suavizado",
                 "RC2.02 — release candidate 2.02 (= SC44.3): RC2.01 + mod matrix of the MIDI 1 / 2 own synth, split keyboard with any pair of note tracks, LFO with a triangle by default and slewed sample & hold"),
        "R202S": ("RC2.02S — versión más segura: RC2.02, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.02S — safer build: RC2.02, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "R201": ("RC2.01 — la versión candidata 2.01 (= SC44.1): RC2 + el sample capturado antes del filtro master",
                 "RC2.01 — release candidate 2.01 (= SC44.1): RC2 + the captured sample before the master filter"),
        "R201S": ("RC2.01S — versión más segura: RC2.01, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                  "RC2.01S — safer build: RC2.01, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "B3.12": ("Beta 3.12 — beta (= SC45.5): RC2.04 + granular en estéreo, LFO a tempo, destinos de la página 4 y Record + paso, soltar la automatización por paso, fila de motores, banco de acordes, arpegiador en orden pulsado y con random-mutate, supersaw y triángulo exponencial. Funciones nuevas sin probar",
                  "Beta 3.12 — beta (= SC45.5): RC2.04 + stereo granular, tempo-synced LFO, page 4 destinations and Record + step, per-step automation release, engine row, chord bank, arpeggiator in pressed order and with random-mutate, supersaw and exponential triangle. New features not yet tested"),
        "B3.3": ("Beta 3.3 — beta (= SC44.6): RC2.02 + vista FX: Shift + Octave ▲ / ▼ = resonancia del filtro master de 16 en 16; Shift + pad 25 = filtro master apagado / encendido. Funciones nuevas sin probar",
                 "Beta 3.3 — beta (= SC44.6): RC2.02 + FX view: Shift + Octave ▲ / ▼ = master filter resonance in steps of 16; Shift + pad 25 = master filter off / on. New features not yet tested"),
        "B3.0": ("Beta 3.0 — beta (= SC44.3): RC2.01 + matriz de modulación del sinte propio de MIDI 1 / 2 (pad 6: K1-K8 = ocho fuentes, la posición del knob = destino y cantidad), teclado partido con cualquier par de pistas de notas, LFO con triángulo por defecto y sample & hold suavizado",
                 "Beta 3.0 — beta (= SC44.3): RC2.01 + mod matrix of the own synth of MIDI 1 / 2 (pad 6: K1-K8 = eight sources, the knob position = destination and amount), split keyboard with any pair of note tracks, LFO with triangle by default and smoothed sample & hold"),
        "RC2": ("RC2 — la versión candidata 2 (= Beta 1.30 / SC44): RC0.9 + todo lo de las betas 1.0-1.30",
                "RC2 — release candidate 2 (= Beta 1.30 / SC44): RC0.9 + everything of betas 1.0-1.30"),
        "RC2S": ("RC2S — versión más segura: RC2, pero nada del mod escribe ni borra ficheros en la SD ni en la memoria interna (esas funciones no hacen nada)",
                 "RC2S — safer build: RC2, but nothing of the mod writes or deletes files on the SD card or in the internal memory (those features do nothing)"),
        "RC0.9": ("RC0.9 — la versión completa: RC0.8 + el pack de la memoria interna, de solo lectura para el mod",
                  "RC0.9 — full version: RC0.8 + the internal memory pack, read only for the mod"),
        "RC0.9S": ("RC0.9S — versión más segura (= RC0.8S): nada del mod escribe ficheros en la SD ni en la memoria interna",
                   "RC0.9S — safer build (= RC0.8S): nothing of the mod writes files to the SD card or to the internal memory"),
        "B1.30": ("Beta 1.30 — beta (= SC44): Beta 1.29 + modo muestra del sinte propio de MIDI 1 / 2: un sample del pack a la altura de la nota, selector en la vista Note ampliada y sample flips por paso",
                  "Beta 1.30 — beta (= SC44): Beta 1.29 + sample mode of the own synth of MIDI 1 / 2: a pack sample at the note's pitch, a picker in the expanded Note view and sample flips per step"),
        "B1.29": ("Beta 1.29 — beta (= SC43.9): Beta 1.28 + seis formas del LFO del sinte propio (página 5, Shift + K8), el programa del DSP compactado",
                  "Beta 1.29 — beta (= SC43.9): Beta 1.28 + six LFO shapes for the own synth (page 5, Shift + K8), the DSP program compacted"),
        "B1.28": ("Beta 1.28 — beta (= SC43.8): Beta 1.27 + sidechain de drums con Synth 1 / 2 y MIDI 1 / 2, el sinte propio guardado entero al apagar",
                  "Beta 1.28 — beta (= SC43.8): Beta 1.27 + drum side-chain from Synth 1 / 2 and MIDI 1 / 2, the own synth fully saved over a power cycle"),
        "B1.27": ("Beta 1.27 — beta (= SC43.7): Beta 1.26 + pitch de drums continuo (K1) y cromático (pads) a la vez, el panorama de drums de vuelta, Clear + Drum, Shift + Play = cuantizar, arpegiador en MIDI 1 / 2",
                  "Beta 1.27 — beta (= SC43.7): Beta 1.26 + drum pitch continuous (K1) and chromatic (pads) together, the drums' pan back, Clear + Drum, Shift + Play = quantize, arpeggiator on MIDI 1 / 2"),
        "B1.26": ("Beta 1.26 — beta (= SC43.6): Beta 1.25 + modo cue en el Mixer (mezcla mono a la izquierda, cue a la derecha), la vista cromática de drums graba por paso",
                  "Beta 1.26 — beta (= SC43.6): Beta 1.25 + cue mode in the Mixer (mono mix on the left, cue on the right), the drums' chromatic view records per step"),
        "B1.25": ("Beta 1.25 — beta (= SC43.5): Beta 1.24 + pitch de drums cromático (K1) y continuo de stock (Shift + K6), Clear + Synth = macros del patch",
                  "Beta 1.25 — beta (= SC43.5): Beta 1.24 + drum pitch chromatic (K1) and the stock continuous one (Shift + K6), Clear + Synth = the patch's macros"),
        "B1.24": ("Beta 1.24 — beta (= SC43.4): Beta 1.23 + sidechain disparado por patrones de Synth / MIDI, mute al compás siguiente, Clear + botón de drum, step-drummer bipolar",
                  "Beta 1.24 — beta (= SC43.4): Beta 1.23 + sidechain triggered by Synth / MIDI patterns, mute on the next bar, Clear + drum button, bipolar step-drummer"),
        "B1.23": ("Beta 1.23 — beta (= SC43.3): Beta 1.22 + step-drummer de MIDI: cada knob desde el punto sin modulación de su destino, con el LED según la cantidad",
                  "Beta 1.23 — beta (= SC43.3): Beta 1.22 + MIDI step-drummer: each knob from its destination's point of no modulation, the LED showing the amount"),
        "B1.22": ("Beta 1.22 — beta (= SC43.2): Beta 1.21 + arreglo: con el arpegiador, los acordes se graban enteros en todo el patrón",
                  "Beta 1.22 — beta (= SC43.2): Beta 1.21 + fix: with the arpeggiator, chords are recorded whole across the pattern"),
        "B1.21": ("Beta 1.21 — beta (= SC43.1): Beta 1.20 + arreglo: los golpes de los rollers y del arpegio de drums con el transporte parado ya no dejan sus cuadros en blanco ni la nota MIDI colgada",
                  "Beta 1.21 — beta (= SC43.1): Beta 1.20 + fix: the drum rollers' and drum arpeggio's hits with the transport stopped no longer leave their boxes white or the MIDI note hanging"),
        "B1.20": ("Beta 1.20 — beta (= SC43): Beta 1.19 + frecuencia, dinámicas y random-mutate del sample en los drums, y los golpes grabados por rollers / arpegio ya no se pierden",
                  "Beta 1.20 — beta (= SC43): Beta 1.19 + frequency, dynamics and sample random-mutate on the drums, and hits recorded by rollers / arpeggio are no longer lost"),
        "B1.19": ("Beta 1.19 — beta (= SC42.9): Beta 1.18 + el arpegio de los drums se graba con Record",
                  "Beta 1.19 — beta (= SC42.9): Beta 1.18 + the drums' arpeggio recorded with Record"),
        "B1.18": ("Beta 1.18 — beta (= SC42.8): Beta 1.17 + el arpegiador de los drums (salta entre los samples mantenidos en la vista Preset)",
                  "Beta 1.18 — beta (= SC42.8): Beta 1.17 + the drums' arpeggiator (it jumps between the samples held in the Preset view)"),
        "B1.17": ("Beta 1.17 — beta (= SC42.7): Beta 1.16 + step-drummer desde 0 y transposición más gruesa, toggles de la vista Micro Step, rollers con el transporte parado",
                  "Beta 1.17 — beta (= SC42.7): Beta 1.16 + step-drummer from 0 and a coarser transposition, the Micro Step view's toggles, rollers with the transport stopped"),
        "B1.16": ("Beta 1.16 — beta (= SC42.6): Beta 1.3 + arpegiador, escala propia, metrónomo con cuenta atrás, gate por pulsación y longitud fija, rollers de drums, página 2 y toggle pitch-vel del step-drummer, sidechain de drums con knobs, canales de Program Change, sin el stutter del delay",
                  "Beta 1.16 — beta (= SC42.6): Beta 1.3 + arpeggiator, custom scale, metronome with count-in, gate by holding and fixed length, drum rollers, the step-drummer's page 2 and pitch-vel toggle, drum sidechain on the knobs, Program Change channels, no delay stutter"),
        "B1.3": ("Beta 1.3 — beta (= SC41.3): Beta 1.2 + el pack de la memoria interna, de solo lectura para el mod",
                 "Beta 1.3 — beta (= SC41.3): Beta 1.2 + the internal memory pack, read only for the mod"),
        "RC0.8": ("RC0.8 — la versión completa: RC0.7 + un arreglo (los knobs de pitch del step-drummer conservan su valor)",
                  "RC0.8 — full version: RC0.7 + one fix (the pitch knobs of the step-drummer keep their value)"),
        "RC0.8S": ("RC0.8S — versión más segura (= RC0.7S + el arreglo de RC0.8): nada del mod escribe ficheros en la SD",
                   "RC0.8S — safer build (= RC0.7S + the RC0.8 fix): nothing of the mod writes files to the SD card"),
        "B1.2": ("Beta 1.2 — beta (= SC41.2): Beta 1.1 + una regla de cadena fuera de rango ya no lee fuera de la memoria",
                 "Beta 1.2 — beta (= SC41.2): Beta 1.1 + a chain rule out of range no longer reads outside the memory"),
        "B1.1": ("Beta 1.1 — beta (= SC41.1): Beta 1.0 + los arreglos de RC0.8, la vista Master FX ya no pisa el estado de otras funciones, valor random del secuenciador de efectos",
                 "Beta 1.1 — beta (= SC41.1): Beta 1.0 + the RC0.8 fix, the Master FX view no longer overwrites the state of other features, random value of the FX sequencer"),
        "RC0.7": ("RC0.7 — la versión completa: RC0.6 + dos arreglos (el step-drummer y el secuenciador de efectos siguen el patrón de su propia pista; knob selector del secuenciador de efectos más lento)",
                  "RC0.7 — full version: RC0.6 + two fixes (the step-drummer and the FX sequencer follow the pattern of their own track; slower selector knob of the FX sequencer)"),
        "RC0.7S": ("RC0.7S — versión más segura (= RC0.6S + los arreglos de RC0.7): nada del mod escribe ficheros en la SD",
                   "RC0.7S — safer build (= RC0.6S + the RC0.7 fixes): nothing of the mod writes files to the SD card"),
        "B1.0": ("Beta 1.0 — beta (= SC40.9): RC0.7 + cadenas de patrones y escenas, Nudge y órdenes fractal / deconstruido, frecuencia y dinámicas por paso, gesto mecánico, Master FX por sesión, knobs de sidechain y compresor, patches propios entre packs y lo de las betas anteriores",
                 "Beta 1.0 — beta (= SC40.9): RC0.7 + pattern chains and scenes, Nudge and the fractal / deconstructed orders, step frequency and dynamics, mechanical gesture, Master FX per session, side-chain and compressor knobs, own-synth patches between packs and what the earlier betas had"),
        "RC0.6": ("RC0.6 — la versión completa: RC0.5 + dos arreglos (el LFO del Auto-Filter y del Phaser arranca al activar el efecto; el blanco tenue de Clear ya no pulsa)",
                  "RC0.6 — full version: RC0.5 + two fixes (the LFO of the Auto-Filter and of the Phaser starts when the effect comes on; the dim white of Clear no longer pulses)"),
        "RC0.6S": ("RC0.6S — versión más segura (= RC0.5S + los arreglos de RC0.6): nada del mod escribe ficheros en la SD",
                   "RC0.6S — safer build (= RC0.5S + the RC0.6 fixes): nothing of the mod writes files to the SD card"),
        "RC0.5": ("RC0.5 — la versión completa: RC0.4 + el sample capturado pasa por los efectos de Master FX (la captura ya no los graba)",
                  "RC0.5 — full version: RC0.4 + the captured sample goes through the Master FX effects (the capture no longer records them)"),
        "RC0.5S": ("RC0.5S — versión más segura (= RC0.4S + el arreglo de RC0.5): nada del mod escribe ficheros en la SD",
                   "RC0.5S — safer build (= RC0.4S + the RC0.5 fix): nothing of the mod writes files to the SD card"),
        "BETA5": ("BETA5 — beta, sin probar en el aparato (= SC39.6): BETA4 + copiar proyectos a otro hueco o a otro pack, knobs de tipo en colores",
                  "BETA5 — beta, not tested on the device (= SC39.6): BETA4 + copying projects to another slot or another pack, type knobs as colours"),
        "BETA4": ("BETA4 — beta, sin probar en el aparato (= SC39.4): BETA3 + guardar el patch del sinte en el pack, destinos de los macro knobs, gestos nuevos de los patches del sinte propio",
                  "BETA4 — beta, not tested on the device (= SC39.4): BETA3 + saving the synth’s patch into the pack, macro knob destinations, new gestures for the own-synth patches"),
        "BETA3": ("BETA3 — beta, sin probar en el aparato (= SC39.2): RC0.5 + lo de BETA2 (patches del sinte propio de MIDI 1 / 2, Clear + pad de página, selector de fuente del granular, random-mutate, teclado partido…)",
                  "BETA3 — beta, not tested on the device (= SC39.2): RC0.5 + what BETA2 has (patches of the MIDI 1 / 2 own synth, Clear + page pad, granular source selector, random-mutate, split keyboard…)"),
        "RC0.4": ("RC0.4 — la versión completa: RC0.3 + arreglos (captura armada desde el primer pulso de Play, Shift + pad 7 = bucle enganchado, Duplicate entre packs a huecos vacíos, Clear blanco fijo en la vista de packs)",
                  "RC0.4 — full version: RC0.3 + fixes (armed capture from the first beat of Play, Shift + pad 7 = latched loop, Duplicate between packs to empty slots, Clear steady white in the packs view)"),
        "RC0.4S": ("RC0.4S — versión más segura (= RC0.3S + los arreglos de RC0.4 fuera de la SD): nada del mod escribe ficheros en la SD",
                   "RC0.4S — safer build (= RC0.3S + the RC0.4 fixes outside the SD card): nothing of the mod writes files to the SD card"),
        "BETA2": ("BETA2 — beta (= SC39.1): BETA1 + patches del sinte propio de MIDI 1 / 2 (64 huecos en el pack), Clear + pad de página, selector de fuente del granular",
                  "BETA2 — beta (= SC39.1): BETA1 + patches of the MIDI 1 / 2 own synth (64 slots in the pack), Clear + page pad, granular source selector"),
        "BETA1": ("BETA1 — beta (= SC39): BETA0 + random-mutate por paso (fila 4 de la vista de probabilidad), teclado partido Synth 1 + Synth 2, patches de sinte por modo de voz",
                  "BETA1 — beta (= SC39): BETA0 + random-mutate per step (row 4 of the probability view), split keyboard Synth 1 + Synth 2, synth patches by voice mode"),
        "BETA0": ("BETA0 — beta, sin probar en el aparato (= SC38.7): RC0.4 + stretch del granular, MIDI Thru Merge / Filter, Clear + pad 27 = valores iniciales del motor",
                  "BETA0 — beta, not tested on the device (= SC38.7): RC0.4 + granular stretch, MIDI Thru Merge / Filter, Clear + pad 27 = engine initial values"),
        "RC0.3": ("RC0.3 — la versión completa (= SC38): RC0.2 + Shift + knob en el Mixer (nivel 100 / 0), Clear + knob en Master FX, Clear + pad para sustituir un drum por la captura, copias entre packs en su sitio y arreglos",
                  "RC0.3 — full version (= SC38): RC0.2 + Shift + knob in the Mixer (level 100 / 0), Clear + knob in Master FX, Clear + pad to replace a drum with the capture, copies between packs in place and fixes"),
        "RC0.3S": ("RC0.3S — versión más segura (= RC0.2S + lo de RC0.3 fuera de la SD): nada del mod escribe ficheros en la SD",
                   "RC0.3S — safer build (= RC0.2S + what RC0.3 adds outside the SD card): nothing of the mod writes files to the SD card"),
        "RC0.2": ("RC0.2 — la versión completa (= SC37.5): RC0.1 + sobrecarga simulada en el Glitch (K4 arriba) y LED de Clear al borrar packs",
                  "RC0.2 — full version (= SC37.5): RC0.1 + simulated overload in the Glitch (K4 up) and the Clear LED when deleting packs"),
        "RC0.2S": ("RC0.2S — versión más segura (= RC0.1S + la sobrecarga del Glitch): nada del mod escribe ficheros en la SD",
                   "RC0.2S — safer build (= RC0.1S + the Glitch overload): nothing of the mod writes files to the SD card"),
        "RC0.1": ("RC0.1 — la versión completa (= SC37.4): RC0 + Duplicate en la Preset de sinte, copiar samples y patches entre packs, cambio de motor sin clic, dos Glitch independientes",
                  "RC0.1 — full version (= SC37.4): RC0 + Duplicate in the synth Preset view, copy samples and patches between packs, engine change without a click, two independent Glitches"),
        "RC0.1S": ("RC0.1S — versión más segura (= RC0S + lo de SC37.4 fuera de la SD): nada del mod escribe ficheros en la SD",
                   "RC0.1S — safer build (= RC0S + what SC37.4 adds outside the SD card): nothing of the mod writes files to the SD card"),
        "RC0": ("RC0 — la versión completa (= SC36.2): sinte granular, Glitch, secuenciador de efectos, gestión del pack en la SD",
                "RC0 — full version (= SC36.2): granular synth, Glitch, FX sequencer, pack management on the SD card"),
        "RC0S": ("RC0S — versión más segura (= SC362S): nada del mod escribe ficheros en la SD",
                 "RC0S — safer build (= SC362S): nothing of the mod writes files to the SD card")}

# 2026-11-03 (the user: «publica sólo la última RC y las betas posteriores. el nombre y su descripción no pueden superar 50 caracteres»): the
# installer's list; a label (name + description) at most 50 characters.
DESC["R408"] = ("RC4.08 — versión candidata actual", "RC4.08 — current release candidate")
DESC["R408S"] = ("RC4.08S — sin escrituras propias en la SD", "RC4.08S — no own writes to the SD card")
DESC["B5.28"] = ("Beta 5.28 — osciladores, wavetable, sync", "Beta 5.28 — oscillators, wavetable, sync")
DESC["B5.29"] = ("Beta 5.29 — ganancia de entrada, páginas, colores", "Beta 5.29 — input gain, pages, colours")
DESC["B5.32"] = ("Beta 5.32 — sub y ruido, vista de flip", "Beta 5.32 — sub and noise, flip view")
DESC["B5.33"] = ("Beta 5.33 — más instrumentos FM: pianos, cuerdas", "Beta 5.33 — more FM instruments: pianos, strings")
DESC["R410"] = ("RC4.10 — versión candidata actual", "RC4.10 — current release candidate")
DESC["R410S"] = ("RC4.10S — sin escrituras propias en la SD", "RC4.10S — no own writes to the SD card")
DESC["B5.38"] = ("Beta 5.38 — morph de patches, color por categoría", "Beta 5.38 — patch morph, colours by category")
assert all(len(t) <= 50 for k in ("R410", "R410S", "B5.38") for t in DESC[k])
DESC["B5.40"] = ("Beta 5.40 — morph de patches, color por categoría", "Beta 5.40 — patch morph, colours by category")
assert all(len(t) <= 50 for t in DESC["B5.40"])
DESC["R411"] = ("RC4.11 — versión candidata actual", "RC4.11 — current release candidate")
DESC["R411S"] = ("RC4.11S — sin escrituras propias en la SD", "RC4.11S — no own writes to the SD card")
DESC["B5.41"] = ("Beta 5.41 — morph, colores, carga de patches ágil", "Beta 5.41 — morph, colours, quicker patch loads")
DESC["B5.48"] = ("Beta 5.48 — mapa del algoritmo FM, pattern mutate", "Beta 5.48 — FM algorithm map, pattern mutate")
DESC["B5.51"] = ("Beta 5.51 — morph de 4, morph lento, caja negra", "Beta 5.51 — 4-patch morph, slow morph, black box")
DESC["B5.56"] = ("Beta 5.56 — retener knob, arreglo del morph", "Beta 5.56 — knob hold, morph fix")
DESC["ALPHA7"] = ("Alpha 7 — experimental: carriles y cadenas", "Alpha 7 — experimental: lanes and chains")
DESC["A7.01"] = ("Alpha 7.01 — experimental, aviso de la caja negra", "Alpha 7.01 — experimental, black box notice")
DESC["A7.04"] = ("Alpha 7.04 — caché, overdub, arreglos", "Alpha 7.04 — cache, overdub, fixes")
DESC["A7.08"] = ("Alpha 7.08 — secuenciador de pasos en Master FX", "Alpha 7.08 — Master FX step sequencer")
DESC["A7.08b"] = ("Alpha 7.08b — pasos en Master FX, sample amarillo", "Alpha 7.08b — Master FX step seq, sample yellow")
DESC["A7.09"] = ("Alpha 7.09 — pasos en Master FX, algoritmos en pad 8", "Alpha 7.09 — Master FX steps, FM algorithms on pad 8")
DESC["A7PROT"] = ("A7PROT — prototipo: solo y mute flip del Mixer", "A7PROT — prototype: Mixer solo group, mute flip")
DESC["R416"] = ("RC4.16 — versión candidata actual", "RC4.16 — current release candidate")
DESC["R417"] = ("RC4.17 — versión candidata actual", "RC4.17 — current release candidate")
DESC["R417S"] = ("RC4.17S — sin escrituras propias en la SD", "RC4.17S — no own writes to the SD card")
DESC["R419"] = ("RC4.19 — versión candidata actual", "RC4.19 — current release candidate")
DESC["R419S"] = ("RC4.19S — sin escrituras propias en la SD", "RC4.19S — no own writes to the SD card")
DESC["A7.13"] = ("Alpha 7.13 — experimental, sin probar", "Alpha 7.13 — experimental, untested")
DESC["R420"] = ("RC4.20 — versión candidata actual", "RC4.20 — current release candidate")
DESC["R420S"] = ("RC4.20S — sin escrituras propias en la SD", "RC4.20S — no own writes to the SD card")
DESC["A7.14"] = ("Alpha 7.14 — experimental, sin probar", "Alpha 7.14 — experimental, untested")
DESC["R421"] = ("RC4.21 — versión candidata actual", "RC4.21 — current release candidate")
DESC["R421S"] = ("RC4.21S — sin escrituras propias en la SD", "RC4.21S — no own writes to the SD card")
DESC["A7.16"] = ("Alpha 7.16 — experimental, sin probar", "Alpha 7.16 — experimental, untested")
DESC["A7.18"] = ("Alpha 7.18 — experimental", "Alpha 7.18 — experimental")
DESC["A7.22"] = ("Alpha 7.22 — experimental", "Alpha 7.22 — experimental")
DESC["R422"] = ("RC4.22 — versión candidata actual", "RC4.22 — current release candidate")
DESC["R422S"] = ("RC4.22S — sin escrituras propias en la SD", "RC4.22S — no own writes to the SD card")
DESC["A7.27"] = ("Alpha 7.27 — experimental", "Alpha 7.27 — experimental")
DESC["A7.37"] = ("Alpha 7.37 — experimental", "Alpha 7.37 — experimental")
DESC["R423"] = ("RC4.23 — versión candidata actual", "RC4.23 — current release candidate")
DESC["R423S"] = ("RC4.23S — sin escrituras propias en la SD", "RC4.23S — no own writes to the SD card")
DESC["A7.52"] = ("Alpha 7.52 — dos destinos en Macros 2", "Alpha 7.52 — two destinations on Macros 2")
DESC["A7.51"] = ("Alpha 7.51 — páginas de sinte, colores por familia", "Alpha 7.51 — synth pages, colour families")
DESC["A7.48"] = ("Alpha 7.48 — solo del Mixer, macros página 2", "Alpha 7.48 — Mixer solo, macro view page 2")
DESC["R416S"] = ("RC4.16S — sin escrituras propias en la SD", "RC4.16S — no own writes to the SD card")
DESC["RC6"] = ("RC6 — versión candidata anterior", "RC6 — the previous release candidate")
DESC["R601"] = ("RC6.01 — versión candidata actual", "RC6.01 — current release candidate")
DESC["R601S"] = ("RC6.01S — sin escrituras propias en la SD", "RC6.01S — no own writes to the SD card")
DESC["RC6S"] = ("RC6S — sin escrituras propias en la SD", "RC6S — no own writes to the SD card")
DESC["B7.60"] = ("Beta 7.60 — 128 samples por pack", "Beta 7.60 — 128 samples per pack")
assert all(len(t) <= 50 for t in DESC["B7.60"])
assert all(len(t) <= 50 for k in ("RC6", "RC6S", "R601", "R601S") for t in DESC[k])
assert all(len(t) <= 50 for k in ("R411", "R411S", "B5.41", "B5.48", "B5.51", "B5.56", "ALPHA7", "A7.01") for t in DESC[k])
assert all(len(t) <= 50 for t in DESC["B5.33"])
assert all(len(t) <= 50 for t in DESC["B5.32"])
assert all(len(t) <= 50 for t in DESC["B5.29"])
assert all(len(t) <= 50 for k in ("R408", "R408S", "B5.28") for t in DESC[k])
DESC["B5.16"] = ("Beta 5.16 — velocity global, el bucle sigue", "Beta 5.16 — global velocity, loop carries over")
DESC["B5.25"] = ("Beta 5.25 — FM de 8 operadores, wavetable", "Beta 5.25 — 8-operator FM, wavetable")
DESC["B5.12"] = ("Beta 5.12 — solo flip y dinámicas del mutate", "Beta 5.12 — solo flip, mutate dynamics")
DESC["R407"] = ("RC4.07 — versión candidata actual", "RC4.07 — current release candidate")
DESC["R407S"] = ("RC4.07S — sin escrituras propias en la SD", "RC4.07S — no own writes to the SD card")
DESC["B5.11"] = ("Beta 5.11 — programas del DSP comprimidos", "Beta 5.11 — DSP programs compressed")
DESC["B5.10"] = ("Beta 5.10 — pads del mutate de drums", "Beta 5.10 — drums’ mutate pads redone")
DESC["B5.9"] = ("Beta 5.9 — solo, acorde inverso, rollers", "Beta 5.9 — solo, inverse chord, rollers")
assert all(len(t) <= 50 for k in ("B5.25", "B5.16", "B5.12", "R407", "R407S", "B5.11", "B5.10", "B5.9") for t in DESC[k])


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CIRCUIT-HACKS RC Uploader</title>
<style>
  :root { --bg:#111317; --panel:#1a1d23; --line:#2b2f38; --ink:#e8e9ec; --dim:#9aa0ab; --ok:#7ee787; --warn:#ffb86b; --bad:#ff7b72; --acc:#79c0ff; }
  * { box-sizing:border-box; }
  body { margin:0; padding:24px 16px 64px; background:var(--bg); color:var(--ink); font:15px/1.55 system-ui,"Segoe UI",sans-serif; }
  main { max-width:760px; margin:0 auto; }
  h1 { font-size:1.4rem; margin:0 0 4px; }
  .sub { color:var(--dim); margin:0 0 20px; }
  section { background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:14px 16px; margin-bottom:12px; }
  h2 { font-size:.8rem; letter-spacing:.08em; text-transform:uppercase; color:var(--dim); margin:0 0 10px; }
  button { font:inherit; font-weight:600; background:var(--acc); color:#0b0d10; border:0; border-radius:7px; padding:8px 14px; cursor:pointer; }
  button:disabled { background:#363b45; color:#7c838f; cursor:not-allowed; }
  select, input[type=file] { font:inherit; color:var(--ink); background:#0f1114; border:1px solid var(--line); border-radius:7px; padding:6px; width:100%; }
  .row { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
  .mono { font-family:ui-monospace,Consolas,monospace; font-size:.82rem; word-break:break-all; }
  .ok { color:var(--ok); } .bad { color:var(--bad); } .warn { color:var(--warn); }
  #log { height:220px; overflow:auto; background:#0b0d10; border:1px solid var(--line); border-radius:7px; padding:8px; white-space:pre-wrap; }
  progress { width:100%; height:14px; }
  ol { margin:0; padding-left:20px; } a { color:var(--acc); }
  .note { border-left:4px solid var(--warn); padding-left:10px; }
  .sub-steps { margin:4px 0 0; }
  html[lang="es"] .en, html[lang="en"] .es { display:none !important; }
  .top { display:flex; justify-content:space-between; align-items:baseline; gap:12px; flex-wrap:wrap; }
  .lang { display:flex; gap:4px; }
  .lang button { font-size:.8rem; padding:4px 10px; background:#2b2f38; color:var(--ink); }
  .lang button.on { background:var(--acc); color:#0b0d10; }
</style>
</head>
<body>
<main>
  <div class="top"><h1>CIRCUIT-HACKS · RC Uploader</h1>
    <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="es">Español</button><button type="button" data-lang="en">English</button></div></div>
  <p class="sub"><span class="es">Parchea en tu navegador el firmware oficial del Circuit Tracks con el mod CIRCUIT-HACKS (__VERSIONS__) y lo envía al aparato. Esta página no contiene código de Novation: solo el trabajo del mod.</span><span class="en">Patches the official Circuit Tracks firmware with the CIRCUIT-HACKS mod (__VERSIONS__) in your browser and sends it to the device. This page contains no Novation code: only the mod’s own work.</span></p>

  <section>
    <h2><span class="es">Antes de empezar</span><span class="en">Before you start</span></h2>
    <ol>
      <li class="note"><span class="es"><b>Haz una copia de seguridad de la tarjeta SD</b> (proyectos, packs y samples) y no trabajes con proyectos importantes mientras pruebas el mod. No se han reportado fallos, pero las versiones están en prueba. Si no quieres arriesgar la SD, elige __SAFER__.</span><span class="en"><b>Back up the SD card</b> (projects, packs and samples) and do not work on important projects while you test the mod. No failures have been reported, but the versions are being tested. If you do not want to risk the card, pick __SAFER__.</span></li>
      <li><span class="es">Descarga el firmware oficial <b>Circuit Tracks 1.2.1 (build 4486)</b> desde Novation: <a href="https://components.novationmusic.com/api/v2/firmwares/168/file" target="_blank" rel="noopener">circuittracks-firmware-4486.syx</a> (descarga directa de Novation Components: el navegador guarda el <code>.syx</code>, 432 961 bytes). Novation Components: <a href="https://components.novationmusic.com/" target="_blank" rel="noopener">components.novationmusic.com</a>.</span><span class="en">Download the official <b>Circuit Tracks 1.2.1 (build 4486)</b> firmware from Novation: <a href="https://components.novationmusic.com/api/v2/firmwares/168/file" target="_blank" rel="noopener">circuittracks-firmware-4486.syx</a> (Novation Components’ direct download: the browser saves the <code>.syx</code>, 432,961 bytes). Novation Components: <a href="https://components.novationmusic.com/" target="_blank" rel="noopener">components.novationmusic.com</a>.</span></li>
      <li><span class="es">Cierra Novation Components y cualquier DAW o programa MIDI (en Windows, un puerto MIDI solo lo puede abrir una aplicación).</span><span class="en">Close Novation Components and any DAW or MIDI program (on Windows a MIDI port can only be opened by one application).</span></li>
      <li class="note"><span class="es">Conecta el Circuit Tracks por USB y <b>enciéndelo en modo bootloader: mantén Scales + Preset + Note al encenderlo</b>. No lo desconectes durante el envío. <b>Nunca envíes un firmware al aparato encendido de forma normal</b>: con el firmware en marcha, la instalación comparte la memoria interna con el disco USB y puede escribir sobre él (se pierde el pack 0 y los ajustes). Esta página solo envía en modo bootloader.</span><span class="en">Connect the Circuit Tracks over USB and <b>power it on in bootloader mode: hold Scales + Preset + Note while switching it on</b>. Do not disconnect it while sending. <b>Never send a firmware to a normally running unit</b>: with the firmware running, the install shares the internal memory with the USB drive and can write over it (pack 0 and the settings are lost). This page only sends in bootloader mode.</span></li>
      <li><span class="es">Usa Chrome o Edge (Web MIDI con SysEx).</span><span class="en">Use Chrome or Edge (Web MIDI with SysEx).</span></li>
      <li class="note"><span class="es"><b>Banco de patches Hacks</b>: 64 sonidos para el sinte propio de MIDI 1 / 2 (bajos, solos, pads, teclas, plucks, metales y campanas, percusión, efectos), cada uno con sus knobs de la página 4 y su matriz de modulación, ordenados como las 4 páginas de un pack. Instálalos con la <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">app de la tarjeta</a> (pestaña <b>Parches</b> → <b>Banco y sonidos de partida…</b> → <i>Banco Hacks</i>): en uno, varios o todos los packs, sustituyendo los huecos ocupados o sin sobrescribir tus parches; o descárgalos de <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/bank" target="_blank" rel="noopener">docs/bank</a>.</span><span class="en"><b>Hacks patch bank</b>: 64 sounds for the own synth of MIDI 1 / 2 (basses, leads, pads, keys, plucks, brass and bells, drums, effects), each with its page-4 knobs and its mod matrix, laid out as a pack's 4 pages. Install them with the <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">card app</a> (<b>Patches</b> tab → <b>Bank and starter sounds…</b> → <i>Hacks bank</i>): into one, several or all the packs, replacing the slots in use or without overwriting your patches; or download them from <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/bank" target="_blank" rel="noopener">docs/bank</a>.</span></li>
      <li class="note"><span class="es"><b>Los sonidos de partida del FM ya no van en el firmware</b> (desde la Beta 5.58): los 48 instrumentos del FM de 8 operadores y 33 sonidos clásicos están en la <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">app de la tarjeta</a> (pestaña <b>Parches</b> → <b>Banco y sonidos de partida…</b>: los sube a los huecos de parches custom de uno o varios packs) y como ficheros en <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches" target="_blank" rel="noopener">docs/patches</a>.</span><span class="en"><b>The FM starter sounds are no longer in the firmware</b> (since Beta 5.58): the 48 instruments of the 8-operator FM and 33 classic sounds live in the <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">card app</a> (<b>Patches</b> tab → <b>Bank and starter sounds…</b>: it uploads them into the custom-patch slots of one or several packs) and as files in <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/tree/main/docs/patches" target="_blank" rel="noopener">docs/patches</a>.</span></li>
      <li class="note"><div class="es"><b>Caja negra: qué hacer si algo falla</b> (Beta 5.51 y posteriores). El aparato guarda en su memoria lo que pasó, pero <b>esa memoria se borra al apagarlo</b>: <b>no lo apagues ni lo desenchufes antes de conectarlo por USB y guardar el registro</b> (un reinicio no lo borra; apagarlo, sí).<ul><li><b>Save parpadeando en violeta = hay un registro esperando</b>: desde la Alpha 7.01 parpadea hasta que vacías la caja negra con la app (en las versiones anteriores, solo unos 30 s tras un reinicio). Aparece si el aparato se colgó o se reinició solo, y si se saltó un valor (abajo).</li><li><b>Valor saltado</b> (Alpha 7 y posteriores): si un paso tiene un valor que la vista de probabilidad o la barra de velocity de un drum no pueden dibujar, la vista se lo salta (antes, el aparato se reiniciaba) y la caja negra guarda ese valor y los botones, pads y knobs que tocaste antes. El aparato sigue funcionando y <b>Save empieza a parpadear en violeta</b> (Alpha 7.01; en la Alpha 7 no se ve ninguna luz).</li><li>Conéctalo por USB, abre la <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">app</a> (vista <b>Hacks</b> → <b>Caja negra…</b>): dice qué se guardó («fallo del procesador», «bloqueo» o «valor saltado» con el valor). Guárdalo con <b>Guardar…</b> y luego pulsa <b>Vaciar</b>: solo se guarda el primer suceso hasta vaciarla.</li></ul><b>Por favor, adjunta el registro a tu informe</b> (issue en GitHub o mensaje): es lo que permite encontrar el fallo.</div><div class="en"><b>Black box: what to do if something goes wrong</b> (Beta 5.51 and later). The device keeps a record of what happened in its memory, but <b>that memory is cleared when it is switched off</b>: <b>do not switch it off or unplug it before connecting it by USB and saving the record</b> (a restart keeps it; switching off does not).<ul><li><b>Save blinking violet = a record is waiting</b>: since Alpha 7.01 it blinks until you clear the black box in the app (in earlier versions, only for about 30 s after a restart). It shows when the device hung or restarted by itself, and when a value was skipped (below).</li><li><b>Skipped value</b> (Alpha 7 and later): if a step holds a value that the probability view or a drum's velocity bar cannot draw, the view skips it (before, the device restarted) and the black box keeps that value and the buttons, pads and knobs you used before it. The device keeps working and <b>Save starts blinking violet</b> (Alpha 7.01; Alpha 7 shows no light).</li><li>Connect it by USB, open the <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">app</a> (<b>Hacks</b> view → <b>Black box…</b>): it says what was recorded («processor fault», «lock-up» or «skipped value» with the value). Save it with <b>Save…</b>, then press <b>Clear</b>: only the first event is kept until it is cleared.</li></ul><b>Please add the record to your report</b> (GitHub issue or message): it is what lets us find the bug.</div></li>
      <li class="note"><div class="es"><b>En caso de brick</b> (el aparato no arranca):<ol class="sub-steps"><li>Desconéctalo de la corriente.</li><li>Pulsa el botón de apagado 15-30 s.</li><li>Mantén <b>Scales + Preset + Note</b> mientras lo enciendes.</li><li>Sube la última versión estable o el firmware de stock («Oficial») a través de esta misma página.</li></ol></div><div class="en"><b>If the device is bricked</b> (it does not start):<ol class="sub-steps"><li>Unplug it from power.</li><li>Press the power button for 15-30 s.</li><li>Hold <b>Scales + Preset + Note</b> while you power it on.</li><li>Send the latest stable version or the stock firmware (“Official”) with this same page.</li></ol></div></li>
    </ol>
  </section>

  <section>
    <h2><span class="es">1 · Firmware oficial</span><span class="en">1 · Official firmware</span></h2>
    <input type="file" id="file" accept=".syx,.bin">
    <div id="fileInfo" class="mono" style="margin-top:8px"></div>
  </section>

  <section>
    <h2><span class="es">2 · Versión</span><span class="en">2 · Version</span></h2>
    <select id="ver"></select>
    <p><a href="#" id="chk"><span class="es">Buscar versiones nuevas</span><span class="en">Check for new builds</span></a> <span id="chkInfo"></span></p>
    <div id="verInfo" class="mono" style="margin-top:8px"></div>
    <label id="ackRow" class="row" style="margin-top:10px;align-items:flex-start;display:none"><input type="checkbox" id="ack" style="margin-top:3px"><span><span class="es">He copiado los datos de la tarjeta microSD a otro almacenamiento y no usaré la memoria interna de Circuit para guardar proyectos.</span><span class="en">I have copied the data of the microSD card to another storage and I will not use the Circuit’s internal memory to save projects.</span></span></label>
    <div id="alphaRow" class="note" style="margin-top:10px;display:none"><div class="es"><b>Aviso.</b> Es posible que Alpha 7 contenga errores. Necesitamos más información para identificarlos. <b>Si en algún momento durante el uso tu botón Save parpadea en color violeta, no apagues tu dispositivo.</b> Conéctalo por USB a tu PC, abre la <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">aplicación</a> y entra en el apartado blackbox (vista <b>Hacks</b> → <b>Caja negra…</b>). Luego pulsa Save (<b>Guardar…</b>) en la app y <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/issues" target="_blank" rel="noopener">mándanoslo</a>. Tu ayuda es necesaria para mejorar.</div><div class="en"><b>Notice.</b> Alpha 7 may contain bugs. We need more information to identify them. <b>If at any time while using it your Save button blinks violet, do not switch your device off.</b> Connect it by USB to your PC, open the <a href="https://ghillermo.github.io/CIRCUIT-HACKS-RC/app.html" target="_blank" rel="noopener">app</a> and go to the black box section (<b>Hacks</b> view → <b>Black box…</b>). Then press <b>Save…</b> in the app and <a href="https://github.com/Ghillermo/CIRCUIT-HACKS-RC/issues" target="_blank" rel="noopener">send it to us</a>. Your help is needed to make it better.</div></div>
  </section>

  <section>
    <h2>3 · MIDI</h2>
    <div class="row"><button id="btnMidi"><span class="es">Permitir acceso MIDI</span><span class="en">Allow MIDI access</span></button><span id="midiState" class="warn"></span></div>
    <p><span class="es">Salida hacia el Tracks</span><span class="en">Output to the Tracks</span></p><select id="outSel"></select>
    <p><span class="es">Entrada desde el Tracks</span><span class="en">Input from the Tracks</span></p><select id="inSel"></select>
    <div class="row" style="margin-top:10px"><button id="btnId" disabled><span class="es">Identificar</span><span class="en">Identify</span></button><span id="idState"></span></div>
    <p class="note"><span class="es"><b>Enviar</b> se activa solo cuando «Identificar» encuentra el aparato en modo bootloader (Scales + Preset + Note al encender).</span><span class="en"><b>Send</b> is enabled only after «Identify» finds the unit in bootloader mode (Scales + Preset + Note at power-on).</span></p>
  </section>

  <section>
    <h2><span class="es">4 · Envío</span><span class="en">4 · Send</span></h2>
    <div class="row"><button id="btnSend" disabled><span class="es">Enviar</span><span class="en">Send</span></button><button id="btnAbort" disabled><span class="es">Cancelar</span><span class="en">Cancel</span></button></div>
    <p id="phase" class="warn"></p>
    <progress id="prog" value="0" max="100"></progress>
    <p class="sub"><span class="es">Durante el envío el Circuit Tracks pide confirmación: pulsa <b>Play</b> en el aparato. Para volver al firmware oficial, elige «Oficial» y envíalo, o usa Novation Components.</span><span class="en">While sending, the Circuit Tracks asks for confirmation: press <b>Play</b> on the device. To go back to the official firmware, pick “Official” and send it, or use Novation Components.</span></p>
  </section>

  <section>
    <h2><span class="es">Registro</span><span class="en">Log</span></h2>
    <div id="log" class="mono"></div>
  </section>
  <p class="sub"><span class="es">CIRCUIT-HACKS no está afiliado a Novation. Circuit Tracks, Components y Novation son marcas de Focusrite Audio Engineering Ltd. Proyecto desarrollado usando Claude (Anthropic).</span><span class="en">CIRCUIT-HACKS is not affiliated with Novation. Circuit Tracks, Components and Novation are trademarks of Focusrite Audio Engineering Ltd. Developed using Claude (Anthropic).</span></p>
</main>
<script>
"use strict";
const PATCHES = __PATCHES__;
const STOCK_SYX = "__STOCK_SYX__", STOCK_IMG = "__STOCK_IMG__";
const DESC = """ + json.dumps(DESC, ensure_ascii=False) + r""";
const NOV = [0xF0, 0x00, 0x20, 0x29, 0x00];
const $ = id => document.getElementById(id);
// ---------- the language: ?lang=, then the last choice, then the browser's
let LANG = (() => { const q = new URLSearchParams(location.search).get("lang"); if (q === "es" || q === "en") return q;
  try { const s = localStorage.getItem("ch-lang"); if (s === "es" || s === "en") return s; } catch (e) {}
  return /^es\b/i.test(navigator.language || "") ? "es" : "en"; })();
const t = (es, en) => LANG === "en" ? en : es;
const log = (m, cls) => { const d = document.createElement("div"); if (cls) d.className = cls;
  d.textContent = new Date().toLocaleTimeString() + "  " + m; $("log").appendChild(d); $("log").scrollTop = 1e9; };
// Text that goes into innerHTML is escaped: a file name like "<img onerror=…>.syx" must not run script on a page with SysEx access.
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const hex = a => Array.from(a, b => b.toString(16).padStart(2, "0")).join(" ");
let devMode = null, midi = null, packets = null, stockImg = null, stockSyx = null, xfer = null, idPending = null;

// ---------- the versions ("Oficial" = the official firmware, its value in either language)
const verLabel = v => v === "Oficial" ? t("Oficial — Novation sin cambios (volver atrás)", "Official — Novation unchanged (to go back)")
  : (DESC[v] ? DESC[v][LANG === "en" ? 1 : 0] : v);
for (const v of [...Object.keys(PATCHES), "Oficial"]) { const o = document.createElement("option"); o.value = v; o.textContent = verLabel(v); $("ver").appendChild(o); }
let midiNote = null;                                       // the MIDI state shown, [es, en, class]
function setMidiState(es, en, cls) { midiNote = [es, en, cls]; $("midiState").textContent = t(es, en); $("midiState").className = cls; }
function setLang(l) {
  LANG = l; document.documentElement.lang = l; try { localStorage.setItem("ch-lang", l); } catch (e) {}
  for (const b of document.querySelectorAll(".lang button")) b.classList.toggle("on", b.dataset.lang === l);
  for (const o of $("ver").options) o.textContent = verLabel(o.value);
  if (midiNote) setMidiState(...midiNote);
  if (!stockImg) $("verInfo").textContent = t("Primero elige el firmware oficial.", "Pick the official firmware first.");
  fillPorts();
}
for (const b of document.querySelectorAll(".lang button")) b.onclick = () => setLang(b.dataset.lang);

// ---------- CRC-32/MPEG-2, 7-bit blocks
const CRC_T = (() => { const t = new Uint32Array(256); for (let i = 0; i < 256; i++) { let c = i << 24;
  for (let k = 0; k < 8; k++) c = (c & 0x80000000) ? ((c << 1) ^ 0x04C11DB7) : (c << 1); t[i] = c >>> 0; } return t; })();
function crc32mpeg(u8) { let c = 0xFFFFFFFF; for (const b of u8) c = ((c << 8) ^ CRC_T[((c >>> 24) ^ b) & 0xFF]) >>> 0; return c >>> 0; }
function nib(arr) { let v = 0; for (const b of arr) { if (b > 15) throw Error("nibble"); v = v * 16 + b; } return v; }
function nibbles(v, n) { const o = []; for (let i = n - 1; i >= 0; i--) o.push(Math.floor(v / 16 ** i) % 16); return o; }
function unpackBlock(p) { if (p.length !== 37) throw Error(t("bloque de longitud ", "block of length ") + p.length);
  let bits = 0n; for (const b of p) { if (b & 0x80) throw Error(t("byte no MIDI", "not a MIDI byte")); bits = (bits << 7n) | BigInt(b); }
  bits >>= 3n; const out = new Uint8Array(32); for (let i = 31; i >= 0; i--) { out[i] = Number(bits & 0xFFn); bits >>= 8n; } return out; }
function packBlock(b) { let bits = 0n; for (const x of b) bits = (bits << 8n) | BigInt(x); bits <<= 3n;
  const o = new Array(37); for (let i = 36; i >= 0; i--) { o[i] = Number(bits & 0x7Fn); bits >>= 7n; } return o; }
function splitSyx(u) { const msgs = []; for (let i = 0; i < u.length;) { const s = u.indexOf(0xF0, i); if (s < 0) break; const e = u.indexOf(0xF7, s); if (e < 0) throw Error(t("SysEx sin terminar", "unterminated SysEx"));
  const m = u.slice(s, e + 1); for (let k = 0; k < 5; k++) if (m[k] !== NOV[k]) throw Error(t("cabecera no Novation", "not a Novation header")); msgs.push(m); i = e + 1; } return msgs; }
function decodeSyx(buf) {
  const msgs = splitSyx(new Uint8Array(buf)), cmd = msgs.map(m => m[5]);
  if (cmd[0] !== 0x71 || cmd[1] !== 0x7C || cmd[cmd.length - 1] !== 0x73 || cmd.slice(2, -1).some(c => c !== 0x72)) throw Error(t("orden de mensajes inesperado", "unexpected message order"));
  const init = msgs[0].slice(6, -1); if (init[0] !== 0x01 || init[1] !== 0x64) throw Error(t("no es un firmware de Circuit Tracks", "not a Circuit Tracks firmware"));
  const hdr = msgs[1].slice(6, -1); const size = nib(hdr.slice(7, 15)), crc = nib(hdr.slice(15, 23));
  const blocks = [unpackBlock(msgs[msgs.length - 1].slice(6, -1))]; for (const m of msgs.slice(2, -1)) blocks.push(unpackBlock(m.slice(6, -1)));
  const img = new Uint8Array(blocks.length * 32); blocks.forEach((b, i) => img.set(b, i * 32));
  if (size > img.length || size > 0x70000) throw Error(t("tamaño inválido", "invalid size"));
  const im = img.slice(0, size); if (crc32mpeg(im) !== crc) throw Error(t("CRC no coincide", "CRC mismatch")); return { msgs, img: im };
}
function encodeSyx(img) {                               // = ct_fw.encode (protocol 0x572, product 0x64)
  const pad = new Uint8Array(Math.ceil(img.length / 32) * 32).fill(0xFF); pad.set(img);
  const msgs = [], H = NOV;
  msgs.push(Uint8Array.from([...H, 0x71, 0x01, 0x64, 0x00, 0x00, ...nibbles(0x572, 4), 0xF7]));
  msgs.push(Uint8Array.from([...H, 0x7C, 0x00, ...nibbles(0x572, 6), ...nibbles(img.length, 8), ...nibbles(crc32mpeg(img), 8), 0xF7]));
  for (let i = 32; i < pad.length; i += 32) msgs.push(Uint8Array.from([...H, 0x72, ...packBlock(pad.subarray(i, i + 32)), 0xF7]));
  msgs.push(Uint8Array.from([...H, 0x73, ...packBlock(pad.subarray(0, 32)), 0xF7]));
  return msgs;
}
function applyPatch(src, ops) {
  let n = 0; for (const o of ops) n += o[0] === 0 ? o[2] : atob(o[1]).length;
  const out = new Uint8Array(n); let p = 0;
  for (const o of ops) {
    if (o[0] === 0) { if (o[1] + o[2] > src.length) throw Error(t("parche fuera de rango", "patch out of range")); out.set(src.subarray(o[1], o[1] + o[2]), p); p += o[2]; }
    else { const s = atob(o[1]); for (let i = 0; i < s.length; i++) out[p++] = s.charCodeAt(i); }
  }
  return out;
}
// SC50.8 / Beta 5.11 on: the DSP programs are packed in the firmware.  The patch gives them unpacked (copied from the official file); they are packed here,
// with the same LZSS as tools/dspz.py byte for byte, and the image's SHA-256 checks the result.
const CRCT = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
function crc32(u) { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = CRCT[(c ^ u[i]) & 0xFF] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
function dzPack(raw) {
  const n = raw.length, WIN = 0x2000, MAXL = 265, bestL = new Int32Array(n), bestO = new Int32Array(n), heads = new Map();
  for (let i = 0; i < n; i++) {
    let bl = 0, bo = 0;
    if (i + 3 <= n) {
      const key = raw[i] << 16 | raw[i + 1] << 8 | raw[i + 2], chain = heads.get(key);
      if (chain) {
        for (let k = chain.length - 1, stop = Math.max(-1, chain.length - 1 - 2048); k > stop; k--) {
          const j = chain[k]; if (i - j > WIN) break;
          let l = 0; while (l < MAXL && i + l < n && raw[j + l] === raw[i + l]) l++;
          if (l > bl) { bl = l; bo = i - j; } if (l === MAXL) break;
        }
        chain.push(i);
      } else heads.set(key, [i]);
    }
    bestL[i] = bl; bestO[i] = bo;
  }
  const cost = new Float64Array(n + 1), pick = new Int32Array(n);
  for (let i = n - 1; i >= 0; i--) {
    let c = 9 + cost[i + 1], p = 0;
    for (let l = 3; l <= bestL[i]; l++) { const mc = (l >= 10 ? 25 : 17) + cost[i + l]; if (mc < c) { c = mc; p = l; } }
    cost[i] = c; pick[i] = p;
  }
  const words = n / 3, crc = crc32(raw), out = [0x44, 0x5A, 0x31, 0, words & 255, words >> 8 & 255, words >> 16 & 255, words >>> 24, crc & 255, crc >> 8 & 255, crc >> 16 & 255, crc >>> 24];
  let flags = 0, items = [], nf = 0, i = 0;
  while (i < n) {
    const l = pick[i];
    if (l === 0) { flags |= 1 << nf; items.push(raw[i]); i++; }
    else { const o = bestO[i] - 1, code = l >= 10 ? 7 : l - 3; items.push(o & 255, (o >> 8) | code << 5); if (code === 7) items.push(l - 10); i += l; }
    if (++nf === 8) { out.push(flags, ...items); flags = 0; items = []; nf = 0; }
  }
  if (nf) out.push(flags, ...items);
  return Uint8Array.from(out);
}
// SC56 on: the range-coded format (tools/dspz.py _pack2, byte for byte): LZ with an optimal parse (two passes, integer prices) + LZMA's range coder.
const DZ2 = (() => {
  const PB = 11, ONE = 2048, MOVE = 5, TOP = 16777216, WIN = 4096, MAXL = 273;
  const ISM = 0x300, ISR = 0x30C, ISR0L = 0x318, MLEN = 0x324, RLEN = 0x324 + 274, SLOT = RLEN + 274, SPEC = SLOT + 256, ALIGN = SPEC + 114, NPROB = ALIGN + 16;
  const NEXT_LIT = [0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 4, 5];
  const PT = [];
  for (let i = 0; i < ONE >> 4; i++) {
    let w = (i << 4) + 8, bc = 0;
    for (let k = 0; k < 4; k++) { w = w * w; bc <<= 1; while (w >= 65536) { w = Math.floor(w / 2); bc++; } }
    PT.push((PB << 4) - 15 - bc);
  }
  const slotOf = d => { if (d < 4) return d; const n = 31 - Math.clz32(d); return 2 * n + ((d >> (n - 1)) & 1); };
  // the coders push (index, bit) pairs to a flat list; direct bits as (-1 - value, n)
  function litBits(L, byte, st, mbyte) {
    let offs = st >= 7 ? 0x100 : 0, m = mbyte, sym = 1;
    for (let k = 7; k >= 0; k--) { m <<= 1; const bit = m & offs, b = (byte >> k) & 1; L.push(offs + bit + sym, b); sym = sym << 1 | b; offs = b ? offs & bit : offs & ~bit; }
  }
  function lenBits(L, o, l) {
    l -= 2; let sub, nb, base;
    if (l < 8) { L.push(o, 0); sub = l; nb = 3; base = o + 2; }
    else if (l < 16) { L.push(o, 1, o + 1, 0); sub = l - 8; nb = 3; base = o + 10; }
    else { L.push(o, 1, o + 1, 1); sub = l - 16; nb = 8; base = o + 18; }
    let m = 1; for (let j = nb - 1; j >= 0; j--) { const b = (sub >> j) & 1; L.push(base + m, b); m = m << 1 | b; }
  }
  function distBits(L, l, d) {
    const sl = slotOf(d), base = SLOT + 64 * Math.min(l - 2, 3); let m = 1;
    for (let j = 5; j >= 0; j--) { const b = (sl >> j) & 1; L.push(base + m, b); m = m << 1 | b; }
    if (sl >= 4) {
      const nd = (sl >> 1) - 1, bse = (2 | (sl & 1)) << nd, rem = d - bse;
      if (sl < 14) { const o = SPEC + bse - sl - 1; m = 1; for (let j = 0; j < nd; j++) { const b = (rem >> j) & 1; L.push(o + m, b); m = m << 1 | b; } }
      else { L.push(-1 - (rem >> 4), nd - 4); m = 1; for (let j = 0; j < 4; j++) { const b = (rem >> j) & 1; L.push(ALIGN + m, b); m = m << 1 | b; } }
    }
  }
  function encoder() {
    let low = 0, rng = 0xFFFFFFFF, cache = 0, csize = 1; const out = [];
    const shift = () => {
      if (low < 0xFF000000 || low >= 4294967296) {
        const c = low >= 4294967296 ? 1 : 0; let t = cache;
        while (true) { out.push((t + c) & 0xFF); t = 0xFF; if (--csize === 0) break; }
        cache = Math.floor(low / 16777216) & 0xFF;
      }
      csize++; low = (low % 16777216) * 256;
    };
    return {
      bits(P, L) {
        for (let q = 0; q < L.length; q += 2) {
          const i = L[q], b = L[q + 1];
          if (i < 0) {
            const v = -1 - i;
            for (let k = b - 1; k >= 0; k--) { rng = Math.floor(rng / 2); if ((v >> k) & 1) low += rng; if (rng < TOP) { rng *= 256; shift(); } }
            continue;
          }
          const p = P[i], bound = Math.floor(rng / 2048) * p;
          if (b === 0) { rng = bound; P[i] = p + ((ONE - p) >> MOVE); } else { low += bound; rng -= bound; P[i] = p - (p >> MOVE); }
          if (rng < TOP) { rng *= 256; shift(); }
        }
      },
      flush() { for (let k = 0; k < 5; k++) shift(); if (out[0] !== 0) throw Error("dz2"); return out.slice(1); }
    };
  }
  function pack(raw) {
    const n = raw.length, cand = new Array(n), heads = new Map();
    for (let i = 0; i < n; i++) {
      const out = [];
      if (i + 2 <= n) {
        const key = raw[i] << 8 | raw[i + 1], ch = heads.get(key);
        if (ch) {
          let bl = 1;
          for (let k = ch.length - 1; k >= 0; k--) {
            const j = ch[k]; if (i - j > WIN) break;
            let l = 0; while (l < MAXL && i + l < n && raw[j + l] === raw[i + l]) l++;
            if (l > bl) { bl = l; out.push(l, i - j - 1); }
            if (l === MAXL) break;
          }
          ch.push(i);
        } else heads.set(key, [i]);
      }
      cand[i] = out;
    }
    let P = new Array(NPROB).fill(ONE / 2), res = null;
    for (let ps = 0; ps < 2; ps++) {
      const Q = ps ? P.slice() : new Array(NPROB).fill(ONE / 2);
      const bp = (i, b) => PT[(b === 0 ? Q[i] : ONE - Q[i]) >> 4];
      const price = L => { let c = 0; for (let q = 0; q < L.length; q += 2) c += L[q] < 0 ? 16 * L[q + 1] : bp(L[q], L[q + 1]); return c; };
      const cost = new Float64Array(n + 1).fill(Infinity); cost[0] = 0;
      const stt = new Int32Array(n + 1), rep = new Int32Array(n + 1), bi = new Int32Array(n + 1), bk = new Int32Array(n + 1), bln = new Int32Array(n + 1);
      const set = (j, pc, s, r, i, k, l) => { if (pc < cost[j]) { cost[j] = pc; stt[j] = s; rep[j] = r; bi[j] = i; bk[j] = k; bln[j] = l; } };
      for (let i = 0; i < n; i++) {
        const c0 = cost[i], st = stt[i], r0 = rep[i], mb = i - r0 - 1 >= 0 ? raw[i - r0 - 1] : 0;
        let L = []; litBits(L, raw[i], st, mb);
        set(i + 1, c0 + bp(ISM + st, 0) + price(L), NEXT_LIT[st], r0, i, 0, 1);
        if (i > r0) {
          let lr = 0; const j = i - r0 - 1;
          while (lr < MAXL && i + lr < n && raw[j + lr] === raw[i + lr]) lr++;
          if (lr) {
            const base = c0 + bp(ISM + st, 1) + bp(ISR + st, 1);
            set(i + 1, base + bp(ISR0L + st, 0), st < 7 ? 9 : 11, r0, i, 1, 1);
            const b2 = base + bp(ISR0L + st, 1);
            for (let l = 2; l <= lr; l++) { L = []; lenBits(L, RLEN, l); set(i + l, b2 + price(L), st < 7 ? 8 : 11, r0, i, 2, l); }
          }
        }
        const base = c0 + bp(ISM + st, 1) + bp(ISR + st, 0), cd = cand[i]; let prevl = 1;
        for (let q = 0; q < cd.length; q += 2) {
          const l = cd[q], d = cd[q + 1];
          for (let ll = Math.max(2, prevl + 1); ll <= l; ll++) {
            L = []; lenBits(L, MLEN, ll); const a = price(L); L = []; distBits(L, ll, d);
            set(i + ll, base + a + price(L), st < 7 ? 7 : 10, d, i, 3, ll);
          }
          prevl = l;
        }
      }
      const ops = []; let i = n;
      while (i > 0) { ops.push([bi[i], bk[i], bln[i], rep[i]]); i = bi[i]; }
      ops.reverse();
      const E = encoder(); P = new Array(NPROB).fill(ONE / 2); let st = 0, r0 = 0;
      for (const [i, k, l, d] of ops) {
        const L = [];
        if (k === 0) { const mb = i - r0 - 1 >= 0 ? raw[i - r0 - 1] : 0; L.push(ISM + st, 0); litBits(L, raw[i], st, mb); st = NEXT_LIT[st]; }
        else if (k === 1) { L.push(ISM + st, 1, ISR + st, 1, ISR0L + st, 0); st = st < 7 ? 9 : 11; }
        else if (k === 2) { L.push(ISM + st, 1, ISR + st, 1, ISR0L + st, 1); lenBits(L, RLEN, l); st = st < 7 ? 8 : 11; }
        else { L.push(ISM + st, 1, ISR + st, 0); lenBits(L, MLEN, l); distBits(L, l, d); st = st < 7 ? 7 : 10; r0 = d; }
        E.bits(P, L);
      }
      res = E.flush();
    }
    return res;
  }
  return { pack };
})();
function dzPack2(raw) {
  const words = raw.length / 3, crc = crc32(raw), s = DZ2.pack(raw), out = new Uint8Array(12 + s.length);
  out.set([0x44, 0x5A, 0x32, 0, words & 255, words >> 8 & 255, words >> 16 & 255, words >>> 24, crc & 255, crc >> 8 & 255, crc >> 16 & 255, crc >>> 24]);
  out.set(s, 12);
  return out;
}
function applyDz(img, P) {
  if (!P.dz) return img;
  for (const [o, n, f] of P.dz) { const b = (f === 2 ? dzPack2 : dzPack)(img.slice(o, o + n)); if (b.length > n) throw Error("dz"); img.set(b, o); img.fill(0xFF, o + b.length, o + n); }
  for (const [o, s64] of P.post) { const s = atob(s64); for (let i = 0; i < s.length; i++) img[o + i] = s.charCodeAt(i); }
  return img;
}
async function sha256(buf) { const h = await crypto.subtle.digest("SHA-256", buf); return hex(new Uint8Array(h)).replace(/ /g, ""); }
function concat(msgs) { let n = 0; for (const m of msgs) n += m.length; const u = new Uint8Array(n); let p = 0; for (const m of msgs) { u.set(m, p); p += m.length; } return u; }

// ---------- the official file and the version
$("file").onchange = async () => {
  stockImg = stockSyx = null; packets = null; updateSend();
  const f = $("file").files[0]; if (!f) return;
  const buf = await f.arrayBuffer(); const h = await sha256(buf);
  let html = `${esc(f.name)} · ${buf.byteLength} bytes<br>SHA-256 ${h}<br>`;
  try {
    if (h === STOCK_SYX) { const d = decodeSyx(buf); stockImg = d.img; stockSyx = d.msgs; }
    else if (h === STOCK_IMG) { stockImg = new Uint8Array(buf); stockSyx = encodeSyx(stockImg); }
    else if (new Uint8Array(buf)[0] === 0xF0) { const d = decodeSyx(buf); if (await sha256(d.img) === STOCK_IMG) { stockImg = d.img; stockSyx = d.msgs; } }
    if (!stockImg) { $("fileInfo").innerHTML = html + `<span class="bad">${t("No es el firmware oficial Circuit Tracks 1.2.1 (build 4486). Descárgalo con el enlace de arriba.", "This is not the official Circuit Tracks 1.2.1 (build 4486) firmware. Download it with the link above.")}</span>`; return; }
    $("fileInfo").innerHTML = html + `<span class="ok">✔ ${t("firmware oficial Circuit Tracks 1.2.1 (build 4486), imagen", "official Circuit Tracks 1.2.1 (build 4486) firmware, image")} ${stockImg.length} bytes</span>`;
    log(t("Firmware oficial verificado", "Official firmware verified")); await prepare();
  } catch (e) { $("fileInfo").innerHTML = html + `<span class="bad">${t("Archivo inválido", "Invalid file")}: ${esc(e.message)}</span>`; }
};
$("ver").onchange = () => { updateAck(true); prepare(); updateSend(); };
// ---------- new builds: the public pages' list; only what passes these checks reaches the page, and the patched image still has to match its SHA-256
const PAGES = "https://ghillermo.github.io/CIRCUIT-HACKS-RC/";
const getJson = async f => { const r = await fetch(PAGES + "builds/" + f, { cache: "no-store" }); if (!r.ok) throw Error(r.status); return r.json(); };
// a version with packed DSP programs comes with its ops as zops (publish_rc): an installer older than Beta 5.11, which cannot pack them, rejects it and
// says to download the new installer (before, it built the image and failed on its SHA-256)
const okPatch = P => { if (P && !P.ops && Array.isArray(P.zops)) P.ops = P.zops; return P && Array.isArray(P.ops) && (!P.dz || Array.isArray(P.dz) && Array.isArray(P.post)) && /^[0-9a-f]{64}$/.test(P.image_sha256) && /^[0-9a-f]{64}$/.test(P.syx_sha256); };
$("chk").onclick = async ev => {
  ev.preventDefault(); const say = m => { $("chkInfo").textContent = m; }; say(t("buscando…", "checking…"));
  try {
    const list = await getJson("index.json");
    const fresh = list.filter(x => /^[A-Za-z0-9.]{1,8}$/.test(x.v) && !PATCHES[x.v]);
    if (!fresh.length) { say(t("ya tienes todas las versiones publicadas", "you have every published build")); return; }
    for (const x of [...fresh].reverse()) {
      const P = await getJson(x.v + ".json"); if (!okPatch(P)) throw Error(x.v);
      PATCHES[x.v] = P; DESC[x.v] = [String(x.es), String(x.en)];
      const o = document.createElement("option"); o.value = x.v; o.textContent = verLabel(x.v); $("ver").insertBefore(o, $("ver").firstChild);
    }
    $("ver").value = fresh[0].v; $("ver").onchange();
    say(t(`${fresh.length} nueva(s): ${fresh.map(x => x.v).join(", ")}; elige y envía como siempre`, `${fresh.length} new: ${fresh.map(x => x.v).join(", ")}; pick one and send as usual`));
  } catch (e) { say(t("no se pudo consultar (¿sin conexión?); descarga el instalador: ", "could not check (offline?); download the installer: ") + PAGES + "rc_uploader.zip"); }
};
async function prepare() {
  packets = null; updateSend(); if (!stockImg) { $("verInfo").textContent = t("Primero elige el firmware oficial.", "Pick the official firmware first."); return; }
  const v = $("ver").value;
  try {
    if (v === "Oficial") { packets = stockSyx; $("verInfo").innerHTML = `<span class="ok">✔ ${t("firmware oficial sin cambios", "official firmware unchanged")} · ${packets.length} ${t("mensajes", "messages")}</span>`; updateSend(); return; }
    const P = PATCHES[v]; const img = applyDz(applyPatch(stockImg, P.ops), P);
    const hi = await sha256(img); if (hi !== P.image_sha256) throw Error(t("la imagen parcheada no coincide con la publicada (", "the patched image does not match the published one (") + hi.slice(0, 16) + "…)");
    const msgs = encodeSyx(img); const hs = await sha256(concat(msgs)); if (hs !== P.syx_sha256) throw Error(t("el .syx no coincide con el publicado (", "the .syx does not match the published one (") + hs.slice(0, 16) + "…)");
    packets = msgs;
    $("verInfo").innerHTML = `<span class="ok">✔ ${v}: ${t("imagen", "image")} ${img.length} bytes, SHA-256 ${hs} ${t("idéntico al publicado", "identical to the published one")} · ${msgs.length} ${t("mensajes", "messages")}</span>`;
    log(`${v} ${t("preparado y verificado", "prepared and verified")} (${hs.slice(0, 16)}…)`, "ok");
  } catch (e) { $("verInfo").innerHTML = `<span class="bad">${esc(e.message)}</span>`; }
  updateSend();
}
$("verInfo").textContent = t("Primero elige el firmware oficial.", "Pick the official firmware first.");

// ---------- MIDI (as tools/ct_uploader.html)
function closePort(p) {
  if (!p) return;
  try { if (p.type === "input") p.onmidimessage = null; } catch (e) {}
  if (p.state === "disconnected") return;
  try { if (p.type === "output" && p.clear) p.clear(); } catch (e) {}
  try { if (p.connection !== "closed") Promise.resolve(p.close()).catch(() => {}); } catch (e) {}
}
function openPorts(inp, out, ms = 6000) {
  return Promise.race([Promise.all([inp.open(), out.open()]),
    new Promise((_, rej) => setTimeout(() => rej(new Error(t("el puerto no responde (¿se está reiniciando el aparato?)", "the port does not respond (is the device restarting?)"))), ms))]);
}
function dropMidi(es, en) { releaseAll(); midi = null; for (const id of ["outSel", "inSel"]) $(id).innerHTML = "";
  $("btnId").disabled = true; setMidiState(es, en, "warn"); $("btnMidi").disabled = false; updateSend(); }
function releaseAll() {
  if (idPending) { clearTimeout(idPending.t); idPending.inp.removeEventListener("midimessage", idPending.h); idPending = null; }
  if (xfer) { clearTimeout(xfer.timer); xfer.inp.removeEventListener("midimessage", onMsg); xfer = null; }
  if (!midi) return; midi.onstatechange = null;
  for (const p of midi.inputs.values()) closePort(p); for (const p of midi.outputs.values()) closePort(p);
}
window.addEventListener("pagehide", () => { try { releaseAll(); } catch (e) {} midi = null; });
window.addEventListener("beforeunload", e => { if (xfer) { e.preventDefault(); e.returnValue = ""; return; } releaseAll(); });
$("btnMidi").onclick = async () => {
  if (midi) releaseAll();
  try { midi = await navigator.requestMIDIAccess({ sysex: true }); }
  catch (e) { setMidiState("acceso denegado: " + e.message, "access denied: " + e.message, "bad"); return; }
  setMidiState("acceso concedido", "access granted", "ok");
  midi.onstatechange = onState; fillPorts(); $("btnId").disabled = false; updateSend();
};
let portsTimer = null;
function onState(ev) {
  const p = ev.port; log(`MIDI: ${p.type} «${p.name}» ${p.state} / ${p.connection}`);
  if (p.state === "disconnected") {
    if (xfer && (p === xfer.out || p === xfer.inp)) { finish(t("el puerto del Circuit Tracks ha desaparecido (¿se ha reiniciado o desconectado?)", "the Circuit Tracks port has gone (restarted or disconnected?)"), "warn"); dropMidi("el aparato se está reiniciando: espera a que arranque y pulsa «Permitir acceso MIDI»", "the device is restarting: wait until it starts and press “Allow MIDI access”"); return; }
    if (idPending && (p === idPending.out || p === idPending.inp)) idDone(t("dispositivo desconectado", "device disconnected"), "bad");
    closePort(p);
    if (/circuit tracks/i.test(p.name || "")) { dropMidi("el Circuit Tracks se ha desconectado o reiniciado: cuando esté listo, pulsa «Permitir acceso MIDI»", "the Circuit Tracks was disconnected or restarted: when it is ready, press “Allow MIDI access”"); return; }
  }
  clearTimeout(portsTimer); portsTimer = setTimeout(() => { if (midi) fillPorts(); }, 400);
}
function score(name) { if (!/circuit tracks/i.test(name)) return -1; if (/midi ?[23]|midiin2|midiout2|midiin3|midiout3|din|daw/i.test(name)) return 0; return 2; }
function fillPorts() {
  if (!midi) return;
  for (const [sel, map] of [[$("outSel"), midi.outputs], [$("inSel"), midi.inputs]]) {
    const prev = sel.value; sel.innerHTML = "";
    const ports = [...map.values()].sort((a, b) => score(b.name) - score(a.name));
    for (const p of ports) { const o = document.createElement("option"); o.value = p.id; o.textContent = p.name + (score(p.name) === 2 ? t("  ← recomendado", "  ← recommended") : ""); sel.appendChild(o); }
    if ([...sel.options].some(o => o.value === prev)) sel.value = prev;
  }
  updateSend();
}
const outPort = () => midi && midi.outputs.get($("outSel").value);
const inPort = () => midi && midi.inputs.get($("inSel").value);
function idDone(msg, cls) { if (!idPending) return; const { t, inp, out, h } = idPending; idPending = null;
  clearTimeout(t); inp.removeEventListener("midimessage", h); closePort(inp); closePort(out); if (msg) { $("idState").textContent = msg; $("idState").className = cls; } }
$("btnId").onclick = () => {
  const out = outPort(), inp = inPort(); if (!out || !inp || idPending || xfer) return;
  $("idState").textContent = t("esperando respuesta…", "waiting for an answer…"); $("idState").className = "";
  function h(ev) { const d = ev.data;
    if (d.length === 17 && d[0] === 0xF0 && d[1] === 0x7E && d[3] === 0x06 && d[4] === 0x02) {
      const tracks = d[5] === 0x00 && d[6] === 0x20 && d[7] === 0x29 && d[9] === 0x64;   // Novation, product 64 = Circuit Tracks (63 = Rhythm)
      const bl = tracks && d[8] === 17, fw = tracks && d[8] === 1;                    // d[8] = the mode: 01 firmware, 11 bootloader (issue #28)
      const mode = !tracks ? t("no es un Circuit Tracks", "not a Circuit Tracks") + ` (${d[8].toString(16)} ${d[9].toString(16)})` : fw ? "firmware" : bl ? "bootloader" : t("modo ", "mode ") + d[8]; const build = d[14] * 128 + d[15];
      devMode = bl ? "bootloader" : "other"; idDone((tracks ? `Circuit Tracks · ${mode} · build ${build}` : mode) + (devMode === "bootloader" || !tracks ? "" : t(" — apágalo y enciéndelo con Scales + Preset + Note, luego «Identificar»", " — switch it off and on holding Scales + Preset + Note, then «Identify»")), devMode === "bootloader" ? "ok" : "bad"); updateSend(); } }
  idPending = { inp, out, h, t: setTimeout(() => idDone(t("sin respuesta", "no answer"), "bad"), 2000) };
  inp.addEventListener("midimessage", h);
  openPorts(inp, out).then(() => { if (idPending && idPending.h === h) out.send([0xF0, 0x7E, 0x7F, 0x06, 0x01, 0xF7]); }).catch(e => idDone(t("no se pudo abrir el puerto: ", "could not open the port: ") + e.message, "bad"));
};
// ---------- the versions that write to the SD card (every one but the safer "…S" builds and the official firmware) ask for a tick first
const needsAck = v => v !== "Oficial" && !/S$/.test(v);
function isAlpha(v) { return /^A(7|LPHA)/.test(v || ""); }
function updateAck(reset) { const need = needsAck($("ver").value); $("ackRow").style.display = need ? "flex" : "none"; if (reset || !need) $("ack").checked = false;  $("alphaRow").style.display = isAlpha($("ver").value) ? "block" : "none"; }
$("ack").onchange = () => updateSend();
function updateSend() { updateAck(false); $("ack").disabled = !!xfer;
  $("btnSend").disabled = !(packets && outPort() && inPort() && !xfer && !idPending && devMode === "bootloader" && (!needsAck($("ver").value) || $("ack").checked)); }

// ---------- transfer (pull protocol, as Components does)
const STATUS = { 0: ["inicio de actualización", "update started"], 1: ["esperando confirmación: PULSA PLAY en el Circuit Tracks", "waiting for confirmation: PRESS PLAY on the Circuit Tracks"],
  16: ["cancelado en el dispositivo", "cancelled on the device"], 17: ["se agotó el tiempo de confirmación", "the confirmation timed out"], 124: ["FALLO (composición no viable)", "FAILED (composition not viable)"],
  125: ["recibido (composición no viable)", "received (composition not viable)"], 126: ["FALLO (CRC)", "FAILED (CRC)"], 127: ["ÉXITO", "SUCCESS"] };
$("btnSend").onclick = () => {
  const name = $("outSel").selectedOptions[0].textContent;
  if (!confirm(t(`Se enviará ${$("ver").value} al puerto: ${name}\n\n¿Has hecho la copia de seguridad de la SD? No desconectes el Circuit Tracks hasta que termine. ¿Continuar?` + (isAlpha($("ver").value) ? `\n\nEs posible que Alpha 7 contenga errores. Si en algún momento tu botón Save parpadea en violeta, no apagues tu dispositivo: conéctalo por USB, abre la app, entra en el apartado blackbox (Hacks → Caja negra…), pulsa Save (Guardar…) y mándanoslo. Tu ayuda es necesaria para mejorar.` : ""),
    `${$("ver").value === "Oficial" ? "The official firmware" : $("ver").value} will be sent to the port: ${name}\n\nHave you backed up the SD card? Do not disconnect the Circuit Tracks until it ends. Continue?` + (isAlpha($("ver").value) ? `\n\nAlpha 7 may contain bugs. If at any time your Save button blinks violet, do not switch your device off: connect it by USB, open the app, go to the black box section (Hacks → Black box…), press Save… and send it to us. Your help is needed to make it better.` : "")))) return;
  start();
};
$("btnAbort").onclick = () => finish(t("cancelado por el usuario (el dispositivo descartará la actualización incompleta)", "cancelled by the user (the device will discard the incomplete update)"), "warn");
function start() {
  const out = outPort(), inp = inPort(); if (!out || !inp || xfer) return;
  if (idPending) idDone("", "");
  xfer = { out, inp, next: 0, last: -1, timer: null };
  $("btnSend").disabled = true; $("btnAbort").disabled = false; $("file").disabled = $("ver").disabled = true;
  inp.addEventListener("midimessage", onMsg);
  const me = xfer;
  openPorts(inp, out).then(() => { if (xfer !== me) return;
    log(`${t("Inicio", "Start")}: ${packets.length} ${t("mensajes", "messages")} → ${out.name}`); sendNext(); if (packets[xfer.next] && packets[xfer.next][5] === 0x7C) sendNext(); arm(25000);
  }).catch(e => finish(t("no se pudo abrir el puerto: ", "could not open the port: ") + e.message, "bad"));
}
function arm(ms) { clearTimeout(xfer.timer); xfer.timer = setTimeout(() => finish(t("tiempo de espera agotado; no se envió nada más", "timed out; nothing more was sent"), "bad"), ms); }
function sendNext() {
  const p = packets[xfer.next++]; xfer.out.send(p);
  $("prog").value = Math.round(100 * xfer.next / packets.length);
  if (xfer.next === packets.length) { $("phase").textContent = t("Transferido; esperando el informe del dispositivo…", "Transferred; waiting for the device’s report…"); arm(30000); }
}
function onMsg(ev) {
  const d = ev.data; if (!xfer || d[0] !== 0xF0) return;
  for (let k = 0; k < 5; k++) if (d[k] !== NOV[k]) return;
  if (d[5] === 0x72) {
    let n = null;
    if (d.length === 10) n = d[6] + (d[7] << 7) + (d[8] << 14);
    else if (d.length === 15) { const s = d.slice(6, 14); n = s[7] + (s[6] << 4) + (s[5] << 8); }
    if (n === null) return;
    if ((n > xfer.last || n === 0) && xfer.next < packets.length) { xfer.last = n; $("phase").textContent = t("Transfiriendo…", "Transferring…"); sendNext(); if (xfer.next < packets.length) arm(10000); }
  } else if (d[5] === 0x73 && d.length === 10) {
    const c = d[6]; log(`← ${t("estado", "status")} ${c}: ${STATUS[c] ? t(...STATUS[c]) : "?"}`, c === 127 ? "ok" : (c >= 124 || c === 16 || c === 17) ? "bad" : "");
    if (c === 1) { $("phase").textContent = t("PULSA PLAY en el Circuit Tracks para confirmar", "PRESS PLAY on the Circuit Tracks to confirm"); arm(25000); }
    else if (c === 0) arm(25000);
    else if (c === 127) { finish(t("Actualización recibida correctamente. El Circuit Tracks se reiniciará e instalará el firmware: espera a que arranque.", "Update received correctly. The Circuit Tracks restarts and installs the firmware: wait until it starts."), "ok"); dropMidi("el aparato se reinicia: cuando haya arrancado, pulsa «Permitir acceso MIDI»", "the device restarts: once it has started, press “Allow MIDI access”"); }
    else if (c === 125) arm(30000);
    else if (c === 16 || c === 17 || c === 124 || c === 126) finish(t("El dispositivo rechazó la actualización; el firmware actual no se modifica.", "The device refused the update; the current firmware is left unchanged."), "bad");
  }
}
function finish(msg, cls) {
  if (!xfer) return; const { inp, out } = xfer;
  clearTimeout(xfer.timer); inp.removeEventListener("midimessage", onMsg); xfer = null; closePort(inp); closePort(out);
  $("phase").textContent = msg; $("phase").className = cls; log(msg, cls);
  $("btnAbort").disabled = true; $("file").disabled = $("ver").disabled = false; devMode = null; updateSend();
}
$("outSel").onchange = $("inSel").onchange = () => { devMode = null; updateSend(); };
setMidiState("sin acceso", "no access", "warn");
if (!navigator.requestMIDIAccess) setMidiState("este navegador no soporta Web MIDI: usa Chrome o Edge", "this browser does not support Web MIDI: use Chrome or Edge", "bad");
setLang(LANG); updateSend();
</script>
</body>
</html>
"""

OLD = ["RC6", "RC6S", "A7.52", "B5.56", "R423", "R423S", "A7.51", "A7.48", "A7.37", "A7PROT", "R422", "R422S", "A7.27", "A7.22", "R421", "R421S", "A7.18", "A7.16", "R420", "R420S", "A7.14", "R419", "R419S", "A7.13", "R417", "R417S", "A7.09", "R416", "R416S", "A7.08b", "A7.08", "A7.04", "A7.01", "R411", "R411S", "B5.51", "B5.48", "B5.41", "ALPHA7", "B5.40", "R410", "R410S", "B5.38", "B5.33", "R408", "R408S", "B5.32", "B5.29", "B5.28", "R407", "R407S", "B5.25", "B5.16", "B5.12", "B5.11", "B5.10", "B5.9", "R405", "R405S", "B5.6", "B5.4", "R402", "R402S", "B5.0", "RC4", "RC4S", "R211", "R211S", "B3.41", "B3.41S", "R210", "R210S", "B3.37", "B3.37S", "B3.36", "B3.36S",
       "B3.35", "R209", "R209S", "R208", "R208S", "R206", "R206S", "R205", "R205S", "R204", "R204S", "R202", "R202S", "R201", "R201S", "RC2", "RC2S", "RC0.9", "RC0.9S"]


if __name__ == "__main__":
    # 2026-11-03 (the user: «las versiones antiguas estarán disponibles en el instalador antiguo (descarga separada)»): --old = tools/rc_uploader_old.html
    # with the versions taken out of the installer (publish_rc puts it on the pages as rc_uploader_old.zip)
    if sys.argv[1:] == ["--old"]:
        main(OLD, "tools/rc_uploader_old.html")
    else:
        main(sys.argv[1:] or ["R601", "R601S", "B7.60"])
