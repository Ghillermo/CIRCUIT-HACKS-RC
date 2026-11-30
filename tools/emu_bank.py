"""The Hacks patch bank (tools/make_bank.py, docs/bank) on the emulated firmware: make_bank.MX_DEST must be the firmware's matrix table (modmx's
dcode, at the start of its code), and every .ctm goes through emu_examples' load into MIDI 1 (c_mpload) + save into another slot (c_mpsave):
the engine and codes 1..34 in the engine's RAM, every block the file sets back byte for byte, the mod matrix (padding + 64) included (the save
gathers it from the matrix's RAM, so it came back = it was applied).

    python tools/emu_bank.py firmware/a7.52
"""
from __future__ import annotations
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_examples as EX  # noqa: E402
import make_bank as B  # noqa: E402


def main(d, bank="docs/bank"):
    img_p = next(Path(d).glob("*.bin")); man_p = Path(d) / "manifest.json"
    img, man = img_p.read_bytes(), json.loads(man_p.read_text())
    r = man["report"]["modmx"]
    a = int(r["arm_start"], 16) - 0x08010000; n = int(r["prev"]["pmax"], 16) // 16
    tab = tuple(img[a:a + n])
    ok = tab == B.MX_DEST
    print(("  ok   " if ok else "  FAIL ") + f"the matrix's destination table ({n}) = make_bank.MX_DEST" + ("" if ok else f": {tab}"))
    EX.BLOCKS.append(("matrix", B.MX_AT, B.MX_LEN))
    rc = EX.main(str(img_p), str(man_p), bank)
    print(f"{man.get('marker', '?')} BANK RESULT:", "ALL PASS" if ok and not rc else "FAIL")
    return 0 if ok and not rc else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
