# Phase 5: Methods deep-dive

## Topic 1: Sample series and replication

**What the paper does.** Two sample sets (Sec. 2.1); TComp series repeated in a second run for d ≥ 3 nm (Fig. 4).

**What standard practice requires.** A stated list of samples with data for each, and replication where the conclusion depends on it.

**Assessment.** Sound in part: the independent second run is a real strength and shows the ordering with d. Gaps: 13 of 15 announced combinations plotted; no repeat at d = 0 or 1.5 nm, where the non-monotonic claim lives; morphology and magnetic sets do not share d = 1.5 nm.

**Claims affected.** C-03, C-07.

**What would close it.** The missing combinations and repeats at small d.

## Topic 2: Morphology

**What the paper does.** Contact-mode AFM on uncapped Au/Pt (Sec. 2.2).

**What standard practice requires.** Roughness of the interfaces that matter, with scan size, tip and statistics stated (unverified judgement).

**Assessment.** Gap: proxy surface only; scan size, number of scans and error-bar meaning not stated; no XRR, which is non-destructive.

**Claims affected.** A-01, A-03, A-05, E-02.

**What would close it.** XRR on every capped stack.

## Topic 3: Magnetometry and TComp extraction

**What the paper does.** VSM; substrate diamagnetism subtracted; moments in emu; loops on warming; TComp from sign change (main text) or divergence (SI), uncertainty the largest of several estimates.

**What standard practice requires.** One stated criterion applied to all samples; care with background and spurious signals for moments of order 1e-5 emu [C-017].

**Assessment.** Sound: two independent signatures (sign change, hard-loop divergence) agree for the representative sample. Gap: per-criterion values not tabulated; sign-change values in Fig. S3 are up to about 18 K below Fig. S2; 400 K lies outside the measured window; no blank-substrate measurement reported.

**Claims affected.** B-02, B-06, C-02.

**What would close it.** A per-sample table of criteria and a blank substrate measured in the same sequence.

## Topic 4: Loop decomposition

**What the paper does.** Two tanh sub-loops (Fig. 3).

**What standard practice requires.** Residuals and parameter uncertainties.

**Assessment.** Gap: about 14% amplitude misfit at 150 K; points near TComp omitted (disclosed).

**Claims affected.** B-03, B-05.

**What would close it.** Residuals and uncertainties.

## Topic 5: Composition and chemistry

**What the paper does.** Fixes nominal thicknesses; caps with 5 nm Au.

**What standard practice requires.** Verification of deposited amounts and of oxidation in rare-earth films (unverified judgement); selective Tb oxidation is documented for ion-bombarded Tb/Co multilayers [C-009].

**Assessment.** Gap: no areal densities, no oxygen profile.

**Claims affected.** A-07, C-08, D-01.

**What would close it.** RBS or ICP and a depth profile before and after heating.

## Topic 6: Atomistic simulation

**What the paper does.** Vampire Monte Carlo, one Co/Tb period, 5+5 layers (SI).

**What standard practice requires.** Composition and period representative of the samples, and reported boundary conditions, anisotropy and statistics (unverified judgement).

**Assessment.** Gap: 50 at.% Tb against about 26-31 at.% in the samples (from bulk densities); 3 nm period against 1.4-1.6 nm.

**Claims affected.** E-01, E-03.

**What would close it.** A model at the experimental areal densities.

## Topic 7: Availability

**What the paper does.** No data or code statement; no simulation input files.

**Assessment.** Gap. Loops and M(T) for most samples are not available.

**Claims affected.** B-07, D-03.

**What would close it.** A repository with M(H), M(T), AFM files and Vampire inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 4, 6 |
| P-3 | Samples consistent | departs | Topic 1; C-07, D-03 |
| P-4 | Agreement recomputable | departs | C-06, B-05 |
| P-5 | Figures match text | departs | B-02, B-05, C-07 |
| P-6 | Separate data differ | complies | Fig. 2 repeats Fig. S1a by design (same sample) |
| P-7 | Control comparison | complies | buffer series itself; d = 0 included |
| P-8 | Alternatives measured | departs | Topic 5; D-01 |
| P-9 | Choices fixed or blind | not enough detail to tell | no statement |
| P-10 | Evidence for headline | departs | A-01, C-03 |
| P-11 | Conclusions match results | departs | F-03, F-04 |
| P-12 | Values beyond limits | departs | C-02 |
| P-13 | Processing described | departs | Topic 4 |
| P-14 | Independent samples | departs | Topic 1 |
| P-15 | Effect sizes, representatives | complies | error bars on TComp; representative sample named |
| P-16 | Uncertainty and calibration | departs | A-01, C-06 |
| P-17 | Spurious small moments | not enough detail to tell | Topic 3 |
| P-18 | One TComp criterion | departs | B-06 |
| P-19 | Relevant roughness | departs | Topic 2 |
| P-20 | Amounts and oxidation | departs | Topic 5 |
| P-21 | Simulation representative | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
