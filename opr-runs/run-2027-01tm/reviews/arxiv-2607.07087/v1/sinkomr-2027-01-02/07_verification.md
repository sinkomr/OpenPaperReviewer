# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Lazzeri and Mauri, PRL 97, 266407 (2006) | full text (arXiv) | error | unsupported | cited for "the frequency shift does not follow the linewidth's Fermi factor", which it does not say and which fails for parallel bands; statement replaced, C-05 re-judged, status corrected |
| C-014 | Luo et al., Infrared Phys. Technol. 152, 106244 (2026) | none | could not open | — | stays unverified; D-02 remains Cannot Evaluate; search for an open copy logged in Phase 4 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). C-010 moved from unverified to confirmed: its Eqs. (22), (23) were read again through a fetch tool (a processed rendering of the page; direct download, Europe PMC and NCBI E-utilities were not available).

The record lookup matched all 12 identifiers (first author and year; the titles it could not compare were compared by eye). No source was cited in Phases 1 to 6 without an entry; refs. [6], [20], [22], [23], [33] and [36] of the paper are mentioned only as unread or background, and no finding rests on them. The sentence in B-01 that said what refs. [20, 22] contain, without their having been read, was removed.

## 2. Numbers

Constants: h = 6.62607e-34 J s, k_B = 1.380649e-23 J/K. Refits were redone with an independent script on points re-extracted from the figure's vector paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: printed ω7 parameters, ħν, 300 K | −0.138 THz, 0.207 ps⁻¹ (three-phonon −0.106, 0.032) | −0.138, 0.207 (−0.106, 0.032) | ω3ph·2n(ν/2) + ω4ph·[3n(ν/3)+3n²], ν = 6.475 THz, n = 1/(exp(ħν/k_B T)−1), same for Γ | yes |
| same with hν | −0.014 THz, 0.0085 ps⁻¹ | −0.0143, 0.0085 | as above with h | yes |
| B-01: data change, Fig. 3(c,d) | −0.142 THz, about 0.21 ps⁻¹ | 6.475→6.332 = −0.143; 0.062→0.275 = 0.213 | digitized end points | yes |
| B-04, I-1: refit with ħ returns printed values | −0.00456, −0.0000319, 0.00136, 0.000177 | −0.004559, −0.0000319, 0.001365, 0.000177 | unweighted least squares | yes, within about 1% |
| B-04: refit with hν | −0.046, +0.0003, 0.011, 0.0069 | −0.0455, +0.00031, 0.0109, 0.00686 | same | yes |
| B-01, B-03: ω7 rms | frequency 0.0034 (h), 0.0012 (ħ); Γ 0.0095 three-phonon vs 0.0049 | 0.0034, 0.0012; 0.0095, 0.0049 | same | yes |
| B-05, I-2: four-phonon share at 300 K | 84% (ħ), 23% frequency, 52% (h) | 85%, 23%, 52% | four-phonon term / total temperature-dependent term | yes |
| B-05 (added) | T → 0 share 11%; half passed above about 60 K | 0.176/1.556 = 11.3%; crossover 58 K | Γ4ph(1+3n+3n²) > Γ3ph(1+2n) | — |
| C-03, I-3: ω2 refit | Γ_ph-e 1.2 (ħ), 0.20 (h), ω_a ≈ 155 K, rms 0.0008 | 1.18, 0.203, 154.5 K, 0.0008 | grid over ω_a, linear in the rest | yes |
| E-01: fixed ω_a | drop 0.24→0.16 (h) | about 0.23→0.15 (3, 5, 10 vs 50, 100) | Fig. 5(b) points, ω_a = 155 K | yes |
| E-01: constancy of \|ω_ph-e\| | χ² ≈ 3, 4 d.o.f. | 3.0 | weighted mean of five read values | yes |
| E-02, I-5: offset Γ(100)−Γ(3) | 0.027 to 0.038 ps⁻¹ | 0.027 to 0.038 | seven temperatures read from Fig. 5(b) | yes |
| E-03 | about 8×10¹⁹ cm⁻³ | 7.7×10¹⁹ | 0.55·100 µJ/cm² / (1.49 eV·30 nm) | yes |
| A-05 | 1.8 J/cm³ = 85 J/mol; about 1.1 K | 1.83 J/cm³ = 85 J/mol; 1.1 K | ×M/ρ, ÷75 J/mol K | yes |
| C-10 | 34 ps, 11 ps | 34.5, 11.0 | 1/Γ | yes |

