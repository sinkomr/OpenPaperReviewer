# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on `citations.json`: 17 of 17 records match. One record ([33], C-011) lists a correction whose content was not read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Shen et al., Ref. [32] | full_text (preprint) | error in the review's description | other | The review said its γ-band gap was measured on (La,Pr,Sm) films. The γ-band data (Fig. 2) are from a 2 UC La2.85Pr0.15Ni2O7 film. Patched; E-06 re-judged and E-07 re-judged |

Valid: C-001 to C-008, C-010 to C-017 (16 sources); C-009 is valid after the patch. Full-text quotations were matched mechanically against the downloaded text; C-014 does not match mechanically because of the math-font encoding and was compared by hand. Abstract quotations (C-004 to C-008, C-017) were compared with the OpenAlex abstracts. C-017 (Ref. [49]) had been recorded as metadata only and unverified; its abstract was opened, supports the thin-film angular form only, and the two statements that used it for more were reworded as the review's own textbook reasoning.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, D-02 | 38 T at 10 K; no arrow | yes | Fig. 3(b) crop and Fig. 4 rendered: seven traces, six arrows, none at 10 K; 10 K trace below the others to the right edge; maximum field 34 T (p. 2) | yes |
| C-03 | 9.6 kHz below at 34.2 T | visual only | About 9 kHz by eye on the rendered panel; vector paths not re-extracted | consistent |
| D-02 | 35.0 and 34.2 T | 34.98, 34.20 T | 1.33 × 26.3; 1.52 × 22.5 (sample-2 points checked on Fig. 3(c) inset, TM ≈ 20 K) | yes |
| D-02 | 31.5 T at about 5.6 K | 31.5 T | 1.97 × 16.0 | yes |
| D-02 | Hab(0) = 48.2 T, n = 0.61, rms 0.3 T | 48.19, 0.608, 0.29 | least squares, six points 15–28 K, TM = 29.5 K | yes |
| D-02 | 42.8 / 53.0 T (n = 0.5 / 0.7), rms about 1 T | 42.8 / 53.0; 1.15 / 0.92 | as above, n fixed | yes |
| D-02 | 33.7 T, rms 1.3 T, γ(0) ≈ 0.84 | 33.6, 1.32, 0.84 | H0[1 − (T/TM)^p] | yes |
| D-02 | γ(0) about 0.8–1.3 | 0.84–1.33 | divided by Hc(0) = 39.98 T; a further form H0(1 − t²)^n gives 0.95 | yes |
| C-04 | n = 1.70, H0 = 40.0 T | 1.697, 39.98 | fit of the H∥c points | yes |
| B-03 | 2.55; 1.91; 1.43 nm | 2.553; 1.912; 1.434 | (Φ0/2πH)^1/2; Φ0/(2πξab H) | yes |
| B-04 | 4.96 nm, 73 % | 4.962, 0.730 | (6Φ0 × 50.5/(π × 90²))^1/2 | yes |
| E-01 (old text) | sqrt(12) ξab/d = 1.8, unity at 8.8 nm | 1.78 | arithmetic right, but d was derived from 90 and 50.5 T, so the ratio returns 90/50.5 by construction; removed | circular |
| C-05 | s/√2 ≈ 0.73 nm, ratio about 2 | 0.725, 1.97 | 1.025/√2; 1.43/0.725 | yes |
| D-01 | 24.1/6.2 = 3.9 | 3.89 | | yes |

## 3. Quotations

All 26 claim texts were matched against the flat text: 20 exact. A-01, A-03, B-03, C-01, C-02 and C-07 were not matched (two-column line breaks and symbols) and were compared by hand with the layout text; all are verbatim. Other paper quotations used in Major and Critical findings were checked by hand.

## 4. Consistency

`claims.json` was built from the registry and blocks; the synthesis table was brought to the same values. The synthesis citation line said partial; it is now all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The value is stated as extrapolated; without the 38 T point the fit still gives about 1.2, and all forms give order unity | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major), confidence Medium | p. 2 and p. 4 ("extrapolated"), Fig. 4 and inset: six in-range points carry the extrapolation; a narrower form of the headline claim stands |
| E-01 | At low T the film is much thicker than ξ, so bulk scaling applies | no | reason (a) rewritten; verdict kept, because Pauli limiting (p. 3) and the lack of a λ measurement remain | — |
| E-02 | Follows from E-01 and an order-unity extrapolation | yes | kept; confidence High to Medium, now blocked by E-01 only | — |
| E-03 | Conditional: if isotropic, 2D bands cannot supply it | yes | none | — |
| E-04 | Ref. [35] finds kz dispersion of the γ band | yes | none | — |
| E-05 | High-field diamagnetic data are presented | yes | none | — |
| E-07 | ARPES on films of this composition shows a γ-band gap | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major), confidence Medium | p. 5, citing Ref. [32]: participation has support independent of the melting data |
| E-06 | Ref. [32] measured the γ gap on (La,Pr)3Ni2O7 | no | severity lowered (Major to Minor), confidence Medium | p. 5 with Ref. [32], Fig. 2: same composition; only the thickness and specimens differ, a clarification |
| C-02 | Onset of screening is a usual proxy; H∥c onsets match a resistance criterion (Fig. S6) | yes | none | — |
| C-03 | Both orientations are mapped from 15 K | yes | none | — |
| C-04, C-05 | Exponent lies in ranges reported for cuprates | yes | none | — |
| D-03 | A second film behaves alike | yes | kept; dependence on D-02 no longer listed as blocking | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [32] γ-band gap described as (La,Pr,Sm) only | Stated as 2 UC La2.85Pr0.15Ni2O7 | group_E, ref_32, ref_35, synthesis | E-06, E-07 | E-06 severity; E-07 verdict and severity |
| 2 | D-02 rated Unsupported, Critical although the review's own refits give order unity | Partially Supported, Major | group_D, 05, synthesis | D-02, D-03, E-02 | yes |
| 3 | Circular thickness estimate in E-01 | Replaced; low-temperature caveat added | group_E, synthesis | E-01 | no |
| 4 | Ref. [49] cited for more than its abstract states | Reworded | group_B, group_C | B-01, C-06 | no |
| 5 | Ref. [58] described as about "bulk" materials | "anisotropic superconductors" | group_E | E-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining statement that the Ref. [32] γ-band data are from (La,Pr,Sm) films only.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. [46], [49], [54], [55], [56] and [58] were read as abstracts only; Ref. [32] and the other preprint versions were not compared with the published articles.
