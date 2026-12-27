# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Nye, Physical Properties of Crystals | none | could not open | — | removed; the isotropy argument in B-08 is now derived from the fourfold rotation |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records match by arXiv lookup (`verify_citations.py`); each recorded quotation was matched mechanically against the downloaded PDF text. The statements resting on C-001 (C66 ratio, no Tc anomaly at 0.7 GPa, Fig. 2b excursion), C-002 (a-axis in-plane length; arXiv has only v1), C-005, C-006, C-007 and C-008 were re-read in the source, as were the T0 field trends in C-004. The published version of ref. 27 was not opened; B-05 stays Medium confidence for that reason.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02/B-04, Fig. 1a-b at 0.35 K | +0.145, +0.055, -0.019, -0.029 (1e-6) | same within reading error | 350 dpi render read against the dashed lines | yes |
| C-04, Fig. 1c | 1.8e-7 at 1 K, 1.3e-7 at Tc | same | read from 350 dpi render | yes |
| C-03 pairings | 0.7-1.7e-7 | 0.74, 0.84, 1.64, 1.74e-7 | differences of the four anomalies | yes |
| B-03 elastic estimate | 2-3e-8 | 1.8-3.0e-8 | 3 MPa / 50 GPa = 6e-5; times ΔC/C 3-5e-4 (ref. 26 Fig. 2b) | yes (assumed modulus) |
| B-07, B-08, Fig. 2a at 0.6 K | 1.3e-6/K2 for both ⟨110⟩ | 1.35 ([110]), 1.55 ([1-10]) | 300 dpi render | no, corrected |
| B-08 estimate | dS/dT 1.6e-13, 0.8 %/K | 1.1-1.5e-13, 0.55-0.75 %/K | (0.55-0.75e-6 × 0.6) / 3e6; / 2e-11 | no, corrected |
| B-04 misalignment | 0.24 of the B2g term | 0.6-0.8e-7 between two runs | 2 × sin 14° × 1.3-1.7e-7 | added |
| D-05 | 0.51 K/GPa | 0.508 and 0.511 | 5.4e-5 × 0.85 × 4.76e-6 / 0.43; 5.4e-5 × 0.98 × 4.15e-6 / 0.43 (Vm recalled) | yes |
| D-06 | -1.25 ± 0.7 K/GPa | same | (0.95-1.20)/0.2; √(0.1²+0.1²)/0.2; Fig. S2d points checked | yes |
| C-06 | ratio about 40 | 38 | 17.5/0.46 | yes |
| A-04 | 3 MPa | 3 MPa | 3 N / 1e-6 m2 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 36 exact. A-05 and F-06 are split by a page break and a figure caption; both were checked by hand and are verbatim. Plain-text extraction drops the overline of [1-10]; the passages on p. 2, p. 3 and p. 5 where this matters were checked on page images. The p. 3 bound "10 for the [1-10] direction" had been misread as [110]. B-04's claim text was extended to include the inference the verdict judges.

## 4. Consistency

No difference between blocks, synthesis appendix and `claims.json` was found before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Opposite signs cannot come from an isotropic transition; C66 softens strongly; force term is small | yes, elastic estimate and narrower reading | none | — |
| B-04 | p. 4 names misalignment and unequal pressures; p. 3 argues twinning from the force | partly | answered with evidence; claim text made the inference | — (the p. 4 caveat concerns the size of δ, not the domain inference) |
| B-05 | The authors know the earlier data; the published version of ref. 27 may state [110] | yes, preprint limit stated | none | — |
| B-08 | Under load, nematic fluctuations can give direction-dependent expansion | yes | none (numbers corrected) | — |
| C-03 | "Qualitatively", order of magnitude only, caveats stated on p. 4 | yes: the order is stable across pairings, the objection is the force part | none | — |
| C-04 (Contradicted) | p. 6 speaks of a change in δ; p. 4 ascribes the anisotropy above T0 to nematic fluctuations | no | answered with evidence; confidence lowered to Medium (wording of the verdict is a judgement) | — |
| D-05 | Both constructions agree and the sign matches experiment | yes (both share the construction) | none | — |
| E-01 (Contradicted) | U = 0.5 eV is the physical value, where [110] is lowest | partly | answered with evidence | — (SM III B gives no reason to prefer U = 0.5 eV) |
| E-03 (Contradicted) | "This suggests" is hedged; at U = 0.5 eV the [110] state is tetragonal and lowest; symmetry allows but does not size the coupling | no | verdict lowered to Unsupported, confidence to Medium; severity stays Major | p. 5 ("This suggests") and SM III B (U = 0.5 eV result): the paper's data do not rule the statement out, but do not establish it |
| F-01 | "might"; p. 3 "if large enough"; p. 6 "maybe not the case" | yes, partly | answered with evidence; Major kept because the headline premise B-03 holds only in part | — |
| F-02 | A distortion of any size restricts allowed order parameters | yes, conditional on B-03 | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review reported that p. 3 and p. 5 give the 10° bound for different directions; both say [1-10] | Statement removed | group_A, synthesis | A-02 | no |
| 2 | E-03 rated Contradicted although the evidence only fails to establish it | Unsupported, Medium | group_E, group_F, synthesis, claims.json | E-03 | yes |
| 3 | C-04 confidence High | Medium; authors' reply added | group_C, synthesis, claims.json | C-04 | no |
| 4 | B-04 judged an observation sentence that is itself true | Claim text now includes the inference; misalignment bound and p. 4 caveat added | registry, group_B, synthesis, claims.json | B-04 | no |
| 5 | α/T at 0.6 K for [1-10] and the B-08 estimate | Values re-read and recomputed | group_B, 00_extraction | B-07, B-08 | no |
| 6 | Recalled textbook source (Nye) cited | Replaced by a derivation; marked removed | group_B, 01_checklist, synthesis, citations.json | B-08 | no |
| 7 | DFT "about 5 meV for U = 1-2 eV": the value is given at 1 eV only | Reworded | group_E, synthesis | E-01 | no |
| 8 | D-05 did not note that ∆C (H along [110]) is also used for βp | Added | group_D | D-05 | no |
| 9 | Synthesis did not say why F-01 stays Major given the paper's qualifications | Added | group_F, synthesis | F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: the published version of ref. 27 was not opened (B-05 rests on the arXiv version, as cited); the molar volume used in the D-05 arithmetic check is recalled.
