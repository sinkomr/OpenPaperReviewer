# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the source texts, not the reasoning behind the review)
Web access: yes (record lookup on all citations; sources re-read from the copies opened in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-008 (8 sources).

- Record lookup: 7 match. C-005 is reported as a year mismatch only because the arXiv record is dated 2004 and the reference gives the 1992 book; authors and title agree. Noted in `citations.json`.
- Sources behind Major findings re-opened: C-001 (C-08), C-008 (D-05). C-004, now behind a Minor finding (A-06), was also re-read. Each contains the statement attached to it.
- Quotations: seven are found by a text match in the source texts. C-004's is not, because the fraction ħvF/2πL is split across lines; it was checked by eye.
- The paper's own reference numbers that the blocks mention in passing (for example [29], [31-34], SI [17-19]) describe what the paper cites. No statement of the review rests on them, so they have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | v_H = 0.53 v_F, square 0.28 | 0.532, 0.283 | 1.4 meV × 200 nm / ħ = 4.25×10⁵ m/s; ÷ 0.8×10⁶. The paper's E_Th = 2.6 meV gives 1.4/2.6 = 0.54 | yes |
| A-06 | v_F = 0.60, 0.76, 1.00, 1.13×10⁶ m/s; ratios 1.6 and 3 | same | 2πLδE/ħ with δE = 0.314, 0.265, 0.209, 0.197 meV (Fig. S8c, re-read) | yes |
| A-07 | 0.34×10⁶ m/s | 0.34 | slope (0.314 − 0.197) meV / 3.33 µm⁻¹ = 0.035 meV µm; × 2π/ħ | yes |
| C-01 | 0.23 R_N at 5.7 T | 0.23 | 75/330 (Fig. 2b, re-read) | yes |
| C-05 | 54 nA, 341 nA | 54.2, 341 | e × 1.4 meV / h and / ħ | yes |
| C-06 | 0.16 nA | 0.16 | 1.0 µA / (π × 4300/2.2) | yes |
| B-04 | 24 mK | 23.8 mK | ħ × 1 nA / 2e / k_B | yes |
| D-01 | 2.5 to 2.8 T | 2.47, 2.79 T | 2ħ√(πn)/(eL), n = 1.8 and 2.3 × 2.49×10¹⁶ m⁻² | yes |
| B-01 | 25.7 T × p/q | 25.8 T | (h/e) / (√3/2 × (13.6 nm)²) | yes, within rounding |
| Minor points | ±6×10¹² cm⁻² = n/n_s ±2.4 | ±2.4 | 6 / 2.49 | yes |
| D-05, former I-3 | at 5.3 T theory "rarely" reaches 0.17 to 0.28 | cannot be read | the Fig. 3c axis ends at 0.1 and the peaks run off it | no: corrected |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 35 exactly; B-02 and D-04 only as words, and both were checked by hand and are verbatim. Other long quotations from the paper in the phase files matched, apart from the abstract in Phase 0, whose two differences from the listing are noted there. Two locations were wrong: A-06 and A-08 are on p. 4, not p. 3.

## 4. Consistency

After the corrections, every verdict, severity and confidence agrees between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (rebuilt from the blocks). Phase 0 numbered two headline claims D-06 and D-07; the registry has D-05 and D-06. Corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Fig. 2a shows dark specks to about 6 T and Fig. 2b a non-linear dip at 5.7 T | yes, C-01 block | none; stays Major | — |
| C-02 | SI E says the orbits "keep existing up to ∼ 6 T" and Fig. 2b shows a 5.7 T feature | yes: no pattern above 4.5 T in Fig. 2c or Fig. S11 | none; stays Major | — |
| E-03 | The limit is exceeded by a wide margin whatever the exact number | yes: E-01 is Supported, and the number is what must change | none; stays Major | — |
| C-08 | The wording is hedged; bulk exclusion in Ref. 20 is for single-cone orbits, which the moiré bands lift (p. 6) | partly | answered with evidence: that is the hypothesis under test, and p. 5 claims evidence for mesoscopic orbits; stays Major | — |
| D-05 | Peaks coincide in Fig. 3c and the maps in Fig. 3d,e share a shape | yes, D-05 block | none; stays Major | — |
| D-06 | p. 6 states the criterion as a conjecture | yes: the abstract and conclusions drop the qualifier | none; stays Major | — |
| D-03 | It is a soft crossover estimate, not a survival limit; a gap reduced by field would lower it | no | verdict kept (the arithmetic is wrong); severity lowered, Major to Minor | p. 6: for E_Th ≲ Δ the current is limited by E_Th, not suppressed; p. 7: ⟨v²⟩ need only be not "substantially lower" than the threshold. At 0.1, E_Th is 0.6 Δ, and Fig. 3d's colour limits do not use 0.17, so D-06 rests on the same comparison either way |
| A-06 | Exponential I_c(T) and I_c R_N ∝ 1/L; the main argument needs ballisticity, not the long limit | partly | verdict kept; severity lowered, Major to Minor | Abstract claims only "ballistic" junctions, shown by Fabry-Pérot (p. 3); p. 6 uses E_Th of the order of Δ and a short-junction criterion. No headline or later main-text conclusion needs the long limit |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Major although no conclusion turns on the number | Severity Minor; effect on conclusions written into the block; synthesis issue moved to minor points; "threshold is wrong" removed from the D-06 summary and the synthesis summary | group_D.md, 05_methods.md, 06_synthesis.md, claims.json | D-03, D-06 | no |
| 2 | A-06 rated Major although it narrows only a side statement | Severity Minor; synthesis issue moved to minor points; issues renumbered | group_A.md, 05_methods.md, 06_synthesis.md, claims.json | A-06 | no |
| 3 | Statement that the 5.3 T calculation rarely reaches the threshold cannot be read from Fig. 3c | Replaced with what the plot shows (D-05); dropped with the former synthesis issue | group_D.md, 06_synthesis.md | D-05 | no |
| 4 | C-08 did not address the strongest reply | Reply and answer added | group_C.md, 06_synthesis.md | C-08 | no |
| 5 | A-06 and A-08 located on p. 3 | p. 4 | group_A.md, 02_claims_registry.md, claims.json | A-06, A-08 | no |
| 6 | Wrong headline-claim ids in Phase 0 | D-05, D-06 | 00_extraction.md | D-05, D-06 | no |
| 7 | Two source notes incomplete | Notes on C-004 and C-005 added | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All eight were read as arXiv versions; published versions were not opened.

Verdicts: 19 Supported, 15 Partially Supported, 2 Unsupported, 1 Contradicted. Severities: 0 Critical, 6 Major, 11 Minor, 1 Cosmetic.
