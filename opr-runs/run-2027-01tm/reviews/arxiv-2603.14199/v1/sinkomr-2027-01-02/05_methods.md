# Methods

## Topic 1: Growth and structural characterization

**What the paper does.** MBE on SrTiO3(111) with RHEED oscillations for thickness (SI Note 6, Fig. S29), in situ ARPES, AFM (S1), cross-section STEM (Figs. 4j, 5, S12, S26-S28).

**What standard practice requires.** Logic: a structural statement holds at the scale sampled.

**Assessment.** Sound for layer identity and local order; the RHEED plus sub-band cross-check is a good one. Gap: nothing probes domain boundaries or MBT coverage over large areas.

**Claims affected.** A-02, A-04, A-06.

**What would close it.** Large-area LEEM or AFM with MBT coverage; ARPES mapping of an MBT/BT film.

## Topic 2: ARPES and gap extraction

**What the paper does.** 6 eV micro-ARPES and He lamp spectra at 13 K; Gaussian fits for gaps (S7, S18).

**What standard practice requires.** Uncertainties from the fit model and background.

**Assessment.** Sound for dispersions and layer assignment; the 1-5 QL series is clear. Gaps: the 2 QL fit is not shown; "approximately 1 meV" errors are not derived; no energy-calibration statement.

**Claims affected.** F-02, G-01, G-02.

**What would close it.** Show all gap fits with background and window variations.

## Topic 3: Photon-energy contrast (orbital character)

**What the paper does.** Difference of 6 eV and 40.8 eV (BT) or 21.2 eV (MBT/BT) maps after one scale factor (156 for BT).

**What standard practice requires.** Logic: intensity differences read as orbital weight require matrix elements and final states to be controlled.

**Assessment.** Gap: atomic cross sections are not tabulated at 6 eV in the paper's own Fig. S9; the SI itself invokes final-state suppression at 21.2 eV.

**Claims affected.** C-02, F-05, F-06.

**What would close it.** Photon-energy and polarization series with one-step calculations for inverted and non-inverted cases.

## Topic 4: Time-resolved ARPES

**What the paper does.** 800 nm pump, 206 nm probe; two damped cosines fitted to EDC positions; frozen-phonon DFT.

**What standard practice requires.** Fitted phases with uncertainties; tracking of the bands that bound the gap.

**Assessment.** The mode identification is sound (FFT and thickness dependence). Gap: phases not quoted; PSS not resolved; the inference to topology rests on one calculation.

**Claims affected.** D-04, D-05, D-07.

**What would close it.** Higher-statistics delay scans resolving the PSS.

## Topic 5: STM/STS

**What the paper does.** Line spectroscopy across one 0/2 QL and one 0/1 QL boundary, 5 mV modulation, 4 K.

**What standard practice requires.** Several edges, in-gap maps, absolute bias of features [C-007 shows edge spectroscopy of this kind].

**Assessment.** Gap: one edge, V_dp not given, control with a higher noise floor.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** In-gap conductance maps along several edges; quoted V_dp.

## Topic 6: Calculations against data

**What the paper does.** Wannier tight binding with field (Fig. 1), DFT frozen phonon (Fig. 2g), Green-function edge states (S8, S25).

**What standard practice requires.** A stated invariant and consistent gaps [C-001 gives parity for BT].

**Assessment.** Qualitatively consistent with earlier theory. Gaps differ between figures (about 15 meV indirect in Fig. 1h, about 55 meV in Fig. 2g) and from the 91 meV measured; no Z2 value is quoted.

**Claims affected.** B-02, B-04, C-01.

**What would close it.** One set of structural parameters and fields, a table of gaps and Z2.

## Topic 7: Data and code

**What the paper does.** Data on request; figure data behind a temporary Zenodo review link; no code.

**What standard practice requires.** A persistent identifier.

**Assessment.** Gap in v1.

**Claims affected.** none.

**What would close it.** A public DOI with raw spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topics 2, 4 |
| P-3 | Uncertainties and origin | departs | D-05, F-02 |
| P-4 | Uncertainty carried into comparisons | departs | D-02, G-06 |
| P-5 | Calibrations described | not enough detail to tell | Topic 2 |
| P-6 | Null control | departs | E-02 |
| P-7 | Selection guarded | not enough detail to tell | E-03 |
| P-8 | Alternatives measured | departs | C-02, E-03 |
| P-9 | Processing described | complies | Note 1, S14, S18 give steps |
| P-10 | Unprocessed data shown | complies | S10, S17 show single-energy maps |
| P-11 | Robust to processing | not enough detail to tell | Topic 3 |
| P-12 | Evidence proportional | departs | E-03, F-06, G-05 |
| P-13 | Abstract matches results | departs | E-03, G-09 |
| P-14 | Values beyond limits | complies | G-01 |
| P-15 | Consistency across text and SI | departs | A-06, G-02, F-04 |
| P-16 | Numbers recomputable, figures match | departs | G-06 |
| P-17 | Separate panels, separate data | complies | panels compared by eye; Fig. 3c and 3d share edge and substrate traces by design |
| P-18 | Number of samples and spots | departs | Topics 1, 5 |
| P-19 | Scatter fits noise | complies | D-04 |
| P-20 | Matrix elements excluded | departs | C-02, F-05 |
| P-21 | Gap-edge bands compared | departs | D-07 |
| P-22 | Edge conductance along several edges | departs | E-03 |
| P-23 | STS gap at ARPES energy | not enough detail to tell | E-01 |
| P-24 | Invariant and consistent gaps | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
