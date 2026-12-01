"""(Beta 7.60, 2026-12-01) Room in the stock's log texts: strings whose every reference (a literal-pool load or an adr / addw) passes them to
0x080481CC or 0x0801B3B8, the two log routines that do nothing (push their arguments and return: docs/NOTAS.md, «Alpha 7.20 / S720D»).  Static
analysis over the stock image (2026-12-01): 76 such texts, 1 998 B; the 16-byte-or-longer ones here.  Nothing reads their contents; the code that
passes their address still does (to a routine that ignores it).  Not trapped on the device (unlike deadruns' runs).
use(): deadruns.add also places modules here, when none of its own runs holds one."""
RUNS = [(134327628, 18), (134327648, 20), (134327684, 26), (134327728, 30), (134328152, 16), (134328168, 19), (134328204, 20), (134328224, 23), (134334388, 26), (134338424, 24), (134338488, 23), (134352324, 26), (134360616, 20), (134361390, 31), (134365716, 22), (134370716, 30), (134370748, 20), (134370768, 22), (134371364, 23), (134371388, 24), (134371412, 25), (134371440, 30), (134372352, 29), (134372944, 24), (134372968, 24), (134373024, 27), (134374244, 29), (134374276, 27), (134375352, 16), (134375368, 25), (134438336, 21), (134443656, 30), (134443688, 32), (134443720, 24), (134443744, 16), (134443760, 19), (134453148, 17), (134453168, 23), (134456700, 16), (134456716, 31), (134456748, 31), (134456780, 29), (134458558, 23), (134458584, 25), (134458612, 27), (134459136, 19), (134459627, 31), (134519892, 31), (134519924, 20), (134585452, 41), (134585496, 45), (134586220, 40), (134586260, 40), (134586540, 40), (134586580, 34), (134588409, 57), (134590640, 51), (134590744, 48), (134590972, 42), (134591060, 41), (134591368, 38), (134591488, 37), (134592076, 33), (134592192, 64)]


def use():
    import deadruns
    deadruns.EXTRA = list(RUNS)
