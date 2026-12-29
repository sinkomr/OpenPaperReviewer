# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Liao et al. 2022, J. Eur. Ceram. Soc. (ref. [31]) | metadata | could not open | — | kept as unverified; no finding rests on it (F-03 rests on C-008 and the paper) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013 (12 sources). The record lookup matched all 13. Re-read in this phase: abstracts of C-001, C-003 (online 10 January 2026), C-004, C-005, C-008, C-010, C-012; the Phase 4 full text of C-002 and the preprint of C-007; the C-006 text via Europe PMC. C-011 and C-013 were checked by record and recorded quotation only. C-006 is a valid source; the review's use of it needed correction (row 1 below). One Europe PMC search for a lead-free ceramic with at least 12 J/cm³ and 95-96 % returned none; it was not exhaustive.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-08, F-06 | 2.0×10⁻⁴ J | 1.95×10⁻⁴ J | own re-digitisation of Fig. 5d, 400 kV/cm: 200 Ω × ∫i²dt | yes |
| F-06 | t90 = 39 ns | 38.5 ns | same trace; 83 % delivered at 31.3 ns | yes |
| F-06 | 85 % / 91 % at 31.3 ns; 90 % near 40 ns | 85-86 % / 92 %; about 38 ns | Fig. 5e: 25 °C 4.85/5.68, 150 °C 4.32/4.72 | yes |
| F-08 | 2.5 and 1.8 J/cm³ | 2.5 and 1.8 | 2.0e-4 / (π·0.05²·0.01) = 2.55; × (5.25/6.24)² = 1.8 | yes |
| F-08 | charge 0.25 µC, 32 µC/cm² | 0.244 µC, 31 µC/cm² | ∫i dt / 7.85e-3 cm² | yes |
| F-08 | thinner specimen about 0.04 mm | 0.03-0.045 mm | 0.1 mm × 2.5/5.6 = 0.045; × 1.8/5.6 = 0.032 | refined |
| Synthesis summary | "about a third" | 0.32-0.45 | 1.8/5.6; 2.5/5.6 | corrected to a third to a half |
| F-04 | 218, 326-fold, η = 92.5 % | same | 11.98/0.055 = 218; 218/(0.43/0.644) = 326; 1 − 11.98/159 = 0.925 | yes |
| E-03 | 1.1e-10, 5e-10; 5e-11, 2.4e-10 F/cm | 1.1e-10, 5e-10; 5.4e-11, 2.4e-10 | 1/(2 M''peak), M'' read off Fig. 4b against its 5.0×10⁹ bar | yes |
| F-01 | failure probability 43 % | 42.5 % | 1 − exp(−(720/729)^47.51) | yes |
| C-04 | 2.5 % | 2.6 % | 0.01 / 0.39 | yes |
| A-01 | 1.17R at x = 0.16 | 1.166R | ideal mixing, A and B sites | yes |
| F-09, F-10 | ±4.0 %, 7.7 %; ±9.2 %, 17 % | same | from 5.21, 4.81 A; 5.68, 4.72 J/cm³ | yes |
| E-01 | 1.97 kHz | 1.97 kHz | 1/(2π·80.72 µs) | yes |

## 3. Quotations

All 50 claim texts were matched mechanically against the paper's text: 45 exact, 1 (F-07) matching apart from numbers and symbols, 4 not found (A-06, B-05, C-06, D-07). The four were compared by eye and are verbatim; line-break hyphens and a page break defeat the match. F-07's words are verbatim on p. 14.

## 4. Consistency

No disagreement was found before the changes below. `claims.json` was rebuilt from the registry and blocks, and Appendix A was updated by hand to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The O K peak falls with x; all B cations are d0, so it is not a d-count effect | no (the review argued from d count) | argument rewritten; verdict and Critical kept: the spectrum is not Nb-specific and nothing is quantified | — |
| D-03 | "First" means first by XAS | yes (D-02: XAS shows no electron cloud) | none | — |
| D-08 | STEM, EXAFS and XAS together support a mechanism | yes | none | — |
| F-02 | "Simultaneous record" means the combination; no work has both values | partly (stated, but judged Contradicted and Critical) | verdict lowered to Partially Supported, severity to Major, confidence to Medium | Fig. 5c, p. 14: no plotted point exceeds both (12, 94.5); the pair remains a leading combination, though neither value is a record |
| F-06 | 31.3 ns is marked on Fig. 5e | yes | none | — |
| F-08 | The discharge specimen was thinner than 0.1 mm | partly | answered with evidence; smaller-electrode and probe-scale alternatives withdrawn; kept Contradicted, Major, Medium | — (Methods p. 19 states ~0.1 mm) |
| C-02 | "Increased" is a slip for "reduced" | no | severity lowered to Minor | p. 10 ranges (98.0-102.0 % to 99.5-100.5 %), p. 11 and Abstract state the reduction; correcting the word leaves the conclusions as written |
| C-03 | The NN comparison is in the supplement | yes (Cannot Evaluate) | none | — |
| C-04 | Fig. S14 shows the contraction | no | verdict changed to Cannot Evaluate; Major kept | p. 11 cites Fig. S14, which was not supplied |
| C-05 | The claim is about the images shown | yes | none | — |
| D-05 | The shift is visible in Fig. 3j | yes | none | — |
| D-06 | "Nb-Nb" is a loose label | yes (Figs 3j, 3k) | none | — |
| D-09 | A motivating phrase only | no | severity lowered to Minor | §2.4, p. 14 and Fig. 5d: discharge results rest on measured overdamped traces into 200 Ω and stand without the phrase |
| B-01, B-04 | Simulated states shrink and reverse as described | yes (narrower forms granted) | none | — |
| E-03 | Low-frequency element is the grain by the paper's assignment | yes (capacitances do not support it) | none | — |
| E-05 | Peaks overlap and DRT shows one dominant process | yes | none | — |
| E-06 | Ref. [26] is the authors' own line of work | yes: "this work pioneers" still needs narrowing | none | — |
| F-03 | Values exceed the cited PLZT | yes | none | — |
| F-12 | High-field tests were done | yes | none | — |
| G-02, G-03 | No rare earth; conventional route | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | O K argument relied on a changing empty-d-state count, but Nb5+, Ti4+ and Zr4+ are all d0 | Rewritten as a site-averaged, mixed-cation confound | group_D, ref_35, 05_methods, 01_checklist, 06_synthesis, citations.json note | D-02 | no |
| 2 | F-02 Contradicted and Critical although a narrower headline (a leading combination) stands | Partially Supported, Major, Medium; moved to Major problems | group_F, 06_synthesis, ref_26, ref_33 | F-02 | yes |
| 3 | C-02 wording slip rated Major | Minor; moved to minor points | group_C, 06_synthesis | C-02 | no (severity) |
| 4 | C-04 judged Unsupported though its evidence is in a missing figure | Cannot Evaluate | group_C, 06_synthesis, 05_methods | C-04 | yes |
| 5 | D-09 rated Major | Minor | group_D, 06_synthesis | D-09 | no (severity) |
| 6 | Smaller electrode or probe scale offered as explanations of the energy gap, which the charge rules out | Removed; specimen thickness 0.03-0.045 mm given | group_F, 05_methods, 06_synthesis | F-08 | no |
| 7 | "About a third" of the plotted discharge energy | "A third to a half" | 06_synthesis | F-08 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the d-count argument.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [31]), read as metadata only. Only the statement that it is titled as a study of a relaxor-like PLZT ceramic (F-03) rests on it. The impedance capacitance criterion, Shannon radii and microscopy practice remain recalled, as the synthesis states.
