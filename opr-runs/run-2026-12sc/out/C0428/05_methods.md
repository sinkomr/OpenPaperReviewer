# Methods

## Topic 1: Tunneling spectroscopy and gap fitting
**What the paper does.** dI/dV at 0.34 K (Fig. 1c, S1); anisotropic two-band McMillan fit with linear background (Note 2). The tunneling model is McMillan, Phys. Rev. 175, 537 [C-013]; the paper cites the Tc paper instead [C-014].
**What standard practice requires.** Energy resolution stated, thermal broadening included, one- versus two-band comparison, fit shown on data with the feature (reviewer judgement).
**Assessment.** Sound: low temperature and small modulation give sharp spectra. Gap: the fitted 4Ha spectrum lacks the shoulder; second-band parameters barely constrained; no spectrum count; no uncertainties for 2H; Γ is used for both broadening and coupling.
**Claims affected.** A-04, A-06, A-09.
**What would close it.** Fits to the Fig. 1c spectra, statistics over many positions, parameter correlations.

## Topic 2: Local wave-vector mapping
**What the paper does.** Hough-transform estimate of local wave-front angles after modulation by two test waves (p. 8).
**What standard practice requires.** Window size, filter, noise floor, drift treatment and a control field (reviewer judgement). A later preprint gives synthetic benchmarks and strain maps [C-007].
**Assessment.** Sound: measures the phase gradient without unwrapping; the Bragg map serves as an internal control for the vortices. Gap: none of the parameters or the noise floor is in this paper; one Bragg vector gives a partial strain measure; sensitivity (about 0.1-0.3 %) exceeds the strain associated with 1Q in 2H [C-001].
**Claims affected.** B-04, B-06, D-02, D-03, D-07.
**What would close it.** Sensitivity test on a single-phase 4Ha field; full displacement-gradient tensor.

## Topic 3: Samples
**What the paper does.** CVT growth, bulk XRD (p. 7).
**What standard practice requires.** Characterization of the measured polytype including stacking faults; matched growth for a comparison (reviewer judgement; disorder in 4H-NbSe2 reported [C-006]).
**Assessment.** Gap: different growth temperatures and cooling; no 4Ha composition; no stacking-fault or transport data on the crystals used.
**Claims affected.** A-01, A-07, E-01, E-02.
**What would close it.** Single-crystal diffraction with diffuse-scattering analysis, residual resistivity, matched growth.

## Topic 4: Ginzburg-Landau calculation (reviewer recomputation)
**What the paper does.** Minimizes Eqs. (3)-(5) with A=-100, C=210, D=100, E=-5.5, F=10, Aδ=1/|Gn|² (p. 7).
**Calculation.** Each energy was minimized over φ on a fine grid (0 to 12, 600,001 points), with x = δ/|Gn|, so the penalty is x²φ². Three readings:
- as printed: the state with Eq. (3) (labelled 1Q^I) is lowest everywhere for B from -6 to -2 and x from 0.65 to 1.05;
- Eq. (3) and (4) labels exchanged, Eq. (5) unchanged: the 1Q^C state is lowest everywhere;
- penalty and lock-in both on 1Q^C, neither on 1Q^I or 3Q (what Eq. (1) and the trial-state definitions on p. 7 give, up to the sign of δn): 1Q^C to 3Q boundary at x = 0.785 (B=-6), 0.866 (B=-5); 1Q^I to 3Q at B = -3.94; 1Q^C to 1Q^I at x = 0.945. Fig. 3e shows about 0.66, 0.78, -3.95 and 0.89. With E = -4.8 the last is 0.88 and the first 0.71. Phase 7 repeated the three readings with a separate script and obtained the same states and boundaries.
At x = 0.7 the energies are near -24 to -25, and φ² about 0.5 (1Q) and 0.16 (3Q). At x = 0.021 the penalty is about 2×10⁻⁴ and the lock-in gain |E|φ⁷ about 0.46.
**Assessment.** Gap: printed equations or parameters do not give the printed figure; the δ axis is not connected to the measured δ; the coupling term as written violates momentum conservation.
**Claims affected.** C-01, C-02, C-03, C-06, C-07.
**What would close it.** Released code and corrected equations.

## Topic 5: Sampling and statistics
**What the paper does.** Representative images and spectra.
**What standard practice requires.** Numbers of crystals, areas and spectra (reviewer judgement).
**Assessment.** Gap: none given; the vortex analysis is one field.
**Claims affected.** A-01, B-01, D-02, D-05.
**What would close it.** State the counts and show further fields.

## Topic 6: Availability
**What the paper does.** No data or code statement. A later preprint links analysis code [C-007].
**What standard practice requires.** Deposit of topographs, spectra and code.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** A repository with the raw data and the GL script.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on quantities | departs | A-04, A-06, B-03 |
| P-2 | Calibration and resolution | not enough detail to tell | Topic 1 |
| P-3 | Controls | departs | B-04, B-06 |
| P-4 | Alternatives measured | departs | A-01, E-01 |
| P-5 | Processing parameters stated | departs | Topic 2 |
| P-6 | Robustness to processing | not enough detail to tell | B-06, D-02 |
| P-7 | Consistency of numbers | departs | A-08; Tc 6.4 vs 6.2 K |
| P-8 | Recomputable numbers | departs | A-08, C-07, A-10 |
| P-9 | Sample counts | departs | Topic 5 |
| P-10 | Conclusions match results | departs | E-01, E-02 |
| P-11 | Data and code | departs | Topic 6 |
| P-12 | Fit constraint and reproduction | departs | A-04 |
| P-13 | Strain sensitivity | departs | B-04 |
| P-14 | GL consistency | departs | C-03, C-07 |

## Effect on verdicts
No verdict changed.
