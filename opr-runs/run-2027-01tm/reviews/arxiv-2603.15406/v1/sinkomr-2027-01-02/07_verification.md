# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every identifier was looked up (`verify_citations.py`: 13 match, 1 year mismatch). Quotations and abstracts for the sources behind Major findings and the Contradicted verdict, and most others, were re-read in this phase.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ai et al. [23] | full_text | error | misattributed (title typos) | patched |
| C-006 | Leng et al. [21] | abstract | error | misattributed (reference [22] run into the text) | patched |
| C-008 | Lee et al. [24] | abstract | error | misattributed (title and author typos) | patched |
| C-009 | Wang et al. [28] | abstract | error | misattributed (venue; [29] run into the text) | patched |
| C-010 | Zhang et al. [29] | full_text | error | misattributed (author typo) | patched |
| C-013 | Dalven [31] | metadata | could not open | misattributed year (1996 for 1966) patched | left unverified |
| C-014 | Vassilev et al. [32] | metadata | could not open | — | left unverified |
| C-015 | Gierlotka et al. [26] | metadata | could not open | — | added (was cited without an entry); unverified |

Valid: C-001, C-002, C-003, C-005, C-007, C-011, C-012 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, B-01 | 3.4×10¹⁷ cm⁻³ | 3.45×10¹⁷ | 1.0×10¹² cm⁻² / 29 nm | yes |
| B-07, B-05 refit | Ea 30.4 meV, Rs 11.3, Rb 0.51, A 0.146 | 30.3, 11.1, 0.51, 0.149 | Fig. 4a re-digitised at 900 dpi; least squares on relative residuals, 25–200 K | yes |
| B-07 prefactor test | 5–15 and 46–52 meV | 4.6–14 and 46–51 meV | same fit with (T/100 K)^(±3/2), ranges 20–300 K | yes, upper ends tightened |
| B-07 rms | n = 0 fits best, 0.5% against 1–5% | true only up to 200 K; to 300 K n = −3/2 is 2.5% against 4.6% | same fits | no, corrected |
| B-07 Hall densities | ≈28 and ≈1 meV | 27.5 and 0.6 meV | ln(1.88/0.65) [− 1.5 ln 2] over (1/150 − 1/300) K⁻¹ | yes |
| B-05 outside window | 11.3 and 1.6 kΩ | 11.3 and 1.61 | Eq. (1), quoted values | yes |
| A-14 | In ≈18, Ag ≈47 at.% | 18, 47 | Fig. 3b axis reading | yes |
| B-14 | p = 1.04×10¹² cm⁻², μ = 400 | same | RH = 4.2 kΩ/7 T; μ = RH/15 kΩ | yes |
| C-02 | 84 meV | 84.1 | ħ·5×10⁵·√(2π·1.04×10¹⁶) | yes |
| A-02, A-05 | d = 3.704–3.708 Å; 3.713 Å | same | Cu Kα Bragg; c sin β/2 | yes |
| A-07 | ≈26 nm | 25.8 | 1.43λ/(Δ2θ cos θ) | yes |

## 3. Quotations

All 42 claim texts were matched against the paper text: 38 exact, 2 as words only (A-03, A-11), 2 not found (B-01, B-11). The four were checked by hand: they are verbatim, split by line breaks, hyphenation, a page number or an ellipsis. One synthesis phrase in quotation marks, "no doping needed" (D-03), is not the paper's wording; the marks were removed.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01, A-03 | FFT matches the [0-10] pattern, XRD is sharp, and InP(111)A was chosen on lattice symmetry (p. 4) | yes: one field and no azimuthal data | none | — |
| A-16 | The claim is a growth-section sentence, not in the abstract | yes: it is still a substantial conclusion with no in-plane test | none | — |
| B-01, B-02, B-15 | S1 and S2 hold the thickness series | yes: not available, so not judged | none | — |
| B-07 | The standard model fits, prefers a constant prefactor and agrees with [21] and 2Ea | partly: the fit preference holds only up to 200 K; an equal Ea would not fix EF | rms statement corrected; severity kept (the paper's only evidence that the film's electronic structure matches bulk) | — |
| C-05 | "Platform for investigating" is forward-looking and p. 9 says the origin is open | partly: the abstract carries no caveat and does not mention the interface channel, and a headline claim standing only in narrower form is Major | none | — |
| A-14 | Only the outermost nanometre, probably preparation; the film body is flat | partly: the paper does not mention the signal, so the verdict stands | severity lowered, Major to Minor | p. 6 and Fig. 3b: uniformity is claimed for "the main body of the film" and is shown there; no abstract or summary conclusion rests on the top surface, so the sentence needs correcting and nothing else changes |
| B-11 | The paper only says the holes are "consistent with" two-dimensional conduction | partly | severity lowered, Major to Minor | p. 7 ("is consistent with") and p. 8 (origin left open): the sentence stands with that caveat; the missing demonstration is carried by B-01 and B-15 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-14 rated Major | Minor; moved to section 4; issues renumbered | group_A, synthesis | A-14 | no (severity) |
| 2 | B-11 rated Major | Minor | group_B, synthesis | B-11 | no (severity) |
| 3 | "n = 0 fits best" stated without its fit window; prefactor ranges slightly wide | window stated; 5–14 and 46–51 meV | group_B, 05_methods, synthesis | B-07 | no |
| 4 | Bi2Se3 called a telluride-family insulator | chalcogenide | group_A | A-01 | no |
| 5 | Errors in citation records; [26] without an entry | patched; C-015 added | citations.json, synthesis | B-04, B-06, A-04 | no |
| 6 | Paraphrase in quotation marks | marks removed | synthesis | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 and C-014 (the 64–80 meV optical gap the paper quotes, B-08; [31]'s year rests on its record); C-015 (the venue correction for [26], record only). The full texts of [21], [22], [24], [30] and [16] were not read: B-06 is Cannot Evaluate for that reason, and no Critical severity or Contradicted verdict rests on any of them.
