# Phase 5: Methods deep-dive

## Topic 1: Time windowing of the THz traces and its effect on linewidth, centre and asymmetry

**What the paper does.** Applies Gaussian windows, σ_t = 3.35–3.85 ps, to sample and reference, averages 60 windows and uses their spread as processing uncertainty (Sec. S1 C, Fig. S1). Fits treat the result as the unwindowed conductivity (Eqs. S4–S6).

**What standard practice requires.** A window shorter than or comparable to the decay time of the resonance must be included in the model, or shown not to matter [C-001 shows the window length changes the lineshape].

**Assessment.** Gap. For Γ = 0.062 THz the decay time 1/(πΓ) is 5 ps, longer than σ_t. The test below is a **calculation on a synthetic film**, not a reanalysis of the paper's data.

Model: film on BaF2 (ns = 2.6, d = 520 nm) with one magneto-Drude term (σ0 = 4.5 kS/cm, γ = 0.4 THz, νc stepped with field) and a Lorentz phonon with constant Ω = 23 THz, ν0 = 0.47 THz, Γ0 = 0.025 THz, the same in both channels: no carrier–phonon coupling. Transmitted Ex, Ey and the reference are windowed, converted back to σ±, sampled every 0.0586 THz over 0.2–2.0 THz and fitted with the paper's Eqs. S4–S6. Splitting is νp− − νp+ in 10^-3 THz.

| Window | Field (T) | Splitting | Γ+ (THz) | Γ− (THz) | Ωp+ (THz) | q+^-1 |
|---|---|---|---|---|---|---|
| none (control) | 0.1–2.0 | 0.0 | 0.025 | 0.025 | 23.0 | 0.00 |
| 3.6 ps | 0.1 | 0.0 | 0.064 | 0.064 | 25.5 | +0.08 |
| 3.6 ps | 0.9 | 10.1 | 0.063 | 0.057 | 26.5 | +0.04 |
| 3.6 ps | 1.2 | 13.3 | 0.060 | 0.055 | 26.4 | +0.01 |
| 3.6 ps | 2.0 | 20.8 | 0.067 | 0.051 | 25.6 | −0.02 |
| 3.35 ps | 0.1 / 1.2 | 0.0 / 14.4 | 0.072 / 0.068 | 0.072 / 0.061 | 25.7 / 26.6 | +0.10 / +0.02 |
| 3.85 ps | 0.1 / 1.2 | 0.0 / 12.3 | 0.058 / 0.052 | 0.058 / 0.050 | 25.5 / 26.4 | +0.07 / +0.01 |

Intrinsic Γ0 of 0.015 or 0.035 THz gives the same splittings within 0.5×10^-3 and Γ(0.1 T) of 0.051 and 0.076. Varying σ0 (3–5.5), γ (0.345–0.445) and the probe width (0.4 ps) changes the 1.2 T splitting only between 12.4 and 14.5×10^-3 (3.6 ps window; reproduced in Phase 7).

Reading: the bias in the splitting (6–23×10^-3 THz) is as large as or larger than the measured splittings (about 2–8×10^-3 THz), has their sign, and depends on the carrier conductivity under the line, hence on field and channel. It does **not** reproduce the sharp jump of Ωp+ to 29.7 THz, the q^-1 dip to −0.25 at 1.2 T, or a peak of the splitting at 1.2 T, and it gives only about a quarter of the regime-I ∆Γ. Assumptions: ideal single-cycle probe, no substrate echo, no noise, uniform weighting, the authors' fit range unknown. A different frequency range or window placement would change the numbers. **Phase 7 checks.** An independent rebuild (e^{-iωt} convention, explicit Fourier sums) reproduced the 3.6 ps values at 0 and 0.45 THz cyclotron frequency. The script centres the window at t = 0, while its probe peaks at −0.25 ps; the paper centres on the reference maximum, which gives Γ(0.1 T) = 0.071 instead of 0.064 and the same splitting. The widths depend strongly on this placement: shifts of ±1 ps give 0.028–0.092 THz. Raising the lower fit bound from 0.2 to 0.3 THz lowers the 1.2 T splitting to 10×10^-3. With no echo in the model, σ_t = 6.7 and 10 ps give 6.5 and 3.5×10^-3.

**Where the model does not match the data.** Splitting at 1.6 T: 17×10^-3 against about 1.7×10^-3 measured. Zero-field q^-1: +0.08 against −0.15. Γ+ does not rise by 34% up to 1.1 T. Between the 3.35 and 3.85 ps windows at 2 T, σ1 changes by 8% (σ+) and 15% (σ−) of the peak, against about 7% and 6% read from Fig. S1b. The model therefore shows that window bias can be large, not how large it is in these data.

