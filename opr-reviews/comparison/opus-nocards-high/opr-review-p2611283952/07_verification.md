# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run, so the whole method, this phase included, was done by one agent that also wrote phases 0 to 6; the checks below were made by re-opening the sources, the paper and the saved files rather than from memory)
Web access: yes

**Interruption.** The run stopped once on a usage limit during Phase 4 (reference deep-dives). On resumption the coordinating agent asked that the review continue from where it stopped, after re-reading the brief and the saved files, under the same isolation rules. The brief and every saved output file were re-read and found intact; Phase 4 was completed (ref_48, ref_50, ref_59) and phases 5 to 7 followed. Nothing was redone or lost. The run's context was also compacted once; work continued from the saved files.

## 1. Sources

All 15 sources in `citations.json` were reopened (full text or abstract) in this phase and the record of each was re-checked with `scripts/verify_citations.py`: 15 matches (for C-011 to C-014 the script could not match the title text, which was compared by hand: titles agree apart from markup). No source cited by the review is an error, and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | |

Valid: C-001 to C-015 (15 sources). For C-011, C-012 and C-015 the review states only what their abstracts show (for C-012 and C-015, that the abstract does not address the point the paper cites them for); whether those sources support the paper's own uses remains open and is stated as such in 04_references/ref_38.md, ref_39.md, group_C (C-02) and group_E (E-02).

Paper's references (not the review's sources): [62] and [63] were not found as cited and are reported as minor points; they are not used as evidence anywhere in this review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Topic 3, synthesis 3.2.1 | rotation 10.57° at 200 K from SM Table I | 10.57° | arctan(4 × (0.296639 − 0.25)) = arctan(0.18656) | yes |
| C-03, Topic 3 | d(Ir–O1) 1.974 Å at 200 K | 1.9742 Å | a / (2√2 cos θ) = 5.48907 / (2.8284 × 0.98303) | yes |
| D-07, synthesis 3.2.5 | decaying fraction 9 %, 14 %, 41 %, 72 % at 200, 210, 215, 220 K | 9.5 %, 13.9 %, 40.5 %, 71.6 % | (g2(1) − g2(∞)) / (g2(1) − 1) with the values printed in SM Fig. 9(d–g), e.g. 0.008862 / 0.093574; SM page re-rendered and re-read | yes |
| D-09, synthesis 3.1.2 | contrast falls about tenfold between 210 and 215 K | 13× | (g2(1) − 1): 0.0846 → 0.0065 | yes (stated conservatively) |
| Topic 5 | wavelength 1.1055 Å at 11.215 keV | 1.1055 Å | 12.398 / 11.215 | yes |
| Topic 5, synthesis 3.2.5 | speckle ≈ 3.3 µm, about 23 × smaller than a 75 µm pixel | 3.32 µm; 22.6× | λL/D = 1.1055 Å × 1.5 m / 50 µm | yes |
| Topic 5 | 2.84 × 10⁻⁴ Å⁻¹ per pixel; 0.004 Å⁻¹ ≈ 14 pixels | 2.842 × 10⁻⁴; 14.1 | (2π/λ) × 75 µm / 1.5 m | yes |
| Topic 5 (benchmark) | Shpyrko speckle ≈ 25 µm | 25.3 µm | 1.686 Å × 1.5 m / 10 µm | yes |
| B-05 | (3 2 4̄) β 0.334 ± 0.007: 2.1σ from XY, 1.1σ Ising, 5.0σ Heisenberg | 2.1, 1.1, 5.0 | |0.334 − 0.3485| / 0.007, etc. | yes |
| B-07, synthesis 3.2.2 | β1 0.25 ± 0.06: 0.3σ from 2D XY 0.23, 1.6σ from 3D XY | 0.3, 1.6 | |0.25 − 0.2313| / 0.06; |0.25 − 0.3485| / 0.06 | yes |
| B-06 | β2 0.36 ± 0.08: 1.6σ from 2D XY | 1.6 | |0.36 − 0.2313| / 0.08 | yes |
| C-07, synthesis 3.2.2 | rotation β vs β1 1.0σ, vs (3 2 4̄) 6.4σ | 1.0, 6.4 (vs β2 2.1) | differences over √(σ1² + σ2²) | yes |
| C-08 | c-strain β vs rotation β 0.64σ | 0.64 | 0.072 / √(0.11² + 0.022²) | yes |
| B-07, C-003 | 2D XY effective β = 3π²/128 ≈ 0.23 | 0.2313 | | yes |
| B-03, Topic 2 | fits reach reduced temperature about 0.56 (0.59 against TN = 244 K); rotation fit about 0.38 | 0.56, 0.59, 0.38 | (227 − 100)/227; (244 − 100)/244; (243.3 − 150)/243.3 | yes |
| D-02 | 1800 s window | 1800 | 30 min × 60 s at 1 Hz | yes |
| D-11 | mean γ 1.81 | 1.813 | mean of ten values read from Fig. 4(j) | yes |
| E-07, synthesis 6 | RIXS regime about 13 orders of magnitude faster | 12.5 to 15 | few ps against 10 to 3000 s | yes (order of magnitude) |

## 3. Quotations

