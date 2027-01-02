# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kumar et al., dual-surface superconductivity | full_text | error | unsupported | A-01: removed "four-plate analysis" (the work is transport only). D-03: removed the unverified lowest D of about 0.03 V/nm. Verdicts unchanged |
| C-003 | Shi et al., multilayer rhombohedral graphite | full_text | error | unsupported | The review placed 10 mK data and low-temperature maps on thick films. The 10 mK data are on the 3 nm device and the thick-film maps carry no temperature. F-03 re-judged |
| C-005 | Xiao et al., DFT of rhombohedral stacks | full_text | error | unsupported | B-02: cited for spin ferromagnetism, which it does not treat; citation removed there. Still supports F-01 and D-07 |

Added in this phase, because the review relied on them without an entry: C-013 (reference 21, read as arXiv v1) and C-014 (published correction to reference 5).

Valid: C-002, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (11 sources).

Records: `verify_citations.py` matched C-001 to C-012. Every quotation in `citations.json` was found in the text of its source by a normalized text match. The quotation for C-011 was replaced by one that supports the statement it is used for. C-013 was compared with arXiv v1 by hand; its later version is retitled.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, C-07 | B_p = 186 mT, factor 5.4 | 186 mT; 5.38 | 1.86 × 0.100 K; 1 T / 0.186 T | yes |
| C-07 | 140 mT corresponds to about 75 mK | 75 mK | 0.140 / 1.86 | yes |
| C-08, I-1 | factors of about 5 to 12 | SC1 5.4; SC2 11.9; SC3 5.9-7.4 | 1/0.186; 1/(1.86 × 0.045); 0.6/0.102 to 0.75/0.102 | yes |
| A-03 | c0/c = 13.3; 11.5 and 15.7 | 13.3; 11.5; 15.7 | c/c0 = 1/(C_sym/c − 1) − 1 | yes |
| B-03 | 515 nT | 515 nT | 2×10^-7 × 4.64×10^-7 A / 180 nm | yes |
| E-05 | 1.18×10^13 cm^-2; 4 × 3×10^12 | 1.18×10^13; 1.2×10^13 | (0.4 eV / 0.658 eV nm)^2 / π | yes |

Figure values looked at again: Fig. S6d,e (T_c and field range of SC2 and SC3) and Fig. S7 (SC4 has no in-plane-field panel).

## 3. Quotations

All 45 claim texts match the paper's text exactly (`build_claims.py --paper`). The paper quotations behind the Major findings and E-06 were checked in the text.

Page locations were mislocated and have been corrected: the Discussion is on p. 8, not p. 9 (E-04 to E-08); the argument for D-06 is on pp. 7-8, not 8-9; D-05 is on p. 7; the calibration of c is on p. 9, not p. 10; Hartree-Fock parameters are on p. 13, not p. 14; A-02, F-02 and F-03 are on p. 1, not p. 2. Page references inside `00_extraction.md` were not re-checked.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for the two changes below (E-06 severity, F-03 verdict).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (I-1) | Three of four pockets are tested and all exceed the limit; SC4 sits on the same kind of spin boundary | yes | none: the abstract's headline sentence still has to be narrowed to SC1-SC3 | — |
| D-06 (I-2) | The claim is hedged ("suggest"); the calculated bands are nearly degenerate at D = 0 (p. 3, Fig. 1a), carriers are surface polarized, and interactions act mainly within a surface (p. 8) | in part | answered with evidence in D-06 and I-2: the band plot cannot resolve a splitting on the scale of the gap, and "independent" and "coupled" remain unestimated | — |
| E-06 (former I-3) | The sentence before it states what was measured, an anomalous Hall onset at 8 K; the sentence itself only opens an outlook | no | severity lowered, Major to Minor | p. 8, "the high temperature for the anomalous Hall onset at 8K"; p. 5, "anomalous Hall signals persist to at least 8K". The outlook on optical probes survives with that wording, and no headline claim uses the sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although it feeds only an outlook | Severity Minor; finding moved from section 3 to section 4 of the synthesis | group_E, ref_16, synthesis | E-06 | severity only |
| 2 | Reference 3 overstated (10 mK and low-temperature maps for thick films) | F-03 rewritten; Contradicted to Partially Supported | group_F, ref_3, synthesis, citations | F-03 | yes |
| 3 | Four-plate analysis and a lowest D attributed to reference 20 | Removed | group_A, group_D, citations | A-01, D-03 | no |
| 4 | Xiao et al. cited for spin magnetism | Citation removed | group_B, citations | B-02 | no |
| 5 | Reference 21 not examined for D-03 | Read; its pockets are at non-zero D | group_D, citations | D-03 | no |
| 6 | Unsourced statements about moiré insulators and McMillan's parameter | Sourced to C-001, and removed | group_E | E-02, E-04 | no |
| 7 | D-06 did not address the paper's band-structure support | Added | group_D, synthesis | D-06 | no |
| 8 | Wrong page numbers (see 3) | Corrected | registry, group_A, group_B, group_D, group_E, group_F, ref_3, methods, synthesis | as listed in 3 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for the statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-010 and C-012 were read at abstract level, and only abstract-level statements rest on them.
