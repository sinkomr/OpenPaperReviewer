# Methods deep-dive

## Topic 1: Single-photon pulse acquisition and averaging

**What the paper does.** Prominence-based finding, pile-up rejection, ±3σ window, upsampled alignment, averaging (Sec. III C).

**What standard practice requires.** A repeatable description, with pulse counts and ideally an uncertainty band.

**Assessment.** Sound in description; gap in that counts per trace and uncertainties are absent.

**Claims affected.** B-05.

**What would close it.** Counts and standard errors per time bin.

## Topic 2: Comparing pulse shapes

**What the paper does.** Overlays unnormalised traces on log axes (Figs. 3, 4, C1).

**What standard practice requires.** Normalised traces and residuals when a statement is about shape.

**Assessment.** Gap. Reading the plotted curves shows energy-ordered differences of up to about 30% (B-05), a non-ordered volume trend at later times (C-01) and a membrane/substrate difference of about 30% (B-08). These readings come from the vector paths in the PDF, not from the deposited data.

**Claims affected.** B-05, B-07, B-08, C-01.

**What would close it.** Normalised overlays with uncertainty.

## Topic 3: Modelling

**What the paper does.** Diffusive Rothwarf–Taylor equations with a measured tail term, one spatial dimension, resonator convolution.

**What standard practice requires.** Parameter sweeps or fits and a stated measure of agreement [C-002].

**Assessment.** Sound in using independently estimated parameters; gap in that no sweep of Dqp or initial width is shown and agreement is judged by eye.

**Claims affected.** B-06, B-07, C-02, C-03.

**What would close it.** Sweeps over Dqp, initial width and clustering.

## Topic 4: Temperature, read power and controls

**What the paper does.** Appendices A–C vary temperature, read power and phonon environment.

**What standard practice requires.** Controls stated with their ranges.

**Assessment.** Sound for read power on the phase tail; gap for phonon trapping (one condition) and the unexplained saturation of τtail.

**Claims affected.** B-08, B-09, B-10, D-05, D-07.

**What would close it.** Fluctuation data at pulse temperatures; all C1 conditions.

## Topic 5: Consistency of derived numbers and labels

**What the paper does.** Quotes estimates in Secs. II and V.

**What standard practice requires.** Numbers that recompute; consistent labels.

**Assessment.** Gap: δnqp(0), n0qp, 3.3 fs; 2.4 against 3.36 µm³; device of Fig. 1(b); Fig. C1 line styles; Fig. 3 legend says Eq. (2) for circles defined by Eq. (3); text refers to Fig. 3(a) and 3(b) where 3(b) and 3(c) are meant. Scattering times and resolving-power Fano limits reproduce.

**Claims affected.** A-03, A-06, B-08, C-01.

**What would close it.** Corrections.

## Topic 6: Availability

**What the paper does.** Zenodo deposit for data and scripts.

**What standard practice requires.** A repository with identifier.

**Assessment.** Sound as stated; contents not opened in this review.

**Claims affected.** None.

**What would close it.** Nothing needed.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | noise and scatter shown | complies | B-01; Topic 1 |
| P-2 | processing described | complies | A-07 |
| P-3 | data and code | not enough detail to tell (deposit not opened) | Topic 6 |
| P-4 | uncertainties | departs | B-04, B-10, E-02 |
| P-5 | responsivity calibration | not enough detail to tell | B-04 |
| P-6 | numbers recompute | departs | A-03, A-06, D-02 |
| P-7 | controls | departs | B-08, C-01 |
| P-8 | conclusions match results | departs | B-07, B-09, D-05 |
| P-9 | quantitative model agreement | departs | C-02, C-03 |
| P-10 | citations used correctly | departs | D-09 |
| P-11 | energy dependence by shape | departs | B-05, C-01 |
| P-12 | alternatives tested | departs | B-06, D-01 |
| P-13 | resolving power separation | complies | E-02 |
| P-14 | consistency of samples and figures | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
