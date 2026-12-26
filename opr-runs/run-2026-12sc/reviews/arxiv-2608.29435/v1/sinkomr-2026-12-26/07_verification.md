# Verification log

Done in a fresh context: yes
Web access: yes (record lookup with verify_citations.py; source texts read from the copies saved in this run)

## 1. Sources

All 15 entries with an identifier passed the record lookup ("15 matches"; C-010's title has markup in the record and was compared by hand). Every recorded quotation was found mechanically in the saved source copy.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bhandari et al., IEEE Trans. Appl. Supercond. (2026) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). The quotations of C-004 and C-010 were replaced by ones that carry the specific statement attached to them (section 6). Phase 4 search for [31] was logged; it was not repeated.

## 2. Numbers

Recomputed with an independent script (Eqs. 3 to 6, caption parameters of Fig. 4).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: model dip near jump | about 0.5 dB | 0.49 dB | minimum of model S21 at the 15 dB pump frequency; −0.52 dB 6 kHz from the fold | yes |
| E-01: model width at 15 dB | about 165 kHz | 166 kHz | −3 dB width | yes |
| E-01: model jump frequency | 5.62587 GHz | 5.625870 GHz | fold of the cubic | yes |
| E-01: width with Fig. 1(d) linewidths | 76 kHz | 76 kHz | κint/2π = 76, κext/2π = 125 kHz | yes; wording corrected (both linewidths were changed) |
| D-04, E-01: measured width | 316 kHz | 320 kHz | pixel trace of Fig. 4(b) crop | yes |
| D-03: gain change near fold | about 14 to 40 dB | 13.6 dB 6 kHz from the fold, 29 dB 10 Hz from it, rising further | same model | yes |
| D-06: nc at gain point; ratio | 4.1 × 10^8; 13 | 4.10 × 10^8; 13.2 | high root; 4.1e8 / 3.1e7 | yes |
| D-06: peak current | 1.7 mA; 8 dB | 1.66 mA; 8.0 dB over 0.66 mA | I0 = √(4 nc h f / Ltot), Ltot = Z0/4f0 = 2.22 nH | yes |
| D-06: total shift; increase to Ic | 1.3; 0.35 MHz | 1.26; 0.345 MHz | f0 LJ,SQ/Ltot; × (4/π − 1) | yes |
| D-06: 235 µA; Z0 for 0.9 MHz | 0.5 MHz; 25 Ω | 0.485 MHz; 27 Ω | scaling 1/(Z0 Ic) | yes |
| D-06: model self-shift | 0.88 MHz | 0.878 MHz | −K nc | yes |
| D-06: Fig. 3(a) comparator | 2.25 MHz set against a self-shift | implies 1.33 MHz self-shift | x from (2.25−0.30)² = (x−0.30)(3x−0.30) | no; corrected |
| B-02: Josephson estimate; 1 dB | 2.4 mHz; 26% | 2.43 mHz; 26% | as block; 10^0.1 | yes |
| B-03: printed formula; source form | 59; 30 mHz | 59.2; 29.5 mHz | L = 1.80 nH, C = 444 fF, LJ = 1.0 pH | yes |
| C-04: offset | 123 kHz; 22 ppm | 123 kHz; 21.9 ppm | 5.626573 − 5.62645 GHz; crossing checked on the figure crop | yes |
| E-04: formula | h, not ħ | h | 2Q²P/(ħQcω²) = Q²P/(πhf²Qc), Eq. 1 of C-006 | yes |

## 3. Quotations

All 36 claim texts were matched with build_claims.py: 31 exact, 4 as words only (C-02, C-03, E-03, E-04), 1 not found (A-06). The five were compared by hand with the text layer; the differences are superscripts, subscripts and symbols. The quoted paper phrases in the synthesis were found in the text.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. After correction no verdict, severity or confidence differs between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (I-2, Major) | The low-power K agrees with a Josephson estimate; the line is uncalibrated so nc may be high; Z0 and Ic are the reviewer's inputs; the gain data may be at a flux bias that lowers the SQUID Ic | partly: flux bias was not addressed, and a probe frequency was set against a pump self-shift bound | assumption added and comparator corrected; 0.88 MHz still exceeds 0.35 MHz at zero flux; a 2.5-fold Ic suppression would admit it but leaves the current excess larger. Verdict and severity unchanged: no passage gives the field of the gain data, a flux curve or a control | — |
| E-01 (I-1, Major) | Jump frequency, tracking and gain growth agree, and Sec. 3.3 claims only the same qualitative features | yes | none. Sec. 3.3 states the level of agreement but not the missed dip depth and width, and Sec. 4 calls the behaviour well-understood, so the claim must be narrowed | — |
| E-02 (Contradicted, Major) | "Quantitatively" refers to the Fig. 2 fits and to feature positions (jump 5.62587 against 5.62586 GHz; model dip about 0.1 MHz from the measured one) | yes (strongest reading) | none. The sentence covers the measured responses under the optimised pump; depth and width there differ by large factors. Sec. 1 asserts more than Sec. 3.3, so the statement must be weakened | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 2.25 MHz probe dip of Fig. 3(a) was compared with a bound on the pump self-shift | Stated as a probe frequency implying about 1.3 MHz through Eq. 5 | group_D.md, 06_synthesis.md | D-06 | no |
| 2 | The shift bound assumed zero flux without saying so | Assumption and its sensitivity stated | group_D.md, 05_methods.md, 06_synthesis.md | D-06 | no |
| 3 | The comparison device was not named as an rf-SQUID where used for D-06 | Named | group_D.md, 06_synthesis.md | D-06 | no |
| 4 | A-05 said the paper does not cite [29] for that sentence; it cites [28, 29] | Corrected | group_A.md | A-05 | no |
| 5 | A-01 rests on recollection: C-008 as read does not give the Al value | Said so; confidence Medium to Low | group_A.md, 06_synthesis.md, citations.json | A-01 | no (confidence only) |
| 6 | Width 76 kHz was attributed to raising κint alone | Both Fig. 1(d) linewidths named | group_E.md | E-01 | no |
| 7 | Quotations of C-004 and C-010 did not carry the statements attached to them | Replaced; other quotations noted | citations.json, ref_30.md | D-06, F-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([31]): that Ic = 330 µA was previously determined there, and the fabrication details. D-06 takes the value from the paper and also tests 235 µA from C-003. The novelty search behind D-07 was not repeated.
