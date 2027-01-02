# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Serin et al. 2009 [50] | abstract | could not open (full text) | none | kept as unverified; the abstract does not mention dislocations; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). The record lookup matched all 10 records. Its first pass flagged the year of C-004, because the arXiv identifier (2025) stood beside the journal year (2026); the identifier is now the journal DOI. Phase 4 files for [4], [42], [43] and [47] described the sources only generically ("see title"); they were rewritten from the downloaded arXiv texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | larger maxima mean 9.3 ± 0.8; smaller 4.6 | 9.2 ± 0.7; 4.6 | (11.35+8.4+8.55+8.45)/4; (6.65+4.0+4.5+3.45)/4, read from Fig. 2(c) | yes |
| I-1 | lobe ratio 1.7–2.4 | 1.7–2.5 | 11.35/6.65 … 8.45/3.45 | yes |
| D-01 | variance explained 15, 50, 79 % | 16, 50, 79 % | least-squares refit of the 0.5 T points (16 angles) | yes |
| B-02 | harmonics 3.5 and 3.9 % | 3.4 and 3.9 % | Fourier sum of the same points | yes |
| C-04 | at d/ξ = 1: 3.4, 6.9, 14, 31 % | 3.4, 6.7–6.9, 14, 31 % | pixel reading of Fig. S5(a) | yes |
| C-04 | Fig. 3(e): 4.8, 9.7, 20, 44 % | 4.8, 9.7, 20, 45 % | re-rendered Fig. 3(e) | yes |
| C-05 | 6.6 % needed on the S5(a) curves | 6.7 % | 5 + 5 × (9.3 − 6.9)/(14.1 − 6.9) | yes |
| C-05 | smaller lobe 2.4 %, two-lobe mean 3.6 % | 2.4 %, 3.6 % | linear between Fig. 3(e) points 2.5→4.8 and 5→9.7 | yes |
| C-07 | d = ξ at k_F d ≈ 1500, ≈ 190 nm; device ≈ 320 | 1500; 188 nm; 320 | Fig. 3(g) top axis; k_F = 8 × 10⁹ m⁻¹; 40 nm × k_F | yes |
| C-07 | ħv_F/(πΔ) ≈ 195 nm | 194 nm | free-electron v_F = 9.3 × 10⁵ m/s, Δ = 1 meV | yes |
| C-07 | at d/ξ = 0.22: 0.8, 1.3, 2.6, 5 % | 0.7, 1.4, 2.7, 5 % | pixel reading of Fig. S5(a) | yes |
| A-03 | 2.4–6 % of G(0) per degree at 0.5 T | 2.4–5.8 % | 8.7 mT × 0.029 or 0.071 µS/mT, over 10.7 µS | yes |
| A-03 | δ ≈ 1.5–4° | 1.6–4.6° | 9/5.8 to 11/2.4 | no; changed to 1.5–4.5° |
| C-03 | Z = 1, 1.5, 1.69, 3: 5, 10.6, 9.5, 3 % | 5.3, 10.8, 9.6, 2.8 % | pixel reading of Fig. S5(b) | close; values updated |
| I-2 | "up to a factor of three between Z = 1 and 3" | endpoints differ 1.9×; maximum over minimum 3.9× | 5.3/2.8; 10.8/2.8 | no; replaced by the three values |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 24 exact, 3 as words only (B-01, B-03, C-06) and 3 not found (A-05, C-03, D-07). The six were checked by hand in the text and are verbatim apart from symbols, ellipses, column breaks and hyphenation. Source quotations were matched against the downloaded texts; those split by a column break or special characters (C-003, C-004, C-006) were confirmed by search.

## 4. Consistency

No differences between the scrutiny blocks, the synthesis table and `claims.json` were found before the change below. C-03 confidence was then changed in the block and the table together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | superconducting state only; flat Cr control; sharp calibration minima in 1° steps; no growth in proportion to H; p. 4 states the model's C2v limitation | partly | answered in block and I-1; kept, confidence Medium; a referee could weigh the Cr control more and rate it Major | — |
| A-03 (Major) | minima are sharp, so the residual is about 1° or less | partly | answered; kept (no residual stated, and 1° still matters) | — |
| C-01 (Major) | the claim compares only with Fig. 2(a); the model's limits are stated on p. 4 | no | answered: model 0° and 90° differ 9.7 %, data about 1 %; kept, since β/α rests on this model | — |
| C-02 (Major) | spin-flip AR is what the model and established theory give | yes | none | — |
| C-03 (Major) | "realistic range" means Z moderately near 1.69, where the change is moderate | partly | kept; confidence High to Medium, as the range is a judgement; added that Z is a chosen value in [46] | — |
| C-04 (Major, Contradicted) | Figs. S5(b,c) agree with Fig. 3(e), so only an axis is mis-scaled | yes (block names this) | none: which set is right decides 5 % or about 6.7 % | — |
| C-05 (Critical) | called an estimate and a quantitative guide | yes | none | — |
| C-07 (Major) | d/ξ with the measured ξ is the controlling ratio; the top axis may be wrong | partly | answered with the clean-length estimate | — |
| D-04 (Critical) | the wording is "points to"; disorder is also seen along ⟨110⟩ | yes | none: the abstract and introduction say "identifies" and "origin", and no [100]/[010] comparison is shown | — |
| D-05 (Major) | strain is visible | yes | none | — |
| E-01 (Critical) | pp. 5–6 state that the method needs modelling and has limits | yes | none: none of those limits supplies a validation | — |
| E-03 (Major) | earlier work supports triplet pairing here | yes | none | — |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | tilt range 1.5–4° | 1.5–4.5°, with the 1° calibration step stated | group_A, 06 | A-03, D-01 | no |
| 2 | Z sensitivity wording and values | values from Fig. S5(b) | group_C, 06 | C-03 | no (confidence High to Medium) |
| 3 | authors' replies missing | added, with answers | group_A, group_C, group_D, 06 | A-03, C-01, C-07, D-01 | no |
| 4 | D-07 block omitted that the End Matter gives the Rashba constants and an argument | added | group_D | D-07 | no |
| 5 | generic text in four deep-dives; [47] support overstated as "asymmetric spectra" | rewritten from sources; [47] limited to one asymmetric spectrum | ref_4, 42, 43, 47, 06 | none | no |
| 6 | [46]'s barrier height not noted as chosen | noted | ref_46, group_C, 06 | C-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([50], abstract only): only the remark in D-03 and the references section that the earlier report could not be checked. The sources read as arXiv versions were not compared with the published ones; the supplement of [53] was not opened.
