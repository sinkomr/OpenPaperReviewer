# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, nonexistent or unsupported for the statement it now carries. Statements attached to sources were corrected where noted in section 6.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Anders et al. 2017 | abstract | could not open | none | stays unverified |
| C-008 | Yamamori et al. 2008 | abstract | could not open | none | stays unverified; C-05 is Cannot Evaluate |
| C-009 | Novotny and Meincke 1975 | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001 to C-005, C-007, C-010 to C-012 (9 sources). C-001 (text, Table 1, Figs. 7 and 9), C-002, C-003 and the C-004 record were reopened; C-005, C-006, C-007, C-008, C-011, C-012 abstracts were rechecked through OpenAlex; C-010 against the saved publisher page.

Record lookup (verify_citations.py): 10 records match; C-002 differs only in year (registry gives the v1 year 2022, the v2 read is 2023); C-004 is not in the registry queried and was confirmed through the Zenodo record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 jc x ρN | 1.56, 1.91, 1.63, 1.48 mV | same | 2.14e-6 A/µm² x 731 = 1.56e-3 V; 2.27e-6 x 843 = 1.91; 2.20e-6 x 743 = 1.63; 5.49e-6 x 269 = 1.48 | yes |
| D-01, D-03, D-04 refits | 704 ± 83; 690 ± 48; 725 ± 56 | same | authors' open data, an3.py then fit.py rerun | yes |
| D-07 deficit | 18% | 18% | 1 - 1.39/1.7 | yes |
| B-01 | 33 of 36, 92% | same | curve files per wafer A chip at 2-4.2 µm | yes |
| F-04 | about a third below 30, down to 22 | 11 of 32, mean 29.4 | Fig. 19 bins | yes |
| E-03 width | 84 and 117 nm | same | (Φ0/(3.8 mT x L) - 14 nm)/2, L = 3 and 2.2 µm | yes |
| E-03 finite thickness | about 115-120 nm with d2 = "200 nm or more" | 117 nm needs d2 = 400 nm; no solution with d2 = 200 nm | λ[tanh(125/2λ) + tanh(d2/2λ)] = 167 nm | corrected |
| A-03 | 16%; ±30 mm points inside edge exclusion | 16.2%; 5.6% without them; they are outside the excluded zone | 38 - 5 = 33 mm > 30 mm | corrected |
| A-04 | Fig. 6 removal 244-276 nm | about 229-276 nm | before minus after, Fig. 6 | corrected |
| D-06 | 139 ± 219, 128 ± 160, 316 ± 135 nm | same | differences, errors in quadrature | yes |
| D-11 | 2.73 mV weak coupling at 4.2 K | about 2.69 mV | 2.81 x tanh(1.74 sqrt(1/0.454 - 1)) | corrected |

## 3. Quotations

build_claims.py with plain.txt: 42 of 44 claim texts exact. D-01 ended "A/cm" without the superscript 2; corrected. D-03 runs across the page 8-9 break and was checked by hand.

## 4. Consistency

No differences between blocks, synthesis table and claims.json after the changes; claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Fig. 4 and Figs. 6-7 show planarisation | yes | none | — |
| B-01 | p.6 reports over 90% with none of low quality | yes (no counts) | none | — |
| B-02 | Thicker top electrode raised yield | yes (not a CMP control) | none | — |
| C-02 | κ procedure is that of [10] (p.7) | partly | severity lowered | p.7; scaling and RN results (Figs. 12, 13, 17, 18) do not depend on the value of κ, so stating it is a clarification |
| C-04, D-07, F-07 | κ comes from switching measurements, so Vc is measured | yes: one κ per wafer, size constancy remains built in | none | — |
| D-01 | Ic scaling with area is shown | yes | severity lowered | Fig. 12, p.8; proportionality and jc near the p.2 target stand once an uncertainty of about 10% is given |
| D-02 | Effective area may be below SEM line width (edge damage) | no | severity lowered | p.10 and Fig. 16b (edge damage); wafer B (§4.4) locates the region split in the resist |
| D-03 | Wafer B shows no region split | no | severity lowered | §4.4, p.11, Figs. 17-18: uniform polishing survives |
| D-04 | Value is reproducible | yes | severity lowered | Fig. 13, p.9; value stands with a larger error and the unit corrected |
| D-10 | [10] plots its ratio spread (its Fig. 7, Table 1) | no | verdict lowered to Partially Supported (from Unsupported), severity lowered | §4.2, p.9 and Fig. 14: spread comparable to the cited batch; only the causal reading needs a caveat |
| E-02 | Smaller junction; edge widths similar (0.8 vs 0.6 µm) | no | severity lowered | §4.3, p.10, Fig. 16b: profiles broadly similar; conclusion needs a caveat on sample and fit |
| F-04 | Fig. 19 shows the whole distribution and the text says quality is lower | partly | severity lowered | Fig. 19 and p.11; lower but working junctions on wafer B stands |
| G-01 | Wafer B covers 1 µm | yes (no counts) | none | — |
| G-04 | A planarised level is the prerequisite for more | yes (not shown) | none | — |

D-11 (Contradicted, Minor) was also tested: the cited source gives measured bulk gaps of 1.5 meV, about 2.87 mV at 4.2 K, close to 2.84 mV.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 used only the calculated gap and called the claim Contradicted | Added measured value; Partially Supported | group_D, synthesis | D-11 | yes: Contradicted to Partially Supported |
| 2 | D-10 said the CMP-free batch gives no basis for a width | Its Fig. 7 and Table 1 show the spread; Partially Supported, Minor | group_D, ref_10, synthesis | D-10 | yes |
| 3 | Gap-voltage spread 0.01 vs 0.03 mV used against D-10 although definition-dependent (the open data give about 0.01 mV here) | Removed | group_D, synthesis | D-10 | part of 2 |
| 4 | Severity re-rated | Major to Minor | groups C, D, E, F, synthesis | C-02, D-01, D-02, D-03, D-04, D-10, E-02, F-04 | no |
| 5 | Finite-thickness λ used an inconsistent electrode thickness | d2 = 400 nm stated | group_E | E-03 | no |
| 6 | ±30 mm points wrongly placed in the edge exclusion | Corrected | group_A | A-03 | no |
| 7 | Fig. 6 removal range; weak-coupling value at 4.2 K | Corrected | group_A, group_D | A-04, D-11 | no |
| 8 | C-007 credited with planarity over several levels, not in its abstract | Statement narrowed | group_G | G-04 | no |
| 9 | Claim text D-01 truncated | Restored | registry, group_D | D-01 | no |
| 10 | Uncited work named without having been opened | Name removed | 01_checklist_and_references | E-03 | no |
| 11 | No κ comparison | Added estimate of about 0.5 against 0.60 | group_C, synthesis | C-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (support structures in [14]; G-02 comparison), C-008 (CMP damage in [22]; C-05), C-009 (bulk gap in [23]; D-11 does not rest on it). C-007's statement on support structures and scrubbing ([25]) is also not checkable from its abstract.
