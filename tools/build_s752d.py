"""Circuit Tracks 4486 - S752D (DIAGNOSTIC; the user, 2026-11-25: «Construye diagnósticos») = Alpha 7.52 + rdiag (read-only use: mem, DSPX with
whole 24-bit words, rdiag.DSPX24) in the dspz gap, in front of the black box on the SysEx entry (as S557D: rdiag takes every F0 7D 43 54 message,
so the black box and the firmware query do not answer over USB in this build).

What for: the DSP56724's 32 Kwords of shared memory ($030000-$037FFF, both cores; the stock's core-1 read lists at the bottom, ours at $37000) and
the ARM's RAM (0x20000000-0x2004FFFF: the stock's variables, heap, task stacks, DMA buffers) have never been mapped: tools/sharedmap.py reads both
over USB (snapshots before / after use / after a power cycle) and says which blocks nobody writes.  Nothing is written by the PC tool.
Room: without the FM algorithm map (build_sc56_3.DROP_FMMAP).  See firmware/s752d/PRUEBA.md."""
import runpy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import linein3  # noqa: E402
import rdiag  # noqa: E402

NAME = "S752D"
rdiag.DSPX = True
rdiag.DSPX24 = True
rdiag.DELETE = False


class _RD:
    @staticmethod
    def install(img, report, base):
        """rdiag in front of the black box: its 'not ours' path (pop, the stock's prologue, b.w HOOK_CONT) goes to c_bbsx instead."""
        import ct_fw
        from thumb import b_w
        BASE = ct_fw.APP_BASE
        H = rdiag.HOOK
        bb = int(report["blackbox"]["labels"]["c_bbsx"], 16)
        assert bytes(img[H - BASE:H - BASE + 4]) == b_w(H, bb)
        img[H - BASE:H - BASE + 4] = rdiag.PROLOGUE
        n0 = len(img)
        labels, code = rdiag.install(img, report, base)
        seg = bytes(code); k = seg.find(rdiag.PROLOGUE)
        at = base + k
        assert k >= 0 and seg.find(rdiag.PROLOGUE, k + 1) < 0 and seg[k + 4:k + 8] == b_w(at + 4, rdiag.HOOK_CONT)
        new = b_w(at, bb) + bytes.fromhex("00bf00bf")
        img[n0 + k:n0 + k + 8] = new                                             # (the code sits at the end until dspz.add moves it)
        code = bytearray(code); code[k:k + 8] = new
        return labels, bytes(code), {}


if __name__ == "__main__":
    import build_sc56_3                                  # room for rdiag (≈ 1 KB): without the FM algorithm map, as S704D --dropmap
    build_sc56_3.DROP_FMMAP = True
    _real = linein3.main

    def _named(name, build, s15, argv, extra=None):
        def ext(img, report):
            if extra: extra(img, report)
            import dspz
            dspz.add(img, report, "rdiag", _RD)
        return _real(NAME, build, s15, argv, extra=ext)
    linein3.main = _named
    sys.argv = [str(Path(__file__).resolve().parent / "build_a7_52.py")] + sys.argv[1:]
    runpy.run_path(sys.argv[0], run_name="__main__")
