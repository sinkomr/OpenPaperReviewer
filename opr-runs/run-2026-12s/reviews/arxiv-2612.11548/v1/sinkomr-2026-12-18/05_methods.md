# Phase 5: Methods deep-dive

## Topic 1: Tunnel spectroscopy and gap extraction

**What the paper does.** Unheated I–V curves at 25–700 mK; sum-gap and matching-peak voltages extracted from steepest rises; gaps from Eq. B2; BCS-shape fits (App. B, Fig. 2, p. 3, p. 9).
**What standard practice requires.** The same two features are used in [14] (C-002) to identify gaps; the extraction should state the field and give uncertainties (P-28).
**Assessment.** Sound, with a gap: the procedure is standard and the paper states that the gaps are correlated reconstructions; the magnetic field at which Fig. 2 was taken and uncertainties on the gaps are not given. Recomputed ratio 0.472; Tc,2 = 1.217 K as stated.
**Claims affected.** A-02, A-03.
**What would close it.** State the field and give gap uncertainties.

## Topic 2: Heater calibration and thermal state

**What the paper does.** Two series heater junctions, bias through 1 MΩ, power taken as half of IH VH; electrode temperatures not measured; heater dependence 0–2300 pW in Fig. 6 (p. 3, App. A3).
**What standard practice requires.** For a thermoelectric attribution, a hot-electrode temperature from a fit of Eq. B1 (P-26, benchmark [14]) and the total power dissipated (P-27, benchmark [24]).
**Assessment.** Gap. The arithmetic reproduces (136 pW; 68 pW) and the 0 pW control is shown, but PH rests on an equal partition, no temperature is derived, the abstract number (100 pW) disagrees, and the curves are unchanged between 22 and 73 pW. My BCS model reproduces the size of Fig. 1(c) at a hot-electrode temperature of ≈ 0.4 K, which makes a thermal picture plausible but is not a fit.
**Claims affected.** A-04, A-05, A-07, A-10, D-04.
**What would close it.** Fit Eq. B1 to the heated characteristics; give the power in Rs and the abstract's origin.

## Topic 3: Electrical measurement and gain reconstruction

**What the paper does.** Stepped quasi-static acquisition alternating modulated and reference points; the output is reconstructed from the current (Eq. A2); gain from a linear fit; ten cycles averaged; rd from a locally smoothed DC sweep (App. A2, A4).
**What standard practice requires.** A calibrated channel for each quantity the gain depends on, an output measured or cross-checked (P-5, P-25, benchmark [24] definition of gain), a stated modulation scheme.
**Assessment.** Gap, small. Drift is handled by alternating reference points. The calibrations (current amplifier, divider, Rseries) and the junction-voltage cross-check are not given; the systematic effect on 11.4 dB is about ±0.3 dB for a 5 % error (calculation, B-03). Modulation frequency, number of phase points and dwell time are not stated.
**Claims affected.** B-03, C-01, C-04.
**What would close it.** Direct VT versus reconstruction at one point; calibrations.

## Topic 4: Gain, linearity and what is not measured

**What the paper does.** Gain at three loads (Fig. 3), versus x for three bath temperatures and two amplitudes (Fig. 5a), LTHD from five harmonics (Eq. 2, Fig. 5b), Device B (Figs. 7–8).
**What standard practice requires.** [24] specifies gain, 1 dB compression, THD, input-referred noise, bandwidth and thermal load (P-24).
**Assessment.** Gap for the scope of the conclusion. Gain and THD are given with statistical uncertainties; noise, bandwidth and compression are not measured, which the paper says. Fig. 5(b) includes only points whose harmonics exceed 5× noise.
**Claims affected.** C-03, C-04, C-06, D-03.
**What would close it.** Frequency-dependent gain and input-referred noise; LTHD from the DC curve.

## Topic 5: Replication and device coverage

**What the paper does.** Device A throughout; Device B in Figs. 7–8; 25 mK mainly, 100 and 200 mK for Device A (App. A2, C).
**What standard practice requires.** Samples named once, with their data shown (P-16, P-20).
**Assessment.** Gap. The second device's DC characteristic, gaps and heating power are not shown. Units of replication are cycles of one setting; no uncertainty reflects device-to-device spread.
**Claims affected.** C-05, C-08, C-09.
**What would close it.** Device B's characterization; more devices if a performance figure is claimed.

## Topic 6: Consistency of numbers across the paper

**What the paper does.** Same quantities appear in abstract, text, captions and appendices.
**What standard practice requires.** One value per quantity (P-16, P-17).
**Assessment.** Sound except one item: the abstract's 100 pW against 68 pW (and ≈ 70 pW) elsewhere. Rechecked and agreeing: RT·A (2.85 × 10³ vs 2.9 × 10³), 11 kΩ construction (7.78 dB vs 7.8), Ic from a standard estimate (3.4 µA), Tc,2, PH.
**Claims affected.** A-05.
**What would close it.** Correct the abstract.

## Topic 7: Availability

**What the paper does.** No data or code availability statement.
**What standard practice requires.** A statement and, where possible, a repository (P-1, P-2).
**Assessment.** Gap: the main results are I–V sweeps that could be deposited; the analysis (smoothing for rd, gain fit, LTHD) is described only briefly.
**Claims affected.** none directly.
**What would close it.** Deposit the data and the analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis detail | departs | B-03; Topic 3, 7 |
| P-3 | Uncertainty on headline quantities | departs | C-01; B-03; A-02 |
| P-4 | Uncertainty propagation | departs | A-04; Topic 2 |
| P-5 | Calibration described | departs | B-03; Topic 3 |
| P-6 | Control with effect absent | complies | A-06, A-09 (0 pW) |
| P-7 | Expectation protection | not enough detail to tell | C-05; Topic 5 |
| P-8 | Alternatives tested | departs | A-06, A-07, A-10 |
| P-9 | Processing steps described | departs | B-01, B-03 |
| P-10 | Unprocessed beside processed | departs | B-01 (smoothed Fig. 1c; Fig. 6 raw-like) |
| P-11 | Robustness to processing | not enough detail to tell | B-01, C-03 |
| P-12 | Evidence for tier-3 claims | not applicable | none are tier 3 |
| P-13 | Independent lines of evidence | complies | C-08, D-01 |
| P-14 | Conclusions match results | departs | D-03, D-04 |
| P-15 | Values beyond limits | complies | C-04 (Ic and gains checked) |
| P-16 | Consistency of samples and values | departs | A-05, C-08 |
| P-17 | Recomputable numbers | complies | A-01, A-04, C-02 |
| P-18 | Figures show what text says | complies | Figs. 1–8 read |
| P-19 | Panels show different data | complies | Figs. 3, 4, 6, 8 |
| P-20 | Unit of replication | departs | C-01, C-05 |
| P-21 | Effect sizes with uncertainties | complies | C-01 |
| P-22 | Exclusions and selection disclosed | departs | C-03, C-06 |
| P-23 | Scatter fits the measurement | complies | C-01, C-03 |
| P-24 | Amplifier figures of merit | departs | D-03; Topic 4 |
| P-25 | Gain definition and measured output | departs | B-03 |
| P-26 | Hot-electrode temperature fit | departs | A-07; Topic 2 |
| P-27 | Total power dissipated | departs | D-04 |
| P-28 | Gap extraction consistent | complies | A-02; Topic 1 |

## Effect on verdicts

No verdict changed.
