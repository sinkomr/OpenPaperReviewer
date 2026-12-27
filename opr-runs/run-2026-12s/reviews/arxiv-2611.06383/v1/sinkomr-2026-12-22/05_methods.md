# Phase 5: Methods deep-dive

## Topic 1: lattice parameters

**What the paper does.** θ-2θ XRD with a Cu internal standard from 403 to 363 K; values at Ms and θc by linear extrapolation (Appendix, p. 45-46; Sec. 3.1).

**What standard practice requires.** An extrapolation that can be reproduced from the tabulated points, with uncertainties carried into derived quantities.

**Assessment.** Gap. The measurements and their ±0.003 accuracy are reported, which is useful. The stated extrapolation does not reproduce, and the uncertainty is not carried into |γ − 1| or αβγ.

**Claims affected.** A-03, A-04, A-06.

**What would close it.** The fit, its inputs and uncertainties, and θc.

## Topic 2: EBSD mapping and variant assignment

**What the paper does.** OIM indexing, parent reconstruction from the variant poles, assignment to 12 calculated orientations (Appendix, p. 46).

**What standard practice requires.** Step size, indexing rate, clean-up, confidence filtering and assignment tolerance (ISO 24173 is named as a benchmark, not opened [C-006]; unverified judgement).

**Assessment.** Gap in reporting. The approach itself is standard and the variant map is coherent, with sharp plate traces.

**Claims affected.** A-07, A-08, A-10, B-01, B-02.

**What would close it.** The acquisition and processing settings and the raw orientation file.

## Topic 3: junction counting and area fractions

**What the paper does.** 5253 junctions counted (Fig. 4); area fractions from pixel colours (p. 13).

**What standard practice requires.** A definition of the counted object and a chance expectation.

**Assessment.** Junction frequencies far exceed chance (74 % against about 36 %), so the trend is robust. The junction rule and area fractions are not given.

**Claims affected.** B-03 (stands), E-03.

**What would close it.** The algorithm and the 12 fractions.

## Topic 4: the test of the identity-average prediction

**What the paper does.** D for ten discs (Fig. 5).

**What standard practice requires.** A null expectation and an uncertainty.

**Assessment.** Gap. This review estimated the area fractions from the Fig. 3 image (nearest-colour classification inside a hand-traced grain outline, 85 % of pixels classified): 8.8, 9.2, 6.3, 12.6, 4.9, 9.1, 6.1, 5.8, 8.2, 10.4, 10.0, 8.7 % for variants 1 to 12, giving D = 0.0052. Over 20,000 random reassignments of these fractions to the variants the median D is 0.0045 and about 85 % fall at or below the true value. Phase 7 repeated this with the grain mask stored in the PDF: D = 0.0049 to 0.0063 across colour-matching thresholds, permutation median 0.0044 to 0.0049, and 57 % to 99 % of reassignments at or below. These are estimates, not the authors' data.

**Claims affected.** E-03, E-05, E-01.

**What would close it.** A null distribution for D and replication on other grains or sections.

## Topic 5: the mathematics

**What the paper does.** Sections 3 to 5.

**What standard practice requires.** Proofs with stated hypotheses.

**Assessment.** Sound where checked. Rank, the sum identity, the nullspace, the eight-variant supports and Table 2 were reproduced numerically. Idealizations γ = 1 and αβ = 1 are stated. Theorem 5.9 is quoted from the literature and was not opened.

**Claims affected.** C-01 to C-05, D-01 to D-06.

**What would close it.** Nothing needed.

## Topic 6: availability and sampling

**What the paper does.** No data or code statement; one grain analysed; plate-length statistics mentioned without data.

**What standard practice requires.** Stated sample count and accessible data.

**Assessment.** Gap.

**Claims affected.** B-06, E-01, E-03.

**What would close it.** Deposit of EBSD data and analysis scripts; data for N(L).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | Topic 1; A-06, E-05 |
| P-3 | Null comparison for effects | departs | Topic 4; B-03, E-03 |
| P-4 | Processing described to repeat | not enough detail to tell | Topics 2, 3 |
| P-5 | Evidence proportional to headline | departs | E-03 |
| P-6 | Values consistent and reproducible | departs | A-03, B-02, E-08 |
| P-7 | Number of grains and specimens | departs | Topic 6 |
| P-8 | EBSD settings stated | departs | Topic 2 |
| P-9 | Resolution for twins, dislocations | not enough detail to tell | A-08, A-09 |
| P-10 | Extrapolation reproducible | departs | Topic 1; A-03 |
| P-11 | Theory numbers reproduce | complies | Topic 5 |
| P-12 | Idealizations separated from data | complies | D-01, Topic 5 |

## Effect on verdicts

No verdict changed.
