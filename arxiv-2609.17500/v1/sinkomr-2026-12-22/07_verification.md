# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Merboldt et al., Nat. Phys. 21, 1093 (2025), read as arXiv v1 | full text | error | unsupported | patched in D-08: statement narrowed and quotation replaced |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources).

All nine bibliographic records match on identifier lookup (Crossref or arXiv; three lookups failed on the first try with a rate limit or time-out and matched on retry). All nine recorded quotations were found in the downloaded source texts. The statements about the 53 meV gap, hbar v = 3 eV A and n = 4.93 (C-001), and about dichroism surviving where the gap cannot be observed (C-002), were read in the source text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04: beta at 3.2e7 V/m | 0.26 | 0.259 | vF E/(hbar-omega [eV]) = 1.7 eV A x 0.0221 A^-1 / 0.145 eV | yes |
| C-04: Dirac gap at beta 0.26 / 0.6 | 18 / about 80 meV | 18.2 / 81.5 meV | sqrt(0.145^2 + 4 (beta 0.145)^2) - 0.145 | yes |
| C-04: similarity with Fig. 3D pixels | 0.56 (beta 0.26), 0.93 (0.60) | 0.54, 0.87 (best 0.60-0.65) | independent rebuild of Eqs. 15-26, 12 harmonics, broadening scanned; beta 0.26 map looks like Fig. 3C, beta 0.6 like Fig. 3D | yes in substance; both values now given |
| C-04: velocity as the explanation | not tested before | 0.56 | vF = 3 eV A at the stated field (beta 0.46) | velocity alone does not explain Fig. 3D |
| C-05: data against calculation | 0.51 (A, C), 0.40 (B, D) | 0.46, 0.38 | cosine similarity of panel pixels | yes, within method |
| I-1: velocity from Wang's gap | about 3 eV A | 53 meV at 3.0; 19 meV at 1.7 | same gap formula, 0.120 eV, 2.5e7 V/m | yes |
| C-02 block, I-3: box signals | about tenfold; about 1.3 times | DP box falls 13-22 times (beta 0.26 to 0.6) and about 20 times (0.13 to 0.6); AC box changes 1.0-1.8 times | box means of the rebuilt maps | reworded to "ten or more" and "less than two" |
| D-03, I-5: rms of D, +0.2 against -0.2 ps | 0.26 against 0.27 | 0.93 (-0.24 to -0.05 eV), 0.80 (-0.3 to 0), 0.87 (-0.3 to 0.2), 1.06 (-0.25 to -0.1), 0.55 (-0.3 to -0.22) | colour-mapped pixels of Fig. 4B | only for a narrow window; corrected |
| D-03: AC-box mean, -0.2 to +0.2 ps | 0.60 to 0.21 | 0.65 to 0.24 | box pixels of Fig. 4B | yes |
| B-01, A-04: D one-signed above E_F | one-signed | negative at kx = 0; positive weight small off centre | Fig. 2F by eye; Figs. 3B, 4B pixels, 0.02-0.14 eV | yes |
| C-03: field | 1.06e8 incident, 3.2e7 V/m | 1.06e8, 3.2e7 | sqrt(0.94 x 16 J m^-2 / 500 fs / (c eps0)) x 0.3 | yes |
| D-01: predicted gap at 2.0 mJ/cm2 | 23 meV | 22.6 meV | beta 0.29 | yes |

## 3. Quotations

All 30 claim texts were compared with the paper's text. 23 match mechanically. The other seven (A-03, A-05, C-02, D-01, D-02, D-03, D-05) are broken by the two-column layout or symbols and were checked by hand: all verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No difference in verdict, severity or confidence from the synthesis table after the D-03 change was applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | SM I states D is a proxy "provided" the prefactors vary smoothly; linear-pump null | yes, in the block and I-2 | none; the abstract and conclusion drop the condition | — |
| B-01 | Sign structure is clear at every gap below E_F; above it replicas are weak | yes | none; the replicated point near +0.06 eV shows no sign change | — |
| B-02 | Modulation with the same spacing continues above E_F on an offset | partly | added to the block; it does not reverse sign | — |
| C-02 | The D pattern visibly changes with fluence, which is redistribution | yes | none | — |
| C-04 | A different implementation or velocity reproduces the figure | yes | second implementation and velocity test added | — |
| C-05 | Both data and maps move weight off the Dirac-point position | yes | none | — |
| D-02 | At matched replica intensity (-0.2, +0.2 ps) only one EDC is double-humped | no | answered in the block: electron temperature differs (46 against 258 K) | — |
| D-03 | The pattern is strongly asymmetric in time while replicas are symmetric | partly | block and I-5 corrected; confidence High to Medium; verdict and severity kept | — |
| D-09 | "Disappear" is loose wording; p. 4 says the weight moves to the Dirac point | yes | none; the sentence is contradicted as written and states a conclusion | — |
| E-01 | Replicas remain while the splitting is lost | yes | none | — |
| E-02 | Symmetry selection and theory support D as a topology signature | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "D as a whole does not decay" and the rms figures held only for one energy window | Window-dependent ratios given; overall fall described as modest; D-03 confidence Medium | group_D.md, 06_synthesis.md, claims.json | D-03, D-09 | no |
| 2 | Box-signal factors stated too precisely | "Ten or more" and "less than two" | group_C.md, 06_synthesis.md | C-02 | no |
| 3 | Similarity values from one implementation only | Both given; velocity test added | group_C.md, 05_methods.md, 06_synthesis.md | C-04 | no |
| 4 | C-007 quotation did not support the dephasing statement | Statement and quotation replaced | group_D.md, citations.json | D-08 | no |
| 5 | Authors' replies on D-02 and B-02 not addressed | Added | group_D.md, group_B.md | D-02, B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's own references that the review does not rely on were not opened. The absence of a data deposit (E-04) rests on a search that was not repeated.
