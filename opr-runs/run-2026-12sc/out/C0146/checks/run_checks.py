"""Reviewer checks of arXiv:2610.36365v2. Needs numpy and scipy. Run: python3 run_checks.py

Data points are read from Fig. 3 of the paper (300 dpi crop), about 3 % in rate and 0.03 GHz.
"""
import os
import sys

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as m

xc = lambda px: 1 + (np.array(px, float) - 255) / 171.0
xs = lambda px: 1 + (np.array(px, float) - 569) / 171.0
CROSS = {
    0: (xc([184,236,321,382,432,476,515,550,582,612,640,665,689,712,733,753,771,789,805,820]),
        10**(1 - (np.array([380,380,382,386,387,391,395,400,406,413,422,433,447,464,481,487,470,435,393,352]) - 283) / 248)),
    1: (xc([184,236,321,382,432,476,515,550,582,612,640,665,689,712,733,753,771,789,805,820,834]),
        10**(1 - (np.array([375,376,377,380,381,384,387,392,397,403,412,421,436,454,482,531,649,592,480,414,365]) - 265) / 249)),
}
SELF = {
    0: (xs([497,740,911,1003,1082,1118,1147,1172,1189,1198]),
        20 * 2**((327 - np.array([329,329,333,337,346,359,379,420,471,535])) / 194.)),
    1: (xs([497,634,740,843,911,979,1025,1066,1102,1134,1156,1168]),
        20 * 2**((587 - np.array([582,579,573,561,553,535,517,494,461,416,376,347])) / 213.)),
}
TABLE_I = {0: ((96.6,145.4,2.3,7.7,18.4), 1.911), 1: ((2.5,10.3,122.1,105.6,29.5), 0.420)}
DESIGN = {0: (80,157,6,5,19), 1: (11,7,152,68,30)}


def amplitudes(line, tgt, w_self, w_cross):
    """Self and cross drive amplitudes relative to the self amplitude at 1 GHz."""
    ref = abs(m.rabi(line, m.EJc_of_wc(1.0), tgt)[0])
    s = np.array([abs(m.rabi(line, m.EJc_of_wc(x), tgt)[0]) for x in w_self]) / ref
    c = np.array([abs(m.rabi(line, m.EJc_of_wc(x), 1 - tgt)[0]) for x in w_cross]) / ref
    return s, c


def rms(a):
    return float(np.sqrt(np.mean(np.square(a))))


def residuals(s0, k, line, tgt, offset=0j):
    w_s, r_s = SELF[tgt]
    w_c, r_c = CROSS[tgt]
    s, _ = amplitudes(line, tgt, w_s, [])
    ref = abs(m.rabi(line, m.EJc_of_wc(1.0), tgt)[0])
    c = np.array([m.rabi(line, m.EJc_of_wc(x), 1 - tgt)[0] for x in w_c]) / ref
    return np.log(s0 * s / r_s), np.log(np.abs(k * s0 * c + offset) / r_c)


print("1. Table I parameters against the digitised data (natural-log residuals)")
for tgt, (line, k) in TABLE_I.items():
    rs, rc = residuals(20, k, line, tgt)
    print(f"  XY{tgt+1} rms self {rms(rs):.3f}, cross {rms(rc):.3f}; null {m.null(line, 1 - tgt)} GHz")

print("2. Designed drive capacitances (Table I)")
for tgt, line in DESIGN.items():
    _, rc = residuals(20, TABLE_I[tgt][1], line, tgt)
    w = [1, 3, 4]
    _, c = amplitudes(line, tgt, [], w)
    print(f"  XY{tgt+1} null {m.null(line, 1 - tgt)} GHz; cross MHz at {w}: {np.round(20*TABLE_I[tgt][1]*c, 2)}; rms {rms(rc):.2f}")

print("3. XY2 refit with the drive-to-coupler capacitance held at chosen values")
TOTAL = 227.7  # C(target u)+C(target d), fixes the unobservable overall scale


def unpack(p, cdc):
    s0, k, frac, vu, vd = p
    return s0, k, (vu, vd, TOTAL * frac, TOTAL * (1 - frac), cdc)


starts = [[20.4,.41,.533,2.6,10.2], [20.4,.41,.5124,11.56,12.45], [20.4,.41,.53,5,10.5]]
for cdc in (0, 10, 20, 29.5, 35):
    def fun(p):
        s0, k, line = unpack(p, cdc)
        return np.concatenate(residuals(s0, k, line, 1))
    # warm start on the line joining the Cdc=0 and Cdc=29.5 solutions
    t = cdc / 29.5
    warm = [20.4, .41, .5124 + .021*t, max(11.56 - 9.0*t, .5), 12.45 - 2.25*t]
    best = min((least_squares(fun, p0, bounds=([15,.05,.2,0,0], [25,8,.8,40,40]), max_nfev=150,
                              diff_step=1e-6, x_scale=[1,.1,.02,3,3]) for p0 in starts + [warm]), key=lambda r: r.cost)
    s0, k, line = unpack(best.x, cdc)
    rs, rc = residuals(s0, k, line, 1)
    ct = m.drive_eff(line)
    print(f"  Cdc {cdc:5.1f}: rms self {rms(rs):.4f}, cross {rms(rc):.4f}; k {k:.3f}; "
          f"caps {np.round(line, 1)}; effective ratios {np.round(ct[:2]/ct[2], 3)}; null {m.null(line, 0)}")

print("4. Null positions when only Cdc,2 differs, starting from the Cdc=0 solution")
for cdc in (0, 29.5):
    print(f"  Cdc {cdc}: {m.null((11.56,12.45,116.7,111.0,cdc), 0, lo=0.5)}")

