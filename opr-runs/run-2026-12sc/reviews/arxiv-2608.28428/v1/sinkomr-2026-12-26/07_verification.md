# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Record lookup (`verify_citations.py`): 10 matched; C-010 was flagged only because the reference text had no year, which was added.

Quotations were matched against the copies read in Phase 4. Two were not verbatim (C-004, C-006) and were replaced with verbatim sentences. C-011's quotation was replaced by one that bears on the Z0/ZR factor. C-010 v2 post-dates the reviewed paper and cites it (noted in the citations table); it is used only for its own four-wave-mixing result.

## 2. Numbers

Plot values were re-read from the vector marker positions of the PDF, with phases referred to the axis ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | factor 5.8 (7.6 dB) | 5.8 (7.6 dB) | 290/50; 10·log10 5.8 | yes |
| F-01 | λ fitted freely, so the model cannot decide | K is predicted from the linear fit; model at π: +11, +30, −15 kHz | Eq. 3 with −U_ABS and Table S1 one-channel values | no |
| B-04 | sign differs only between I and II near π-window | at 0.75π: I +0.5, III +2.4, II −1 to −2 kHz | zoom row of Fig. 2d | no |
| B-04 | K(π) for III about −30 kHz | about −20 kHz | Fig. 2d markers | no |
| B-05, G-01 | \|g3\| at K zeros about 20 (I), 55 kHz (II) | about 13–26 (I), 75 kHz (II); II zeros at 0.80π and 1.19π | Fig. 2d, 2e; the II phase axis had been offset by about 0.05π | no |
| D-02 | d⁴U/dφ⁴ = +0.08 Δ at τ = 0.8 | 0.080 | 24·(τ/96 − τ²/128) | yes |
| E-06 | 3 dB width 0.35 ± 0.1 MHz | 0.33 MHz | Fig. S5c markers; peak 24.4 dB | yes |
| E-06 | B ≈ 0.19 MHz; 32 MHz for 2 MHz | 0.19; 31.7 MHz | 3.03 MHz/15.8; 2·15.8 | yes |
| F-02 | 4.8 and 19.8 MHz vs 2.1 and 5.8 MHz | same | 2·230n + 2n²; 230n − 2n² (kHz), n = 10, 37 | yes |
| F-03 | g3 ratios 1.03, 1.10, 1.78 | same | exact one-port inversion against Eq. S5 at 10 dB | yes |
| C-02 | 24.5 dB on-off, about 17 dB over incident | about 25 and 17 dB | Fig. 1f | yes |

## 3. Quotations

`build_claims.py --paper` matched 30 of 39 claim texts exactly. The other nine (A-07, B-01, E-01, E-04, E-07, E-08, F-04, G-02, G-04) were compared by hand with the layout text and are verbatim; the misses come from line breaks, symbols and an ellipsis. Page numbers for B-02, B-04, B-05, B-06, C-03 and C-04 were given as p.4; the sentences are on p.5.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | At a fixed phase near 0.75π, away from the resonance, K is positive at V1 = 0.35 and 1.25 V and negative at 2.2 V, so a zero lies between if K is continuous in V1 | no; the block read the difference as unresolved between I and II only and missed III | verdict raised to Supported, severity removed, confidence Medium | Fig. 2d, zoom row, p.4. The sentence claims a sign change and infers a zero; both follow. No gate sweep is a caveat, kept in the block |
| F-01 (Major) | The model curves take τ, λ, Δ from the linear shift only, so the K magnitude is predicted; it agrees with the data and would not after a 5.8-fold rescaling. The abstract and conclusion quote no K value | no; the block said λ was fitted freely to K | severity lowered to Minor; verdict unchanged | p.5 "By using the parameters extracted from δωr ...", Fig. 2 caption, Table S1. No conclusion depends on the unexplained factor; signs and zeros do not depend on it at all |

Contradicted verdicts, re-derived:

- A-08: holds. Table S1 lists 9 and 13 GHz for Dataset III against a two-tone value of 13 GHz said to be kept fixed. The reading in which Δ is fixed at another value per fit was added to the block.
- D-02: holds. Derivation repeated; the plotted curves are reproduced only with −U_ABS.
- E-06: holds. Width re-measured.
- F-02: holds. The plotted fit follows Kn̄ − |K′|n̄², not Eq. S3 with the caption values. A possible change of convention was noted in the block.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Gate sign change at fixed phase missed | B-04 rewritten; Supported | 03 group_B, 06, claims.json, 05 | B-04 | yes (Partially Supported, Major → Supported) |
| 2 | Model wrongly said to be unable to test the K scale | F-01 rewritten; Minor | 03 group_F, 06, claims.json, 05 | F-01 | severity Major → Minor |
| 3 | Dataset II phase axis offset; \|g3\| at zeros wrong | B-05 and G-01 rewritten; B-03 zero phase 0.78π → 0.80π | 03 groups B, G; 06; 00 | B-03, B-05, G-01 | no (B-05 confidence Medium → High) |
| 4 | K(π) for III read as −30 kHz | −20 kHz | 03 group_B, 00 | B-04 | no |
| 5 | Cools et al. said not to derive the formula at all | Its appendix derives the input–output form, then adds Z0/ZR without derivation | 03 group_F, 04 ref_38, 06 | F-01 | no |
| 6 | Sivak Δ described as signal detuning | resonator detuning from half the pump frequency | 03 group_F | F-03 | no |
| 7 | Fig. S5c peak 24.1 dB | 24.4 dB | 03 group_E, 06 | E-04 | no |
| 8 | Non-verbatim source quotations; missing year | replaced or added | citations.json, 04 ref_21, ref_33 | A-04, G-03 | no |
| 9 | Wrong page numbers | p.4 → p.5 | 02, 03 groups B, C | listed in section 3 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The Frattini thesis cited by the paper for Eq. S3 was not opened; no statement of the review rests on it. Most sources were read as arXiv preprints.

Counts after verification: 24 Supported, 11 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate; 0 Critical, 0 Major, 15 Minor.
