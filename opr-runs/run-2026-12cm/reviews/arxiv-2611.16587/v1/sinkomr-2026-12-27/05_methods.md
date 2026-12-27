# Phase 5: Methods

## Topic 1: SANS and SAXS measurement and reduction

**What the paper does.** SANS at 1, 4, 12 m, 7.0 Å, 10% spread; SAXS with glassy-carbon absolute scale; both circularly averaged (p. 9).

**What standard practice requires.** Stated fit range, resolution, background treatment and sample descriptions (judgement).

**Assessment.** Instrument description sound and absolute units given. Gap: nothing on the SAXS samples' solvent, salt or preparation, or NP1's source; SAXS intensities fall towards zero near q = 0.1 1/Å (Fig. 3a), which suggests background over-subtraction (hypothesis); Eq. (11) has no resolution smearing.

**Claims affected.** D-01, D-03, D-05.

**What would close it.** Sample table, buffer subtraction shown, q range, smeared model for SANS.

## Topic 2: Forward model and interactions

**What the paper does.** Non-interacting spheres, Gaussian or Gamma radius distributions, constant b >= 0 (Eqs. 11, 20, 25, 26).

**What standard practice requires.** For charged particles at low salt, S(q) assessed by concentration series or screened-Coulomb model [C-005].

**Assessment.** Gap. This is the largest one: the salt comparison changes S(q) by construction, and the model has no term for it.

**Claims affected.** A-01, B-04, C-02.

**What would close it.** Dilution series; Hayter-Penfold S(q) fitted jointly.

## Topic 3: Inference and model selection

**What the paper does.** Exchange Monte Carlo, 40 replicas, evidence for three models (pp. 4, 13); Fig. 1d, e diagnostics.

**What standard practice requires.** Adequate fits, stated priors, null and synthetic-data tests [C-002].

**Assessment.** Sampler diagnostics are shown, which is sound. Gaps: priors for K = 2 and Gamma parameters not given (evidences depend on them); no residuals; posterior widths (±0.5 Å) are conditional on a model that misses the data; model selection not applied to the 0 mM sample or the mixture.

**Claims affected.** B-03, D-04, G-01, G-02.

**What would close it.** Priors table, residual plots, K = 1, 2, 3 on every sample.

## Topic 4: Number, volume and intensity weighting

**What the paper does.** Eqs. (9)-(11) use number-weighted P(R); mixtures are prepared and quoted by volume (Eq. 1, p. 5).

**What standard practice requires.** Convert to one basis before comparing (logic).

**Assessment.** Gap: Fig. 3d areas are 0.916 and 0.084; by volume that is 77:23. Digitisation and Gaussian areas computed by this review; recomputing the Fig. 3c fit curve from them shows the areas are number fractions.

**Claims affected.** D-05, B-06, B-07.

**What would close it.** Tabulated weights and volume fractions.

## Topic 5: Consistency between SAXS, SANS and DLS

**What the paper does.** Compares SAS fits with CONTIN and correlation functions (Figs. 2d, 3e).

**What standard practice requires.** Quantities from different methods reconciled (logic).

**Assessment.** Gap: DLS of the mixture implies an NP2 intensity weight near 0.75 where 0.30 is expected; NP2 DLS radius (≈ 100 Å) is below its SAXS radius (139 Å); the DLS shift with salt is expected from screening [C-005]. Including DLS at all, with raw correlation functions, is a strength.

**Claims affected.** C-02, E-02, F-01.

**What would close it.** Concentration-extrapolated, replicated DLS; composition check of the mixture.

## Topic 6: Availability

**What the paper does.** Data on request; code promised (p. 14, ref. 14).

**What standard practice requires.** Deposited data and code (core card C-AVAILABILITY).

**Assessment.** Gap: neither is available; Figs. S1-S5 are missing from the preprint.

**Claims affected.** A-06, G-04.

**What would close it.** Repository and supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | A-06; Topic 6 |
| P-2 | uncertainties and calibration | departs | D-01, D-03 |
| P-3 | null control for second population | departs | B-04, D-04 |
| P-4 | alternatives tested by measurement | departs | B-04, C-02 |
| P-5 | processing described and robust | departs | Topic 1 |
| P-6 | conclusions matched to results | departs | G-01, G-02 |
| P-7 | internal consistency | departs | B-01, D-05, F-01 |
| P-8 | replication and scatter | not enough detail to tell | Topic 1; no replicates reported |
| P-9 | goodness of fit | departs | D-01; Topic 3 |
| P-10 | structure factor | departs | A-01; Topic 2 |
| P-11 | selection validated on known data | departs | D-04, G-02; Topic 3 |
| P-12 | weighting basis | departs | D-05; Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5.
