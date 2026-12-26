# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in the citations table. The record lookup gave 12 matches, one year mismatch (C-006) and one entry with no identifier (C-004). Sources were checked against the texts downloaded in this run; records were looked up with the supplied script.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kristen thesis (2023) | none | could not open | — | E-03 stays Cannot Evaluate; download was refused (logged in Phase 4) |
| C-006 | Antonenko et al. | full_text (preprint) | error | other: journal reference and year not found in Crossref | cite as the preprint; B-05 and B-06 unchanged |

Valid: C-001, C-002, C-003, C-005, C-007 to C-014 (12 sources). Two statements attached to valid sources were corrected (C-007 in B-06, C-011 in E-04; section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, Fig. 5a (300 dpi) | model near +25 kHz at 320 mK; peak 250–280 mK | +26 kHz; peak about 270 mK; data +4 kHz | pixel reading of curve and points | yes |
| B-05 zero crossing | 360 mK against 325 mK | 345 mK against 325 mK | same | no, corrected |
| B-06, I-1, B-07 | 1/Qi 4–5×10⁻⁵ against 4–5×10⁻⁷ | same | Fig. 5b | yes |
| B-06 device scales | 250 and 150 mK | 249 and 154 mK | h(10.5 − f0 in GHz)/k | yes |
| B-09 | F = −1×10⁻⁵, −0.74, −10.9 | −1.2×10⁻⁵, −0.739, −10.92 | −(8√π/3)x^{3/2}e^{−x/2}I₁(x/2) at 0.01, 1, 5 | yes |
| B-01 | TLS bound about 0.24 kHz; −24 kHz at 150 mK | 0.236; −23.6 kHz | Eq. 6 with Γ = 5×10⁻⁷ and 0.5×10⁻⁴ | yes |
| B-02 | −16.6, −23.6, −21.2 kHz | same | Eq. 6 | yes |
| B-03 | −2.6, −15, −18 kHz | −2.6, −15.3, −17.6 kHz | Eq. 2 | yes |
| C-05, Fig. 3c (300 dpi) | 0.45 to 0.25×10⁻⁶ | 0.37–0.49 to about 0.26×10⁻⁶; factor 1.5–1.9 | plot reading | yes; text now says about 1.7 |
| C-07 | −118, −109, −90 dBm: n = 4.5×10³, 4×10⁴, 2.9×10⁶ | 4.6×10³, 3.6×10⁴, 2.9×10⁶ | Eq. 1, Qe = 0.6×10⁶, Qi = 1.85×10⁶ | yes |
| C-07, Fig. 3a axis end | −108 dBm | about −106 dBm | plot reading | no, corrected |
| C-08 | R 7.2 kΩ, EJ 39 GHz, EC 0.18 GHz, 0.18–1.6 Hz | 7.21, 38.9, 0.182, 0.18–1.60 | Eqs. 9, 10 (square root checked on rendered page 9) | yes |
| C-08, 3±1 nm grains | 0.03–0.11 Hz | 0.028–0.114 Hz | Eq. 9 | yes |
| A-06 | 3.4 kHz | 3.39 kHz | 7.53 GHz × 4.5×10⁻⁷ | yes |
| E-04 | no exponent near 3.5 | [69] Table I rate exponents down to 1.7, so a down to about 3.7 | a = p + 2 | no, corrected |

## 3. Quotations

All 38 claim texts were matched against the non-layout text: 34 exact. A-03, B-03, C-02 and D-05 failed on hyphenation or column and page breaks and are verbatim on inspection. The B-09 claim text follows the text layer, which drops the radical sign; the typeset formula reads 8√π/3, as the block now states. Source quotations in the citations table match their texts, allowing for line wrapping and line numbers.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the rebuild. Phase 1 cited McRae and de Visser under ids that do not exist (C-018, C-017); corrected to C-014 and C-013.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The caption calls the curves fit attempts and the fit "decent" | partly | none: peak and crossover misfit is not stated by the paper | — |
| B-06 | The loss mismatch is stated repeatedly, and other devices behaved similarly (Sec. V) | partly | answered with evidence: repeated statements and the unshown devices added; Introduction and Sec. VI still say "explain" and no cross-device fit is shown | — |
| B-08 | Eq. 8 gives the leading behaviour and Ref. [62] will give the rest | yes | none: the fit has D = 0.4, outside Eq. 8's stated limit | — |
| B-09 | The review misread the formula | yes | none: rendered page 8 confirms the typeset form, which tends to 0 at small x and diverges at large x | — |
| B-10 | The sentence is about the smooth-spectrum models treated; inductive terms are exempted; saturation is not linear response | no | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | Sec. VI, p.11, same paragraph ("purely inductive contribution", "relevant models discussed in Sec. V") and Fig. 5b: the loss mismatch rests on computed model loss, so the conclusion stands without the general statement |
| C-02 | The text and App. A state the behaviour was seen in all devices | yes | none: still no data | — |
| C-04 | Sec. V E calls the theory semi-phenomenological and states the range of the collapse | yes | none: Introduction says "explains" | — |
| C-05 | β is the quasiparticle fraction, so only β/Qi must be constant; the fall in total loss may be TLS saturation | no | verdict lowered (Contradicted to Unsupported); severity kept, since the test of C-04 needs the condition | verdict: Sec. V E, Eq. 11, definition of β |
| C-09 | The estimate is offered for the junction-array model only | partly | severity lowered (Major to Minor) | Sec. V D and Fig. 8 caption attribute it to the junction array; Sec. VI does not use it, so its conclusion stands with a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 treated total 1/Qi as the quasiparticle loss | restated the condition on β/Qi | group_C, synthesis, methods, claims.json | C-05, C-04 | Contradicted to Unsupported |
| 2 | B-10 rested on a strongly driven counterexample and a reading broader than the context | narrowed statement given | group_B, synthesis, claims.json | B-10 | Contradicted to Partially Supported, Minor |
| 3 | E-04 missed Table I of [69] and its T² regime | exponents added | group_E, synthesis, citations, claims.json | E-04 | Unsupported to Partially Supported |
| 4 | C-09 severity | lowered | group_C, synthesis, claims.json | C-09 | severity only |
| 5 | B-05 zero crossing and summary range | 345 mK; 70 and 20 mK | group_B, claims.json | B-05 | no |
| 6 | B-06: ±26 µeV (a BCS-fit value on films near 300 µΩcm) read as a bound on grain-to-grain spread | reworded | group_B | B-06 | no |
| 7 | D-02 claimed a conflict with Table I, which lists only a subset of devices (App. A) | removed | group_D, synthesis, claims.json | D-02 | no |
| 8 | C-07 axis value, Fig. 3a | −106 dBm | group_C, extraction | C-07 | no |
| 9 | C-006 journal reference not confirmed | cited as preprint | citations, synthesis | B-05, B-06 | no |
| 10 | Phase 1 citation ids | corrected | checklist | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (thesis), on which only E-03 (Cannot Evaluate) rests. Ref. [62] is unpublished, so the fitted model (B-08) was not reproduced.
