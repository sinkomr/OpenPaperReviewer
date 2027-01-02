# Verification log

Done in a fresh context: yes
Web access: yes (record lookups and abstract re-reads; full texts were checked against the copies downloaded earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Zhao et al., arXiv:1605.08469 | full_text | error | other | patched: context of the contact-resistance figure stated; two requirements no longer attributed to it; year added |
| C-013 | Debye 1914, the paper's [21] | none | could not open | — | added to the table as unverified; nothing is attributed to it |

Valid: C-001, C-002, C-004 to C-012 (11 sources). Records: 12 match on lookup (C-003 after the year was added), C-013 has no identifier. Quotations of the full-text sources were matched mechanically against their PDFs; those of the abstract-only sources (C-004, C-005, C-007, C-008, C-012) against the OpenAlex abstracts re-fetched in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | offset 18, 26, 17 mK; factor 1.56 | 18.0, 26.1, 16.7 mK; 1.57 | MoSi minus interpolated reference, Fig. 2b points | yes |
| C-04, I-1 | local slopes differ up to ×2 | 1.5 below 500 rad/s, 2.0 above 3000 rad/s | 0.0130/0.0086; 0.0126/0.0063 | yes |
| C-04 (new) | ×1.36 after best rescaling | 1.36 at factor 0.954 | least-squares MoSi = s·ref + c, then spread of MoSi − s·ref | — |
| C-04 | penetration depth 630 µm | 630 µm | √(10⁻⁴/(2·126)), D assumed | yes |
| C-02, I-1 | df/κ 2.2e-8 and 5.7e-9 m²K/W | 2.20e-8, 5.68e-9 | 91 nm / 4.13 and / 16.03 | yes |
| D-02 | film about 2 % of reference | 1.9 % | 5.7e-9 / 3e-7 (SiO2 conductivity assumed) | yes |
| D-03, I-3 | T^−1.47 (−1.46, −1.35) | −1.47, −1.46, −1.35 | log–log fit, Fig. 3 points above 130 K, without 219 K, above 220 K | yes |
| D-04 | exponents 2.8, 2.3, 2.9; residuals +14/−11 % | 2.77, 2.35, 2.90; +13.9/−11.0 % | log–log fits below 76, 70, 80 K | yes |
| B-05, I-2 | κe(295 K) 0.9, 1.8, 3.6 W/mK | 0.90, 1.80, 3.60 | 2.44e-8·295/ρ | yes |
| D-08 | 22 % and 3 % | 21.7 %, 3.2 % | 0.895/4.13; 0.166/5.15 | yes |
| E-01 | 4.6 at 293.5 K; 30–60 below 135 K | 4.6; 30–61 | κ/(LT/ρ10K) | yes |
| E-01 | excess about 8e-8 m²K/W | 7.9e-8 | 91 nm/0.90 − 91 nm/4.13 | yes |
| E-02, I-2 | crossover 10 K; 0.010 and 0.022 W/mK at 7.2 K | 10.4 K; 0.0105, 0.022 | (L/(ρ·2.8e-5))^½; extrapolation of the paper's fit | yes, now labelled as extrapolation |
| E-02 | mean free path 6 nm | 6 nm | 3·16/(2e6·4e3), C and v assumed | yes |

Figures 1, 2b and 3 were viewed on the page images; axis units and the digitized values agree with them.

## 3. Quotations

All 35 registry claim texts were matched against the paper's text: 30 exact, 1 as words only (E-06), 4 not found by the match (C-04, C-05, D-05, D-07). The four and E-06 were checked by eye against the page images or the two-column text: they are verbatim apart from symbol and line-break extraction.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis table was updated for C-04, D-05, D-07, E-05 and E-07. Group summaries of D and E were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | NIST van der Pauw procedure on a same-thickness, same-cap sample | partly | answered with evidence; "geometry factor" wording corrected (no lateral geometry is needed) | — |
| C-02 | cap is in the reference stack on the same chip | yes | reply written into block | — |
| C-04 | fit uses Z, which corrects wire differences; ΔT plot is only illustrative | partly | answered with a rescaling test; confidence High → Medium | — |
| D-01 | a direct, differential measurement | yes (C-02, C-04) | none | — |
| D-02 | rise and fall are seen over many points | yes | none | — |
| D-03 | caption states the −3 W/mK offset and the fit is good | partly | answered: pure A/T misses by up to 20 % | — |
| D-04 | points follow the green line | yes (range and free exponent) | none | — |
| D-05 | paper says it is not clear the theory applies; Sec. V does not rest on it | no | severity Major → Minor | Sec. IV p. 4 ("It is not clear if this theory can be applied to amorphous materials"); Sec. V argues from the gap to LT/ρ, so the conclusion stands without the kinetic explanation |
| D-07 | paper admits the lattice theory may not apply; continuum models give the same laws | no | verdict Contradicted → Unsupported (benchmarks are insulators and a-Si); severity stays Major | — |
| D-09 | temperature dependence clearly differs from LT/ρ | yes | none | — |
| E-01 | models set total κ to LT/ρ, and the total is ≥4.6 times that | partly | reply written into block; stays Major (ρ and interfaces) | — |
| E-02 | non-electronic part is large over the whole measured range | yes (ρ, interfaces) | T³ extrapolation labelled | — |
| E-03 | any phonon channel makes WF-only models incomplete | yes (not shown at device temperature or thickness) | none | — |
| E-04 | the claim is hedged with "might" | yes | none: a headline claim judged Partially Supported is Major by the rubric's rule | — |
| E-07 | "additional" means beyond the disorder already present | no | verdict Contradicted → Unsupported; severity stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 and E-07 Contradicted on benchmarks for other materials | Unsupported | group_D, group_E, synthesis, claims | D-07, E-07 | yes |
| 2 | D-05 rated Major | Minor, moved to the minor list | group_D, synthesis | D-05 | severity only |
| 3 | [12]'s remark on the electron–electron interaction correction was not reported | added; confidence High → Medium | group_E, synthesis | E-05 | no |
| 4 | Contact-resistance figure given without its context; requirements attributed to C-003 that it does not state | reworded | group_C, 05_methods, synthesis, citations | C-02, D-01 | no |
| 5 | Van der Pauw "geometry-factor" alternative imprecise | reworded | group_B | B-05 | no |
| 6 | C-04 did not test the paper's Z correction | rescaling test added; confidence Medium | group_C, synthesis | C-04 | no |
| 7 | T³ crossover presented without saying it is an extrapolation | labelled | group_E, synthesis | E-02, E-03 | no |
| 8 | [21] missing from the citations table | added as unverified | citations, ref_21, synthesis | D-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the corrected source for a statement it does not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [21] (Debye 1914, C-013). Only D-06, which is Cannot Evaluate, depends on it. Several other sources were read as abstracts only (C-004, C-005, C-007, C-008, C-012); C-008 supports part of D-05, D-07, E-02, E-04 and E-07, none of them Contradicted or Critical.
