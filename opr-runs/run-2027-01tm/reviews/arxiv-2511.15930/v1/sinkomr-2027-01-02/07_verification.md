# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; source texts read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-013 (13 sources). Record lookup: 13 of 13 match. Each recorded quotation was found in the downloaded arXiv text and is within 40 words. Published versions were not opened. C-001, on which C-04 and D-02 partly rest, was read again at the sum rules and at the potential formulas (Eqs. 2-4 of the source).

## 2. Numbers

Recomputed with new scripts, without reading the review's own.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Phase 0 and methods Topic 2, Fig. 2 values | 18 values | same within 0.0002 RK | polyline vertices of the vector figure, gridline calibration, mean at \|B\| >= 0.3 T | yes |
| C-05 | rank 8 | 8 (15 and 18 values) | measurement functionals on random symmetrised zero-sum matrices | yes |
| C-05, synthesis 3.2 | R(45;85)- = R(81;21)- + R(85;24)- + R(15;24) | sign of R(85;24)- is minus | 1.0143 against 0.9287 - 0.2403 + 0.3266 = 1.0149; as written it gives 1.4956 | no; corrected |
| C-04 | 16, paper 17 | 16; 17 off-diagonal orbits | rank of symmetrised matrices; orbit count (56+0+6+6)/4 | yes |
| Methods Topic 2 | six identities; 7 ohm, chi-square 60 | same; 7.4 ohm, 59.6 for 10 relations | weighted projection onto the null space | yes |
| E-01 | 4.2 ohm, chi-square 3600, reduced 280 | 4.20 ohm, 3575, 275 | 15 x (64.8/4.197)^2, divided by 13 | yes |
| C-03 | C2 gives (6,4;5,7)- | same; equal to (1,3;2,8)+, unequal to (1,3;2,8)- | Eq. 2 and the numerical check | yes |
| D-02 | -80.6; 0.771 or 0.0095 | -80.60; 0.7714 or 0.0095 | N = 8, i = 1, j = 5, k = 0.3 | yes |
| D-03 | 0.0165, 0.080, 0.22; Eq. 9 0.0164, 0.077, 0.20 | same | direct solution | yes |
| D-04 | Fig. 3 about -3.9; two-terminal 1.4e-4 | -3.86; 1.37e-4 | direct solution and the embedded Fig. 3 image | yes |
| E-08, E-07 | RK/(1+k)^2; k^6/(1+k)^8 | 0.980, 0.826, 0.592; 4.7e-7 | direct solution | yes |
| E-09 | +0.076, -0.071 | +0.0760, -0.0713 | Fig. 2(c) | yes |
| E-11, E-12 | 4.75, 4.54, 6.6; F = 0.11 | 4.747, 4.543, 6.608; 0.112 | F distribution | yes |
| E-01, E-02, E-04, I-1 (reviewer's finite-element estimates) | 61 and 56 ohm; 0.322, 0.955; k = -0.0035 +- 0.0075 | 56 and 53 ohm; 0.319, 0.954; -0.0036 +- 0.0072 | independent finite-element code, same estimated geometry | yes, roughly |
| I-1, E-01 | residuals up to about 25 dR | 26 to 28 dR | the review's own figure shows 28 | changed to about 28 |
| E-10 | +M offset of 0.076 needs k near 0.65 | not reachable at any k (maximum 0.013 uniform, 0.021 with factor 1.8) | direct solution of the chiral+non-chiral matrix, k up to 20 | no; corrected |
| E-06 summary, synthesis 4 | lowest about 710 ohm | 756, 718, 710; 649 to 702 with duplicates | refit of k | no for "710"; corrected to about 650 |
| D-09 | 756 and 717 ohm | 756 and 718 ohm | same | yes |

## 3. Quotations

All 49 claim texts were matched against the raw text: 44 exact, 3 as words only (B-02, D-07, E-05), 2 not found (D-08, F-06). D-08 and F-06 differ only in a hyphen at a line break ("co-existing", "non-local"). B-02, D-07 and E-05 differ in symbols, spacing or a hyphen. None belongs to a Major finding. The Major claim texts matched exactly.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The synthesis row for E-10 was updated with its block. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | "Well" is comparative; the geometry is stated to be idealized | partly | answered in the block: Sec. IV.1 takes dR as total uncertainty and Sec. V drops the caveat; stays Major | — |
| C-05 | "Independent" means symmetry-inequivalent; F = 0.11 anyway | yes | none; stays Major under the headline rule | — |
| E-10 | The argument is made within the chiral+non-chiral model; the coexisting case is tested by the combined fit | no | severity lowered, Major to Minor | Sec. IV.1 and Table I: k = 0.0016 +- 0.0017 and F = 0.11 test the coexisting channel, so the conclusion stands without the offset argument |
| F-01 | The title is shorthand; the abstract says "not strong evidence" | partly | answered in the block; stays Major | — |
| F-02 | "Effectively" refers to macroscopic behaviour; geometry is idealized | partly | answered in the block; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Example identity had a wrong sign | sign corrected, measured values added | group_C.md, 06_synthesis.md | C-05 | no |
| 2 | "+M offset of 0.076 would need k near 0.65" is false | replaced by the computed maximum; block rewritten | group_E.md | E-10 | no |
| 3 | E-10 rated Major | Minor (defence pass); Major item removed from synthesis 3.2, point added to section 4, next item renumbered I-3 | group_E.md, 06_synthesis.md | E-10 | severity only |
| 4 | "Lowest found about 710 ohm" ignored the block's own variants down to 650 | corrected | group_E.md, 06_synthesis.md | E-06 | no |
| 5 | Residual maximum understated | about 28 dR | group_E.md, 06_synthesis.md | E-01 | no |
| 6 | Methods of some checks not reproducible from the text | method added | group_C.md, group_D.md, group_E.md, 06_synthesis.md | C-03, C-04, C-05, D-02, D-03, D-04, E-08, E-09 | no |
| 7 | Some model-based statements not marked as the reviewer's estimate | reworded | group_E.md, group_F.md, 06_synthesis.md | E-04, F-01, F-02 | no |
| 8 | "et al. et al." in the sources table | fixed | 06_synthesis.md | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. References of the paper that were not read are listed in the synthesis, Appendix C.
