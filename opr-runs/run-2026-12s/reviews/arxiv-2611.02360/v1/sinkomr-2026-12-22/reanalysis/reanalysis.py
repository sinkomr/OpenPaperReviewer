"""Review reanalysis of arXiv:2611.02360v1 from the vector graphics in its PDF.

Usage: python3 -I reanalysis.py paper.pdf      (needs numpy and pdfplumber)
Axis calibrations are read from tick positions in this one PDF; they do not transfer.
"""
import sys
import numpy as np
import pdfplumber

with pdfplumber.open(sys.argv[1]) as pdf:
    page4, page12 = pdf.pages[3], pdf.pages[11]
    segs = [c for c in page4.curves if c["stroking_color"] == (1.0, 0.0, 0.0)
            and c["x0"] >= 85 and c["x1"] <= 222 and c["top"] > 350
            and c["bottom"] < 480 and len(c["pts"]) >= 20]
    fits = [c for c in page12.curves if len(c["pts"]) == 200]

# Fig. 4(a): x = 1/B, y = rho_osc/rho_bg
pts = np.array([p for c in segs for p in c["pts"]])
x = 0.04 + (pts[:, 0] - 114.0) / 88.8 * 0.06
y = (411.6 - pts[:, 1]) / 47.3 * 10e-3
order = np.argsort(x)
x, y = x[order], y[order]
u = np.linspace(x.min(), x.max(), 4096)
v = np.interp(u, x, y)
step = u[1] - u[0]
print(f"Fig. 4(a) trace: {len(x)} points, 1/B {x.min():.4f}-{x.max():.4f}, span {np.ptp(x):.4f} 1/T")


def residual(deg):
    return v - np.polyval(np.polyfit(u, v, deg), u)


def peaks(r, lo, hi, n=5):
    m = (u >= lo) & (u <= hi)
    s = r[m] - np.polyval(np.polyfit(u[m], r[m], 2), u[m])
    w = np.hanning(len(s))
    amp = np.abs(np.fft.rfft(s * w, 2**16)) * 2 / w.sum()
    f = np.fft.rfftfreq(2**16, step)
    found = [i for i in range(1, len(amp) - 1)
             if 120 < f[i] < 1100 and amp[i] > amp[i - 1] and amp[i] >= amp[i + 1]]
    found.sort(key=lambda i: -amp[i])
    return [(int(round(f[i])), round(float(amp[i]) * 1e3, 3)) for i in found[:n]]


def stft_peaks(r, centre, width, fmax=450):
    m = np.abs(u - centre) <= width / 2
    w = np.hanning(m.sum())
    s = r[m] - np.polyval(np.polyfit(u[m], r[m], 1), u[m])
    f = np.arange(150, fmax, 2.0)
    amp = 2 * np.abs(np.exp(-2j * np.pi * np.outer(f, u[m])) @ (s * w)) / w.sum()
    return [(int(f[i]), round(float(amp[i]) * 1e3, 2)) for i in range(1, len(f) - 1)
            if amp[i] > amp[i - 1] and amp[i] >= amp[i + 1] and amp[i] > 1e-4]


def branch(r, centre, width, lo, hi):
    return [p for p in stft_peaks(r, centre, width, fmax=850) if lo <= p[0] < hi]


