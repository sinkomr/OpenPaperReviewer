# Methods deep-dive

## Topic 1: Magnetotransport and what is counted as negative MR

**What the paper does.** Rzz(B) and Rzx(B) of gated Hall bars to 32 T; ΔR/R0 quoted including oscillations (Figs. 1e, 2c).
**What standard practice requires.** Separate quantum Hall and SdH minima from a smooth background; analyze the conductivity tensor where |Rzx| ≥ Rzz [C-001, C-002].
**Assessment.** Sound: both components are measured, over a wide gate range, with an electron/hole contrast in one system. Gap: the tensor is not inverted and plateau regions are counted into the headline percentage.
**Claims affected.** A-01, A-04, E-01.
**What would close it.** σxx(B,T) from the tensor; quantized regions marked.

## Topic 2: Curvature fitting and processing

**What the paper does.** A0 + F0|B| − C0B² over 1-8 T for the angle scans, with downsampling and exclusion filters (SI 4); parabolas over wider fields in Fig. 5b.
**What standard practice requires.** Symmetrize, state windows, report all parameters, uncertainties and exclusions.
**Assessment.** Sound: the angle-scan procedure is written down. Gap: F is discarded as "anti-symmetric" although even; F values, covariance, number of excluded sets and fit windows for Figs. 5b, 5e, 5f are missing; Fig. 5b parabolas hold only below the turnover, about 20 T.
**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-06, A-09.
**What would close it.** Released data and fit code; refits without F and with windows varied.

## Topic 3: Controls and alternative mechanisms

**What the paper does.** p-type contrast, two field-rotation planes, temperature series, second device.
**What standard practice requires.** Tests that separate interaction corrections, quantum Hall minima, chiral anomaly and current jetting [C-001, C-002, C-003, C-004].
**Assessment.** Sound: the rotation and temperature series are informative and show that the effect follows mostly the normal field. Gap: no alternative is tested quantitatively.
**Claims affected.** B-01, B-03, B-06, E-01, E-02.
**What would close it.** Tensor analysis with (μB)² ln T scaling; multiple contact configurations for B parallel to current.

## Topic 4: The two-band theory

**What the paper does.** Weyl Hamiltonian, perturbative Drift-Zeeman term, quantum-metric diffusion.
**What standard practice requires.** All factors evaluated at the same field; gauge invariance; a number for the predicted size.
**Assessment.** The interband velocity-metric identity in SI Sec. 1 is a standard two-band result. Gap: B dependence of gij is neglected although it cancels that of (Δε)² for B along y; the Drift-Zeeman derivation drops a same-order term; no magnitude; Hall response absent. Eq. (6) omits a factor λz in its odd term relative to SI Eq. (62).
**Claims affected.** C-02, C-03, C-04, D-02.
**What would close it.** Recalculation with gij(k, B) and the conductivity tensor.

## Topic 5: Samples, consistency and availability

**What the paper does.** Growth and fabrication described; figures at several gate settings.
**What standard practice requires.** Device list with thickness and geometry; data statement.
**Assessment.** Gap: no device table, thickness or L/W per figure; no data or code statement; contact metal is Ni/Au in Methods and Ni/Ti-labelled in Fig. 1a; density ranges differ (p.6, p.19); 35 T / 42 T stated against 32 T shown; Fig. S1 caption says θ is measured from the sample plane, Fig. 3 from the normal; SI cites a nonexistent Eq. (89).
**Claims affected.** A-08, A-03.
**What would close it.** A device table and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 5 |
| P-2 | Uncertainties | departs | Topic 2; D-04 |
| P-3 | Control without effect | complies | A-05, B-02 |
| P-4 | Alternatives tested | departs | Topic 3; E-01 |
| P-5 | Processing described | departs | D-03 |
| P-6 | Evidence for tier 3 | departs | E-02 |
| P-7 | Consistency | departs | Topic 5; A-08 |
| P-8 | Device count, selection | departs | D-03; Topic 5 |
| P-9 | Quantum Hall separation | departs | A-01 |
| P-10 | Interaction correction | departs | E-01 |
| P-11 | Longitudinal alternatives | departs | B-01, B-03 |
| P-12 | Fits reproduce data | departs | D-01 |
| P-13 | Metric at finite field | departs | C-03 |
| P-14 | Symmetry allows field | not enough detail to tell | C-01 |

## Effect on verdicts

No verdict changed.
