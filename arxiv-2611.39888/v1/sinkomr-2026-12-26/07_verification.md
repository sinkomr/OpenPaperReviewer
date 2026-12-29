# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Makuła et al. 2018 | metadata | could not open (not retried; refused or unreachable in Phase 4) | | stays unverified; benchmark only |
| C-003 | Würth et al. 2013 | metadata | could not open (no open copy listed) | | stays unverified; benchmark only |
| C-008 | Souza et al. 2022 | metadata | could not open (papers.ssrn.com did not resolve; doi.org led to an Elsevier redirect page without content) | | stays unverified; C-05 stays Cannot Evaluate |

Valid: C-001, C-004, C-005, C-006, C-007, C-010, C-011, C-012 (reopened in this phase); C-009, C-013 (recorded quotation and record checked, not reopened) (10 sources).

Record lookup: all 13 entries resolve. The one mismatch (C-002, first author) was the missing diacritic in "Makuła".

## 2. Numbers

Recomputed with separate code from the embedded figure images.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: fringe period | 0.235 +/- 0.005 nm (6.3 px, 1.74x) | 0.239 nm; 0.236-0.240 | Fig. 5c Fourier period 6.42 px; 6.42/1.73 x 10/155 (scale bar measured 154-155 px). Direct transform of the matching part of Fig. 5a: 0.232-0.241 nm | no: corrected to 0.24 nm; verdict unaffected |
| D-03: windows over Fig. 5a | 0.233-0.245, some 0.27 and 0.17 nm | 0.23-0.25 and 0.27-0.29 nm; none at 0.19-0.215 nm | peaks of 128 and 256 px windows | restated |
| D-03: graphene d(100) | 0.213 nm | 0.213 nm | 1.5 x 0.142; next spacing 0.213/sqrt(3) = 0.123 nm | yes |
| B-10: (ahv)^2 intercepts, pH 0 | 2.90, 3.01, 3.20, 3.50, 3.82 eV | 2.92, 3.01, 3.20, 3.50, 3.83 eV | new digitisation of Fig. 2a, linear fit in each window | yes |
| B-10: pH 4 | 2.80, 2.87, 2.94, 2.97, 3.47 eV | 2.81, 2.87, 2.94, 2.97, 3.47 eV | same | yes |
| B-09: R2, 3.0-3.4 eV | 0.993/0.997 against 0.920/0.989 | 0.993/0.997 against 0.924/0.989 | same | yes (holds for this window; summary now names it) |
| C-03, E-03, E-05: map maxima | 244 and 46 | 240 and 45 | colour-bar inversion; the bar itself ends at 239.8 and 44.8 | no: corrected; ratio still about 5 |
| E-05, C-06, B-08: 300 nm excitation | 7 and 31 | about 0 (within 3 counts) and 29 | bottom rows of each map | no: corrected; direction unchanged |
| E-05: 350 and 425 nm | 203/46, 129/18 | 199/44, 127/18 | same | yes, restated |
| E-03: emission per absorbed photon ratio | about 7 | 7.2 | (238.5/0.079)/(44.3/0.106) | yes |
| C-01, B-11 (sample) | 432, 466 nm; 2.88, 2.66 eV | 431, 466 nm; 2.88, 2.66 eV | 1239.84/430, /467 | yes |
| C-04 (sample) | 354-377, 330-367 nm | 354-377, 334-368 nm | region above 95 % of maximum | restated |
| D-05 (sample) | 1.94, 1.90 | 1.94, 1.90 | 6.44/3.32, 7.27/3.82 | yes |
| C-02 (sample) | about 105, 128 nm | consistent | read from Fig. 4 by eye | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 37 exact; F-01 fails only on a line-break hyphen ("UV-Visible") and was checked by hand. Quotations added in this phase were taken from the text. The quotations for C-001, C-005, C-007, C-010, C-011 and C-012 were matched against the source text; C-004 against the arXiv PDF; C-006 through the page reader.

## 4. Consistency