All 54 claim texts were compared with the paper's text by `render.py` (normalized for ligatures, superscripts, line-break hyphenation and spacing; ellipses split): all found verbatim, all within 60 words; all summaries within 40 words. Quotations from the paper used in phases 5 and 6 ("highly suggestive rather than definitive", "structurally tilted domains", "local strain, local structural distortions, or interstitial defects", "for simplicity", "taken to be unity", "dynamically imprinting critical magnetic fluctuations onto the lattice", "complete decorrelation", "Signatures of critical slowing down near the magnetic transition", "as the possible mechanism", "SM Fig. S6", "Supplementary Fig. 6", "See Sec.II in Supplementary Materials") were found in paper.txt. The Fig. 3(c) axis label "Δ dc/dT (Å/K)" and legend "dc(T)/dT − High-T slope" and the SM Fig. 9 parameter values are read from figure images, not text; SM Fig. 9 was re-rendered and re-read in this phase. Source quotations in `citations.json` were taken from the saved full texts or abstracts and are within 40 words.

## 4. Consistency

A script compared verdict, severity and confidence for all 54 claims across the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences (after correction 1 below was rendered into all three).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-08 (Critical) | Vale et al. and Fujiyama et al. both report 2D correlations persisting above the 3D transition, so a 2D component above T3D is expected. | yes, B-08 Literature: in those sources the 2D correlations are diffuse, streaked along l and collapse into the Bragg peak at a single TN, unlike the sharp, persisting, angularly offset component here | none |
| D-09 (Critical) | τ rises by about 3× on approaching T3D from below, which is the signature claimed, not a full scaling analysis. | yes, D-09: the decaying fraction and contrast change over the same range, τ is non-monotonic between 190 and 220 K, and no point lies within 5 K of T3D | none |
| E-10, F-01, F-02 (Critical) | The abstract and p. 8 hedge ("suggest", "possible mechanism", "highly suggestive"); the claim is a hypothesis. | yes, F-01 cites the hedges; but the title ("Driving") and the conclusion ("We demonstrate") are unhedged, and E-10's verdict assesses the stated mechanism, which no measurement tests | none |
| C-03, C-06 | The figures may come from a later, constrained refinement; SM Table I may be an earlier model. | yes, C-03: no such second model is described, and neither set matches the accepted 11.8° | none |
| C-07 | Landau theory requires ε ∝ M² at lowest order, so assuming it is standard. | yes, C-07: the assumption is granted; the finding is that the fitted exponent then matches only the minority component and a different specimen | none |
| C-08, B-07 | 2D XY and XYh4 are the same family (XY with fourfold anisotropy), so 0.19 and 0.25 are consistent. | partly; B-07 and C-08 note both lie in the 0.1–0.25 window [C-003] but that the uncertainties do not exclude 3D classes; the verdict (Partially Supported) already allows the narrow reading | none |
| C-09 (Contradicted) | The panel shows the derivative for clarity; the fit was to Δc_mag. | yes, C-09: the inset itself shows c below the baseline well above TN, which contradicts "develops near TN" whichever quantity was fitted | none |
| D-07 (Contradicted) | "Complete decorrelation" refers to the normalized ISF, which does reach zero. | yes, D-07: the normalization divides out the static part; SM Fig. 9 shows 91 % of the correlation remaining at 200 K | none |
| D-02 | Two timescales are clearly present; extrapolated τ_slow is a model estimate. | yes, D-02 is Partially Supported: two timescales accepted, the slow values treated as lower-bound-like | none |
| D-04 | The authors call the assignment suggestive. | yes, D-04 quotes it | none |
| A-04, B-04 | (1 2 0) is forbidden for certain stacking patterns and so is sensitive to in-plane order. | yes, A-04: no structure-factor argument or L-scan is given; a sharp peak at fixed L is 3D | none |
| B-03 | ±0.03 K may be the fit's formal error. | yes, B-03: a formal error that small from data spaced 2–10 K, with TN uncertain by 0.8 K in the same fit, is not credible as a measurement uncertainty | none |
| E-09 | Domain-wall motion necessarily involves the lattice through magnetoelastic coupling. | yes, E-09: plausible, but untested in the paper; the verdict is Partially Supported | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In Phase 3, five headline claims judged Unsupported were given severity Major. The rubric defines Critical as "a headline claim of the paper does not stand if this claim fails" and states that "a headline claim that does not stand is itself Critical". For B-08, D-09, E-10, F-01 and F-02 no narrower form of the headline stands (their strongest readings are different, weaker claims), so the rubric's own definition makes them Critical. This was found when re-reading the rubric for Phase 6; the validator encodes the same rule, but the change was made because the definition applies on the merits. | Severity Major → Critical for B-08, D-09, E-10, F-01, F-02; verdicts and confidences unchanged; each has a paper-location basis | 03_scrutiny/group_B.md, group_D.md, group_E.md, group_F.md, claims.json, 06_synthesis.md (rendered from the same data) | B-08, D-09, E-10, F-01, F-02 | no (severity only) |
| 2 | run.json recorded citation verification as "partial" provisionally, before the source statuses were set. After every source was reopened in this phase, all 15 are confirmed for what the review says about them. | review.citation_verification "partial" → "all"; synthesis header set to all | run.json, 06_synthesis.md | none | no |
| 3 | Reference strings in citations.json differed from the source titles in small ways (Fujiyama, Vale, Zafar). | Titles and first-author initials corrected | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked), and no remaining statement that the review has no Critical findings.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Nine sources were verified from abstracts only (C-006 to C-012, C-014, C-015); statements resting on them are limited to what those abstracts say.
