# Phase 5: methods

## Topic 1: 2D-BTK fitting of the edge spectra

**What the paper does.** Fits eight thin-flake spectra with an s+d gap and two thick-flake spectra with an extended s gap (ED Fig. 4; pp. 14, 17); parameters Z, Γ, α, Δ.

**What standard practice requires.** A stated expression and normalization, such that the quoted parameters regenerate the curves [C-001]; stated free parameters, starting values, uncertainties and residuals.

**Assessment.** Gap. With the expression in [C-001], the paper's gap function and T = 1.3 K, the quoted parameters give:

| Curve | Quoted Z, Γ (meV), α (deg), Δd, Δs (meV) | Zero-bias, plotted | Recomputed |
|---|---|---|---|
| ED4 d1 | 0.78, 0.17, 0.02, 2.33, 0.22 | 4.5 | 2.6 |
| ED4 d2 | 0.76, 0.09, 1.2, 2.13, 0.25 | 5.5 | 2.7 |
| ED4 d3 | 0.59, 0.11, 18.6, 2.32, 0.22 | 2.65 | 1.9 |
| ED4 d4 | 0.61, 0.11, 31.6, 2.12, 0.19 | 1.55 | 1.25 |
| ED4 e1 | 0.62, 0.03, 0.12, 1.93, 0.23 | 4.45 | 2.7 |
| ED4 e2 | 0.61, 0.15, 0.03, 2.42, 0.37 | 4.9 | 2.4 |
| ED4 e3 | 0.59, 0.19, 25.7, 2.47, 0.24 | 2.12 | 1.5 |
| ED4 e4 | 0.83, 0.65, 22.9, 2.53, 0.32 | 1.56 | 1.24 |
| Fig. 5d, α = 0, 20, 26, 34 | 0.5, 0.2, Δ = 3 | 4.0, 2.3, 1.8, 1.4 | 2.3, 1.8, 1.6, 1.3 |

Plotted values are read from 300 dpi crops (about ±0.1). Phase 7 reproduced the recomputed column with a separately written implementation (Gauss-Legendre quadrature). Other conventions tried: the alternative barrier definition Z = 2mH/(ħ²kF) and an average without the cosθ weight both stay below 3.0 for d1, d2, e1 and e2. Multiplying Z by 1 to 2.5 does not reproduce all of Fig. 5d and ED Fig. 4 at once. For a pure d-wave gap at its nodal direction the zero-bias value cannot exceed 2/<σN> (about 4.1 at Z = 0.78, T = 0, Γ = 0), so 5.5 at Z = 0.76 is above the ceiling of this formula. Setting T = 0 leaves d1, d2, e1 and e2 at 2.5 to 3.3. Not weighting the numerator by σN raises d1 to 5.7, but then G/GN does not return to 1 at high bias. An unweighted average of the angle-resolved ratios gives 2.8 for d1. In ED Fig. 3d (T = 0, Z = 0.3) the plotted pure d-wave peaks at 0 and 22.5 degrees (about 3.8 and 2.35) exceed the formula (2.3 and 1.9) and are matched by Z = 0.75; the zero-bias value at 45 degrees and the s+d curve at 0 degrees in ED Fig. 3e (about 1.85, formula 2.1) are not. The measured peaks are not incompatible with a nodal d-wave gap: larger Z raises the formula's values (d1 reaches about 4.2 at three times the quoted Z), so the finding concerns the quoted parameters. A likely explanation is a convention or normalization in the authors' code that the supplied material does not state; this is a hypothesis. It would be refuted by code using the stated expression that returns the plotted curves.

Recalculation code (Python, standard library):

