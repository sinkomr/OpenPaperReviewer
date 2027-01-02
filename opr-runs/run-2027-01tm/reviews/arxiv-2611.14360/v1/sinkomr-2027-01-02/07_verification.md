# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Wulferding et al., Nat. Commun. 16, 114 | full_text (preprint) | error | misattributed (DOI did not resolve; an arXiv copy had been missed) | DOI corrected, source read, D-11 redone |
| C-015 | Gao et al., PRB 113, 075115 | full_text (preprint) | error | misattributed (DOI did not resolve; an arXiv copy had been missed) | DOI corrected, source read, B-03, B-05, B-06, C-02, E-04 redone |
| C-016 | Mangeolle and Knolle, PRB 113, 245132 | full_text (preprint) | error | misattributed (DOI did not resolve; an arXiv copy had been missed) | DOI corrected, source read, E-01, E-02 redone |

Valid: C-001 to C-012, C-014 (13 sources). C-014 moved from metadata to abstract.

- C-001, C-002, C-003, C-006, C-007: opened again for the statements behind B-10, B-12, E-01, A-07 and D-10. C-007's Eq. 3, as printed on PubMed Central, has B0 in the crossed-channel numerator. The review had written B. The printed form is apparently a misprint (with B the intensity peaks near 6 T, as the source's text says), but the figures could not be retrieved (image host not allowed by the network), so the measured zero-field intensity is unseen.
- C-006: the [001] current-direction sentence and the 350 % (2 K) and 7 % (80 K) values at 8.8 T are verbatim in arXiv:2411.04871v1.
- All quotations in `citations.json` were matched against the copies read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10 fan refit | 0.47, slope 109 T | 0.47, 109.1 T | least squares on the 11 marker positions of Fig. 2f | yes |
| B-10 tensor condition | ρaa ≫ ρxy | ρaaρcc/ρxy² ≈ 7 (Fig. 1b); ≈ 1.2 (Fig. 1c) | 4.9 × 2.2 / 1.25²; 2.0 × 0.96 / 1.25² | condition restated |
| B-10 slope fixed at 101 T | new | 0.92 | mean n 6.5 − 101 × mean 1/B 0.0552 | added |
| B-12 shift | 1.6 T, 1.6 % | 1.6 T, 1.6 % | 102.6 − 101.0 | yes |
| C-02 area | 9.5e-3 Å⁻², kF 0.055 Å⁻¹ | same | 2πeF/ħ; √(A/π) | yes |
| A-07 MR from Fig. 1b | ≥1300 %, ≈210 % | 1340 %, 214 % | 6.5/0.45 − 1; 1.35/0.43 − 1 | yes |
| A-07 value implied by Fig. 1c | 2.0 µΩcm | 2.03 | 0.45 × 4.5 | yes |
| A-08 tilt | 0.31 T at 2° | 0.314 T | 9 × sin 2° | yes |
| B-05 ratios | 0.6, 0.8 | 0.57, 0.81 | peak heights in Fig. 2a | yes |
| A-04 | ≈2 | 2.2 | (11.5/7.8)² | yes |

## 3. Quotations

All 45 registry texts were matched against the paper. `build_claims.py` did not match 9 exactly; a second match ignoring symbols found all but A-01 and D-01, which are split by a page break and a figure and were checked by hand: verbatim.

## 4. Consistency

No differences found between blocks, synthesis appendix and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 | Hall resistivity dominates at high field, or anisotropy changes the rule, so integers at Δρaa minima are right | partly | answered: tensor condition stated, dependence on Fig. 1b against 1c and on the slope stated; severity kept, since the phase is not shown either way | — |
| B-12 | Fig. 3b shows a clear downward drift linear in T², and the paper says only "further supports" | partly | answered: drift acknowledged; compatibility is not identification (C-002), no mass is given and the other support fails; Critical kept. An expert could instead rate it Partially Supported, Major | — |
| C-02 | The Supplement may match orbits; bulk crystals have no 100 T orbit, so η is new | yes, after adding C-015 | none: a new orbit is not thereby a surface orbit | — |
| E-02 | Ref. [11] gives a fluctuating-boson mechanism with thermally activated new orbits | no | answered with evidence: needs a reconstructed orbit and an uncondensed boson, neither shown | — |
| E-01 | Refs. [9] and [11] do show non-LK from such coupling | no | verdict lowered, Contradicted to Partially Supported; severity Major kept | p. 3 says "can arise", which Ref. [11] establishes for reconstructed orbits |
| A-04 | The claim says only "suggestive", and the optics give independent support | yes | none | — |
| A-07 | Fig. 1b and 1c may be different devices or films | yes | none: the paper does not say so | — |
| A-08 | A slight misalignment does not remove the pattern | yes | none; mirror argument corrected | — |
| B-05 | The [001] peak near 105 T is background; bulk J∥c also lacks it | yes | none: the supported form already says so | — |
| C-03 | Anisotropic dispersion in Figs. 3e,f makes the weight anisotropic | yes | none | — |
| D-03, D-05 | Two independent probes agree, and the paper lists the order vector as open | yes | none: p. 4 still asserts broken translation | — |
| D-09, D-13 | Opposite signs among modes exclude a throughput drift | yes | none | — |
| E-03 | The two bars differ in several quantities with matching Hall data | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three constructed DOIs; three open preprints reported as unavailable | DOIs fixed, preprints read | citations, ref_11, ref_25, ref_33, 01, synthesis | B-03, B-05, B-06, C-02, D-11, E-01, E-02, E-04 | see 2 to 4 |
| 2 | "Cited theory does not cover" η-type anomalies | Ref. [11] covers reconstructed orbits; I-3 rewritten | group_E, ref_10, synthesis | E-01, E-02 | E-01 Contradicted → Partially Supported |
| 3 | B-03 and D-11 unjudged for lack of sources | judged | group_B, group_D, synthesis | B-03, D-11 | Cannot Evaluate → Partially Supported (B-03), Supported (D-11) |
| 4 | D-10 Contradicted rested on an inference from a formula the source prints differently; no common metric | restated | group_D, ref_32, synthesis | D-10 | Contradicted → Unsupported |
| 5 | Index rule stated as ρxx against ρxy for an anisotropic film; Fig. 1c values wrongly said to satisfy it | tensor condition; slope sensitivity added | group_B, synthesis | B-10 | no |
| 6 | Mirror argument used the wrong mirror to reach ρaa(θ) = ρaa(−θ) | mirror normal to a | group_A, synthesis wording | A-08 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong DOIs. No source marked as an error is in use in its uncorrected form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprint versions were read for most sources; C-009, C-011, C-012 and C-014 as abstract only.
