# Verification log

Done in a fresh context: yes
Web access: yes (records looked up with verify_citations.py; sources checked against the arXiv copies saved in Phase 4)

## 1. Sources

verify_citations.py: all 9 records then listed (C-001 to C-009) match. No source is an error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Shtefiienko et al. (ref 26) | none | could not open | — | stays unverified; no verdict rests on it |
| C-010 to C-013 | refs 14, 29, 32, 15 | none | could not open (not tried) | — | entries added; named in blocks F-03, F-06, F-07; stay unverified |

Valid: C-001 to C-008 (8 sources). Quotations of C-001 to C-005, C-007 and C-008 matched the saved text mechanically; C-006 was checked by eye. Sources behind Major findings (C-001, C-003, C-004, C-006) were reread at the relevant passages; C-002 at its frequency and mass results.

## 2. Numbers

Fig. 2(c), 2(f), 5 and S2(f) values were digitized again from the images extracted with pdfimages, with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, curve of Fig. 2(c) | X/T 1.007, m* 3.73 | 1.005, 3.72 | LK fit to curve pixels, 54.4 T | yes |
| B-03, B needed for 2.78 | 40.6 T | 40.6 T | 2.78 x 14.69 / 1.005 | yes |
| B-03, plotted points alone | about 3.3 | 3.7 (four points, free amplitude); 3.1 (2.9 and 4.2 K only) | LK fit at 54.4 T | no, corrected |
| B-03, B-05, control fits | within 5% | alpha 0.363, beta 0.414, alpha' 0.150, beta' 0.254 | same method | within 7%, corrected |
| C-02, Fig. 2(f) | 1.68 at 79.1 T | 1.68 | X/T 0.311 | yes |
| C-03, Fig. S2(f) | 0.34 m0 | 0.34 (curve and points) | 9.41 T | yes |
| D-03, Fig. 5 T_D | 4.3, 5.4, 25, 6.5 K | 4.4, 5.2 to 5.5, 24.6, 6.4 to 6.6 K | point and line slopes / (14.69 m*) | yes |
| B-04 | 56% (61% DFT) | 56.2% (60.6%) | 2 pi e F/hbar over 8 pi^2/(sqrt3 a^2) | yes |
| E-02 | 0.27 | 0.265 | 0.39 - 0.125 | yes |
| E-04 | 82, 99 meV; 71 meV shift | 82.4, 98.5; 71.0 | 2 hbar F/m*; 41.1 + 29.9 | yes |
| E-05 | 69 meV, deeper in Sc | yes; about -0.29 and -0.22 eV | Fig. 2(k) of C-003 | yes |
| F-05 | 6% SVS, 13% YVS | 6.3%, 13.4% | Fig. 7 end values | yes |
| B-07 | 1.96 kT | 1.96 kT | 15.65 / 8 | yes |

## 3. Quotations

All 36 claim texts were matched against a plain pdftotext extraction: all found, some only as words. In eight registry texts symbols lost in extraction (F, m*, gamma, chi subscripts) had been dropped; they were restored in the registry and blocks. The remaining word-only matches are extraction of symbols. The p.16 quotation behind F-06 is verbatim. No text addressed to a reviewer or AI system was noticed.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. Verdict, severity and confidence agree across blocks, claims.json and the synthesis tables.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The orbit is heavy either way; only the number moves | no | verdict and severity lowered (Contradicted/Critical to Partially Supported/Major) | Fig. 2(c) with p.6: both curve and points damp faster than 2.8 allows, so "heavy" stands and only the value changes |
| B-04 | 8.8 kT is measured and the pocket is large; 67% is a derived restatement | no | verdict and severity lowered (Contradicted/Critical to Partially Supported/Major) | Fig. 2(b) (8794 T) with Table 2 (a) gives 56%, more than half of the zone; the Conclusion's "large unreconstructed Fermi surface" (p.18) rests on the orbit, not on 67% |
| F-06 | p.16 says "we argue" and calls for further study; the DOS slope lines up with sublinear R(T) | yes | none: the Abstract and Conclusion state causation without the caveat | — |
| D-01 | Small pockets are very sensitive to E_F (p.6-7); unshifted gamma mass 3.47 (p.31) agrees with a corrected mass | partly | answered: 3.47 noted | — |
| D-03 | Another ordinate, logarithm base or mass was used | yes | none: no single convention reconciles four panels | — |
| C-04, C-06 | p.10 says the orbit is reproduced only in the rhombohedral cell | yes | none: no hexagonal-cell values are listed | — |
| C-05 | "To our knowledge"; the earlier orbit differs | yes | none: 3.6% apart, same kind of assignment | — |
| E-02 | Hole carriers change the whole phase convention | no | answered with evidence: about 0.5 pi under either sign and indexing | — |
| E-03 | The other low orbit is non-trivial | yes | none: the claim is plural | — |
| E-04 | The cone model is stated as an assumption (p.15); SVS agrees with a DFT node | partly | answered with evidence (ref 22 node at 57 meV); rigid-shift argument marked indicative | — |
| E-05 | Ref 22 has a node at 57 meV; ARPES shows weight near -0.1 eV | partly | verdict lowered (Contradicted to Partially Supported); severity unchanged, Major | p.15 cites [22] beside ARPES: the SVS estimate is of the order of its node; the ARPES agreement is still not shown |
| F-05 | YVS is masked by a Curie term (pp.17-18) | yes | none: Abstract and Conclusion omit this | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Points-only mass given as 3.3 | 3.7 (all points), 3.1 (two points) | group_B | B-03 | with row 3 |
| 2 | Control agreement given as 5% | within 7% | group_B, synthesis | B-03, B-05 | no |
| 3 | B-03 rated Contradicted/Critical although "heavy" stands | Partially Supported/Major | group_B, synthesis, claims.json | B-03 | yes |
| 4 | B-04 rated Contradicted/Critical although "large pocket" stands | Partially Supported/Major | group_B, synthesis, claims.json | B-04 | yes |
| 5 | E-05 omitted the DFT node in ref 22 | Partially Supported/Major | group_E, ref_22, ref_37, synthesis, citations, claims.json | E-05, E-04 | yes (E-05) |
| 6 | E-01 did not note the rho_xx/rho_xy value in ref 22 | added | group_E | E-01 | no |
| 7 | E-02 robustness to hole convention not shown | added | group_E, synthesis | E-02 | no |
| 8 | Rigid-shift argument applied to the CDW phase without caveat | marked indicative | group_E | E-04 | no |
| 9 | Symbols dropped from eight claim texts | restored | registry, blocks, claims.json | B-01, B-05, C-01, C-02, C-03, D-03, F-03, F-04 | no |
| 10 | Sources named but missing from the table | C-010 to C-013 added | citations, synthesis | F-03, F-06, F-07 | no |
| 11 | Ref 25's 40 T orbit given without its tilt condition | added | group_B | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref 26 (none); refs 14, 29 (the experimental shoulder in F-03, which is Cannot Evaluate); refs 14, 32 (named as alternative mechanisms in F-06, whose verdict rests on the paper's own p.16); refs 29, 15 (mentioned in F-07 as the paper's citations). No Contradicted verdict or Critical severity rests on an unverified source.