```python
"""2D BTK (Tanaka-Kashiwaya) conductance for an s + d gap; stdlib only.
Gap seen at injection angle t:  D+/- = ds + dd*cos(2*(+/-t - alpha) + pi/2)
"""
import math, cmath

def sigma_s(E, t, ds, dd, alpha, G, sn):
    z = complex(E, G)
    gam, phase = [], []
    for sgn in (1, -1):
        D = ds + dd * math.cos(2 * (sgn * t - alpha) + math.pi / 2)
        a = abs(D)
        if a < 1e-9:
            gam.append(0j); phase.append(1.0); continue
        om = cmath.sqrt(z * z - a * a)
        if om.imag < 0:
            om = -om
        gam.append((z - om) / a); phase.append(D / a)
    gp, gm = gam
    pp = phase[0] * phase[1]          # exp(i(phi_- - phi_+)) for real gaps
    num = 1 + sn * abs(gp) ** 2 + (sn - 1) * abs(gp * gm) ** 2
    den = abs(1 + (sn - 1) * gp * gm * pp) ** 2
    return num / den                  # already divided by sigma_N(t)

def make(Z, mode):
    def sn(t):
        c = math.cos(t)
        k = 4 if mode == "KT" else 1   # KT: Z=2mH/(hbar^2 kF) (alternative); BTK: Z=mH/(hbar^2 kF)
        return k * c * c / (k * c * c + Z * Z)
    return sn

def G(V, ds, dd, alpha_deg, Z, Gam, T=1.3, mode="BTK", nt=240, ne=121):
    """G/G_N at bias V (meV). mode: BTK, KT (both cos-weighted) or flat (BTK Z, no cos weight)."""
    al = math.radians(alpha_deg); kT = 0.0861733 * T
    sn = make(Z, mode)
    ts = [-math.pi / 2 + math.pi * (i + 0.5) / nt for i in range(nt)]
    w = [(1.0 if mode == "flat" else math.cos(t)) * sn(t) for t in ts]
    W = sum(w)
    def at(E):
        return sum(wi * sigma_s(E, t, ds, dd, al, Gam, sn(t)) for t, wi in zip(ts, w)) / W
    if T <= 0:
        return at(V)
    es = [V + kT * (-12 + 24 * i / (ne - 1)) for i in range(ne)]
    f = [1 / math.cosh((E - V) / (2 * kT)) ** 2 for E in es]
    return sum(fi * at(E) for fi, E in zip(f, es)) / sum(f)
```

**Claims affected.** D-02, D-03, D-06, D-07, D-08, D-09, D-11.

**What would close it.** Release of the fitting code and data; residuals and parameter correlations.

## Topic 2: contact fabrication and transport regime

**What the paper does.** Side contacts after Ar plasma (60 s, 60 W), twin-branch three-terminal dI/dV; checks that the high-bias conductance is flat in T and that features vanish near Tc (pp. 32-36; Fig. 3).

**What standard practice requires.** A contact-size estimate against the mean free path, and tests against critical-current and heating artefacts [C-001] [C-005].

**Assessment.** The temperature checks and the thick-flake null (no zero-bias peak) are sound. The size estimate is in the missing supplement. The paper notes that plasma exposure can damage thin flakes and chose the dose from a series of devices judged on contact resistance and on the presence of low-bias features (p. 33); the series is not shown and does not test whether the treatment changes the gap. Printed RN = 19.7 Ω for the 31 nm contact (Fig. 3b) corresponds to 0.051 S, while its high-bias conductance in Fig. 3d is about 0.066 to 0.069 S (14.5 to 15 Ω); the 350 nm value (11.1 Ω, 0.090 S) agrees with Fig. 3c. How GN is chosen for normalization is not stated.

**Claims affected.** C-01, C-05, D-10.

**What would close it.** Size estimate; several contact resistances on one edge; the source of GN.

## Topic 3: polarization-resolved Raman

**What the paper does.** B1g and B2g spectra, Bose-corrected, partial susceptibility to 50 meV; lower limit 5 meV (bulk) and 2 meV (flakes); no substrate subtraction (pp. 33-35; ED Figs. 1, 2).

