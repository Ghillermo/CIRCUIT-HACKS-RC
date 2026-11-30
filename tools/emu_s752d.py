"""S752D tests: rdiag on Alpha 7.52, in front of the black box (emu_sc35d8's remote-diagnostic tests through the real SysEx entry 0x0801EB30), plus
the 24-bit block-copy read of rdiag.DSPX24 (emu_sc342d's simulated DSP host port, semaphore and sleep):
  * command 8 reads whole 24-bit words (6 nibbles, n clamped to NX24) from the DSP's shared memory ($030000..), the copy registers written in order
    under the semaphore, the host port only under it; a running copy = status 3; a copy that never ends = status 4;
  * command 3 still reads X / Y internal words;
  * a foreign / black-box SysEx still reaches the black box (emu_sc35d8's forwarded check).

    python tools/emu_s752d.py firmware/s752d/circuittracks-4486-S752D.bin firmware/s752d/manifest.json
"""
from __future__ import annotations
import gc, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rdiag as RD  # noqa: E402
import emu_sc342d as X  # noqa: E402   (sets RD.DELETE / DSPX; S752D has no delete)
RD.DELETE = False
RD.DSPX = RD.DSPX24 = True
import emu_sc35d8 as T8  # noqa: E402
import ctremote as CR  # noqa: E402
import sampler_dsp as SD  # noqa: E402


def main(img, man):
    RD.DSPCOPY = RD.RAMCK = "rc_dcopy" in str(man["report"]["rdiag"])     # S752D2
    fails = T8.main(img, man)
    gc.collect()

    def check(c, m):
        nonlocal fails
        print(("ok  : " if c else "FAIL: ") + m); fails += 0 if c else 1
    check(man.get("marker", man["report"]["D"].get("marker")) in ("S752D", "S752D2") and "blackbox" in man["report"] and "rdiag" in man["report"], "the image is S752D (black box + rdiag)")
    e = X.EX(img, man)

    def ask(make, cmd, seq=9):
        e.log.clear(); e.sysex(list(make(seq))); return CR.parse(e.out[0][2], cmd, seq) if len(e.out) == 1 else None
    e.x.update({SD.LEN: 0x012345}); e.y.update({0x3BFE: 0x00FF00})
    d = CR.dec_dspr(ask(lambda s: CR.req_dspr(s, 0, SD.LEN, 1), 3))
    check(d == dict(status=0, words=[0x012345]) and e.bad == 0 and e.held == 0, f"dspr X:LEN {d}")
    e.ext = {0x030000 + i: (0xA50000 | i * 7) & 0xFFFFFF for i in range(100)}
    e.x[SD.CPLEN] = 5
    d = CR.dec_dspx24(ask(lambda s: CR.req_dspx(s, 0x030000, 32), 8))
    check(d == dict(status=3, words=[]) and not any(l[0] == "w" for l in e.log) and e.held == 0, "dspx while a copy runs: status 3, nothing written")
    e.x[SD.CPLEN] = 0
    d = CR.dec_dspx24(ask(lambda s: CR.req_dspx(s, 0x030010, 32), 8))
    writes = [l for l in e.log if l[0] == "w"]
    check(writes == [("w", SD.CPSRC, 0x030010), ("w", SD.CPDST, RD.WIN), ("w", SD.CPLEN, 32)], f"dspx: CPSRC, CPDST = WIN, CPLEN in order {writes}")
    check(d["status"] == 0 and d["words"] == [(0xA50000 | (16 + i) * 7) & 0xFFFFFF for i in range(32)] and e.bad == 0 and e.held == 0,
          f"dspx: 32 whole 24-bit words from $030010 ({e.bad} bad host-port uses)")
    d = CR.dec_dspx24(ask(lambda s: CR.req_dspx(s, 0x030000, 200), 8))
    check(len(d["words"]) == RD.NX24 == CR.NX24, f"dspx: n clamped to {RD.NX24}")
    e.stuck = True; e.sleeps = 0
    d = CR.dec_dspx24(ask(lambda s: CR.req_dspx(s, 0x030000, 8), 8))
    check(d == dict(status=4, words=[]) and e.sleeps == 100 and e.held == 0, f"a copy that never ends: status 4 after {e.sleeps} sleeps")
    if "rc_dcopy" in str(man["report"]["rdiag"]):                          # S752D2: command 21 = block copy Y:src -> Y:dst
        e.stuck = False
        e.ext.update({0x580000 + i: (0x5A0000 | i * 13) & 0xFFFFFF for i in range(300)})
        e.x[SD.CPLEN] = 7
        d = CR.dec_rchk(ask(lambda s: CR.req_dcopy(s, 0x580000, 0x031000, 64), 21))
        check(d["status"] == 3 and not any(l[0] == "w" for l in e.log) and e.held == 0, "dcopy while a copy runs: status 3, nothing written")
        e.x[SD.CPLEN] = 0
        d = CR.dec_rchk(ask(lambda s: CR.req_dcopy(s, 0x580010, 0x031000, 100), 21))
        writes = [l for l in e.log if l[0] == "w"]
        check(writes == [("w", SD.CPSRC, 0x580010), ("w", SD.CPDST, 0x031000), ("w", SD.CPLEN, 100)], f"dcopy: CPSRC, CPDST, CPLEN in order {writes}")
        check(d["status"] == 0 and all(e.y.get(0x031000 + i) == e.ext[0x580010 + i] for i in range(100)) and e.bad == 0 and e.held == 0,
              "dcopy: 100 words copied, the host port only under the semaphore")
        d = CR.dec_rchk(ask(lambda s: CR.req_dcopy(s, 0x580000, 0x031000, 255), 21))
        check([l for l in e.log if l[0] == "w"][2] == ("w", SD.CPLEN, CR.NCOPY), f"dcopy: n up to {CR.NCOPY} (a SysEx data byte)")
        e.stuck = True; e.sleeps = 0
        d = CR.dec_rchk(ask(lambda s: CR.req_dcopy(s, 0x580000, 0x031000, 8), 21))
        check(d["status"] == 4 and e.sleeps == 100 and e.held == 0, "dcopy that never ends: status 4")
        p = CR.dec_ping(ask(CR.req_ping, 1))
        check((p["version"] - 0x35D8) & 0x4000 and (p["version"] - 0x35D8) & 0x2000, f"ping version {p['version']:#x}: DSPCOPY + DSPX24")
    print("S752D RESULT:", "ALL PASS" if fails == 0 else f"{fails} FAILURES")
    return fails


if __name__ == "__main__":
    a = sys.argv
    sys.exit(1 if main(Path(a[1]).read_bytes(), json.loads(Path(a[2]).read_text())) else 0)
