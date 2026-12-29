# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error. C-001, C-002, C-003, C-004: records match (verify_citations.py, 4 of 4) and each recorded quotation was found in the arXiv copy read in the review.

Valid: C-001, C-002, C-003, C-004 (4 sources). Published versions were not opened.

The paper's references [55] and [59] are named in the review as not opened. A further attempt at [55] (www.mdpi.com) failed: the host is outside the session's network settings. No verdict or statement rests on [55] or [59], so they have no entry in citations.json.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 05 Topic 1 table, A-03, E-02 | toy values | same | reran the embedded script (identical to an/window_bias.py); no-window control returns the inputs | yes |
| 05 Topic 1, conventions | 3.6 ps: Γ 0.064; split 13.3 at 1.2 T | same | independent rebuild with e^{-iωt} and explicit Fourier sums (0 and 0.45 THz CR) | yes |
| 05 Topic 1, variants | 1.2 T split 12.4–14.5×10^-3 | 12.4–14.5 | σ0 3 and 5.5, γ 0.345 and 0.445, probe 0.4 ps: 13.3, 12.9, 14.5, 12.4, 13.6 | yes; other choices go outside it (row below) |
| 05 Topic 1, further variants | not stated | lower fit bound 0.3 THz: 10.0; window shifted ±1 ps: Γ(0.1 T) 0.028–0.092 | rerun of the script | added |
| 05 Topic 1, "same size as measured 2–8×10^-3" | same size | 6–23×10^-3, larger | table | no, corrected |
| A-02 | n ≥ 5×10^17 cm^-3 | 5.1×10^17; 4.9×10^17 without the TO tail | n = 2m∫σ1 dω/(πe²), m = 0.039 me, ∫ = 0.93×10^3 Ω^-1cm^-1·THz over 0.6–2 THz | yes |
| A-02 | 1.7×10^18; 0.16 kS/cm | 1.74×10^18; 0.160 | σ0 = 2.11(1+(0.47/0.4)²) = 5.0 kS/cm; n = σ0 m/(e²τ); neµ | yes |
| B-02 | amplitude ratio 0.4–0.7 | 0.35–0.70; area 0.26–0.74 | reran an/an.py on sp.json, ±0.5 THz fits, 3–6 T; amplitude × width | no, corrected |
| E-02 | 60% | 60% | 2×0.0088×2.11/0.062 | yes |
| E-04 | 0.024 THz | 0.0239 | 2×0.0088×(2.84−1.48) | yes |
| D-01 | g* 0.244 | 0.244 | h×0.0082 THz/(2µB×1.2 T) | yes |
| D-02, D-03 | 0.050; 0.027 at 9 T; −0.004 at 25 T | 0.0502; 0.0268; −0.0044 | c0 + c1/B² | yes |
| C-02 | 4.7 and 3.3 standard errors | 4.7, 3.3 | (0.16−0.02)/0.03; (0.16+0.04)/0.06 | yes |

## 3. Quotations

build_claims.py against raw.txt: 14 claim texts exact, 6 as words only, 6 not found, of 26. Checked by hand against the page for the Major findings among them (B-02, E-06): verbatim. Not matched by the script and not all checked by hand: B-03, B-04, C-03, D-02, E-04 (not found); A-02, B-01, D-03, F-01 (words only).

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. No disagreement remains with the synthesis table. The synthesis and run.json said citation verification was partial while citations.json supports all; both now say all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The two extreme windows change σ1 little (Fig. S1b); the window removes the echo; C-001 supports 3.33 ps | partly | answered with evidence: the toy changes 8–15% between the same windows yet carries a common bias | — |
| E-02 | Λ comes from the channel difference, which a common window cannot produce; the toy does not match the data | partly | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | Table S3 and Sec. S4 D: Λ = 0.0088 from regime-I ∆Γ, against about 0.0015 in the uncoupled toy. A carrier-dependent part of the width survives, so a narrower form of the Abstract claim stands; the 59% does not |
| C-01 | σ− sees the same window and shows no anomaly; sharp features are not reproduced | yes | answered in the block; Major kept, mainly for the frequency change | — |
| D-01 | Line-maximum splitting is reported (p.4, Sec. S6) | yes | none: Abstract and Conclusions ignore it | — |
| E-01 | Regime-I ∆Γ is mostly not window bias | yes | wording narrowed | — |
| E-03 | The paper states the wrong sign and the need for other terms (p.5, Sec. S7 A, Conclusions) | partly | answered in the block; a lowering to Minor was considered and not made, because the headline rule requires Major for a headline claim judged Partially Supported | — |
| E-06 | Table S4 lists all routes | yes | none: main text and Conclusions compare only the damping value | — |
| B-02 | Sec. S3 states the σ− excess | partly | answered in the block: main text and Conclusions still assign it to ellipticity | — |
| C-02 | Sec. S7 B says the size is not determined precisely | yes | none | — |
| C-04 | The toy overstates the bias | partly | caveat added; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Unsupported, Critical, though a narrower form survives | Partially Supported, Major; block rewritten with a defence | group_E.md, 06, claims.json | E-02 | yes |
| 2 | Toy model's mismatches with the data not stated (splitting at 1.6 T, sign of q^-1, Γ+ rise, window sensitivity) | stated; "shows that the test is needed" kept | 05, group_E.md, group_A.md, group_C.md, group_D.md, 06 | A-03, C-01, C-04, D-01, E-01, E-02 | only as in 1 |
| 3 | Splitting bias described as the same size as, or no larger than, the measured splittings | described as as large or larger | 05, group_D.md, 06 | D-01 | no |
| 4 | Window placement in the script differs slightly from the paper's; sensitivity to it and to the fit range not stated | stated | 05 | E-02, A-03 | no |
| 5 | B-02 ratios 0.4–0.7 and "2.5–4 times" | 0.35–0.7 amplitude, 0.26–0.74 area, 1.6–4.5 times | group_B.md, 05, 06 | B-02, C-02 | no |
| 6 | A-02 bound included the TO tail; "observed" value was the Drude dc value | noted | group_A.md, 06 | A-02 | no |
| 7 | "Vary σ_t widely" ignored the echo near 10 ps | echo to be modelled or removed; C-001's support for 3.33 ps stated | 05, 06, ref_84.md, group_E.md | A-03, E-02 | no |
| 8 | Citation-verification line partial | all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. [55] and [59] were not opened; the review says so where it names them.

Not verified: the authors' raw traces and fit code (so the size of any window bias in the data is unknown); the published versions of the four sources; the digitisation script's page calibration beyond the 3% and 6% agreement with the two quoted 0.1 T conductivities.
