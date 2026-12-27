# Phase 5: Methods deep-dive

## Topic 1: THz emission measurement as used

**What the paper does.** Transmission geometry, 800 nm, 35 fs, 1 kHz, 0.25 mJ/cm2, electro-optic sampling in 2 mm ZnTe, wire-grid polarizers, split-coil magnet, 10 to 300 K, up to 7 T (p.1-2, Fig. 1a). Field-odd and -even decomposition by pairing opposite field sweeps (p.3).

**What standard practice requires.** Emission studies that claim a mechanism normally show fluence dependence, pump-direction and sample reversal, and thickness series (C-001, C-002 in this review).

**Assessment.** Sound for what it shows: a clean, reproducible-looking waveform set with the control of reversing field, circular and linear pump polarization, and substrate-side pumping, and a clearly stated odd/even separation. Gap: a single fluence, no pump-direction reversal, no thickness series, no spot size or noise level, undefined time zero.

**Claims affected.** C-02, C-04, C-05, C-07, C-09, D-06, D-08.

**What would close it.** Fluence series, pump-direction reversal, thickness series, stated noise and time-zero convention.

## Topic 2: Sample preparation and characterization

**What the paper does.** 30 nm Mn2.86Ga on MgO(110), UHV sputtering, ICP composition, MgO/W cap, theta-2theta XRD only (p.1-2, Fig. 1b).

**What standard practice requires.** Epitaxial Mn3Ga films are characterized by structure, magnetization and transport (C-012, abstract) so that the magnetic state is known; composition determines the low-temperature behaviour (C-004, C-005).

**Assessment.** Gap. XRD is consistent with the out-of-plane orientation (recomputed peak positions agree, B-02), but no in-plane epitaxy, magnetization, dc Hall/Nernst, or low-temperature structure. The composition (about 74.1 at% Mn) lies outside the bulk hexagonal range quoted in C-004 and C-006, with no uncertainty. Every statement that the film is in an octupolar state at 10 K rests on literature for other compositions.

**Claims affected.** A-03, B-01, B-02, D-03, D-07, E-05, E-07, F-07, F-08.

**What would close it.** Magnetometry, dc anomalous Hall and Nernst loops from 10 to 300 K, rocking curves and phi scans, composition with uncertainty, low-temperature diffraction.

## Topic 3: Calibration, controls and nulls

**What the paper does.** Bare MgO substrate at 7 T (Fig. 1c); field reversal; substrate-side pumping; LP, LCP and RCP pumping; zero field.

**What standard practice requires.** A null where the effect should be absent and tests aimed at each alternative mechanism (P-6, P-7).

