# Phase 5: Methods deep-dive

## Topic 1: Energy scale and resolution

**What the paper does.** Calibrates on lead X and gamma lines and quotes resolutions to ±0.05 eV (p. 4).

**What standard practice requires.** A stated scale uncertainty at the analysis energies, carried into the limit (checklist P-9; reviewer's judgement).

**Assessment.** Gap. The source paper validates the LED scale only to better than 10% [C-001], and an earlier run quotes 8% [C-005]. Recalculation in this review (same optimum-interval setup, comparing expected signal counts in 0.155-2 keV with the signal energies scaled): a -10%/+10% scale change moves the coupling limit by about +14 to +40% / -10 to -27% between 1 and 0.55 GeV/c2, and by under 10% at 10 GeV/c2. This is an approximation, not a rerun of the paper's analysis.

**Claims affected.** A-04, A-06, D-01, D-02.

**What would close it.** Quote the scale uncertainty per die and a band on Fig. 3.

## Topic 2: Performance at threshold

**What the paper does.** Lowers the threshold to 155 eV with a multi-channel filter, subtracts noise, quotes about 50% cut efficiency (p. 4).

**What standard practice requires.** Efficiency versus energy to threshold and a noise-trigger estimate there [C-005].

**Assessment.** Gap. No efficiency curve; the data were triggered online at 4.5 sigma of a single-channel filter [C-001]; the two dice disagree in the first bin. The source shows flat LED efficiency only down to about 0.23 keV, under the earlier filter [C-001]. A trigger turn-on centred at 149 eV with 33 eV width (an assumed model) would weaken limits near 0.55 GeV/c2 by about 20% and at 1 GeV/c2 by about 10%.

**Claims affected.** A-05, A-08, A-10, D-02.

**What would close it.** Efficiency measured with injected pulses from 100 to 600 eV; per-die trigger spectra of both signs.

## Topic 3: Limit setting and reproducibility

**What the paper does.** Optimum interval on unbinned events, no background subtraction in the limit (p. 5).

**What standard practice requires.** The method of [C-007] with stated halo parameters [C-008].

**Assessment.** Sound. This review recomputed the limits with its own rate code (28Si, Helm form factor, stated halo, 31.1 eV Gaussian smearing, efficiency applied once) and its own Monte Carlo optimum-interval thresholds, using events reconstructed from the vector points of Fig. 2 spread evenly within each bin.

| Interaction | Paper, 1 GeV/c2 | Recomputed |
|---|---|---|
| anapole (GeV^-2) | 4.5 | 4.8 |
| magnetic dipole (mu_B) | 2.3e-5 | 2.5e-5 |
| electric dipole (GeV^-1) | 1.2e-5 | 1.3e-5 |
| millicharge (e) | 1.2e-7 | 1.18e-7 |
| charge radius (GeV^-2) | 4.0e-3 | 4.5e-3 |

At 3 and 10 GeV/c2 the agreement is within about 20%. At 0.65 GeV/c2 the paper's limits are about 1.8 times weaker than recomputed and at 0.55 GeV/c2 2-3 times weaker, in the conservative direction; an efficiency falling towards threshold is one possible reason. Gap: event list, efficiency and code are not given.

**Claims affected.** D-01, D-02, C-04.

**What would close it.** Release the event list, efficiency curve and limit code.

## Topic 4: Surface operation and the dark-matter flux

**What the paper does.** Assumes the standard halo flux at the detector (p. 2).

**What standard practice requires.** A check that large couplings do not stop the particles before they arrive [C-009].

**Assessment.** Not discussed; an estimate made here finds no ceiling problem at the limits. Using the mean nuclear energy loss in silica rock at the limit couplings and 300 km/s, the stopping length at 1 GeV/c2 is about 1.6 x 10^3 km for millicharge and above 10^4 km for the others, so building, air and lead are negligible. For millicharge part of the flux arriving through the Earth would be slowed, lowering the rate by at most about a factor of 2. Separately, millicharged particles at these charges may be expelled from the Galactic disk [C-006], so the millicharge limit is conditional on the assumed local density.

**Claims affected.** D-01 (caveat).

**What would close it.** One sentence with the estimate and the assumption.

## Topic 5: Background description

**What the paper does.** Compares a Geant4 model with the data and makes no subtraction (p. 5).

**Assessment.** Sound for an upper limit: the unexplained rise is stated and kept as signal candidates, which is conservative. The 6.8 x 10^4 level quoted beside Fig. 2 belongs to the earlier selection.

**Claims affected.** B-01 to B-04.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap. The vector figure allows the binned spectrum to be recovered, but not events, efficiencies or code.

**Claims affected.** D-01, D-02.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and detail | not enough detail to tell | Topic 6 |
| P-3 | same samples and values | complies | A-02 |
| P-4 | recomputable numbers | complies | D-01, D-06, A-09 |
| P-5 | separate data in panels | complies | Fig. 3 panels differ |
| P-6 | figures match text | departs | B-01, D-03 |
| P-7 | scope of conclusions | departs | E-01 |
| P-8 | citations carry statements | departs | A-07 |
| P-9 | uncertainties carried | departs | A-04, A-06; Topic 1 |
| P-10 | processing described | not enough detail to tell | A-10; Topic 2 |
| P-11 | noise near threshold | departs | A-08, A-10 |
| P-12 | efficiency versus energy | departs | A-08; Topic 2 |
| P-13 | background comparison | complies | B-02, B-03 |
| P-14 | limit procedure | complies | C-04; Topic 3 |
| P-15 | operator coefficients | complies | C-01 |
| P-16 | kinematics and isotopes | complies | C-02, D-06, D-07 |
| P-17 | cross-checks shown | departs | C-03 |
| P-18 | overburden | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
