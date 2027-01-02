# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). The record lookup (`verify_citations.py`) returned 11 matches. Quotations for C-001 to C-007, C-009 and C-011 were matched against the copies the review read; C-008 and C-010 (abstract only, used for the reference check, not for any Major or Contradicted finding) were confirmed by record lookup, their recorded quotations not re-read in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | 0.55 mHz (Fig. 2d) | 0.55 mHz | Eq. S37 (rendered and checked), ΔE0 = 0, Z = 50 Ohm, Cr = 5e-21 F, divided by 2π; T = 0.1 to 1 K | yes |
| B-03, I-1 | 0.6 to 2.2 mHz (Fig. 2f) | 0.58 to 2.2 mHz | same, Fig. 2f parameters | yes |
| B-03, I-1 | "0.50 kHz and 1.2 to 2.2 kHz, 2 to 4 times low" for Cr = 5 aF | 0.55 kHz and 0.6 to 2.2 kHz; factor about 2 to 6 | same with Cr = 5e-18 F, against 1.8 and 3.7 kHz read from Fig. 2 | no; corrected |
| I-1 (added) | Cr near 9 aF | 9.0 aF | 5 aF × sqrt(1.8/0.55) | yes |
| S36, S37 against a circuit model | consistent | consistent | capacitive loading gives δω = -ω0² Z (Ec Cr/e)²/(2 kB T) for fast tunnelling, and δκ/|δω| = 2ω0/Γ | yes |
| B-04 | Eq. S5 is √2 below what S36, S37 imply | √2 below the circuit value; S36, S37 are reproduced by S32, S33 with Eq. S5 | rendered pp. 12, 15 | wording corrected |
| B-10 | ħΓ/kB about 1.4 mK; FWHM 0.047 to 0.23 | 1.4 mK (at T = 0.1 K, Γ = 1.8e8 s^-1); thermal factor about 5 from 0.2 to 1 K | Γ = 2 kB T/(e² Rt), Rt = 600 kOhm | yes |
| B-08 | 0.133 and 0.019 | 0.133 and 0.019 | 3.53 kB T/(2 Ec) | yes |
| C-04 | Cj = 0.35 fF needs r about 20 nm, "41 nm across, outside the range" | r = 20.5 nm, inside 10-30 nm | the paper uses "grain size" for the radius (pp. 17-18) | no; corrected (also C-05) |
| D-03 | saturable loss about 16 kHz (85 to 69 kHz) | about 16 kHz | Fig. S7c at 300 dpi | yes |
| D-01 | S14 peaks 0.92, 1.85, 2.74 in ratio 1:2:3 | 1 : 2.01 : 3.0 | Fig. S14 at 400 dpi | yes |
| B-06 | 21 mV | 21 mV | sqrt(ħω0/(2 × 5e-21 F)) at 6.7 GHz | yes |
| Fig. 2 caption periods | match Ctip | 4.9 V and 2.8 V | e/Ctip | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text by `build_claims.py`: 34 exact, 1 (C-09) matching when numbers and symbols are ignored (a page break inside the sentence), 1 (B-06) not found because of the formula. Both were checked by eye on the rendered page and are verbatim. Page locations of C-06, C-07, C-08 (p. 5, not p. 6) and C-09 (pp. 5-6) were wrong and are fixed. The weak-tunnelling condition is on p. 13, not p. 12.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after all changes. The synthesis rows for B-10, B-11, C-04 and D-06 were updated with the blocks; group summary counts in groups C and D were corrected. Final counts: 14 Supported, 17 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate; 0 Critical, 8 Major, 14 Minor, 0 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The curves visibly follow the data | yes | none; magnitudes cannot be regenerated | — |
| B-03 | Cr is a misprint; one free Cr can set the height | partly | answered with evidence (Cr near 9 aF added); verdict and severity kept, as the value used is not given | — |
| B-10 | p. 4 speaks of strongly coupled defects in general, and the paper allows other broadening | partly | severity lowered Major to Minor | p. 6: width "limited by lifetime broadening or external charge noise"; p. 16: "could be limited by a different mechanism". The measured temperature independence stands whichever cause applies (Fig. S8), so only the attribution needs correcting. Verdict kept: the fitted Rt, and the absent δf, exclude fast tunnelling |
| B-11 | A width that does not track temperature down to 0.25 K will not fall further | no | verdict raised from Unsupported to Partially Supported (Fig. S8); severity kept, as one defect has data and p. 16 treats defect 3's width as comparable to thermal | Fig. S8 (supports the narrower form only) |
| C-01 | p. 6 names grains only as the most likely origin | yes | none; the abstract states it without the caveat | — |
| C-04 | Cj fits of both modelled defects give radii of 11 and 20 nm | no | verdict changed from Unsupported to Partially Supported; false "outside the range" argument removed; severity kept, as "all the defects" rests on one simulation | SI VI (narrower form only) |
| D-03 | p. 6: few TLS are resonant with a device | yes (Fig. S7c) | none | — |
| D-06 | Gates cannot hold a periodic response with drifting offset charge | partly | verdict changed from Contradicted to Partially Supported; severity lowered Major to Minor | p. 6 and Fig. 2a: offset charge is random and fluctuates in time. No other claim depends on the sentence; with "reliably" added, the discussion's conclusions stand |
| D-07 | The claim is "challenging", not replacing, the TLS picture | yes | none; no single-photon budget is given | — |
| D-08 | The abstract's proposal follows if the islands are grains | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cr = 5 aF values and shortfall factor | 0.55 kHz, 0.6 to 2.2 kHz, factor 2 to 6; Cr near 9 aF noted | group_B, synthesis | B-03 | no |
| 2 | Statement about Eq. S5 | Reworded: compensating factor between S21-S22 and S32-S33; S36, S37 correct | group_B, synthesis | B-04 | no |
| 3 | Severity of B-10; added δf argument | Major to Minor | group_B, synthesis, methods | B-10 | no |
| 4 | B-11 verdict | Unsupported to Partially Supported; block rewritten; issue I-2 rewritten | group_B, synthesis | B-11 | yes |
| 5 | Grain "size" read as diameter | Argument removed from C-04 and C-05 | group_C, synthesis | C-04, C-05 | C-04: Unsupported to Partially Supported |
| 6 | D-06 verdict and severity | Partially Supported, Minor; issue I-5 removed, noted under minor points | group_D, synthesis | D-06 | yes |
| 7 | Page numbers | C-06 to C-09 and the weak-tunnelling condition relocated | registry, scrutiny, reference files, methods, triage | C-06, C-07, C-08, C-09, B-02 | no |
| 8 | "et al. et al." in Appendix B | Fixed | synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as preprints or manuscripts, as each entry notes.
