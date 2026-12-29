# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources were checked against the arXiv copies downloaded in this run and read in Phase 7; all eight records match on lookup (`verify_citations.py`).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Delattre et al. 2025 [40] | full_text | error | other | patched: size of the pumped transmission rise is about 0.6 dB (Fig. 6), not "of order 1 dB"; C-02 stays Supported |

Valid: C-001 to C-007 (7 sources). Two uses of valid sources were also corrected (rows 1 and 2 of section 6); the sources say what is quoted, but the review's comparison or wording went further.

Unopened mentions of the paper's references [34], [35] and [42] in the scrutiny blocks were removed; the review does not rely on them.

## 2. Numbers

Curve values were recomputed from the vector paths with `an.py` (81 points).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-03 | G^B 23.0–30.5 dB, mean 27.5; 12 points ≥29.5 | 23.01–30.54, 27.54; 12 | path | yes |
| D-02, I-1 | 0.50, 0.56, 0.70 K for 0.5, 1, 2 dB loss | 0.497, 0.557, 0.702 | 0.443/10^(−L/10) | yes |
| D-03 | 0.25, 0.30, 0.41, 0.54 K | 0.248, 0.295, 0.405, 0.544 | (0.207+0.131)/η − 0.131 | yes |
| D-04, D-05 | added 0.31 K, 2.4× and 1.6× ½ħω/k_B | 0.312 K, 2.39, 1.58 | 0.443−0.131; 0.207/0.131 | yes |
| D-04 | 0.025 K below inputs (0.01–0.08) | 0.025 (0.013–0.076) | T^B − (T^L+T_Q)/ΔSNR^S | yes |
| C-06, I-2 | 0.415 and 0.330 K; product 29.8, 25.5, 21.2 K; about 0.34 K | 0.415, 0.330; 29.77, 25.52, 21.16; 0.337 | path | yes |
| C-06 | T_HEMT 4.2 to 10.3 K | 4.16 to 10.32 | (dashed − hf/k_B)·G | yes |
| C-01, I-6 | −107 to −108 dBm | −107.5 | −80−16−14+2.5 | yes |
| A-07, I-3 | idlers 5.35–5.75 GHz; products 3.65–4.05 | same | 11−f_s; 9.4−(11−f_s) | yes |
| E-06 | G^L mean 16.4, max 19.9 | 16.35, 19.91 | path | yes |
| A-03 | 0.63 µV, −111 dBm | 0.632 µV, −111 dBm | 10 pV·√(4·10⁹); V²/50 Ω | yes |
| B-04 | mean 0.17, max 0.41 dB | 0.171, 0.406 (median 0.16) | path | yes |
| D-06 | 117 mK | 117 mK | mean T^L/G^S | yes |
| B-08 | about −99 dBm | −99 | −117.4+15+3 | yes |
| B-06 | path of order 2 m | 1.8 m | 2·10⁸/(2·55 MHz) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 30 exactly, 1 as words only (D-05), 4 not found (B-06, C-04, D-01, D-03). Those five were checked by hand: the differences come from superscripts, symbols and a figure or page break splitting the sentence; wording and locations are correct.

## 4. Consistency

Verdicts, severities and confidences of the synthesis Appendix A were updated with the blocks; `claims.json` is built from the registry and blocks. The synthesis headline table listed B-03 as contradicted and E-04 as not established while their blocks left a narrower form standing; both are now "established in part".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | "idlers" means those below 5 GHz that the L-TWPA would see (Fig. 1 caption) | yes, A-07 Alternatives | none | — |
| B-02 | the pumps tune the band; Fig. 1b shows 5–6 GHz available | yes: passive transmission, no tuning shown | none | — |
| B-03 | Fig. 2a does exceed 30 dB | no | verdict lowered to Partially Supported; severity Major under the headline rule | Fig. 2a, p. 7: a crest reaches 30.5 dB; the statement holds only there |
| C-01 | p. 8 says the power is input-referred and Fig. 2c shows the point | yes: calibration not described; the 6 dB estimate is labelled as assumption-dependent | none (Major, Medium) | — |
| C-06 | Fig. 2d uses Eq. 2 with other inputs | yes: inputs not shown | none | — |
| D-02 | identical cable; "as closely as possible" | yes: the cable does not include the unpumped device loss | none | — |
| D-03 | Eq. 2 reproduces | yes: it does; the loss is the gap | none | — |
| D-04 | about 1.7 quanta of system noise is commonly called near the limit | partly | none: the loss is unmeasured, so the headline still lacks evidence | — |
| D-05 | "∼" is order of magnitude | yes: 1.6× to 2.4× on the paper's own data | none | — |
| E-01 | Fig. 3a against 3c: 1.5 K falls to 0.44 K with the first stage | no | answered with evidence; confidence lowered to Medium | — |
| E-02 | gain and cascade are shown | yes | none | — |
| E-03 | noise is not worse than [12] | partly | answered; the [8] ranking removed | — |
| E-04 | a low-noise first-stage operating point is measured | only in the block's text | verdict lowered to Partially Supported; severity Major under the headline rule | p. 9–10, Fig. 3c: first stage about 0.2 K at about 11 dB; no optimisation shown |
| E-05 | the headline results are measured directly and do not rest on the filtering statement | no | headline flag removed; Contradicted and Major kept | p. 6–10, Figs. 2a, 3c: gain and noise are measured with whatever idlers are present |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [8]'s 350 mK was ranked below the cascade's 443 mK. Its Eq. 11 subtracts the following chain's noise, at about 13 dB mean gain, so the two are not like for like | ranking removed everywhere | group_D, group_E, ref_8, 06 | D-04, E-01, E-03 | no (E-01 confidence High to Medium) |
| 2 | [32] described as showing that removing idler-port noise removes its contribution | reworded to the cold-idler condition | group_A | A-05 | no |
| 3 | [40] rise "of order 1 dB" | about 0.6 dB | group_C, ref_40, 06 | C-02 | no |
| 4 | B-03 judged Contradicted although a crest exceeds 30 dB | Partially Supported | group_B, 06 | B-03 | yes |
| 5 | E-04 judged Unsupported with a narrower form stated as standing | Partially Supported, Medium | group_E, 06 | E-04 | yes |
| 6 | E-06 judged Contradicted although the peak reaches 20 dB | Partially Supported | group_E, 06 | E-06 | yes |
| 7 | E-05 marked headline, Contradicted and Major, against the headline rule | not headline: a setup statement, not stated in the abstract, on which no headline result rests | registry, group_E, 00, 06 | E-05 | no |
| 8 | "Not compared with a single amplifier" omitted the long-TWPA-chain data of Fig. 3a | comparison stated with its limits | group_E, 06 | E-01 | no |
| 9 | Le Gal cited for measuring each stage's compression alone | citation limited to input-line calibration | 05 | methods | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. All were read as arXiv preprints, not the published versions.
