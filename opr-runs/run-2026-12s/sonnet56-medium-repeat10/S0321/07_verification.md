# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-007 (7 sources).

Record lookup: first run gave 6 matches and 1 mismatch (C-001, year: arXiv record 2025, reference cited the 2026 journal version). The journal record (doi:10.1016/j.physb.2026.418310) was confirmed on Crossref and the entry now carries it; the second run gave 7 matches. Content checks: the C-002 level scheme, its low-temperature peaks and its 7.5 meV assignment, and the C-003 620 K statement, were re-read in the downloaded text; the C-004, C-005 and C-007 abstracts were re-read from OpenAlex; the C-006 text was searched for the three compounds. The paper's background references listed in 01 had record lookups only and no finding rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, D-04, I-4 | ground population 0.292, 0.209, 0.199 | 0.292, 0.209, 0.199 | p0 = 1/sum exp(-E/kT) over the 8 doublets of C-002 | yes |
| B-07, C-05, D-03 | excited transitions 5.2, 7.0, 7.6, 12.2 meV | 5.17, 7.04, 7.64, 12.21 | level differences | yes |
| C-01, I-6 | 2.8 and 3.5 km/s | 2.75 and 3.45 | v = E/(hbar q), a = 5.26, c = 7.59 angstrom (assumed) | yes |
| B-01 | step at 89 degrees to (2,0,4) | 88.9 | dot product, same constants | yes |
| B-06 | Bose factor 3.4, 6.7, 7.7 at 9 meV | 3.40, 6.73, 7.69 | 1/(1-exp(-E/kT)) | yes |
| D-04 | Bose factor about twice as large at 750 K at 11 meV | 2.2 | 6.39/2.89 | yes |
| D-06, D-07, B-10, I-1 | transverse intensities 2.35-2.5k, 1.15-1.55k, 0.65-1.55k; ratios 0.3-0.65 | 0.28-0.65 | Fig. 2b re-read | yes |
| D-06, B-10 | Fig. 2b behaves as area (added here) | heights 0.36k, 0.48k (300 K), 0.64k, 0.66k (650 K) | 2A/(pi W), q = 0.4, 0.5; Fig. 1 shows about 0.35k, 0.45k, 0.6k, 0.65k | yes |
| B-11 | CF step 0.40, 0.45 meV; TA step 0.95, 0.90 meV | same | Fig. 2a, q = 0.4 to 0.5 | yes; the earlier "factor 5 to 20" used q = 0.3, outside the claim's range |
| D-01 | DFT minus measured TA 2-3 meV at q = 0.1, 0.2 | 2.0, 2.9 (0.25-1.25 elsewhere) | Fig. 2a | yes; summary "1-3 meV" reworded |
| D-05 | shift 1.6, 0.85, 0.5 meV | same | Fig. 2a, 300 K minus 650 K | yes |
| D-08 | "six of eight" widths at or above 300 K | five above, one about equal, two below | Fig. 4c re-read | no; corrected |

## 3. Quotations

