# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Li et al., Nat. Commun. 15, 7779 | full_text | error | unsupported | E-01 block, G-02 block and Topic 2 narrowed to what the text says |
| C-003 | Gao et al., Science 381, 181 | full_text | error | misattributed | arXiv:2306.09285v2 is Wang et al.; read Gao et al. as arXiv:2306.09575v2; G-04, F-06 and ref_11.md redone |

Valid: C-001, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (11 sources). C-012, previously checked at record level only, was opened in full. The record lookup (`verify_citations.py`) matched all 13 entries; five titles with markup were compared by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-2: V3ω(2.5 µA)/V3ω(5 µA) | 0.22–0.24 | 0.18–0.26 | pixel colour digitizing of Fig. 2a, five traces | no; corrected |
| B-02, I-2: 3ω log–log slopes | 1.6–2.5 | mostly 1.9–2.6 | e.g. 330°: ln(17.7/2.11)/ln(4.95/2) = 2.35 | no; corrected |
| B-02, I-2: 5ω slopes | 2.9–3.3 | 2.7–3.5 | from Fig. 2b at 2.5 and 5 µA | no; corrected |
| I-1: fit of Fig. 2d | −3.3 + 22.7 cos 2(θ − 35°), residual 1.25 µV | −3.33, 22.69, 35.3°, 1.25 | least squares on the 12 values | yes |
| I-1: ρJρ = (det ρ)J, one sign | — | holds | transverse voltage ∝ −det ρ (ρn)ᵀQ(ρn) for symmetric ρ; one sign for Q ∝ identity | yes |
| I-3: ratio and ΔT̄ | 0.0093, 0.019, 0.9–1.6 K | 0.00925, 0.0185, 0.93–1.54 K | 18.5/2000; ×2; ÷0.02, ÷0.012 | yes |
| I-3: power, longitudinal 3ω | 62 nW, 120 µV | 62.5 nW, 116 µV | (5 µA)²×2.5 kΩ; 0.00925×12.5 mV | yes |
| I-4: Fig. 3b values | 28, 14, 3 µV at 1.8, 5, 10 K | 28.2, 13.8, 3.0 | pixel digitizing | yes |
| F-07: shift needed | δ ≳ 20 meV | 19 meV or more | δ/2 ≳ m = 10 meV less thermal width 0.43 meV | yes |
| D-05 | V1ω_xx 12.8–13.1 mV | 13.06, 12.78, 12.88 | (V/η)^(1/n) | yes |
| D-06 | ratios 6.0, 5.0, 4.6 | 6.0, 5.0, 4.62 | 18/3, 3/0.6, 0.6/0.13 | yes |
| D-06 block: Fig. 17d deviation | about 2× at two points | up to about 1.6× | 1.1/0.7, read from plot | no; corrected |

## 3. Quotations

`build_claims.py` matched 27 of 37 claim texts exactly. The other ten (B-01, B-02, B-04, B-05, B-06, C-02, C-03, D-03, D-04, D-05) contain mathematical symbols and were compared by hand with the page text. B-01 had dropped the two symbols, leaving empty brackets; restored. Quotations in the citations table were matched against the source texts.

## 4. Consistency

After the corrections, `claims.json` was built from the registry and blocks, and the synthesis table was updated to match (B-02, B-06, F-05). Before the corrections no difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | The claim says only "may"; a Berry quadrupole anisotropic under twofold symmetry could give the sign change | partly | answered: the paper computes only an isotropic model (p. 10, Fig. 4f); noted in the block | — |
| B-02 (Major) | Low-current fits in S3 follow the law; higher terms or saturation bend the curves at high current | no | answered with the S3 data and their limits; severity raised to Critical, because the rubric's headline rule applies to a Contradicted headline claim and superlinear growth is not a form of the stated power law | — |
| B-03 | Harmonics are instrument-independent and twofold | yes (I-3) | none | — |
| E-01 | Weak heating would give I³, which is not seen | no | answered in E-01 and I-3: saturating heating is not excluded | — |
| D-09 | 6SL shows comparable harmonics | yes | none | — |
| D-01 | The main device peaks clearly at neutrality, as do S2 and the maps of Supplementary Fig. 4 | yes | wording on S3 and the 6SL maps made exact | — |
| D-02 | No signal is seen above TN, and p. 8 gives the lower onsets | yes (I-4) | kept Major: p. 10 goes on to tie the disappearance to TN | — |
| F-04 | p. 10 itself says the signal should vanish in the gap | yes (I-6) | kept Major: the conclusion of agreement relies on the uncalculated shift | — |
| F-05 | The claim says only that model and data are consistent | no | severity lowered from Major to Minor | p. 10 claims consistency only, and p. 8 gives the onsets; no conclusion needs narrowing beyond what D-02 already covers |
| F-06 | Supplementary Note 1: uneven defects lower the symmetry | partly (C-04) | answered in F-06: that is not an average property of Sb doping | — |
| F-07 | Disorder broadening could fill the gap | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wrong arXiv copy read as Gao et al. | Correct copy read; statements redone | ref_11.md, group_F.md, group_G.md, 06 | F-06, G-04 | no |
| 2 | Two statements attributed to Li et al. went beyond the text | Narrowed | group_E.md, group_G.md, 05 | E-01, G-02 | no |
| 3 | Second harmonic called small without noting it exceeds 7ω and 9ω | Block rewritten | group_B.md, 06 | B-06 | Supported → Partially Supported (Minor) |
| 4 | Headline claim Contradicted but rated Major | Critical; issue I-2 moved to 3.1 | group_B.md, 06 | B-02 | severity Major → Critical |
| 5 | Severity of F-05 | Minor | group_F.md, 06 | F-05 | severity Major → Minor |
| 6 | Digitized ratios and slopes; S3 fits not mentioned | Recomputed; S3 added | group_B.md, 05, 06 | B-02 | no |
| 7 | 6SL fit description, Fig. 17d deviation, S3 gate sweep, 6SL gate maps | Wording made exact | group_B.md, group_D.md, 06 | B-02, D-01, D-06, D-08 | no |
| 8 | Heating discussion silent on the exponent; F-01 silent on anisotropic quadrupole and current geometry | Caveats added | group_E.md, group_F.md, 06 | E-01, F-01 | no |
| 9 | Claim text B-01 not verbatim | Symbols restored | 02, group_B.md | B-01 | no |
| 10 | Reference [46] of the paper bears on G-01 and was not opened | Stated | group_G.md | G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one remaining mention of arXiv:2306.09285v2 under Gao et al. is the correction note in ref_11.md.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv copies, not as published versions.