print("5. XY1 with and without a coupler-independent complex term added to the cross amplitude")
for with_offset in (False, True):
    def fun(p):
        s0, k, frac, vu, vd, cdc = p[:6]
        line = (242*frac, 242*(1 - frac), vu, vd, cdc)
        off = complex(*p[6:]) if with_offset else 0j
        return np.concatenate(residuals(s0, k, line, 0, off))
    lb = [15,.05,.2,0,0,0] + ([-8,-8] if with_offset else [])
    ub = [25,8,.8,30,30,60] + ([8,8] if with_offset else [])
    rng = np.random.default_rng(2)
    p0 = np.array([20,1.5,.4,5,7,20] + ([0,0] if with_offset else []), float)
    best = None
    for i in range(8):
        start = p0.copy()
        if i:
            start[1:] = (np.array(lb) + (np.array(ub) - lb) * rng.uniform(.1, .7, len(lb)))[1:]
        r = least_squares(fun, start, bounds=(lb, ub), max_nfev=80, diff_step=1e-4)
        best = r if best is None or r.cost < best.cost else best
    n = len(SELF[0][0])
    print(f"  offset={with_offset}: rms cross {rms(best.fun[n:]):.3f}; parameters {np.round(best.x, 2)}")

print("6. Excited-state population from a residual cross-drive, detuning 94 MHz")
for r in (4.06, 1.50, 3.6, 0.29):
    print(f"  R={r} MHz: {r*r/(r*r + 94**2):.2e}")

print("7. XY1 refit with the drive-to-coupler capacitance held at chosen values (self residuals weighted x5)")
n = len(SELF[0][0])
for cdc in (0, 10, 18.4, 30, None):
    def fun(p):
        s0, k, frac, vu, vd = p[:5]
        c = p[5] if cdc is None else cdc
        rs, rc = residuals(s0, k, (242*frac, 242*(1 - frac), vu, vd, c), 0)
        return np.concatenate([5*rs, rc])
    rng = np.random.default_rng(3)
    lb, ub = np.array([15,.05,.2,0,0]), np.array([25,8,.8,30,30])
    starts = [np.array([19.4,2.8,.36,14,19]), np.array([19.4,1.9,.40,2.3,7.7]), np.array([19.5,.35,.40,5,7])] + [lb + (ub - lb)*rng.uniform(.1,.7,5) for _ in range(9)]
    if cdc is None:
        lb, ub = np.append(lb, 0), np.append(ub, 60)
        starts = [np.append(p0, c) for p0 in starts for c in (2, 20)]
    r = min((least_squares(fun, p0, bounds=(lb, ub), max_nfev=150, diff_step=1e-5, x_scale=[1,.2,.03,3,3,5][:len(lb)])
             for p0 in starts), key=lambda r: r.cost)
    print(f"  Cdc {'free ' if cdc is None else f'{cdc:5.1f}'}: rms self {rms(r.fun[:n])/5:.3f}, cross {rms(r.fun[n:]):.3f}; parameters {np.round(r.x, 2)}")

print("8. No digitised data: Table I curves reproduced with other drive-to-coupler capacitances (both lines)")
print("   target and victim pad sums held at Table I values; only the split within each pair is solved")
for tgt, (line, _) in TABLE_I.items():
    ct0 = m.drive_eff(line)
    tg, vi = ((0, 1), (2, 3)) if tgt == 0 else ((2, 3), (0, 1))

    def with_cdc(p, cdc):
        x = np.array(line, float)
        x[4] = cdc
        x[tg[0]], x[tg[1]] = p[0], line[tg[0]] + line[tg[1]] - p[0]
        x[vi[0]], x[vi[1]] = p[1], line[vi[0]] + line[vi[1]] - p[1]
        return x

    def shape(x):
        ref = m.rabi(x, m.EJc_of_wc(1.0), tgt)[0]
        return np.array([m.rabi(x, m.EJc_of_wc(w), j)[0] / ref for w in np.linspace(.6, 4.6, 41) for j in (0, 1)])

    for cdc in (0, 10, 35):
        def fun(p):
            ct = m.drive_eff(with_cdc(p, cdc))
            return ct[:2] / ct[2] - ct0[:2] / ct0[2]
        sol = least_squares(fun, [line[tg[0]], line[vi[0]]])
        x = with_cdc(sol.x, cdc)
        print(f"  XY{tgt+1} Cdc {cdc:4.1f}: caps {np.round(x, 2)}; max curve difference {np.abs(shape(x) - shape(line)).max():.0e}; "
              f"null {m.null(tuple(x), 1 - tgt)}; null with Cdc+10 {m.null(tuple(x + [0, 0, 0, 0, 10]), 1 - tgt, lo=0.3)}")
    print(f"  XY{tgt+1} Table I: null with Cdc+10 {m.null(tuple(np.array(line, float) + [0, 0, 0, 0, 10]), 1 - tgt)}")

print("9. XY1 with a purely quadrature (90 degree) coupler-independent term added to the cross amplitude")


def quad(p):
    s0, k, frac, vu, vd, cdc, im = p
    return np.concatenate(residuals(s0, k, (242 * frac, 242 * (1 - frac), vu, vd, cdc), 0, 1j * im))


rng = np.random.default_rng(2)
lb, ub = np.array([15, .05, .2, 0, 0, 0, -8]), np.array([25, 8, .8, 30, 30, 60, 8])
starts = [np.array([20, 1.5, .4, 5, 7, 20, 1.])] + [lb + (ub - lb) * rng.uniform(.1, .7, 7) for _ in range(9)]
best = min((least_squares(quad, p0, bounds=(lb, ub), max_nfev=150, diff_step=1e-5) for p0 in starts), key=lambda r: r.cost)
print(f"  rms cross {rms(best.fun[len(SELF[0][0]):]):.3f}; parameters {np.round(best.x, 2)}")