All 39 claim texts were matched by script against the paper's text: 36 exact. B-03 and B-13 match as words only and A-01 was not found; all three were compared by hand (symbols and line breaks) and are verbatim. Quoted phrases in B-13 and D-12 were compared with the text and are verbatim.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the corrections (claims.json built from the registry and blocks). Group B's verdict count line was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Major) | Relative to low temperature the ground population is about 0.2 at 650-750 K, so "strongly suppress" is true | no | verdict lowered (Contradicted to Partially Supported); severity kept Major | III.A, p. 5 (the sentence names no reference temperature; calculation from C-002); the comparison with 300 K still does not carry the argument |
| B-11 (Critical) | The claim is about q > 0.3, where the CF peak rises with the TA at both temperatures | partly | verdict lowered (Contradicted to Unsupported), confidence Medium; severity kept Critical | III.A, p. 5 ("q = 0.5 slightly higher in energy than that at q = 0.4"), Fig. 2a; the step is real in sign but two points at about twice the bars do not show phonon-like dispersion. III.C's longitudinal behaviour is judged in C-07 |
| D-06 (Critical) | "Intensity" means the taller peak at q = 0.4-0.5 (Fig. 1b,c) | partly | answered with evidence (area check) | - |
| D-07 (Critical) | Features persist despite depopulation; one longitudinal point (750 K, q = 0.4) exceeds 300 K | yes | none; the point is within about 1.5 sigma and no phonon loss is measured | - |
| D-10 (Critical) | Several signatures together, including longitudinal q dependence and narrowing | partly | answered with evidence in the block | - |
| B-10 (Major) | The peak is taller (Fig. 1) | yes | answered with area check | - |
| B-12 (Major) | Borrowed intensity shows in the narrower, taller peak | yes, via D-06 | none | - |
| B-13 (Major) | The repulsion sentence is conditional | yes | none | - |
| C-01 (Major) | The peak overlaps the first CF, so its position is uncertain; it grows on heating like a phonon | partly | none; this does not remove the conflict with DFT and the TA velocity | - |
| C-05 (Major) | The 7 meV feature is new at q = 0.3 on heating | yes | wording: "could account"; C-002's growth of the 7.5 meV peak is from base temperature (up to about 90 K), now stated | - |
| C-07 (Major) | Data and DFT both fall from q = 0.3 to 0.5 | yes | none | - |
| C-09 (Major) | The peak persists and shifts | yes | none | - |
| D-01 (Major) | DFT agrees near the zone boundary | yes (values listed) | wording | - |
| D-02 (Major) | 300 to 650 K changes are clear | yes | none | - |
| D-03 (Major) | Shifts seen in both directions | yes | none | - |
| D-04 (Major) | Thermal weakening is strong relative to low temperature | no | answered in the block; verdict unchanged | - |
| D-05 (Major) | Shifts exist and longitudinal shifts grow with q | yes, partly | none; no model links them to hybridisation | - |
| D-08 (Major) | Energy shifts appear in both directions | yes | count corrected | - |
| D-09 (Major) | Changes are observed | yes | none | - |
| D-11 (Major) | The paper says the work "demonstrates" this for the family | yes | none | - |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Contradicted against a comparison the sentence does not name | Partially Supported, Medium; D-04, B-07, I-4 reworded | group_B, group_D, 06 | B-05, B-07, D-04 | B-05 yes |
| 2 | B-11 slope comparison used q = 0.3, outside "q > 0.3" | rewritten for q = 0.4-0.5; Unsupported, Medium; summary, I-2, D-10 and headline table follow | group_B, group_D, 06 | B-11, D-10 | B-11 yes |
| 3 | Meaning of "intensity" left open against the obvious reply | area check added | group_B, group_D, 06 | B-10, D-06 | no |
| 4 | 7.5 meV peak described as growing on heating without saying from what temperature; C-05 summary overstated | reworded | group_C, 06 | C-05 | no |
| 5 | Fig. 4c width count wrong | corrected | group_D | D-08 | no |
| 6 | C-003 described as a study that measured 620 K; it states the value | reworded | group_A, 06 | A-02 | no |
| 7 | Fig. 5b axis listed as mislabelled; (2+q,0,4+2q) is the same line with q of opposite sign | removed | 06 | none | no |
| 8 | D-01 summary and literature wording beyond the figure and the abstract | reworded | group_D | D-01 | no |
| 9 | Citation line "partial" though all sources the review relies on are confirmed; C-001 year mismatch | "all"; C-001 entry updated; limits line reworded | 06, citations.json, run.json | none | no |
| 10 | 01 remarked on shared authorship of an uncited work | removed | 01 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. C-004, C-005 and C-007 were read as abstracts only. Values read from plots and the assumed lattice constants remain limits of the review.
