# Methods deep-dive

## Topic 1: PL intensity comparisons across thickness and devices

**What the paper does.** Overlays spectra from different flakes in a.u. and uses the Si Raman line as reference (Fig. 1a, 1c); compares 2L/2L and 2H samples in words (p. 10).

**What standard practice requires.** Equal or stated excitation and integration, a constant internal standard and a stated background treatment (unverified judgement).

**Assessment.** Gap. Power and integration time are not given, panels a and c are on different scales, the 3L Raman line differs from the rest, and no background is subtracted.

**Claims affected.** A-01, A-02, A-11, B-03, C-06.

**What would close it.** Power, times, subtraction recipe, integrated areas with repeats.

## Topic 2: Stark analysis and dielectric constants

**What the paper does.** Linear fits to tracked maxima (Fig. S2), converted with 3/7 (p. 5); slopes for 3L/3L quoted without fits (pp. 11-13).

**What standard practice requires.** Fits shown for every quoted slope; constants with a source and range [C-002], [C-003].

**Assessment.** The 4L-6L fits are shown and are a strength. The 3L/3L slopes have no shown fits; one (D-07) does not match my figure reading. Constants differ from the cited source; absolute lengths carry about 10-15 per cent.

**Claims affected.** A-05, A-06, D-01, D-07, D-09.

**What would close it.** Tracked points, fit ranges, uncertainties, constants.

## Topic 3: Domain identification and switching

**What the paper does.** KPFM before the top electrode, PL after field (Fig. 3b); one hysteresis loop (Fig. 4); a symmetric control (Fig. S8).

**What standard practice requires.** Domain state known at the optical spot and repeated switching [C-007] (abstract, phenomenon only; the procedure is unverified judgement).

**Assessment.** Building a symmetric control is sound practice; its zero-field result does not reproduce the splitting. Branch assignment, repeats and leakage data are missing.

**Claims affected.** C-02, C-03, D-04, D-05, D-11, E-02.

**What would close it.** Spots far from walls in both domain types, repeated loops, maps before and after, leakage current.

## Topic 4: GW-BSE analysis and field model

**What the paper does.** Spinor GW-BSE for 4L and 6L with full disclosure of cutoffs, meshes, window and decomposition (S4).

**What standard practice requires.** Convergence tests; states followed by character when a field is applied; degeneracy-summed comparisons (unverified judgement).

**Assessment.** Documentation and the optical decomposition are thorough and sum correctly. No convergence test; single representative states from degenerate groups; fixed-rank level following.

**Claims affected.** B-01, B-04, B-06.

**What would close it.** Convergence data, field spectra weighted by dipole strength, 3L and 5L.

## Topic 5: Sample numbers

**What the paper does.** One flake per thickness, one or two spots per domain, one loop.

**What standard practice requires.** Stated numbers of independent samples and repeats.

**Assessment.** Gap; trends and assignments are device observations.

**Claims affected.** A-01, A-03, A-07, C-03, D-04.

**What would close it.** A second thickness series and repeated spots and loops.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited spectra and analysis inputs.

**Assessment.** Gap.

**Claims affected.** All quantitative claims.

**What would close it.** A repository with spectra, maps and BSE outputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | noise and background in intensities | departs | A-01; Topic 1 |
| P-2 | absent-effect controls | departs | C-06, D-11 |
| P-3 | numbers of samples | departs | Topic 5 |
| P-4 | text-figure agreement | departs | A-11, D-07 |
| P-5 | peak extraction shown | departs | Topic 2 |
| P-6 | uncertainty of derived lengths | departs | A-05 |
| P-7 | conclusions match results | departs | E-01, E-02 |
| P-8 | data and code | departs | Topic 6 |
| P-9 | alternatives to hybridization | departs | A-08 |
| P-10 | equal measurement conditions | not enough detail to tell | Topic 1 |
| P-11 | internal standard | departs | A-02 |
| P-12 | cited constants and numbers | departs | A-06, A-09 |
| P-13 | GW-BSE handling | departs | Topic 4 |
| P-14 | domain identity at the spot | departs | C-03, D-05 |
| P-15 | leakage and charging | not enough detail to tell | D-04 |
| P-16 | map registration and contrast | departs | C-02, C-05, D-10 |

## Effect on verdicts

No verdict changed.
