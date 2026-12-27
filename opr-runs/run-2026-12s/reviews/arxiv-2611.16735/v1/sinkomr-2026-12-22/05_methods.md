# Phase 5: Methods

## Topic 1: Kerr depinning-field measurement
**What the paper does.** Wide-field longitudinal Kerr imaging during field sweeps, steps of 0.002–0.005 mT; one loop per array (Methods, p.11).
**What standard practice requires.** Repeated sweeps where depinning is stochastic, with a distribution per site.
**Assessment.** Direct imaging of wall position is sound and establishes direction and order. Gap: one loop gives two values per geometry, so reproducibility is barely sampled, and field calibration is not described.
**Claims affected.** E-02, E-03, D-06, B-03.
**What would close it.** Tens of loops on a few arrays; per-row distributions.

## Topic 2: Selection and like-for-like comparison
**What the paper does.** Excludes first and penultimate rows of graded arrays (III.C.1); compares a graded pair's branch gap with a periodic array's full range (III.C.3).
**What standard practice requires.** Same exclusions and same statistic on both sides.
**Assessment.** Gap. Exclusion data are not shown and it is not said whether the periodic array was treated alike.
**Claims affected.** E-02, E-03, D-06.
**What would close it.** Standard deviation per row group, same rows removed, for both.

## Topic 3: Fits and scaling forms
**What the paper does.** Linear fits of H vs 1/bx; a two-parameter fit H·bx vs p·bx (Fig. 11). No coefficient uncertainties.
**What standard practice requires.** Uncertainties, and a comparison with the simpler form before a new variable is credited.
**Assessment.** The 1/bx trend is sound and reproduces in an independent refit. Gap: the periodicity term is not tested against its absence. Refit of 74 digitized cooperative constant-b points (read error about ±0.01 mT): p·bx form R² 0.764; bx form R² 0.763; bx form with b-dependent intercept R² 0.817. With 13 digitized E-array points added: 0.726 and 0.717 for the first two. The digitized set omits some overlapping symbols.
**Claims affected.** F-06, F-09, F-10.
**What would close it.** The point table and a nested-model comparison.

## Topic 4: Pinning models
**What the paper does.** Elastic (narrow-wall) and rigid expressions, eqs. 2–6.
**What standard practice requires.** Validity conditions checked; more predictions than free parameters.
**Assessment.** Algebra of eqs. 5 and 6 follows from eqs. 1 and 4 (units T). Text writes ΔL_DW = bx + 2Δz tan θ where L_DW is meant. Gap: δ, σ0 and two σ′ are all set from the data; eq. 6 is invalid for b = 2.5 µm with δ = 3.8 µm. The source reports that finite width softens elastic fields without significantly changing the asymmetry [C-001], so it does not remove the elastic ratio's disagreement.
**Claims affected.** F-05, F-08.
**What would close it.** Independent δ and σ(z), or micromagnetics.

## Topic 5: XMCD-PEEM
**What the paper does.** Co L3 imaging, multi-azimuth vector reconstruction with learned image registration (ref. 35, in preparation).
**What standard practice requires.** Stated registration accuracy.
**Assessment.** Single-projection and vector images are adequate for qualitative texture identification. Gap: registration error not given; few walls imaged; no field sequence.
**Claims affected.** C-02, C-03, C-05.
**What would close it.** Registration residuals; counts over several walls; field series.

## Topic 6: Film and sample characterization, availability
**What the paper does.** SQUID and MOKE of the free film (suppl.); XRD mentioned, not shown; no data or code statement.
**What standard practice requires.** A list of samples and available data [none cited].
**Assessment.** Film characterization is good. Gap: no per-array parameter table, no point data.
**Claims affected.** A-01.
**What would close it.** A table of the fifteen arrays and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 2, 3 |
| P-3 | uncertainties on derived values | departs | Topic 3; F-04, F-06 |
| P-4 | field calibration | not enough detail to tell | Topic 1 |
| P-5 | mirrored and periodic controls | complies | D-05; Topic 2 |
| P-6 | alternatives tested | departs | E-04, F-10 |
| P-7 | sample sizes stated | departs | Topic 1; E-02 |
| P-8 | exclusions disclosed, applied equally | departs | D-06; Topic 2 |
| P-9 | scatter consistent with claims | departs | E-03 |
| P-10 | conclusions match results | departs | F-11, E-05 |
| P-11 | internal consistency | departs | A-02; synthesis section 4 |
| P-12 | repeated-sweep statistics | departs | Topic 1 |
| P-13 | competing scaling forms | departs | Topic 3 |
| P-14 | free parameters counted | departs | Topic 4 |
| P-15 | model validity range | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
