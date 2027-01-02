# Phase 5: Methods deep-dive

## Topic 1: independent recalculation of the model

**What the paper does.** Plane-wave evolution of an incoherent band mixture through the switched sequences (Eqs. 1, 2, B1–B7, C1–C7).

**What standard practice requires.** Curves produced with the stated parameters for the sequence that was run.

**Assessment.** Gap. The script below (Python, NumPy) implements the stated model. It reproduces the STA theory of Fig. 3(c) with unscaled durations, the Fig. 6 theory with ×0.9 durations (31.6 against 31.5 ER after the jump, 25.4 against about 25 ER at the end), and the Fig. 4(c) curves only if τhold is multiplied by 1.33 (rms about 1 point; 12 points without). Phase 7 repeated this with separate code against the vector paths of the figures: Fig. 3(c) within 0.5 point, Fig. 4(c) 0.5 point rms at 1.33 × τhold and 12 points at τhold. No other reading tried gives the curves at the stated times (φ of either sign, 1.14 or 0.285; s = 160; τoff 0 or 18 µs; no five-band normalization; Eq. B3 or pure s start). Fitting s, φ and τoff freely gives about 2 points rms at s ≈ 113, φ ≈ 0.52.

Initial state: (s,p,d) = (0.825, 0.128, 0.047), inferred from the Fig. 3(c) curves; using Eq. B3 changes no conclusion (Fpop at stated times within 0.02).

```python
import numpy as np
hbar = 6.62607015e-34/(2*np.pi); m = 6.0151228*1.66053907e-27
d = 1064e-9/(2*np.sin(np.radians(10))); ER = hbar**2*(np.pi/d)**2/(2*m)
TU = hbar/ER*1e6                       # microseconds per time unit
n = np.arange(-15, 16); Q = -1 + (2*np.arange(27)+1)/27   # q in units of k_L
def H(q, s, phi):                      # p^2/2m + s ER cos^2(k_L x + phi), units of ER
    off = s/4*np.exp(2j*phi)*np.ones(n.size-1)
    return np.diag((q+2*n)**2 + s/2) + np.diag(off, -1) + np.diag(off.conj(), 1)
def U(q, s, phi, t):
    E, V = np.linalg.eigh(H(q, s, phi)); return (V*np.exp(-1j*E*t/TU)) @ V.conj().T
def fractions(t, init, durations=None, hold=False, phi=0.57, s=80):
    """five-band fractions; durations: STA sequence cut at time t; hold=True: phase reset, t = tau_hold"""
    tot = np.zeros(5)
    for q in Q:
        V0 = np.linalg.eigh(H(q, s, 0))[1]
        rho = (V0[:, :len(init)]*init) @ V0[:, :len(init)].conj().T
        if hold:
            u = U(q, s, phi, t) @ U(q, 0, 0, 20.0); rho = u @ rho @ u.conj().T; V = V0
        else:
            left = t
            for i, (depth, ph) in enumerate(((0,0), (s,0), (0,0), (s,phi), (0,0))):
                step = left if i == 4 else min(left, durations[i])
                if step <= 0: break
                u = U(q, depth, ph, step); rho = u @ rho @ u.conj().T; left -= step
            V = np.linalg.eigh(H(q, s, phi if t >= sum(durations[:3]) else 0))[1]
        tot += np.real(np.einsum('ia,ij,ja->a', V[:, :5].conj(), rho, V[:, :5]))
    return tot/tot.sum()

init = np.array([0.825, 0.128, 0.047]); seq = np.array([22, 15, 5, 9, 9.])
for tau in (4, 8, 12, 16, 20):
    print(tau, fractions(tau, init, hold=True).round(3), fractions(1.33*tau, init, hold=True).round(3))
for scale in (1.0, 0.9):
    print(scale, fractions(60*scale, init, durations=scale*seq).round(3))
```

**Claims affected.** A-08, B-03, B-07, B-08, C-03, C-04.

**What would close it.** Release of the simulation code and parameters.

## Topic 2: timing and lattice-depth calibration

**What the paper does.** s = 80 as a target; a global factor 0.9 for the STA sequence; AOM time 0.8 µs.

**What standard practice requires.** Depth measured by diffraction or modulation spectroscopy [C-006] [C-007]; pulse shapes measured.

**Assessment.** Gap. No depth calibration is described. The phase-reset data are fitted better by s ≈ 115 (rms 5 points) or holds 1.44× longer than by the stated values (14 points). The same depth applied to the STA data fits them no better than s = 80, so no single explanation is established.

**Claims affected.** B-06, C-03, C-04.

**What would close it.** Kapitza–Dirac or parametric calibration, photodiode traces of depth and a heterodyne record of the phase step.

## Topic 3: band-mapping readout and fit

**What the paper does.** 4 ms ramp, 9 ms TOF, five error-function templates on a 16-shot average.

**What standard practice requires.** An adiabatic ramp [C-006]; momentum-to-position scale including field curvature [C-004].

**Assessment.** Gap, mostly of description. Δ quoted as 120.8 µm does not match the zones drawn (about 145 µm). Curvature is not mentioned. The fit baseline and population above the g zone are not discussed. Errors are fit errors only. The five fractions sum to 100% by construction; the model's five-band share is 89–94% at the end of the sequence, which the paper's wording "within the lowest five bands" covers.

**Claims affected.** A-06, A-07, B-04, B-16.

**What would close it.** TOF calibration, per-repetition spread, residuals.

## Topic 4: controls and agreement measure

**What the paper does.** Compares data with one model using Fpop.

**What standard practice requires.** A null run and a measure that separates competing predictions.

**Assessment.** Gap. No run without the phase step is shown. Fpop stays above 0.9 for a flat distribution against the post-jump STA data and cannot separate the scaled from the unscaled sequence (both ≥ 0.96).

**Claims affected.** B-09, C-04.

**What would close it.** Residuals in units of the error bars; a φ = 0 control.

## Topic 5: optimization of the sequence

**What the paper does.** L-BFGS within unstated bounds (App. B).

**Assessment.** Gap. Under the stated model the quoted durations are not a local maximum of the p fraction with 5 µs lower bounds (51.3% against up to 57.6%).

**Claims affected.** B-02.

**What would close it.** Bounds, objective and initial state.

## Topic 6: availability

**What the paper does.** Data on request; no code.

**Assessment.** Gap: neither the data nor the code behind the model curves can be checked directly.

**Claims affected.** none directly.

**What would close it.** A data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and propagation | departs | A-07, B-04 |
| P-3 | calibrations described | departs | Topic 2; A-04, A-05 |
| P-4 | null comparison | departs | Topic 4; B-01 |
| P-5 | alternatives measured | not enough detail to tell | C-07, B-17 |
| P-6 | processing described, robust | departs | Topic 3 |
| P-7 | conclusions match results | departs | C-02, B-09 |
| P-8 | internal agreement | departs | A-06, A-08, B-08, C-04 |
| P-9 | sample size, selection, scatter | departs | B-04, B-05 |
| P-10 | momentum scale, adiabaticity | departs | Topic 3 |
| P-11 | lattice depth calibration | departs | Topic 2 |
| P-12 | pulse sequence as executed | departs | Topic 2; B-06 |

## Effect on verdicts

No verdict changed.
