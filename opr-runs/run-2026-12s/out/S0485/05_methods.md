# Methods deep-dive

## Topic 1: Optimization of t, defocus and N

**What the paper does.** Gaussian-process BO with at least 500 evaluations, restarts, iteration and regularization sweeps (Figs. 2, S3-S5, S7).

**What standard practice requires.** Optimizer convergence shown with repeated trials from random starts, as in [C-005], and sensitivity to fixed settings.

**Assessment.** Sound at 2 kV. Restarts and sweeps were not repeated for 5, 8, 30 kV or BaTiO3. The error minimum is shallow (relative 3e-4 for 20 A).

**Claims affected.** B-01, B-03, B-08, B-09

**What would close it.** Restarts for each dataset.

## Topic 2: Forward-model systematics

**What the paper does.** Elastic multislice, one probe mode, 1 px detector blur, regularization 0.2; the paper states the thermal and wrap-around limitations (Sec. 4).

**What standard practice requires.** A known-truth simulation to bound bias, as used for MEP metrology [C-010].

**Assessment.** Gap: no simulated or phantom test of t* or t_a. Restarts and sweeps within one model cannot reveal a shared offset.

**Claims affected.** C-03, D-04, D-09

**What would close it.** Simulated Si with amorphous faces, thermal displacements, experimental dose.

## Topic 3: Reference thickness measurements

**What the paper does.** EELS log-ratio with lambda = 138 nm; BaTiO3 cross-section of a sister film.

**What standard practice requires.** lambda accuracy about 20% and dependent on collection angle [C-007] [C-008]; reference on the same location with uncertainty.

**Assessment.** Gap: collection angle unstated, registration to the 4D-STEM area undescribed, BaTiO3 reference has no uncertainty and is a different film. EELS as an independent method is a strength.

**Claims affected.** C-02, C-04

**What would close it.** State angles; co-registered measurements; same-specimen cross-section.

## Topic 4: Depth response and interface fitting

**What the paper does.** Per-column 3x3 px profiles, symmetric double erf, exclusion B(x2-x1)<2, four criteria compared (Table S4, Fig. S13).

**What standard practice requires.** Depth response measured and compared with feature size [C-009].

**Assessment.** Sound: exclusion counted, four criteria agree to 0.3 nm. Gap: transition widths of 7-9 nm (Fig. S6b, one 2 kV column) exceed the 3-7 nm layers measured at 2-8 kV; all criteria are half-height variants.

**Claims affected.** D-02, D-04, D-08, D-09

**What would close it.** Simulate layers of 0-7 nm and report recovery.

## Topic 5: Sampling and statistics

**What the paper does.** One area of 2.3 x 2.3 nm2 per voltage; 100-118 columns; bars are min-max.

**What standard practice requires.** Independent units stated; uncertainty with components.

**Assessment.** Gap: columns in one area are not independent specimens; no combined uncertainty for t_a or t*.

**Claims affected.** D-04, D-05, D-09

**What would close it.** Several areas per voltage; an uncertainty budget including t*.

## Topic 6: Data and code

**What the paper does.** Zenodo DOI for raw data, volumes and code.

**What standard practice requires.** Deposit with identifier.

**Assessment.** Sound as declared; contents not inspected here.

**Claims affected.** E-05

**What would close it.** Not needed.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposited | complies | E-05; Topic 6 |
| P-2 | Uncertainties on headline values | departs | D-04; Topic 5 |
| P-3 | Systematics carried into t_a | departs | D-04 |
| P-4 | Calibrations described | not enough detail to tell | E-04; Topic 3 |
| P-5 | Control of known amorphous thickness | departs | Topic 2 |
| P-6 | Alternatives to amorphous layer | departs | D-02, D-04, D-11 |
| P-7 | Processing described and robust | complies | B-02, B-08, D-08 |
| P-8 | Evidence proportionate | departs | C-03, C-04 |
| P-9 | Internal agreement | departs | B-01, D-08, D-10 |
| P-10 | Independent units | departs | Topic 5 |
| P-11 | Exclusions disclosed | complies | D-07 |
| P-12 | Depth resolution against layer size | departs | D-02, D-04; Topic 4 |
| P-13 | Validation on known truth | departs | Topic 2 |
| P-14 | Reference on same location with uncertainty | departs | C-02, C-04 |
| P-15 | EELS angle and lambda stated | departs | A-03; Topic 3 |
| P-16 | Like-for-like literature comparison | not enough detail to tell | D-10 |

## Effect on verdicts

No verdict changed.
