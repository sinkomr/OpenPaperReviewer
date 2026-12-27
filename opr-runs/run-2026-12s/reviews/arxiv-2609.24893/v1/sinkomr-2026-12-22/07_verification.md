# Verification log

Done in a fresh context: yes
Web access: yes

Checked 2026-12-22. Model: Claude Sonnet 5.6 (claude-sonnet-5-6).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Roberts et al., arXiv:2208.11769 (2022) | full_text | error | unsupported | The statement that Ar annealing changes d(111) compared two different films. Status corrected; G-02, synthesis I-2 and methods Topic 3 rewritten; G-01 wording on x fixed |

Valid: C-001, C-002, C-003, C-005, C-006, C-008 (6 sources). C-007 (abstract only) is not an error but stays unverified: the abstract does not settle what the paper cites it for.

How checked: `verify_citations.py` on `citations.json` gave 7 matches and 1 year mismatch (C-004, the reference text had no year; added). C-001 abstract re-read at OSTI (conductive, lattice matched, strain-free, Al0.70Ga0.30N). C-002 full text checked for the equilibrium, basin-size and stability statements. C-004 Table 1 read from the rendered PDF page. C-005 checked for the 4.33-4.42 Å range. C-003, C-006, C-008: the recorded quotations were compared with the statements attached to them; not re-fetched. The record claim for the paper's other references was repeated: 20 of the DOIs matched and ref. 23's lookup failed in that batch (it matched as C-008); refs. 15 and 17 have no DOI.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | anion/Ta 0.49-0.82 as grown | 0.49, 0.82, 0.67 | y/(1-y) for 0.33, 0.45, 0.40 | yes |
| C-01 | 0.67-0.82 at 1525-1550 °C | 0.67, 0.82, 0.79 | y/(1-y) for 0.40, 0.45, 0.44 | yes |
| C-02 | N/(C+N) 0.44, 0.14, 0.15, 0.74 | same | 1 - 0.56, 0.86, 0.85, 0.26 | yes |
| G-07 | x = 1 needs d = 2.541 Å | 2.541 | 3.112 / 1.2247 | yes |
| G-07, F-06 | d = 2.5546 Å gives x ≈ 0.78 | 0.78 | (3.189 - 2.5546 x 1.2247)/0.077 | yes |
| G-07, I-1 | x ≈ 0.44-0.56 at 1525-1550 °C | 0.44, 0.56 | same formula for 2.5759, 2.5688 Å | yes |
| B-04 | 34.75° is d = 2.5795 Å | 2.5795 | 1.5406 / (2 sin 17.375°) | yes |
| F-04 | C/Ta 0.46 to 0.37; 0.79 to 0.70 | 0.458, 0.373; 0.785, 0.704 | anion/Ta x C fraction | yes |
| Methods Topic 1 | TaN a = 4.42, 4.38, 4.33 Å | 4.42, 4.38, 4.33 | from 35.12°, 3.097 Å x √2, 2.500 Å x √3 | yes |
| E-04 | area fraction of one lamella about 1e-11 (also written 1e-9) | 1e-8 | 1e-3 cm x 1e-5 cm / 1 cm2 | no, corrected |

Values re-read from figures: Fig. 3A and 3B points, Fig. 4A and B widths, Fig. S1A and B ordering, Fig. 2 secondary peaks. All agree with the review.

## 3. Quotations

All 50 claim texts were matched by `build_claims.py`: 48 exact, C-01 as words only, D-02 not found. Both were checked by hand against the paper's text and are verbatim apart from line breaks. Quotations in the scrutiny blocks, synthesis and methods were matched against the paper and source texts. Two were not verbatim and concerned paper wording: G-04 (words dropped, fixed) and the old synthesis I-4 ("near stoichiometric", replaced by the paper's "approach stoichiometric"). The other unmatched strings were fragments of the review's own prose.

## 4. Consistency

