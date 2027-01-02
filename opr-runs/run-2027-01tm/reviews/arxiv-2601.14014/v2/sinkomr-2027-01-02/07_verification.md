# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookups (`verify_citations.py`): 12 of 12 match. Recorded quotations for C-001 to C-009 were matched against the downloaded arXiv texts: eight match mechanically; C-001 differs only by an "=" lost in text extraction and was read by hand. No source that a finding rests on has result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Su et al., Nature (2025), ref. 16 | metadata | could not open (not attempted beyond the record) | — | added as unverified; no verdict rests on it |
| C-011 | Shi et al., Nature (2020), ref. 26 | metadata | could not open (not attempted beyond the record) | — | added as unverified; no verdict rests on it |
| C-012 | Polshyn et al., Nature Physics (2022), ref. 47 | metadata | could not open (not attempted beyond the record) | — | added as unverified; no verdict rests on it |

Valid: C-001 to C-009 (9 sources). One detail attributed to C-003 in the review (a device count) could not be confirmed and was removed; the source itself stands.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, D6 ν=3 ρxx | ≈ 4.6 kΩ; ρxy/ρxx below 2 | 4.6 kΩ; 1.85 | 0.18 × 25.81 kΩ; 0.333/0.18 | yes |
| F-01, D7 ν=2.88 ρxx | 3 kΩ | 3.1 kΩ | 0.12 × 25.81 kΩ | yes |
| F-01, D5 C=3 at B=0 | ρxy ≈ 0.19 h/e², not h/3e² | 57% of h/3e² | 0.19/0.333 | yes |
| F-01, D6 ν=1 ρxx (added) | 1.7 kΩ | 1.68 kΩ | 0.065 × 25.81 kΩ | yes |
| C-02, D2 in ED Fig. 10b | edge of C = 4 region | θ = 1.15°: C = 4 at Δ = 12 meV, C = 1 at Δ ≥ 13 meV | panel re-read at 2× | yes |
| C-04 slopes | Δν = 0.150, 0.252 in 2 T | 0.150, 0.252 | 4CeΔB/(h n_s), λ = 10.92, 12.26 nm (θ = 1.15°) | yes |
| C-09 slope | Δν = 0.20 in 4 T | 0.200 | same formula, C = 2, λ = 10.92 nm | yes |
| E-04 Δ/2k_B | 12 K, 6 K | 12.2 K, 5.8 K | 2.1 and 1.0 meV / (2 × 0.08617 meV/K) | yes |
| E-01 fan slopes | 0.17, 0.23 | 0.171, 0.227 | λ = 11.64 nm | yes |
| C-03, D3 | 2.5% high; 390 Ω | 2.5%; 387 Ω | 0.205/0.200; 0.015 × 25.81 kΩ | yes |

Figure readings behind the two Major findings were re-checked on the extracted images (ED Figs. 7c, 8b, 8c, 9b, 9c, 10) and agree.

## 3. Quotations

All 32 claim texts were compared with `paper.txt`: 18 exact, 7 match as words only, 7 not found mechanically (B-01, C-03, C-08, D-02, E-02, E-03, E-04; math symbols). The 14 were read by hand against the text and are verbatim apart from symbol rendering. Two non-verbatim quotations elsewhere in the review were found and fixed (section 6, rows 3 and 4).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The change to F-01's confidence was applied to the block, the synthesis table and `claims.json`; no mismatch remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The sentence is scoped to the stacks studied at ν = 1; Fig. 1b states θ and Δ; ED Fig. 10 and its caption show the θ–Δ dependence openly, as a "prediction". | partly | answered with evidence; severity stays Major | none sufficient. ED Fig. 10 discloses the dependence, but the Abstract and p. 6 state the layer rule without it, so the stated-limitation rule does not reduce it to Minor. The headline survives narrowed to the measured window. |
| F-01 (Major) | "The QAH states reported here" means the properly quantized states; Fig. S5 may show them; imperfect states are attributed to disorder or contacts; "suppressed" is relative. | partly | answered with evidence; verdict Contradicted and severity Major stay; confidence High → Medium | none. The p. 6 disorder-or-contact explanation concerns the ν = 3/2 and 7/3 states. ED Fig. 7 presents D5's C = 3 state among the seven devices and it is unquantized at B = 0. Fig. S5 was not read and an expert could read the sentence's scope differently. |

On the rubric's tests alone: C-02 is a headline claim that stands only in narrower form (Major). F-01 is not a headline claim; it is the paper's concluding reproducibility statement across devices, which must be narrowed (Major, not Critical).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 omitted that D6 at ν = 1 also has non-negligible ρxx; list of good devices left out D7 | added ρxx ≈ 0.065 h/e²; D7 listed | group_F, synthesis 3.2 | F-01 | no |
| 2 | F-01 confidence High with the cited Fig. S5 unread and scope open to argument | Medium | group_F, synthesis table, claims.json | F-01 | no |
| 3 | Synthesis put paraphrased words in quotation marks for F-06 and for the layer rule | F-06 quotation made verbatim; paraphrase unquoted | synthesis 1, 3.2, 4 | F-06, C-02 | no |
| 4 | F-06 block quoted "suggests a more versatile platform" | "suggest" | group_F | F-06 | no |
| 5 | "five devices" attributed to C-003 for the ν = 1 transition, not confirmed in the text | count removed | group_E, ref_54 | E-01 | no |
| 6 | C-02 did not note that D2 sits at the edge of its calculated window, or answer the authors' likely reply | added | group_C, synthesis 3.2 | C-02 | no |
| 7 | Refs. 16, 26, 47 mentioned without citation entries | added C-010 to C-012 as unverified | citations.json, synthesis 6 and Appendix B | C-07, C-10 | no |
| 8 | Broken table rows in ref_39 | line breaks restored | ref_39 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, C-011, C-012 (paper refs. 16, 26, 47), mentioned in the C-07 and C-10 blocks and in synthesis section 6; no verdict or finding rests on them. Other background references of the paper were not opened and the review relies on none of them.