**It is falsified as a concern** if the paper's own pipeline, applied to such a synthetic film, returns the input parameters.

**Claims affected.** A-03, C-01, C-04, D-01, D-02, E-01, E-02.

**What would close it.** Fit with the window included in the model, or use a record long enough (after echo removal) that parameters stop depending on σ_t; show Γp, νp, Ωp, q^-1 against σ_t from 3 to 10 ps, with the substrate echo (about 10 ps, Fig. S1a) modelled or removed.

The script (Python 3 and NumPy) that produced the table:

```python
"""Toy model: bias from a Gaussian time window on an UNCOUPLED phonon under a sweeping CR.
Needs numpy. Film: single-pole magneto-Drude + Lorentz phonon (constant at all fields)."""
import numpy as np

Z0, EPS0, D, NS = 376.73, 8.854e-12, 520e-9, 2.6
dt, N = 0.01e-12, 2**18
t = (np.arange(N) - N//4) * dt
f = np.fft.rfftfreq(N, dt) / 1e12                       # THz
ref = -t/0.25e-12 * np.exp(-t**2 / (2*0.25e-12**2))     # idealised probe pulse
Eref = np.fft.rfft(ref)
GRID = np.arange(0.2, 2.0, 0.0586)                      # spacing of the points in Fig. S2
OMEGA, NU0, S0, GAM = 23.0, 0.47, 4.5, 0.40             # THz, THz, kS/cm, THz

def film(nc, G0, sign):
    """sigma in S/m, synthesis convention exp(+i w t). sign: +1 co-rotating, -1 counter."""
    drude = S0*1e5 / (1 + 1j*(f - sign*nc)/GAM)
    w, w0 = 2*np.pi*f*1e12, 2*np.pi*NU0*1e12
    O, G = 2*np.pi*OMEGA*1e12, 2*np.pi*G0*1e12
    return drude + EPS0*O**2 * 1j*w / (w0**2 - w**2 + 1j*w*G)

def measured(nc, G0, sw):
    """Re(sigma+-) in kS/cm after windowing E_x, E_y and reference (sw in s; None = no window)."""
    Tp, Tm = (1/(1 + Z0*D*film(nc, G0, s)/(1+NS)) for s in (1, -1))
    ex = np.fft.irfft((Tp+Tm)/2 * Eref, N)
    ey = np.fft.irfft((Tp-Tm)/2j * Eref, N)
    W = 1.0 if sw is None else np.exp(-t**2/(2*sw**2))
    R = np.fft.rfft(ref*W)
    with np.errstate(all="ignore"):
        X, Y = np.fft.rfft(ex*W)/R, np.fft.rfft(ey*W)/R
        return [np.interp(GRID, f, ((1+NS)/(Z0*D)*(1/T - 1)).real)/1e5 for T in (X+1j*Y, X-1j*Y)]

def model(p, x):
    """Eqs. (S4)-(S6): Drude (s0, g, nc) + Fano phonon (Om, nu, G, 1/q)."""
    s0, g, nc, Om, nu, G, qi = p
    z = (Om/nu)**2 * nu**2/(nu**2 - x**2 - 1j*x*G) * (1 + 1j*nu*qi/x)**2 + (Om*qi/x)**2
    return (s0/(1 - 1j*(x-nc)/g)).real + (-2j*np.pi*x*1e12*EPS0*z).real/1e5

def fit(y, nc):
    """Levenberg-Marquardt least squares on the real part."""
    p = np.array([S0, GAM, nc, 23, 0.47, 0.05, 0.0]); lam = 1e-2; r = y - model(p, GRID)
    for _ in range(300):
        J = np.array([(model(p+h, GRID) - model(p, GRID))/1e-6 for h in np.eye(7)*1e-6]).T
        H = J.T @ J
        step = np.linalg.solve(H + lam*np.diag(np.diag(H) + 1e-9), J.T @ r)
        r2 = y - model(p+step, GRID)
        if np.all(np.isfinite(r2)) and r2 @ r2 < r @ r: p, r, lam = p+step, r2, lam/3
        else: lam *= 5
        if lam > 1e9: break
    return p

FIELDS = [(0.1, 0.0), (0.6, 0.20), (0.9, 0.34), (1.2, 0.45), (1.4, 0.55), (1.6, 0.66), (2.0, 0.87)]
for label, sw, G0 in (("no window", None, 0.025), ("3.35 ps", 3.35e-12, 0.025),
                      ("3.60 ps", 3.6e-12, 0.025), ("3.85 ps", 3.85e-12, 0.025),
                      ("3.60 ps, G0=0.015", 3.6e-12, 0.015), ("3.60 ps, G0=0.035", 3.6e-12, 0.035)):
    rows = []
    for B, nc in FIELDS:
        yp, ym = measured(nc, G0, sw)
        rows.append((B, fit(yp, nc), fit(ym, -nc)))
    print(label)
    for B, p, m in rows:
        print(f"  B={B:3.1f}  split={1e3*(m[4]-p[4]):5.1f}e-3  G+={abs(p[5]):.3f} G-={abs(m[5]):.3f}"
              f"  Om+={p[3]:.1f}  q+={p[6]:+.2f} q-={m[6]:+.2f}")
```

