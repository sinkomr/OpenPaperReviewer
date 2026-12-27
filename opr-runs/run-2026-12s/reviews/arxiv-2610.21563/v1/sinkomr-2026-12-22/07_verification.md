# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Guo et al. 2013 | metadata | could not open | n/a | stays unverified; only its title is used (F-02) |
| C-012 | Liu et al. 2024 | metadata | could not open | n/a | stays unverified; F-01 does not rest on it |
| C-013 | Xiao et al. 2022 | metadata | could not open | n/a | stays unverified; no verdict rests on it |
| C-014 | Punia et al. 2024 | metadata | could not open | n/a | stays unverified; C-02 rests on Fig. 4 |
| C-015 | Zimmermann et al. 2014 | metadata | could not open | n/a | stays unverified; checklist items marked as unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-016, C-017 (12 sources). C-017 (ref [23]) was cited in the D-04 block without a table entry; it was opened (abstract) and added.

- Abstracts were re-opened through OpenAlex for C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010 and C-017. C-005 was checked in the downloaded full text, C-003's parallel resistance in its full text, and C-016 was used directly (pvlib 0.16.2).
- Record lookup: the first pass (16 entries) matched 13 on Crossref; C-011 and C-013 were rate-limited and matched by hand on OpenAlex; C-016 has no identifier. A second pass after adding C-017 matched 15, with one lookup failure. C-007's title was flagged only because the reference gives it shortened. OpenAlex returned no retraction flag for the records queried.
- Papers that blocks mention as "not opened" (the paper's own refs [4], [10], [11], [13]-[15], [37], [40]) support no statement of the review and have no entry.

## 2. Numbers

EQE and Fig. 2b,c were digitised again from the embedded images, with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-02, B-04: EQE-integrated Jsc, 400-1100 nm (mA/cm2) | 20.3 / 20.7 / 21.0 (Gr / PP / trilayer) | 20.2 / 20.6 / 21.2 | colour-mask medians per pixel column, q∫EQE·Φ, ASTM G173 global; a by-eye point list gives 20.2 / 20.7 / 21.1; ±2 EQE points shifts each by ±0.8 | yes |
| Trilayer/PP EQE current ratio | 1.01 ("about 1 %") | 1.03 (second reading) | 21.2/20.6 | within reading error; now stated as 1-3 % |
| 280-400 nm ceiling | 1.4 | 1.35 | EQE = 100 % | yes |
| J-V/EQE ratios | 1.39, 1.40, 1.57 | 1.39, 1.40, 1.57 | 28.2/20.3, 28.9/20.7, 33.0/21.0 | yes |
| FF x Voc | 0.258 V both | 0.2582, 0.2581 | 8.52/33.0, 7.46/28.9 | yes |
| Efficiencies at EQE current | 3.3, 5.3, 5.4 % | 3.3, 5.3, 5.4 (5.5 with 21.2) | PCE x J_EQE/J_JV | yes |
| B-09: trilayer guide line | slope 20.6, intercept -14.3, n 1.9, 0.79 V | 20.62, -14.28, 1.88, 0.786 V | fit of dash pixels; n = 1/(slope·kT), 300 K, A* 112 | yes |
| B-07, B-08: Gr and PP guide lines | 1.6, 0.86 V; 3.1, 0.68 V | 1.59, 0.862 V; 3.10, 0.683 V | same | yes |
| B-09: n over data windows | 1.6-3.8 | 1.7-4.0; best window 0.35-0.45 V gives 1.7, 0.82 V | marker centres of Fig. 2b | corrected |
| Fig. 2c slopes (ohm cm2) | 5.3, 1.02, 1.22 | 5.24, 1.01, 1.22 | marker centres, linear fit (Gr: 12 markers recovered) | yes |
| Fig. 2c intercepts (V) and n | 0.083, 0.045, 0.096; 3.2, 1.8, 3.7 | 0.081, 0.045, 0.095; 3.1, 1.7, 3.7 | intercept / 0.02585 V | yes (Gr now 3.1) |
| B-10: reverse-current ratio at -1 V | about 250 | about 270 | exp(-8.7 + 14.3) | yes |
| D-05: PP/trilayer reverse current | about 15 | 13.5 | exp(-6.1 + 8.7) | yes |
| E-01, E-02, E-05 retention | 29, 89.8, 93 % | 28.7, 89.8, 93.0 % | 2.14/7.46, 7.65/8.52, 4.24/4.56 | yes |
| E-02: Voc check | 7.86 / 7.70 % | 7.86 / 7.70 % | 31.5 x 0.52 x 0.48 / 0.47 | yes |
| D-01: RC scales | 0.1, 1 ms | same | R x 1 nF (assumed) | yes |
| D-06 ratio | about 20 | 22 | 100/4.6 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text by `build_claims.py`: 36 exact; A-05 and F-02 match apart from reference numbers and symbols; D-08 is not matched only because of a line-break hyphen ("high-quality"), and is verbatim by hand (Sec. 4, p.16). Several registry locations list "Abstract; Conclusions" where the quoted wording is in one (mostly the Abstract or Sec. 3) and the other restates it; the claims are not mislocated. The quoted "on the same sample" (p.8) is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; no verdict, severity or confidence differs among blocks, synthesis table and `claims.json`. Counts: 11 Supported, 13 Partially Supported, 11 Unsupported, 2 Contradicted, 2 Cannot Evaluate; 1 Critical, 13 Major, 14 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Critical) | J-V is the direct 1-sun measurement; EQE (p.13 uses it qualitatively) may read low without bias light; the trilayer current stays high at day 75 (Table S1) | partly | answered with evidence: the shortfall would have to differ between coated cells by about 11 %; day 75 is the same cell and area. Verdict and severity kept. The Gr/n-Si half of the sentence is judged separately in B-03, so no narrower form of this comparison remains | — |
| B-02 | Same; 8.52 % follows from the J-V curve | yes | none; synthesis wording aligned with Partially Supported | — |
| B-05 | FF gain alone explains much of the improvement | yes | none | — |
| B-09 | Dashed lines are guides to the eye; table may come from another window; Cheung plot is used only for Rs (p.10) | partly | answered with evidence: no window of the plotted points gives both 1.51 and 0.84 V | — |
| B-10 | Equal barriers, and Voc nearer Gr/n-Si than PP/n-Si | partly | answered with evidence | — |
| C-01 | Both spots are "on the same sample" (p.8); shift called "moderate" doping with [34,39] | partly | answered with evidence: Fig. 1f labels show bare-Si and oxide regions | — |
| C-05 | Worded "likely"; TPV is shortest for PP/n-Si (p.13) | yes | none | — |
| D-01 | Common practice with [4,11,13,14]; trend matches junction quality (p.12) | partly | answered with evidence: PP/n-Si has the shortest decay and highest Voc | — |
| D-05 | Lower dark current and higher RSH than PP/n-Si | yes | none | — |
| D-07 | Trend agrees with reverse current in J-V (p.11) | yes (both electrical) | none | — |
| D-08 | Gr/n-Si has the lowest dark current of the three | yes | none | — |
| E-03 | Rs rose alike in both coated cells but only PP/n-Si's ideality degraded (Tables 1, S1) | no | answered with evidence: supports junction protection, not water blocking; verdict and severity kept | — |
| F-03 | Stability contrast and FF gain are real | yes | none | — |
| F-04 | Three-way comparison adds and removes the layers (p.3) | yes | none | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 said ref [9]'s 5.53 % lay below the rescaled trilayer value (5.4 %) | Reworded: it is above the rescaled value | group_B | B-03 | no |
| 2 | EQE current difference given as "about 1 %" alone | "1-3 %" from two readings | group_B, synthesis, methods | B-04 | no |
| 3 | Ref [23] cited without a citations entry | Opened and added as C-017 | citations.json, synthesis, group_D | D-04 | no |
| 4 | Raman traces "may"/"appear to" differ in substrate | Stated from the figure labels; G peak noted as covered | group_C, synthesis | C-01 | no |
| 5 | Trilayer window range; guide-line ranking and nature of the lines not stated; Cheung n presented without saying the paper uses that plot only for Rs | Updated; Gr intercept n 3.2 to 3.1 | group_B, methods, synthesis | B-09, B-10 | no |
| 6 | Schriver's long-term result stated without "on copper" | Scoped to copper | group_D, methods, synthesis | D-07, E-03 | no |
| 7 | Wording referring to a cited group rather than the cited work | Now refers to the reference | group_B, group_E | B-10, E-05 | no |
| 8 | Authors' replies missing for B-04, B-10, D-01, E-03 | Added with answers | group_B, group_D, group_E, synthesis | B-04, B-10, D-01, E-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref [27] is, by title, a polymer-design review: F-02, Cannot Evaluate); C-012 (ref [32] may report a larger loss: F-01, which rests on C-001 and keeps Medium confidence); C-013 (ref [42] used graphene with PEDOT:PSS: F-03, C-02, context only); C-014 (ref [22] on film thickness: A-02, C-02, context only); C-015 (benchmark for the mask and J-V/EQE checklist items P-11 and P-12, which stay unverified judgement; the Critical finding rests on the paper's own figures and C-016).
