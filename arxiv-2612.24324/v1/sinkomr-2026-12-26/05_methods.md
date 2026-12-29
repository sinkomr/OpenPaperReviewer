# Phase 5: Methods deep-dive

## Topic 1: Crystals and surface imaging

**What the paper does.** Self-flux growth, powder and single-crystal XRD, EDX named, UHV STM at 78 K on cleaved crystals (Secs. 2.1, 2.2).
**What standard practice requires.** Composition with numbers; termination identified by spectroscopy or simulation.
**Assessment.** Sound for phase identification and hexagonal atomic order. Gap: no EDX result, no termination-sensitive measurement.
**Claims affected.** A-01, A-02, A-05.
**What would close it.** EDX table; dI/dV on both terraces.

## Topic 2: Units and mutual consistency of the transport data

**What the paper does.** ρ(T) (Fig. 2a), Δσ(B) (Fig. 2b), Kohler plot (2c), Hall (3), in-plane angle dependence (4).
**What standard practice requires.** One set of units and scales, recomputable from raw data.
**Assessment.** Gap, affecting several results. (i) Fig. 3a and Fig. 3c differ by about 400 in carrier density and have opposite trends at 300 K. (ii) The Kohler abscissa is about 7.7 times what Fig. 2a allows. (iii) Δσ in Fig. 2b corresponds to a relative change of about 0.0014 % at 3 T, against about 0.1 % MR in Fig. 2c. (iv) In-plane ρxx in Fig. 4a reaches 118 times ρ(0) and vanishes at 0°. (v) Fig. 3b exceeds ρxx by about 23 times. (vi) Fig. 4d,f are in µΩ·cm, Fig. 4b,e in mΩ·cm.
**Claims affected.** B-05, B-07, C-01, D-02, D-05, E-01, E-02, E-04.
**What would close it.** Raw resistances, sample dimensions and contact geometry, and regenerated figures.

## Topic 3: Weak-antilocalization analysis

**What the paper does.** HLN plus βB² fitted to Δσ (Eq. 1).
**What standard practice requires.** Sheet conductance with a stated thickness, a justified two-dimensional regime, parameters with uncertainties and fit windows [C-005].
**Assessment.** Gap. No thickness, no β, no window, visible misfit at 2 K (less at 5 K), two-dimensional regime not tested.
**Claims affected.** B-06 to B-10.
**What would close it.** Field-angle dependence, thickness series, residuals, fit-window study.

## Topic 4: Quantum-oscillation analysis

**What the paper does.** d(MR)/dB against 1/B over 4–7 T; fan diagram with N = 1–5.5.
**What standard practice requires.** FFT, stated background and smoothing, indices consistent with F/B, intercept read on the N axis, quarter-period derivative offsets [C-003].
**Assessment.** Gap. The quoted intercept is a 1/B value; indices are offset by about 10; phase offsets ignored.
**Claims affected.** C-01 to C-05.
**What would close it.** FFT-constrained refit of σxx extrema to the full 9 T.

## Topic 5: Hall and planar-Hall processing and controls

**What the paper does.** Low-field Hall feature shown with background removed; PHE and AMR at one rotation geometry.
**What standard practice requires.** Stated (anti)symmetrisation, both polarities, misalignment control [C-004].
**Assessment.** Gap. No processing is described; no control for contact mixing or tilt.
**Claims affected.** D-02, D-03, D-04, E-01, E-05, G-02.
**What would close it.** Raw sweeps in both directions, swapped contacts, remount.

## Topic 6: First-principles calculations

**What the paper does.** FPLO GGA-PBE, Wannier model, Z2 indices, surface spectral functions.
**What standard practice requires.** Stated structure, convergence, Wannier-fit quality, each claimed invariant computed.
**Assessment.** Mixed. Basis and convergence criteria are stated and the Wannier count (81 = 9 + 4×9 + 4×9) is consistent. Gaps: cell differs from the cited experiment; no mirror Chern calculation; no Wannier-band comparison.
**Claims affected.** F-01, F-03, F-04, F-05.
**What would close it.** Mirror Chern number; band overlay; rerun at the experimental cell.

## Topic 7: Statistics, uncertainty and availability

**What the paper does.** One quoted uncertainty (c = 0.1308 ± 0.0010). Number of crystals not stated. No data or code statement.
**Assessment.** Gap.
**Claims affected.** B-08, B-09, C-02, G-03.
**What would close it.** Uncertainties, sample count, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7; B-03, B-12 |
| P-2 | Analysis reproducible | departs | Topics 2-5 |
| P-3 | Uncertainties | departs | Topic 7; B-08, B-09 |
| P-4 | Calibration | not enough detail to tell | A-03, A-04 |
| P-5 | Controls | departs | B-04, D-02 |
| P-6 | Alternatives measured | departs | B-11, D-03, D-04 |
| P-7 | Processing steps | departs | C-01, D-02, E-01 |
| P-8 | Evidence vs claim size | departs | B-11, C-04, G-05 |
| P-9 | Conclusions match results | departs | F-04, G-04 |
| P-10 | Physical limits | departs | D-02, E-01 |
| P-11 | Consistent values and units | departs | Topic 2; F-01, F-07 |
| P-12 | Recomputable numbers | departs | C-02, D-05, E-02, E-04 |
| P-13 | Figures show what text says | departs | G-01, E-01 |
| P-14 | Separate data | not enough detail to tell (no duplicated panel noticed) | - |
| P-15 | Sample number | departs | Topic 7; G-03 |
| P-16 | Analysis choices | departs | B-06, B-09, E-03 |
| P-17 | Landau fan method | departs | C-02, C-03 |
| P-18 | HLN normalisation | departs | B-07, B-08 |
| P-19 | AMR/PHE relation and tilt | departs | E-02, E-05, G-02 |

## Effect on verdicts

No verdict changed.