The main finding holds: the printed ω7 parameters reproduce Fig. 3(c,d) with ħν in the Bose factor and miss it by about an order of magnitude with hν.

## 3. Quotations

All 33 claim texts were matched against the paper's text: 27 exactly, 4 on words only (A-05, C-09, E-01, E-05; symbols), 2 not found (C-01, C-08). Both were checked by hand and are verbatim: C-01 differs only by the line-break join "lowfrequency", C-08 by an extraction artefact in "ω2 mode". The Fig. 3 caption's reference to Eqs. (6), (7) and the values of the four printed parameters were checked in the text.

## 4. Consistency

No differences between scrutiny blocks, the synthesis table and `claims.json` before the changes below; the three were updated together and `claims.json` rebuilt from the blocks (0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | With the right energy the same forms still fit | yes, refit given | none | — |
| B-04 (Major) | ħω0 is correct if ω0 is angular | no | answered with evidence (numbers require ħ times the ordinary frequency of Eq. (1)) | — |
| B-05 (Major) | "∼10%" is the coefficient or zero-temperature share | partly | answered with evidence; severity kept: the weighting of the ω7 channels is stated flatly and is reversed over most of the range | — |
| C-02 (Major) | p. 5 speaks of a change of slope, which is what is meant | yes in substance | severity lowered to Minor | p. 5, "obvious change in slope around 100 K"; the departure from anharmonic decay (C-01) does not use non-monotonicity |
| C-03 (Major) | Standard form, as in WP2, and it fits both quantities | partly | answered (consistency check noted in C-06); kept | — |
| C-05 (Major) | Parallel bands give both parts of the self-energy one Fermi factor | no, the reply is right | verdict changed to Supported | p. 4 and Fig. 4, parallel-band assumption; one energy separation makes both parts proportional to f_i − f_f |
| C-06 (Major) | A shared factor fitting both quantities is evidence | partly | block amended; kept, ω_a and offsets unreported | — |
| C-07 (Major) | tr-ARPES shift and 1/√ω support stronger coupling | yes (C-08, C-09) | none | — |
| D-02, D-03 (Major) | The link is offered only as a possibility | no | severity lowered to Minor | p. 5 "may be induced"; Conclusion "(possibly the Lifshitz transition)"; no other conclusion depends on it |
| E-01, E-02 (Major) | Fig. 5(d) shows a clear drop in Γ_ph-e | yes | none | — |
| E-03 (Major) | Screening is worded as an interpretation and "likely" | yes | none: it is the Conclusion's stated mechanism and would have to become a hypothesis | — |
| F-01 (Major) | The framework is sound once refitted | yes (blocked by B-01) | reason updated after C-05 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the frequency shift cannot follow the linewidth's Fermi factor | Replaced: for parallel bands it does | group_C, group_F, 05_methods, 06_synthesis, citations | C-05, C-06, F-01 | C-05 Unsupported/Major → Supported |
| 2 | C-02 severity too high | Minor; moved to minor points | group_C, 06_synthesis | C-02 | severity only |
| 3 | D-02, D-03 severity ignored the paper's hedge | Minor; moved to minor points | group_D, 06_synthesis | D-02, D-03 | severity only |
| 4 | B-05 did not address the 11% reading | Added T → 0 share and crossover | group_B, 06_synthesis | B-05 | no |
| 5 | B-01 described unread refs. [20, 22] | Sentence removed | group_B | B-01 | no |
| 6 | B-04 did not address the angular-frequency reading | Added | group_B | B-04 | no |
| 7 | Ref. [32] marked unverified and "in part" | Confirmed; supports | ref_32, citations, 06_synthesis | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [40]); nothing is asserted about its content, and D-02 is Cannot Evaluate because of it. Preprints were read for C-001 to C-004, C-006 to C-009 and C-011.
