# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts refused by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Wyatt and Page 1978 | abstract | error | unsupported | dropped from E-02: the abstract gives no phonon energies, so it is not a counter-example above 1.49 meV; E-02 still rests on C-001 |
| C-017 | Osterman 2023 thesis | none | could not open | — | stays unverified; D-02 remains Cannot Evaluate |

Valid: C-001 to C-013 and C-016 (14 sources). C-015 is an unused number.

Records: `verify_citations.py` matched all 15 entries that have an identifier. Quotations from full-text sources were matched against the downloaded copies; C-003, C-004, C-009 and C-013 needed a hand check because of line breaks and ligatures. C-003's quotation was replaced by one that shows the signal loss itself. The abstracts of C-001, C-002, C-010, C-011, C-012, C-014 and C-016 were re-read through OpenAlex. No full text of C-001 or C-002 was reached: E-01 and E-02 rest on abstracts, at Medium confidence. C-001's abstract gives a heater temperature (about 5 K), and the step to energies above 1.49 meV is the review's estimate. C-002's abstract gives no temperature.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 dry Tc, film and bulk fits | 53.08, 52.46 mK | 53.08, 52.46 (β = 5); 53.12, 52.48 (fitted β) | Tc,wet (P0,dry/P0,wet)^(1/β); model form re-derived | yes |
| B-03 differences | 0.62, 1.24 mK; about 4 and 9 standard errors | same | divided by 0.14 mK | yes |
| B-03 Fig. 6 gap | about 16 fW, "nearly vanishes above 50 mK" | bulk 15.9 fW at 19 mK; 2.6 fW at 50 mK (fits); film gap still about 6 fW at 50 mK | Eq. A1 with Table I; figure viewed | wording tightened |
| E-01 Planck fraction above 1.49 meV | about half at 5 K, about 80 % at 8 K | 51 %, 79 % | integral of x³/(eˣ−1) | yes |
| C-003, ref. [4] peak | about 905 vs 1040 eV (13 %) | about 905 vs 1037 eV | read from its Fig. 2 | yes |
| F-01 coverage | 0.8, 5, 22 % | 0.84, 5.4, 22 % | 0.34f/(0.34f+0.6) | yes |
| F-03 reduction at high coverage | 2-3 fold | 3.0 at f = 0.9, 4.5 at f = 0.5 | inverse of the above | no: corrected to 3-5 fold |
| C-02 suppression | 99.15, 99.18 % | same | 1 − ECE,wet/19.19 | yes |
| D-05 escape per incidence | "about 0.15 %" | 0.27 % | 0.4 × 0.548 × 0.01/(1 − 0.99 × 0.3 × 0.6) | no: the paper's 0.3 % is right; remark removed |
| G-03 converted variances | 4.7, 5.9 nA² | 4.73, 5.93 | 32.1 and 31.0 eV per nA | yes |
| G-03 lines and noise at 61 eV | 73, 87 and 82, 98 eV | 73.0, 86.8 and 82.3, 98.4 | σ² = intercept or laser-off variance + slope × 1.9-2.0 nA | yes |
| G-03 digitized widths | 73, 87 eV | 74.0, 89.5 eV | rerun of the digitization fit | no: corrected to 74, 90 |
| G-01 Fig. 8 axes | 3.43, 1.59 eV per nA (9 %) | 3.42, 1.58 | tick positions | yes |

## 3. Quotations

`build_claims.py` matched 34 of 35 claim texts exactly. C-04 was checked by hand: the sentence runs from the foot of p. 4, column one, across the Fig. 4 caption to "much faster on average when wet"; it is verbatim and correctly located.

## 4. Consistency

No difference found between scrutiny blocks, synthesis table and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | App. A states that a removed load should change Tc, that none is seen, and that the question is open | partly | severity lowered (Major to Minor); verdict kept, since a constant load as the whole cause is inconsistent with Table I | App. A, p. 7, last two paragraphs; Sec. V keeps both explanations, so no conclusion changes |
| E-01, E-02 | Heat pulses are thermal and not resolved above 1.49 meV; the claim is "to our knowledge" | yes: this measurement is not resolved either | none | — |
| F-01 | Sec. IV C 1 names less leaky sensors and future paths to overcome leakage | partly | kept Major (the abstract drops the qualification); confidence High to Medium | — |
| F-03 | Hedged ("may see as much as"); the radiation case is stated to be unstudied | partly | severity lowered (Major to Minor) | IV C 2, p. 6; abstract and Sec. V claim only that helium may serve as a sink, which stands |
| G-02 | Worded as an interpretation; Fig. 8 values are marked incorrect | partly | severity lowered (Major to Minor) | App. C and Fig. 8 caption, p. 8; no abstract or Sec. V conclusion rests on the mechanism |
| G-04 | An order-of-magnitude disagreement is shown, and photon delivery is unlikely to change that much | yes | severity lowered (Major to Minor): a caveat on one word of an appendix | App. C, p. 8; the abstract only says the systematics are discussed |

Also looked at, verdicts unchanged: D-01 stays Supported despite D-02 (the faster energy arrival, C-04, counts against a quasiparticle-only change; added to its block). C-02 stays Supported on the assumption stated in III B; the resolution ratios are now marked as not independent of it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03, F-03, G-02, G-04 rated Major though every conclusion stands | Minor; issues moved to Sec. 4 of the synthesis, others renumbered; summary rewritten; Sec. 8 reordered | groups B, F, G; 06 | B-03, F-03, G-02, G-04 | no (severity only) |
| 2 | D-05 said the paper's 0.3 % escape was per pass, about 0.15 % per incidence | Removed; recomputation confirms the paper | group D; 06 | D-05 | no |
| 3 | F-03 estimate "2-3 fold" did not follow from its inputs | "roughly 3-5 fold" for 50-90 % coverage | group F; 06 | F-03 | no |
| 4 | C-014 used as a counter-example without stating energies | Dropped, status removed | group E; citations; 06 | E-02 | no |
| 5 | C-002 implied to reach above 1.49 meV | Wording limited to what the abstract says | group E; 05; citations | E-01, E-02 | no |
| 6 | "The group's own earlier calorimeter" (authorship remark, not in any claim block) | "The calorimeter of the paper's ref. [4]" | 06; ref_4 | E-01 | no |
| 7 | C-003 quotation did not show the loss | Replaced | citations; ref_4 | C-02, E-01 | no |
| 8 | Digitized widths and Fig. 6 gap wording imprecise | Corrected | groups B, G; 00 | B-03, G-03 | no |
| 9 | F-01 confidence High on a judgement about scope | Medium | group F; 06 | F-01 | no |

Final sweep: the only remaining mentions of C-014 are its removed entry in `citations.json`, the sources table and this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (Osterman thesis), on which only D-02 (Cannot Evaluate) rests in the review.
