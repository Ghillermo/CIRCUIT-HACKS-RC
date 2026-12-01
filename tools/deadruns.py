"""(Alpha 7.54, 2026-11-29) Room in the stock's dead code: the 21 runs S753D trapped (tools/stocktrap.py over fullwalk's runs unreached since our
patches, mostly the factory-test handlers factcut bypasses), 2 648 B.  Nothing ran there: the user's hands-on session (packs, project and patch
saves, a sample capture and its save, a pack duplicated, Components, a power cycle) and a 7-minute MIDI run plus a read-only USB file session
on 2026-11-27, with the black box empty after each (docs/NOTAS.md, «S753D»).

add(img, report, name, mod): as dspz.add, first fit over the runs (each keeps its own `next`): a trial install on a copy gives the size, the run's
bytes are checked against the official image before they are replaced.  The runs are below MOD_START: only modules that neither write to the
card nor save settings themselves (rodisk / lazysave look at the caller's LR), like those in the hole."""
from __future__ import annotations
import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

BASE = 0x08010000
RUNS = [(0x8026910, 530), (0x80391C6, 310), (0x8026BD4, 264), (0x802904E, 260), (0x80267F6, 258), (0x8023E22, 210), (0x801F282, 186),
        (0x803908A, 122), (0x8026B68, 100), (0x803916A, 48), (0x80295BA, 42), (0x801F4F4, 42), (0x8024F70, 40), (0x803B758, 36),
        (0x80294CA, 36), (0x8029314, 36), (0x802916C, 36), (0x80470A8, 32), (0x804D398, 26), (0x8024872, 18), (0x8038B8C, 16)]


EXTRA = []                                    # (deadstr.use) more runs, tried only when none of RUNS holds a module


def _stock():
    return (Path(__file__).resolve().parents[1] / "stock/circuittracks-firmware-4486-STOCK.bin").read_bytes()


def add(img, report, name, mod):
    import build_shared_channels as sc
    d = report.setdefault("deadruns", {"next": {}, "blocks": {}})
    stock = _stock()
    for a, n in sorted(RUNS, key=lambda r: r[1]) + sorted(EXTRA, key=lambda r: r[1]):   # the smallest run that holds it (the length can depend on the address)
        at = (int(d["next"].get(hex(a), hex(a)), 16) + 3) & ~3
        if at >= a + n: continue
        size = len(mod.install(bytearray(img), copy.deepcopy(report), at)[1])
        size += size & 1
        if at + size > a + n: continue
        assert img[at - BASE:a + n - BASE] == stock[at - BASE:a + n - BASE], f"run {a:#x}: not the stock's bytes"
        n0 = len(img)
        labels, code, prev = mod.install(img, report, at)
        blob = bytes(img[n0:]); del img[n0:]
        assert blob[:len(code)] == bytes(code) and all(x == 0xFF for x in blob[len(code):]) and len(code) <= size, f"{name}: install did not append its code at the end"
        img[at - BASE:at + len(code) - BASE] = bytes(code)
        d["next"][hex(a)] = hex(at + size); d["blocks"][name] = [hex(at), hex(at + size)]
        report[name] = dict(arm_start=hex(at), labels={k: hex(v) for k, v in labels.items()}, prev={k: hex(v) for k, v in (prev or {}).items()},
                            listing=sc.disasm(bytes(code), at), deadrun=hex(a))
        return labels
    raise AssertionError(f"{name}: no dead run holds it")