def lsq(r, lo, hi, freqs):
    m = (u >= lo) & (u <= hi)
    t = u[m]
    cols = [np.ones_like(t), t - t.mean(), (t - t.mean()) ** 2]
    for f in freqs:
        cols += [np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    a = np.array(cols).T
    c = np.linalg.lstsq(a, r[m], rcond=None)[0]
    amps = [round(float(np.hypot(c[3 + 2 * i], c[4 + 2 * i])) * 1e3, 3) for i in range(len(freqs))]
    return amps, round(float(np.std(r[m] - a @ c)) * 1e3, 3)


r = residual(9)
print("\nFourier peaks (T, amplitude 1e-3), 9th-order background")
for lo, hi in [(x.min(), 0.0671), (0.0457, 0.0885), (0.0671, x.max()), (x.min(), 0.036),
               (x.min(), 0.040), (0.030, 0.045)]:
    print(f"  {lo:.4f}-{hi:.4f}  1/width={1/(hi-lo):.0f} T  {peaks(r, lo, hi)}")

print("\nSliding Hann window, peaks below 450 T, by window width and centre (1/T)")
for width in (0.015, 0.0215, 0.030):
    for centre in (0.037, 0.040, 0.043, 0.046, 0.050, 0.056):
        if centre - width / 2 >= u.min():
            print(f"  width {width} centre {centre}: {stft_peaks(r, centre, width)}")

print("\nUpper (420-640 T) and lower (320-370 T) branches by window width")
for width in (0.0215, 0.030, 0.043):
    for centre in (0.044, 0.048, 0.056, 0.064, 0.072, 0.080, 0.088, 0.096):
        if centre - width / 2 >= u.min() and centre + width / 2 <= u.max():
            print(f"  width {width} centre {centre}: upper {branch(r, centre, width, 420, 640)}"
                  f"  lower {branch(r, centre, width, 320, 370)}")

print("\nLeast-squares amplitude of the 345 T term, with/without it in the model")
for deg in (5, 7, 9, 11):
    rd = residual(deg)
    for lo, hi in [(0.0244, 0.038), (0.0244, 0.040), (0.0244, 0.045), (0.030, 0.045), (0.045, 0.067)]:
        a, rms1 = lsq(rd, lo, hi, [235, 345, 500, 557, 702])
        _, rms0 = lsq(rd, lo, hi, [235, 500, 557, 702])
        print(f"  bg {deg:2d}  {lo}-{hi}: A345={a[1]}  A235={a[0]}  rms {rms1} / {rms0}")

# Fig. S4: each solid line against a Lifshitz-Kosevich factor plus a constant
names = {(1.0, 0.0, 0.0): ("alpha", 0.69), (1.0, 0.667, 0.0): ("gamma", 1.36),
         (0.0, 1.0, 0.0): ("delta", 1.51), (0.0, 0.667, 1.0): ("epsilon", 1.28),
         (0.0, 0.0, 1.0): ("zeta", 1.43)}
ks = np.linspace(0.01, 0.4, 7801)  # k = (m*/me)/B_eff in 1/T
print("\nFig. S4 fitted lines: A = a*X/sinh(X) + offset, X = 14.693 k T")
for c in fits:
    name, mass = names[tuple(round(float(z), 3) for z in c["stroking_color"])]
    p = np.array(c["pts"])
    temp = (p[:, 0] - 162.4) / 158.1
    amp = (0.09 - (p[:, 1] - 95.2) / 4213 if name == "alpha" else 0.20 - (p[:, 1] - 206.0) / 1027)
    best = []
    for k in ks:
        z = 14.693 * k * np.maximum(temp, 1e-6)
        a = np.array([z / np.sinh(z), np.ones_like(temp)]).T
        co = np.linalg.lstsq(a, amp, rcond=None)[0]
        best.append((np.std(amp - a @ co), k, co))
    rms, k, co = min(best, key=lambda q: q[0])
    print(f"  {name:8s} offset={co[1]:+.4f}e-3  k={k:.4f}  B_eff for paper mass {mass}: {mass/k:.1f} T  rms={rms:.5f}")

# Table I: assigned-orbit distances against the distance expected for an arbitrary frequency
calc = np.array([364, 414, 440, 530, 590, 611])
grid = np.arange(360, 621)
print("\nMean distance from an arbitrary frequency in 360-620 T to the nearest calculated orbit:",
      round(float(np.abs(grid[:, None] - calc).min(1).mean()), 1), "T")
assigned = {"gamma": (402, 364), "delta": (437, 440), "epsilon": (499, 530), "zeta": (573, 590)}
print("Assigned-orbit distances (T):", {k: abs(a - b) for k, (a, b) in assigned.items()})