**Assessment.** Sound for the substrate and window background (shown at one field only), field reversal, polarization and interface controls. Gap: no control against the ordinary photo-Nernst effect at 7 T (the authors' own C-002 shows it exists under these conditions), none against dipole emission from the net moment, and no non-magnetic or paramagnetic reference film. The detection response, amplitude scale (arbitrary units everywhere), temperature at the film under pumping, field and rotation-angle zero are not described.

**Claims affected.** B-04, C-04, C-07, C-09, D-04, D-07, E-05.

**What would close it.** A nonmagnetic film or the film above its ordering temperature measured in the same fields; dc coefficients of the same film; calibrated amplitude.

## Topic 4: Data processing

**What the paper does.** Peak amplitudes from the waveforms (at t = 0 for the easy plane and at 0.8 ps for the hard axis); peak-to-peak in Fig. 4b; odd/even decomposition; sinusoidal fits (Fig. 3a); reference curves (Fig. 3b); FFT (Fig. 1d).

**What standard practice requires.** Each step described and shown to survive reasonable alternatives (P-8, P-10).

**Assessment.** Gap, limited: the choice of different time points for the two configurations means the "opposite sign" and relative sizes (Fig. 2c, 2d) depend on that choice; no raw waveforms with both field signs are shown for the hard axis; no fit parameters are reported. At 0 T the odd/even decomposition is unavailable, which matters for E-08.

**Claims affected.** D-02, D-06, D-07, E-01, E-04, E-08.

**What would close it.** Waveform overlays at both fields, the peak definition varied (fixed delay, peak-to-peak, spectral amplitude), fit parameters with uncertainties, and half-differenced angular scans after opposite remanent preparations.

## Topic 5: Statistics, replication and uncertainty

**What the paper does.** No error bars, no uncertainty on coercive field, remanence, fractions or kink temperature, one film, one fluence (as far as stated), no repeats.

**What standard practice requires.** Uncertainties on headline quantities and the number of independent samples (P-3, P-19, P-20).

**Assessment.** Gap. Scatter in Fig. 3 and in the loops looks modest, so the main qualitative features are not in doubt, but quantitative statements (phase difference, 34%, 190 K) cannot be given an uncertainty, and reproducibility across films is unknown.

**Claims affected.** D-02, E-01, F-01, F-06, F-08.

**What would close it.** Repeated sweeps, a second film, and uncertainties on the fitted values.

## Topic 6: Consistency within and between figures

**What the paper does.** Same film and conditions in Figs. 1 to 4.

**What standard practice requires.** The same quantity with the same value throughout (P-15 to P-18).

**Assessment.** Mostly sound. Recomputed: 24% and 16% (F-01), 34% against 33% (D-02), the XRD peak positions (B-02). Items: the Fig. 1e inset amplitude (about 5) differs from the peak (about 3.8) and peak-to-peak (about 8.6) in the same panel (Q-1); the easy-plane peak at 7 T is about 3.9 in Fig. 1c and about 4.5 in Fig. 2c (different time points and field-odd part). Traces in Figs. 1c, 1e, 1f, 2a and 4a appear to be different measurements (different shapes and noise); none was seen to be reused under a different label.

**Claims affected.** C-02, D-02, F-01.

**What would close it.** Define the amplitude plotted in each panel.

## Topic 7: Availability of data and code

**What the paper does.** "available from the corresponding authors upon reasonable request"; no code statement; no supplement.

**What standard practice requires.** A repository with an identifier or a stated reason (P-1, P-2).

**Assessment.** Gap (small): data on request only; the analysis is simple but unspecified.

**Claims affected.** none directly.

**What would close it.** Depositing the waveforms of Figs. 2 to 4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 4, 7 |
| P-3 | Uncertainties on headline numbers | departs | Topic 5; D-02, E-01, F-01 |
| P-4 | Uncertainty carried into derived values and x | departs | Topics 2, 5; B-01 |
| P-5 | Calibration described | departs | Topic 3 |
| P-6 | Control where effect absent | complies in part (substrate at one field) | Topic 3; B-04 |
| P-7 | Alternatives tested by measurement | departs | Topic 3; C-07, C-09, D-07, E-05 |
| P-8 | Each processing step described | departs | Topic 4 |
| P-9 | Raw data shown beside processed | departs (field-odd only for the hard axis) | Topic 4; D-09, E-08 |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 4; D-06 |
| P-11 | Tier-3 evidence strength | departs | E-05, E-07, F-08 |
| P-12 | Independent lines of evidence | departs (one technique) | A-03, D-03, D-07, E-07, F-08 |
| P-13 | Conclusions match results | departs in part (abstract wording stronger) | C-09, E-05, F-08 |
| P-14 | Values beyond established limits | complies (coercive field is larger than the cited bulk value; composition outside the bulk range, noted) | B-01, D-02 |
| P-15 | Same value everywhere | complies in part (inset amplitude) | Topic 6 |
| P-16 | Derived numbers recomputable | complies | D-02, F-01 |
| P-17 | Figures show what text says | complies in part (arbitrary units, reference curves not fits) | Topic 6; E-04 |
| P-18 | Separate measurements are different data | complies | Topic 6 |
| P-19 | Number of independent samples | departs (one film) | Topic 5; E-07, F-08 |
| P-20 | Effect sizes with uncertainties | departs | Topic 5; E-04 |
| P-21 | Analysis choices disclosed | departs in part | Topic 4; F-06 |
| P-22 | Scatter fits the measurement | complies (scatter looks modest, no sign of over-smoothing) | D-01, D-05 |
| P-23 | Fluence dependence | departs | Topic 1; C-09 |
| P-24 | Thickness and pump-direction reversal | departs | Topic 1; C-04, C-05, C-09 |
| P-25 | Sign and size against dc ANE | departs | C-09, D-07, F-04 |
| P-26 | Dipole and field-linear contributions separated | departs | C-07, D-04, D-07, E-05 |
| P-27 | Quantitative estimate of expected emission | departs | C-05, C-08, F-05 |
| P-28 | Film magnetic state characterized | departs | Topic 2; A-03, D-03 |
| P-29 | Composition within stability range | departs (outside the bulk range, no uncertainty) | Topic 2; B-01, F-07 |
| P-30 | Quantitative symmetry model for angular data | departs | E-03, E-04, E-05 |

## Effect on verdicts

No verdict changed.
