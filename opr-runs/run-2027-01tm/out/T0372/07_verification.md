# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts read from the copies saved in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Golub, weak antilocalisation | full_text | error | misattributed (year 2005 given; record read is the 2004 arXiv one) | patched; statement unchanged |
| C-015 | Plewa et al. | abstract | could not open | — | stays unverified; C-02 does not rest on the assignment being right |
| C-016 to C-019 | spin-orbit benchmarks [28]-[31] | abstract | could not open | — | stay unverified; I-5 says values were not checked |
| C-020 | Javaid and Akhtar | abstract | could not open | — | stays unverified; A-05 (Minor) |
| C-021 | Hikami et al. | abstract | could not open | — | stays unverified; formula not checked against it |
| C-022 | JCGM guide | none | error | other (named but never opened, no table entry) | removed from D-13 |

Valid: C-002 to C-014 (13 sources). Records: Crossref/arXiv lookup matched all DOI and arXiv entries except the C-001 year. The recorded quotation of each confirmed source was found mechanically in the saved copy. C-004 Table II, C-003 Table II (selection rules) and C-005 (no mention of Bi2Se3) were read again.

Reference deep-dives for [44] and [46] said "Contradicts"; the sources put Eg in RL, as the paper's mode symbols do. Changed to "Supports in part"; F-08 now also rests on the paper's own naming of Eg as in-plane (Sec. V).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-2 | B_so 0.162, 0.150, 0.173 T | 0.162, 0.151, 0.173 | ħ/(4e D τ_so), Table 1 | yes |
| D-07, I-2 | D ratio 1.74-1.91; 1/τ_so ratio 1.6-2.0 | 1.74, 1.91; 1.62, 2.04 | 102.2/58.8, 112.2/58.8; 0.173/0.107, 0.173/0.085 | yes |
| D-07, I-2 | Ω ratio 1 (n-p), 1.25 (p-n) | 0.95, 1.25 | sqrt of 1/(τ_so τ_0): 131, 120, 206 ps^-2 | yes |
| D-03, I-3 | B_tr 0.31, 0.10, 0.12 T | 0.307, 0.099, 0.118 | ħ/(2e l^2) | yes |
| D-10, I-4 | B_0 0.64, 0.21, 0.26 T | 0.636, 0.206, 0.257 | ħ/(4e D τ_0) | yes |
| D-10 | 2.3, 2.9, 2.5 e^2/(2π^2 ħ) | 2.31, 2.92, 2.51 | MR at 1 T (1.05, 0.92, 0.55 %, read again from Fig. 3c) / (ρ/14 nm) | yes |
| D-10, I-4 | MR ratio 0.52, ρ ratio 0.48 | 0.52, 0.48 | 0.55/1.05; 249/517 | yes |
| D-12, I-2 | 2.35 and 3.94 meV | 2.35, 3.93 | ħ/τ_so: 3.80, 6.15, 7.74 meV | yes |
| D-02, I-3 | λ 0.74, 0.74, 0.79 | 0.74, 0.74, 0.80 | 1+λ+0.625λ^2 = D_std/D, D_std = l^2/2τ_0 = 122, 212, 246 | yes |
| B-06 | 76 %, 61 % | 75.6, 61.5 | mfp ratios | yes |
| B-01, B-07 | -20.5 %, +59 % | -20.5, +58.7 | n ratios | yes |
| D-09 | p-n τ_i 36 % lower | 35.8 | 21.5/33.5 | yes |
| D-13 | 0.12 %, 0.34 %, 14 % | 0.12, 0.34, 13.6 | Table 1 errors / values | yes |
| F-09 | p-n amplitude differs by 1.3 s.e. | 1.26 | 0.04/sqrt(0.01^2+0.03^2) | yes |

Figure readings checked again: Fig. 2e (charge at the Bi2Se3 surface nearly bias-independent; the curves differ on the C60 side), Fig. 3e-f, Fig. 4e insets.

## 3. Quotations

