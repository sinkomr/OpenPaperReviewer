# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Parish and Littlewood, Nature 426, 162 (2003) | full_text | error | unsupported | patch: statement narrowed to semiconductors in C-07 and synthesis I-3; verdict rests on the missing Hall and scaling tests |
| C-010 | Welter et al., J. Magn. Magn. Mater. 187, 278 (1998) | abstract | error | other | patch: a paraphrase had been recorded as a quotation; replaced by the abstract's wording |
| C-012 | Malaman et al., J. Alloys Compd. 210, 209 (1994) | metadata | could not open | — | kept, marked unverified; no abstract at OpenAlex or Semantic Scholar |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-011 (9 sources).

Record lookup: ten records matched. The arXiv lookup of C-005 timed out and its title, authors and year were confirmed on the arXiv abstract page. The Crossref lookup of C-010 was rate limited; title and year were confirmed through OpenAlex and the text through the OSTI record. C-002, C-004, C-006 and C-007 were checked against the arXiv full texts, and the abstracts of C-001, C-008, C-009, C-010 and C-011 were reopened.

A mention in the F-04 block of an unidentified conference abstract, which had no entry in the citations table, was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: 300 K slopes (muB/T) | 0.027, 0.018, 0.013 | 0.026, 0.017, 0.013 | least squares on vector marker positions of Fig. 2b, 2-4, 4-6, 6-8 T | yes; values updated |
| B-04: 300 K slope above 3 T and 2 T (cm3/mol) | 9e-3, 1.0e-2 | 9.2e-3, 1.02e-2 | slope x 0.5585 cm3/mol per muB/T | yes |
| C-06, I-2: local exponents at 2 K | 1.72, 1.53, 1.38 | 1.71, 1.53, 1.38 | log-log fits on vector marker positions of Fig. 3b | yes; updated |
| C-06: 1-6 T exponent | 1.57 (2 K) | 1.57, 1.52, 1.48, 1.56 at 2, 10, 20, 50 K | same | yes; other isotherms added |
| E-05, I-4: ratios | 1.3-1.4; 3.4-3.7 | 1.29, 1.40; 3.38, 3.66 | 2.7/2.1, 2.93/2.1, 2.7/0.8, 2.93/0.8 | yes |
| A-03 | c/a = 2.5385 | 2.53853 | 10.9289/4.3052 | yes |
| A-02 | 0.49 muB/f.u. | 0.494 | (5.1/492.6)/(94.9/342.8) = 0.0374; x 5 x 2.64 | yes |
| A-06 | 2.627 Å, 7 % | 2.627, 7.2 % | 10.9289 x (1 - 2 x 0.3798); 0.177/2.45 | yes |
| A-05 | 33 meV | 32.5 meV | 4 x 1.3 x 2.5^2 | yes |
| B-07 | powder average 1.1e-3, ratio about 2 | 1.07e-3, 1.97 | (2 x 1.5 + 0.2)/3; 2.1/1.07 | yes |
| D-03 | 2.93, 2.67 states/eV f.u. | 2.93, 2.67 | 6.9/2.357, 6.3/2.357 | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: none missing; 19 exact and 23 as words only before correction. The claims behind Major findings (B-04, B-06, B-08, C-06, C-07, E-05) were compared by hand with the layout text and are verbatim, after replacing an extraction artefact in B-04 ("&" for "≳"). The other claims matched as words only were not checked symbol by symbol: A-01, A-02, A-04, B-01, B-07, C-01, C-04, C-08, C-09, D-01, D-03, D-05, E-02, E-03, E-07, F-01, F-02, F-03, F-04, F-05.

## 4. Consistency

The script check found no difference in verdict, severity or confidence between the blocks and `claims.json`. `claims.json` was rebuilt from the registry and the blocks. The synthesis appendix agrees with them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | Ferromagnetic contributions saturate above about 1 T, and BaMn2As2 was treated the same way | yes: the 300 K curve is not linear, and Sec. 3.2 itself says saturation begins only at 275 K and below | answered with evidence | — |
| B-06 (Major) | The paper only says the decrease is consistent with AFM order, and 2-100 K is flat as expected far below TN | yes: the decrease lies wholly in the contaminated points, and flat values do not bound TN | none | — |
| B-08 (Major) | The claim says "suggest"; Sec. 5 asks for neutron and high-temperature data; DFT and analogy favour AFM | yes, in B-08 and I-1: the abstract rests the suggestion and the bound on susceptibility, and the stated caveat does not say that the slopes are contaminated | none | — |
| C-06 (Major) | Sec. 3.3 states fields ≥1 T, and 1.50(8) is reproduced over that window for all isotherms | partly; now stated in C-06 | answered with evidence: the local exponent drifts inside the window in every isotherm, and abstract and Sec. 5 state a power law without the window | — |
| C-07 (Major) | "and/or complex magnetic scatterings" is broad and hedged, and single-crystal work is called for | yes, in I-3: Sec. 5 goes further and calls multiband conduction dominant, with no Hall or scaling data | none | — |
| E-05 (Major) | The measured DOS exceeds both calculated values, and the wording is "suggest" | yes, in I-4: with PBEsol the ratio is ordinary, and the impurity share is not removed | none | — |

Re-rating on the rubric's tests: each of the six calls for a headline claim or a substantial conclusion to be narrowed and leaves a narrower form standing, so all stay Major. No finding was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 applied to inhomogeneous conductors in general | limited to semiconductors | group_C.md, 06_synthesis.md, citations.json | C-07 | no |
| 2 | Paraphrase recorded as a quotation for C-010 | replaced by the abstract's wording | ref_25.md, citations.json, 06_synthesis.md | B-08 | no |
| 3 | Figure values read by eye | replaced by values from marker positions | group_B.md, group_C.md, 05_methods.md, 06_synthesis.md | B-04, C-06 | no |
| 4 | Authors' replies on B-04 and C-06 not written out | added | group_B.md, group_C.md, 06_synthesis.md | B-04, C-06 | no |
| 5 | C-005 cited as if it set a standard of practice | reworded as the reason for the practice | 05_methods.md | E-05 | no |
| 6 | Source mentioned without a citations entry | mention removed | group_F.md | F-04 | no |
| 7 | Extraction artefact in a claim text | "&" replaced by "≳" | 02_claims_registry.md, group_B.md, claims.json | B-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 24). The G-type order and observed values for CaMn2Ge2 and BaMn2Ge2, mentioned in B-08 and F-01, rest on the paper's citation. No verdict or severity rests on it.
