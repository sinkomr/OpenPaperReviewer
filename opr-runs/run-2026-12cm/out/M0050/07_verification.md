# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Kukkonen and Sohn, J. Phys. F 7, L193 (1977) | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011 (10 sources). `verify_citations.py` matched all 11 records.

Opened or searched again in this phase: C-001 and C-002 (bases of C-04, D-02, D-03); quotations or supporting passages of C-003, C-005, C-006, C-008, C-009, C-010 and C-011 in the saved texts. The C-004 quotation was matched mechanically. The record's C-005 quotation did not support the statement attached to it (field dependence of Bi resistance); a supporting sentence from the introduction of the same version replaced it. The C-006 quotation was completed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | about 690 % and about 4 % | 693 % | 13.32/1.68 − 1 (Table II); 4 % read from Fig. 5b inset | yes |
| C-04, synthesis §2 | about 510 S, about 10^7 e²/h | 513 S, 1.3 × 10^7 | 1/1.7 mΩ − 1/13.3 mΩ; ÷ 3.874e-5 S | yes |
| B-01 | 1.85, 1.78 | 1.85, 1.78 | 2.67/1.44; 2.98/1.67 | yes |
| D-01 | 2.9, 1.25 | 2.94, 1.25 | 1/0.34; 1/0.80 | yes |
| B-04 | f = 0.32 to 0.59 | 0.32, 0.59 | (5 − 1.54)/(1/ρ_Bi − 1.54), ρ_Bi = 0.080, 0.135 mΩ cm | yes |
| E-01 | r ≈ −0.05; 0.33 with origin | −0.048; 0.329 | Pearson over the Fig. 6 points | yes |
| E-03 | 87 %, 19 %, 3 % | 87.3 %, 19.1 %, 2.7 % | R_int/(R_int + R_inc) at 0, 0.4, 2 T | yes |

## 3. Quotations

All 26 claim texts were compared with the paper by `build_claims.py`; those it did not match exactly were checked by hand against the raw text. F-02 had "anti-localization" for "antilocalization" and F-03 "sub-surface" for "subsurface"; both corrected. The others differ only in hyphenation, symbols or line breaks. The paper quotations in the blocks behind C-04, D-02 and F-03 were checked against the text.

## 4. Consistency

`claims.json` is built from the registry and blocks. No mismatch of verdict, severity or confidence with the synthesis table remains after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Major) | The abstract speaks of physical removal; the ScPtBi crystal with the 4 % cusp is "another sample", never polished, and Secs. II and III.D disclose possible hidden inclusions | no | answered with evidence; verdict and severity kept (the abstract carries no caveat, and the only ScPtBi crystal shown without visible inclusions has a cusp) | — |
| F-03 (Major) | The conclusion says only that subsurface inclusions "can be present", a limitation already stated in the body | no | severity lowered to Minor; verdict kept | Sec. II ("we cannot rule out ... inclusions under the surface") and Sec. III.D (origin undetermined; "may contain small inclusions under the surface"). The conclusion is worded as a possibility and no other conclusion depends on it, so a rewording suffices |
| C-05 (Contradicted) | The sentence is about the concave features near ±3 T, which do appear in both states; "vertically shifted" is loose wording | partly | verdict lowered to Partially Supported | Fig. 4a, 4b and Sec. III.C.2: the features persist without inclusions, so the host-origin reading survives; the simple shift does not |
| D-02 (Contradicted) | Ref. [14] may be a mistaken number, or a cross-compound comparison | yes | none; LuPtSb shows a semiconducting-to-metallic crossover and no ScPtBi data | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review treated the ScPtBi comparison as the same crystal before and after polishing; Sec. III.D says "another sample" | Reworded; ambiguity stated in synthesis and limits | 00_extraction, 03_scrutiny (B, C, E, F), 05_methods, 06_synthesis | B-02, B-03, C-04, E-04, F-01, F-02, F-03 | no |
| 2 | F-03 rated Major for a limitation the paper states | Severity Minor; moved from I-1 to the minor points | group_F, 06_synthesis | F-03 | no (severity) |
| 3 | C-05 rated Contradicted though part of the claim holds | Partially Supported | group_C, 06_synthesis | C-05 | yes |
| 4 | Two claim texts not verbatim | Corrected | 02_claims_registry, group_F | F-02, F-03 | no |
| 5 | C-005 quotation did not support its use; C-006 quotation truncated | Replaced or completed; C-005 access now full_text (introduction) | citations.json, ref_39, ref_40, 06_synthesis | E-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (paper's Ref. [38], residual resistivity of Bi); the review only reports that it could not be read, and no verdict rests on it.