## Topic 2: Circular-channel separation and the carrier response
**What the paper does.** Analyzer at ±45°, ±B symmetrization, T± = Txx ± iTxy; one magneto-Drude term per channel.
**What standard practice requires.** A bound on channel mixing when a weak counter-rotating signal is the result (unverified judgement, P-18).
**Assessment.** Gap. The σ− channel shows a CR with 0.35–0.7 of the σ+ amplitude and 0.26–0.74 of its area at 3–6 T (f−/f+ = 0.16 expected) and a field-dependent high-frequency baseline. The single Drude term also omits the conjugate pole and excess σ− response that Secs. S3 describes.
**Claims affected.** B-02, C-02, F-03. **What would close it.** A known-isotropic calibration sample; Hall data.

## Topic 3: Sample characterization
**What the paper does.** One film; density asserted as 10^17 cm^-3; mobility from CR width.
**What standard practice requires.** Hall data for a film whose conductivity enters the argument.
**Assessment.** Gap. Sum rule on the paper's spectra gives at least 5×10^17 cm^-3 (A-02). The longitudinal valley would carry 36% of the in-plane weight (p.14) but no resonance at about 1.04 THz/T is seen in σ+ at 1–2.5 T either, which the paper discusses only for regime I; strain or depopulation would explain it (speculation).
**Claims affected.** A-02, B-02. **What would close it.** Hall and Shubnikov–de Haas data on this film.

## Topic 4: Lineshape fitting
**What the paper does.** Seven-parameter independent fits of σ1 only; correlations 0.83–0.90 near the crossing; σ2 not used; points 0.059 THz apart for lines 0.04–0.09 THz wide.
**What standard practice requires.** Joint fit of Re and Im, as in the comparison study [C-003], or a KK check.
**Assessment.** Gap. σ2 would constrain the carrier term and the asymmetry; σD2, which drives the splitting model, is inferred rather than measured. Line-maximum and centre splittings disagree (D-01).
**Claims affected.** C-01, C-03, D-01, E-03. **What would close it.** Global fit of Eq. S24 to Re and Im of both channels.

## Topic 5: Field-dependence models
**What the paper does.** Regime fits with empirical terms (gL, constant excess, narrow resonance, c0 + c1/B^2), tabulated with χ² in Table S3.
**What standard practice requires.** Disclosure of models, which is done, including the failures.
**Assessment.** Sound disclosure; the empirical terms chosen per regime are after-the-fact. **Claims affected.** C-03, D-03, E-01.

## Topic 6: Replication and availability
**What the paper does.** One film, one temperature; data on request; no code.
**What standard practice requires.** Deposited data and code.
**Assessment.** Gap (optional for verdicts). **What would close it.** Deposit raw ±B traces and fit code, which would let anyone run Topic 1 on the real data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Systematic uncertainties on headline values | departs | Topic 1; D-01 |
| P-3 | Propagation into derived values | departs | E-02 |
| P-4 | Calibration described | not enough detail to tell | Topic 2 |
| P-5 | Control where effect absent | departs (σ− is partial only) | C-02, Topic 2 |
| P-6 | Alternatives tested | departs | C-01, E-02 |
| P-7 | Processing robustness | departs | Topic 1 |
| P-8 | Raw data shown | complies in part (Fig. S1 traces at 2 T) | Topic 1 |
| P-9 | Evidence in proportion | departs | D-01, E-02 |
| P-10 | Abstract matches results | departs in part | C-02 |
| P-11 | Values beyond limits | complies (ionic excess stated) | D-04 |
| P-12 | Internal consistency | departs | A-02, D-03 |
| P-13 | Figures match text | departs in part | B-02 |
| P-14 | Sample size | departs (one film, not discussed) | Topic 6 |
| P-15 | Fit choices disclosed | complies | Topic 5 |
| P-16 | Linewidth independent of window | departs | Topic 1 |
| P-17 | Re and Im fitted | departs | Topic 4 |
| P-18 | Channel mixing bounded | departs | Topic 2 |
| P-19 | Carrier weight against density | departs | Topic 3 |
| P-20 | Positions robust to parametrization | departs | D-01 |

## Effect on verdicts
The Topic 1 calculation was run before the Phase 3 verdicts were written. Phase 7 then lowered E-02 (Unsupported, Critical to Partially Supported, Major); see 07_verification.md.