`claims.json` was rebuilt from the registry and the edited blocks; appendix A, section 9 and the issue headings were updated to match. A dangling reference to a "C-07" in the A-03 block was removed. Group summaries for D and G were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-07 (Critical) | Conclusions say "possibility"; p. 9 says less strain would move the range | yes: abstract and last conclusion say "demonstrates"; no in-plane data, so no lattice matching is shown for any x | none | — |
| F-03 | A prior annealed TaC template matched x = 0.70 | yes, in F-03 | none | — |
| C-01 | Stoichiometry carries no conclusion; vacancies are assumed and left to be quantified | no | severity lowered Major to Minor | p. 10 ("More analysis is needed to quantify the vacancy concentrations") and Conclusions p. 12, which state no near-stoichiometry; vacancy filling presumes vacancies |
| C-02 | Only two temperature regimes are meant | yes: Results p. 6 and the Fig. 3 caption state a trend with temperature | none | — |
| C-04 | WD-XRF is only qualitative and shows the high/low split | yes: Fig. S1B reverses 1525 and 1550 °C | none | — |
| C-03 | The 1600 and 1650 °C XRF spectra coincide, so the sample label matters little; inhomogeneity is stated | partly | severity lowered Major to Minor | Fig. S1A, B and p. 10; the conclusion about films at or above 1600 °C is unchanged, and the phase average is carried by G-05 |
| E-04 | A hedged attribution that the conclusions do not repeat | no | severity lowered Major to Minor | Conclusions p. 12 say higher temperatures increase secondary phases, without radial origin; "avoiding" is judged under G-10 |
| F-05 | The paper also says phase separation is likely; rock salt is seen directly | partly | severity lowered Major to Minor | Fig. 2 and Conclusions p. 12, which do not rest on thermodynamic stability and call hexagonal TaN the ground state |
| F-07 | "Practically accessible temperatures" is a practical, not thermodynamic, limit | yes: EPMA at one temperature, multiphase films | none | — |
| G-02 | Ar annealing of TaC leaves d(111) unchanged at 1600 °C in the earlier preprint | no, the review said the opposite | source corrected; verdict and severity kept, since no matched control exists and composition is not monotonic | — |
| G-03 | N is incorporated and d shifts | yes, as the narrower form | none | — |
| G-05 | p. 10 states the films are not homogeneous | yes: the abstract's wording does not carry that caveat | none | — |
| G-06 | The abstract sentence is conditioned on ≥ 1600 °C; relative to 1550 °C phases, (113) width, roughness and terraces all worsen | no | verdict raised to Supported (was Partially Supported, Major) | Abstract; Fig. 2, Fig. 4B, Fig. 5E-F, p. 8; the flat (111) width and trace hexagonal TaN at 1525 °C do not contradict a worsening at ≥ 1600 °C |
| G-08 | TaC is a known conductor | yes: annealed multiphase films were not measured | none | — |
| G-10 | "1550 °C or less" minimises secondary phases | yes: the claim says "avoiding" | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 misread: Ar anneal said to change d(111) | Table 1 values for the 150 nm film given | group_G, 05_methods, 01, 06, citations | G-02 | no |
| 2 | x = 0.45 called the value for bulk-like TaC | Ideal TaC 0.55; preprint's film 0.45 | group_G | G-01 | no |
| 3 | G-06 judged without its temperature condition | Supported, Medium confidence | group_G, 06 | G-06 | yes |
| 4 | "Similar trend" marked Contradicted although the next sentence gives the minimum | Partially Supported | group_D, 06 | D-08 | yes |
| 5 | Severities above what the rubric's tests give | Major to Minor | group_C, group_E, group_F, 06, ref_12 | C-01, C-03, E-04, F-05 | no |
| 6 | Synthesis issues I-4, I-5 no longer Major; I-3, I-7 included lowered claims | Issues renumbered I-1 to I-5, moved points to section 4 | 06 | — | no |
| 7 | E-04 area estimate | 1e-8 | group_E | E-04 | no |
| 8 | D-02 summary said ref. 10 does not carry the statement, though it could not be judged | Reworded | group_D | D-02 | no |
| 9 | Misquotation in G-04; dangling "C-07" | Fixed | group_G, group_A | G-04, A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 10, Lee et al. 2005), read as an abstract only. Whether it supports the paper's two-component and critical-thickness statement (D-02) is not settled; no Critical or Major finding rests on it.