No disagreement found between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | Fringed domains are visible and "crystalline" survives | partly | answered with evidence: the distinctive claim is graphene layers; neither 0.24 nor 0.27 nm is a graphene reflection; the crystalline-domain part is D-02 | — |
| D-06 (Critical) | Sec. 3.3 says "may indicate", Conclusions "possibly" | no | answered: p. 3 says HR-TEM "confirm" GQDs and the title presents their synthesis; severity kept | — |
| E-02 (Critical) | The optical pH dependence is shown | yes (judged in E-01) | none | — |
| E-04 (Critical) | The abstract says "may be influencing" | partly | answered: Sec. 3.2 and Conclusions assert the surface-group origin without the hedge | — |
| F-03 (Critical) | It is a proposal ("may"); Conclusions defer applications to next studies; the sensor potential survives in F-02 | partly | answered: the abstract still says "demonstrating potential" and no functionalisation or detection exists in any form; severity kept. This is a judgement an expert could weigh as Major | — |
| A-04 (Major) | Emission and lattice fringes indicate dots | yes | none | — |
| D-01 (Major) | Everything measured or circled is below 10 nm | yes | none | — |
| D-02 (Major) | No inorganic reagent was used, so fringes must be carbon | partly | answered in the block: composition unmeasured, spacings do not identify carbon | — |
| D-03 (Major) | 0.24 nm rounds to "0.2 nm" | no | answered: Fig. 5c labels read 0.20 nm and the value is 12 % above graphene's | — |
| D-07 (Major) | An aim stated in the introduction; Sec. 2.3 names both CQDs | yes | none | — |
| E-01 (Major) | Rinsing is how pH was set | yes | none | — |
| E-03 (Major) | Offered as "probably" in the Conclusions | yes | none: Sec. 3.2 says the results "show" it | — |
| E-05 (Major) | Conclusions claim only a wider excitation range | no | severity lowered to Minor | Conclusions, p. 12: "increases the range of excitation wavelengths to higher energy wavelenths". No conclusion or abstract sentence claims a gain in intensity; the sensor argument is judged in F-02 |
| F-02 (Major) | Hedged, and applications left to later studies | yes | none: the claim needs narrowing (GQDs, suitability) and is in the abstract | — |
| B-05 (Major) | n-pi* assignment near 285 nm is usual for carbon dots and cites [10] | yes (HMF alternative) | none | — |
| B-10 (Major) | The fits are shown in Fig. 2b and the ordering holds in every window | partly | severity lowered to Minor | Abstract and Conclusions (p. 12) do not use the gap values; the pH statements there rest on the emission spectra (Figs 3, 4), so a stated window, uncertainty and caveat leave them as written |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fringe period 0.235 nm from a 6.3 px reading | 0.24 nm (0.239 +/- 0.005) | group_D, synthesis, methods | D-03, D-04 | no |
| 2 | Map maxima 244/46 exceed the colour scales; 300 nm values 7/31 | 240/45; about 0/29; gain only below about 320 nm | group_B, group_C, group_E, synthesis, extraction | B-08, C-03, C-04, C-06, E-03, E-05 | no |
| 3 | E-05 rated Major | Minor | group_E, synthesis | E-05 | severity only |
| 4 | B-10 rated Major (synthesis I-6) | Minor; moved to section 4; I-7 renumbered I-6 | group_B, synthesis | B-10 | severity only |
| 5 | "which is wash-sensitive" read as part of the abstract of [20] | marked as the review's inference | group_E | E-01 | no |
| 6 | [21] said to have studied "microelectronic power devices, not biosensors" (abstract only read) | restated to what the abstract says | group_F | F-05 | no |
| 7 | F-03 labelled "detection ... demonstrated", which the paper does not say | relabelled | group_F, synthesis | F-03 | no |
| 8 | Hedges in the paper not acknowledged | added to D-02, D-03, D-06, E-04, F-03 and I-1 | group_D, group_E, group_F, synthesis | D-06, E-04, F-03 | no |
| 9 | "First three" settling steps omit F-03 | first four | synthesis | F-03 | no |
| 10 | Author names without diacritics | Makuła, Würth | citations, synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-002 (Tauc benchmark, B-09, methods topic 2) and C-003 (quantum-yield benchmark, methods topic 3), labelled unverified judgement, with no verdict resting on them alone; C-008 (ref. [15]), on which C-05's Cannot Evaluate rests.

The run record's effort entry was not changed: this verification context could not read its own effort setting by name.