All 56 claim texts were compared with the paper's text mechanically. With page numbers removed all match as words; B-04 spans a page break and F-08 contains symbols, and both were checked by hand. Quotations inside the block reasoning were not all matched separately.

## 4. Consistency

No disagreement found between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the blocks. The validator found E-04 (Major) in no issue heading; settled by the re-rating below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | Worded as "indicating ... and/or"; Fig. 3e shows doubled branches and flat bands | in part (said no splitting computed) | text corrected; verdict and severity kept; confidence High to Medium. The branches are undiscussed and unquantified | — |
| E-04 | Stated only as a possibility ("can result in") | no | severity lowered Major to Minor | Fig. 3 caption "can result in"; Sec. IV "may be partly localised". No reported result rests on it; the headline inference is rated under E-05 |
| A-01 | EFTEM shows layers for both stacks; Sec. II says phthalocyanine imaging is limited by beam damage | yes, in part | none: the abstract does not carry the caveat; headline, narrower form stands | — |
| B-03 | Opposite signs cannot come from air protection alone; vacuum growth | yes (contact doping remains) | none | — |
| B-04 | Sec. III quotes a C60-only value; Sec. IV cites a Supplementary table comparing C60 with C60/MnPc | no | block states the table was not supplied; confidence High to Medium; verdict kept (no MnPc-only control anywhere) | — |
| B-11 | Fig. 2e shows interface transfer for every model | yes | summary wording made precise | — |
| D-02 | Ratios barely depend on the D formula | yes | none: absolute lifetimes still rest on it | — |
| D-03 | Fits follow the data over ±1 T | yes | none: a good fit does not validate the parameters outside the model's range | — |
| D-05 | Table 1 and Sec. IV give 0.173 ps, so the abstract is a slip | yes | none: headline value wrong as written, order of magnitude stands | — |
| D-06 | Table 1 values also drop | yes | none | — |
| D-07 | A shorter τ_so is the usual measure of stronger SOI in such fits | yes | none | — |
| D-08 | Text compares with named alloys | yes | none | — |
| D-10 | τ_0 is fixed and τ_i nearly equal, so the remaining parameter is τ_so | yes (B_0, τ_i, resistivity differ) | none | — |
| D-12 | Presented as an estimate via ħ/τ_so | yes | none | — |
| F-04 | Two of three modes match the calculated sign; Debye link also offered | no | verdict Unsupported to Partially Supported; severity kept | Sec. V "consistent with ... may also be linked" |
| F-06 | "may be controlled"; shifts depend on wavelength | yes | none | — |
| F-09 | Fig. 4e offsets rise under both stacks, so the ratio is enhanced | no (amplitudes only) | verdict Unsupported to Partially Supported; severity kept: the spin-orbit attribution is untested | Fig. 4e inset |
| G-05 | Conclusion follows from the shorter τ_so | yes (no fields given or compared) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 block and I-1 said no splitting was computed | doubled branches in Fig. 3e described and answered; p-n caveat added | group_E, 05, synthesis | E-05 | no (confidence) |
| 2 | E-04 over-rated | Major to Minor | group_E, synthesis | E-04 | severity |
| 3 | F-04 ignored the two-mode agreement | narrower form stated | group_F, synthesis | F-04 | yes |
| 4 | F-09 ignored the offset rise | rewritten | group_F, synthesis | F-09 | yes |
| 5 | B-04, B-07 did not mention the unsupplied table | added | group_B, 05, synthesis | B-04, B-07 | no |
| 6 | [44], [46] described as contradicting | "Supports in part" | ref_44, ref_46, group_F, synthesis | F-08 | no |
| 7 | C-001 year | corrected | citations, synthesis | — | no |
| 8 | JCGM named without an entry | removed (C-022) | group_D, citations | D-13 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the removed source C-022.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (pre-edge assignment, C-02), C-016 to C-019 (benchmark lifetimes, D-08), C-020 (orientation-dependent transfer, A-05), C-021 (HLN formula, D-03). No Critical severity or Contradicted verdict rests on them.