**What standard practice requires.** Separation of the quasi-elastic peak and analysis of its temperature dependence, compared with tetragonal and nematic reference behaviour [C-004]; control of substrate and collection-efficiency terms.

**Assessment.** Sound for bulk: maximum near Ts, stable to cutoff, flat B2g. Gap for flakes: B1g rises about 4 to 5 times on cooling, B2g 2 to 2.8 times with a step near 110 to 125 K, and neither is decomposed or corrected.

**Claims affected.** B-01, B-02, B-04, B-05.

**What would close it.** Off-flake reference at each temperature; quasi-elastic decomposition; Curie-Weiss fit.

## Topic 4: magnetotransport, structure and internal consistency

**What the paper does.** Two- and three-band fits with compensation (pp. 36-37); STEM lattice spacings (ED Fig. 6).

**Assessment.** The fits are self-consistent: with the Fig. 1e values the two-band zero-field resistivity is 29.7 µΩ cm (Fig. 1d: 29.3) and the three-band 350 nm value 24.8 (23.7). The same 20 nm values give ρxy(8 T) = B·RH = 0.38 µΩ cm, in line with Fig. 1c (about 0.31 after its "× 5" label); Fig. 1d therefore appears to plot the 20 nm ρxy multiplied by 5 without saying so. No parameter ranges or uniqueness test. STEM is well executed with confidence intervals. Smaller inconsistencies: third edge angle 26 degrees (pp. 13-14) against 28 ± 2 (Fig. 5b); Raman upper cutoff 150 meV (caption, Methods) against 140 meV (legend, ED Fig. 1e); the Methods describe magnetocaloric analysis that no result uses.

**Claims affected.** A-02, A-03, A-04, E-03.

**What would close it.** Corrected labels; fit ranges.

## Topic 5: field dependence

**What the paper does.** Zero-bias conductance to 8 T in two field directions compared with Doppler and vortex-fraction models (Fig. 4).

**Assessment.** The data and the flat 6 mV reference are useful. The model comparison is a gap: the out-of-plane data are fitted as well by a straight line with a vortex radius of 8.8 nm (rms 0.14) as by the plotted Doppler curve (rms 0.16), and the plotted vortex curve becomes unphysical. A radius fixed independently by the coherence length would change this.

**Claims affected.** C-06, C-07, D-11.

**What would close it.** Fits of full spectra with both models and free parameters.

## Topic 6: sampling and availability

**What the paper does.** Data "available in the manuscript or the Supplementary Information" (p. 30); no code or repository.

**Assessment.** Gap: the number of devices per thickness, the number of contacts made and excluded, and the rule for choosing displayed contacts are not stated; numerical data and code are not deposited.

**Claims affected.** C-04, C-08, D-08, D-09.

**What would close it.** A device table and a data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated | not enough detail to tell | D-02; Topic 4 |
| P-3 | Controls | complies for thick flake and bulk; not enough detail to tell for plasma damage | Topics 2, 3 |
| P-4 | Alternatives tested | departs | B-01, C-06, E-02 |
| P-5 | Processing described | departs | Topics 1, 2, 3 |
| P-6 | Strength of tier-3 evidence | departs | D-10 |
| P-7 | Conclusions match results | departs | B-02, D-11 |
| P-8 | Values beyond limits | departs (2Δ/kBTc, G/GN not discussed) | D-03; Topic 1 |
| P-9 | Internal consistency | departs | Topic 4 |
| P-10 | Sample numbers and selection | departs | Topic 6 |
| P-11 | BTK parameters regenerate curves | departs | Topic 1 |
| P-12 | Ballistic contacts | not enough detail to tell | C-01 |
| P-13 | Field and angle tests | angle complies; field departs | C-06, C-08 |
| P-14 | Raman compared with tetragonal FeSe family | departs | B-01 |
| P-15 | Substrate background | departs | Topic 3 |
| P-16 | Hall fit uniqueness | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
