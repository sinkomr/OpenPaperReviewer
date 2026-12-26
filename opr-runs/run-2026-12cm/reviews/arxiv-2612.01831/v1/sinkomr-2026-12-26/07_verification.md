# Verification log

Done in a fresh context: yes
Web access: yes (publisher sites refused automated access and were not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Thaler et al., PRResearch 2, 043156 (2020) | metadata | could not open | — | stays unverified; C-08 remains Cannot Evaluate |
| C-005 | Steiner et al., ACS Nano 13, 7083 (2019) | metadata | could not open | — | stays unverified; nothing Major or Contradicted rests on it |

Valid: C-001, C-002, C-003, C-006 (4 sources). All six records match on DOI lookup. The quotations for C-001, C-002, C-003 and C-006 were matched mechanically against the text read in this phase. C-001 Fig. 3 was viewed again. C-006, read only in part before, was opened in full text and searched.

The review's statements about the sources were correct, but two verdicts leaned too hard on them (section 6, items 1 and 2). Paper references that the review only names as not opened (for example 24, 28, 30, 34, 36, 41–43, 59, 60, 63, 64) carry no finding and have no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-2 | distances 0.33 and 0.224 nm; shifts +0.45, −0.4 V | 0.224 nm; +0.45, −0.40 V | 0.33 − 0.106; −0.65 − (−1.1); −1.5 − (−1.1) | yes |
| B-05, I-2 | model shift ≈0 at 3.3 Å, minimum −0.27 eV, >1 eV at 2.25 Å | same | read from C-001 Fig. 3 | yes |
| D-01 | constant-height intercept about 0.3 eV higher | 0.32–0.40 eV | refit of peaks 5.96, 7.05, 7.85 V (valley), 5.97, 7.00, 7.77 V (hill), Φtip 4.5–5.5 eV | yes; now given as 0.3–0.4 eV |
| D-01 | 0.1 nm height difference shifts intercept by about 0.05 eV | 0.015 eV | same model, gap ≈4.0 nm from the fit, gap ± 0.1 nm | no; corrected |
| D-02 | mean 4681, SD 54, SE 10 meV | 4681, 53.6, 9.8 | 30 digitized points | yes |
| D-02 | regional SDs about 24–40 meV | about 15–29 meV | 8–15 lowest or highest points | no; corrected |
| A-04 | 0.113 nm from Fig. 2a minima | 0.113 nm | 0.060 − (−0.053) | yes |
| D-03 | difference 31 meV | 31 meV | 4720 − 4689 | yes |
| D-04 | contrast about 0.10 eV | 0.09–0.13 eV | means of 8–15 highest and lowest points | yes |

## 3. Quotations

All 36 claim texts were compared mechanically with the paper's text: 35 match exactly and 1 (D-01) matches as words only because of the equation layout; it was checked by hand and agrees. No claim text is missing from the paper. Figs. 2–5 were viewed again for the readings behind the Major findings.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for D-01, D-06 and D-07; no other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | h-BN's gap means in-gap current ends in substrate states, so the modulation is of Pt states | no | answered with evidence in the block and I-2: hybrid states also lie in the gap (§2.3) | — |
| B-04 | features reproduced across tips and preparations (§4) | yes: reproducibility does not show identity | none | — |
| B-05 | quantitative agreement is not expected, the trend is captured (§2.2) | yes, but the conclusion was not addressed | answered: §3 states the two-way shift without the caveat | — |
| C-02 | the 400 meV peak is present at lower intensity (§2.3) | yes | none | — |
| C-03, C-04 | DFT, ref. 39 and tip reproducibility support the assignment | yes, I-1 | none | — |
| C-05 | wording is "indicating", supported by Bader analysis | yes: computed, normalization unstated | none | — |
| C-09 | registry dependence is known for h-BN/metals | yes: known for corrugation, not shown for resonances, work function and charge here | none | — |
| D-01 | caption wording is loose; only the lateral contrast is used in the conclusions | partly | severity lowered Major → Minor | Abstract and §3 use only the spatial variation; §2.4 (p. 6) calls its size a lower bound; Fig. 5b shows sharp resonances to 8 V. The contrast survives a constant-height sweep (bias ≈0.015 eV, opposite sign), so only a clarification and the absolute values are affected. |
| E-02 | a site dependence is observed whatever its origin | yes: the claim names N pz–d hybridization | none | — |
| E-03 | adsorption studies are left to future work (§3) | yes: nothing is varied | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 marked Contradicted, but ref. 32's 86 and 148 meV lie inside the paper's 50–300 meV range and refs. 28, 34 were not opened; only the attribution of the endpoints fails | Partially Supported; confidence High → Medium | group_D, ref_32, synthesis | D-06 | yes |
| 2 | D-07 marked Contradicted, but ref. 37's second FER peaks (about 6.2 against 6.6–6.7 V) and computed potential (4.2–4.6 eV) allow 0.4 eV; its stated value is roughly 0.5 eV | Partially Supported | group_D, ref_37, synthesis | D-07 | yes |
| 3 | D-01 rated Major although no headline or concluding statement changes | Minor; former issue I-3 moved to section 4, I-4 renumbered I-3 | group_D, synthesis | D-01 | severity only |
| 4 | D-01 height-difference estimate 0.05 eV | 0.015 eV | group_D | D-01 | no |
| 5 | D-02 regional standard deviations overstated | restated; only the hill value is clearly below the data's scatter | group_D | D-02 | no |
| 6 | C-006 listed as abstract, unverified | full text, confirmed | citations.json, synthesis | A-04 | no |

Final sweep: no source is marked as an error, and no phase file still calls D-06 or D-07 Contradicted except this log.

## 7. Outcome

Citation verification: partial.

Sources still unverified: C-004 (C-08; the PES value in D-03; the DFT and ARPES background to C-03) and C-005 (the structure and 0.10 nm value behind A-03 and A-05). No Critical finding exists and no Contradicted verdict remains.
