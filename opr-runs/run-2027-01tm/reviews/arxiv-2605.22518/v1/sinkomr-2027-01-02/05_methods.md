# Phase 5: Methods deep-dive

## Topic 1: THz emission and polarization analysis

**What the paper does.** 400 nm pump, waveplate scans, electro-optic sampling of E_x with a stated field-calibration formula (p. 12).
**What standard practice requires.** A second-order photocurrent is proportional to pump intensity and has the polarization dependence the symmetry permits [C-002].
**Assessment.** Sound in design: QWP and HWP scans, two domains, a measurement above T_N. Gap: pump energy and polarization for Figs. 1–3, the crystal orientation and the Néel direction of the THz sample are not stated; Fig. S3 is far from proportional to pump energy.
**Claims affected.** C-06, F-03, F-04, D-04.
**What would close it.** A fluence series to low energy, and a table of settings per figure.

## Topic 2: Separating helicity-odd from helicity-even signals

**What the paper does.** Half-sum and half-difference of RCP and LCP traces (Fig. 2d); ratio of their spectra (Fig. 3c).
**What standard practice requires.** A small difference of two large signals needs a null test that the two settings deliver equal amplitude and timing (review's judgement, no outside source).
**Assessment.** A 17% amplitude difference and 42 fs delay would reproduce Figs. 2d and 3c. The 75 K null (Fig. S2b) argues against one that large, on a surface signal; no reference-emitter test and no decomposition for the second domain are shown.
**Claims affected.** C-02, C-03, E-02, E-03.
**What would close it.** The same waveplate settings on a non-magnetic emitter, and the difference for both domains.

## Topic 3: Temperature series, subtraction and fitting

**What the paper does.** 79 K data or fit values subtracted; Eq. 3 fits; power laws with T_N fixed at 68 K over 40–67 K (p. 3, Fig. S4).
**What standard practice requires.** Unsubtracted data, fit uncertainties and range tests [C-001 gives the log-log procedure used for SHG].
**Assessment.** Gap: A1(T) conflicts with the linear-pump trace of Fig. 1g; Fig. 2e plots the half-wave-plate fits, not the quarter-wave-plate ones; subtracting a fitted amplitude with a phase term (A2 cos(4φ−φ0)) as a scalar is only valid if the phases match, which is not stated. No uncertainties on β.
**Claims affected.** D-01, D-02, D-04, D-05, D-06.
**What would close it.** Raw scans and a joint fit with a complex background.

## Topic 4: SHG domain readout and field cooling

**What the paper does.** Crossed SHG with quadrupole background fixed from 80 K; ten cooldowns per field sign; zero-field and along-spin controls (Fig. 1c,d, S1).
**What standard practice requires.** Resolving the 180° state through interference with a reference contribution [C-001].
**Assessment.** Sound. Counts and controls support deterministic selection. The number of crystals is not stated, and the SHG crystal is not shown to be the THz flake.
**Claims affected.** A-02, A-04, A-03.
**What would close it.** Repeat on a second crystal and on the THz sample.

## Topic 5: Symmetry analysis

**What the paper does.** Irrep analysis for D3d and C3i and magnetic point groups (pp. 13–16).
**What standard practice requires.** Consistent tensor forms between sections.
**Assessment.** Largely sound. Errors: Eq. 1/S18 y component, swapped real and imaginary definitions on p. 3, angle convention of S20. None changes the x-component fits.
**Claims affected.** F-01, F-02, F-04, F-03.
**What would close it.** Correct the three expressions.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** τ = 223 ± 48 fs; no other uncertainties; data "on request" beyond the paper; "Codes are not used".
**What standard practice requires.** Stated uncertainty and accessible data.
**Assessment.** Gap: origin of ±48 fs, sample count and the fitting code or procedure are absent, although fits are central.
**Claims affected.** D-02, D-03, E-03.
**What would close it.** Deposit raw traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 6; E-03 |
| P-3 | absent-effect comparison | complies | B-02, C-04, A-04 |
| P-4 | protection against expectation | not enough detail to tell | Topic 6 |
| P-5 | alternatives tested | departs | D-06, E-02 |
| P-6 | processing steps described | departs | Topic 3 |
| P-7 | raw data shown | departs | Topic 3 |
| P-8 | robust to processing choices | departs | D-02, D-04 |
| P-9 | tier-3 evidence strength | departs | D-05, E-02 |
| P-10 | independent lines of evidence | departs | D-05, E-02 |
| P-11 | conclusions match results | departs | D-05, G-04 |
| P-12 | values beyond benchmarks | complies | E-04 |
| P-13 | values consistent everywhere | departs | D-04, F-01, F-02 |
| P-14 | numbers recomputable | departs | D-03, D-04; τ recomputes |
| P-15 | figures show what text says | not enough detail to tell | C-03 |
| P-16 | separate panels, separate data | complies (S1b states it repeats Fig. 1c) | Topic 4 |
| P-17 | sample and repeat numbers | departs | A-02, Topic 6 |
| P-18 | effect sizes with uncertainties | departs | D-03 |
| P-19 | exclusions and choices disclosed | not enough detail to tell | Topic 3 |
| P-20 | scatter fits noise | complies | Figs. 2c, 3c scatter visibly |
| P-21 | uncertainties stated | departs | D-02, E-03 |
| P-22 | model assumptions in uncertainty | departs | E-03 |
| P-23 | calibration described | departs (field formula given; heating not) | C-06 |
| P-24 | linear in pump energy | departs | C-06 |
| P-25 | reversal per polarization channel | departs (implicit in Fig. 2a, not shown separately) | C-03 |
| P-26 | pump-setting artifact excluded | partly (Fig. S2b null) | E-02 |
| P-27 | angles and orientation stated | departs | F-03, F-04 |
| P-28 | domain state verified, background separated | complies for SHG sample; not enough detail for THz sample | Topic 4 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed several (see 07_verification.md).
