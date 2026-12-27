# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error. Sources read earlier in the run as preprint files were checked against the saved texts; records were looked up by DOI or arXiv id.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Koechlin and Bonin 1996 | metadata | could not open | — | stays unverified, marked in the synthesis; only supports a Minor remark |

Valid: C-001 to C-018 and C-020 to C-022 (21 sources). For most preprint entries whose year differs from the published one, the published DOI record was looked up and is now the identifier. Entries read as preprints keep the preprint URL. C-022 ([37], Kong et al.) was added: D-07 had described it without opening it; its abstract was read.

Supporting quotations changed: C-002 (the clean-limit T⁴ statement replaces a sentence about the fitted conductance exponent), C-014 (the Ce = AγT statement, which is what C-05 cites it for). The quotations of C-001 and C-003 are split by the two-column layout and were matched by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 18.14 meV at 2.66 µA, 17.38 at 2.67 | same | marker centres in the 350 dpi panel, 18.47 px/meV | yes |
| B-05, I-2 | simulation 33%, 31%, 20% above data | 33%, 31%, 23% | simulated line 35.5, 29.8, 21.3 meV vs 26.8, 22.8, 17.4 | no at 2.67 µA: corrected |
| B-05 | slope ratio 1.6 | 1.59 | (34.5−12.6)/(25.9−12.1), 2.56–2.74 µA | yes |
| D-02 | 17%, 22% | 16.9%, 21.8% | 21.2 vs 18.1 and 17.4 | yes |
| C-09 | power ratio 230, 110 | 234, 106 | 1.03(T³−T0³)/[0.021(T⁴−T0⁴)], T0 = 0.11 K | yes |
| C-09, C-10 | conductance ratio 330, 80 | 334, 80 | 36.8 K / T | yes |
| C-09 | T⁴ coefficient 0.016–0.053 | 0.016–0.053 | π²D²μkB⁴/(15ρħ⁵v³c³), n = 1.3×10¹⁶ m⁻², D = 10–18 eV | yes |
| C-02, I-4 | 5.6 times the base conductance, offered as the change in relaxation rate | relaxation rate 2.4 times (1.8 averaged) | Ce ∝ T had been left out: Gth/Ce ∝ Te | no: corrected |
| C-01, I-4 | true 19.5 ns fitted as about 14 ns | 12.8–13.6 ns | numerical solution of Eq. (1) from 260 mK, exponential fit of Te²−T0² over 12–99 ns (17–18 ns for Te−T0) | yes, now given as 13–14 ns |
| C-01 | shift about 2.5 times the point scatter | several times (0.025 vs about 0.003 µA) | Fig. 4(b) | no: corrected |
| C-05 | χ² ≈ 6 (line), 0.4 (power law) | 24 and 1.4; p = 1.55 ± 0.12 | the bars are 95% intervals and had been used as 1σ | no: corrected |
| C-06, I-5 | α point by point 9 to 18; A ≈ 2.1 µm²; n ≈ 1.3×10¹² cm⁻² | 8.8, 11.0, 15.8, 18.1, 17.7 | 12.4 × Ce/(1.44 kB/mK × Te) | yes |
| D-06 | Te ≈ 0.55 K | 0.55 K | Te² = 0.0121 + 2×18.1 meV / 1.99×10⁻²⁰ J K⁻² | yes |
| A-06 | slope 2.0 meV/ns (summary said 1.9) | 2.05 | (39−22.6)/8 | summary corrected |
| E-03 | 12% fractional bandwidth | 11.8% | 0.9/7.64 | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text: 26 exactly, 3 as words only (C-06, C-10, D-05) and 2 not found (A-04, E-01). The five were checked by hand against the layout text (pp. 1–2, 10, 13, 14) and are verbatim; the misses come from symbols and hyphenation.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdicts, severities and confidences in the synthesis table match it after the change to C-02. The build check flagged a trial lowering of B-01 (see below), which was undone.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | "Self-consistent" claims internal agreement, not absolute accuracy (p. 13) | partly | answered with evidence: internal agreement is itself partial (Fig. 2(d), α = 8.9 vs 12.4). Major kept | — |
| B-01 | Ethres is defined as a median absorbed energy (p. 7); a missing uncertainty is a caveat | partly | Minor was considered on the missing-uncertainty test; not applied, because a headline claim standing only in narrower form is Major by the rubric and the value also differs from Fig. 2(d) | — |
| B-05 | Agreement is good near the operating bias | yes: at 2.67 µA it is still 23% and the slope differs | none | — |
| C-01 | The bias is within the quoted ±30%, and measured τ varies weakly with temperature (Fig. 4(c)) | added | answered: the claim is an "intrinsic" value, which the window does not establish. Major kept | — |
| C-02 | The claim says only "approximately"; τ at 280 mK suggests mild nonlinearity (p. 12, Fig. 4(c)) | no | verdict lowered from Contradicted to Unsupported; severity kept Major (same effect on the headline τ) | p. 12 and Fig. 4(c): the conclusion of a decay time of tens of ns survives, but the estimate against linearisation depends on Eq. (1) and an assumed signal, so it does not contradict the claim outright |
| C-06 | p. 13 already calls the values upper bounds and names contact doping, and keeps an order-of-magnitude excess | yes: area, density, T dependence and fit window are not covered, and the abstract states 12.4 without caveat | none | — |
| C-09, C-10 | 0.021 could be a disorder-assisted T³ estimate, making the ratio sound | added | answered: the text attributes it to [20], a T⁴ source, and the abstract calls the estimate "ideal". Major kept | — |
| D-02 | 21.2 and 18.1 meV agree well enough to explain an order-of-magnitude gap (p. 13) | yes: the explanation is kept, "quantitatively" is not | none | — |
| D-03 | p. 13 hedges the origin with "may be" | yes: the abstract and conclusions do not hedge | none | — |
| E-01 | The paper describes the reset by lowering Ib (p. 5) and speaks of thermal relaxation time | yes: the forefront comparison is not like for like and dead time is not given | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Relaxation-rate change taken from Gth alone (5.6 times) | 2.4 times, using Ce ∝ T | group_C, synthesis | C-02, C-01 | C-02 Contradicted → Unsupported |
| 2 | 95% bars treated as 1σ: linear Ce called acceptable | proportional law fits poorly (χ² ≈ 24) | group_C, synthesis, methods (P-15) | C-05, C-06 | no |
| 3 | Scatter in Fig. 4(b) overstated ("2.5 times", "signal small against scatter") | several times the scatter | group_C, methods | C-01 | no |
| 4 | Fig. 2(d) simulated values at 2.66–2.67 µA slightly low | 22.5 and 21.3 meV; 23% | extraction, group_B, synthesis | B-05 | no |
| 5 | α used in Fig. 2(d) called an inference only | p. 7 points to the two-pulse α | group_B | B-05 | no |
| 6 | Alternative reading of 0.021 not considered; Fong and Schwab said to quote "the same coefficient" | caveat added; "same clean-limit law" | group_C, synthesis, ref_10, citations | C-09, C-10 | no |
| 7 | [37] described without being opened | abstract read, entry C-022 added | citations, group_D, synthesis | D-07 | no |
| 8 | A-01 did not mention the partial internal consistency; I-3 did not say the scale still stands as an estimate | added | group_A, synthesis | A-01, B-01 | no |
| 9 | C-10 summary's "80–330" not labelled | labelled as conductance ratio | group_C | C-10 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 ([28]), the remark under D-06 and section 4 that it is a niobium parametrisation, known from the title only.
