# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Henderson et al., arXiv:2208.00023 | full_text | error: the phantom-table ratio attributed to it ("up to about 5") was wrong; record and other statements hold | other | ratio restated in synthesis, B-01 and ref_21 note; argument survives; status stays confirmed because the source supports the statement as now written |

Valid: C-002 to C-016 (15 sources). C-001 is valid after the patch.

C-011, C-012 and C-013 were unverified at the start and were opened in this phase (preprint abstracts). C-014 to C-016 (paper references [55], [56], [36]) were named in Phases 1 to 3 without an entry and were added. Paper references [10], [25], [43], [69] and [70] are only named by number; no statement of the review rests on their content, and they have no entry. All 16 records match the identifier lookup (three needed the preprint year added to the reference text). Published versions of [21] and other preprint-read papers were not read; a search of Europe PMC returned no copy of the published [21].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, topic 2 | 1.7e7 unknowns | 1.68e7 | 128×128×512×2 | yes |
| I-1, B-01 | 3.8e6 pixels at most; 5e5 separate | 3.78e6; 5.2e5 | 21×11×16384; (21+11)×16384 | yes |
| I-1, B-01 | beam volume of order 40 mm³, 1e9 × model | 38 mm³; 1.4e9 | π×2²×3 mm³; 27.4 µm³ model | yes, given a 3 mm thickness taken from [21] (now stated) |
| topic 1, I-1 | 0.7 and 1.4 µm | 0.70; 1.39 µm | 2π/(0.0052 Å⁻¹ × sin 10°, sin 5°) | yes |
| topic 1 (added) | 170 nm at detector edge | 171 nm | q = 64×3.3 µm⁻¹ = 0.021 Å⁻¹; 2π/(q sin 10°) | yes |
| I-1 (C-001 table) | "up to about 5" | about 4 (preferred weight), about 10 (all) | 54/13 = 4.2; 133/13 = 10.2 | no, corrected |
| I-6, D-02 | disordered 0.025 T "mostly 0.03 to 0.08" | 0.04, 0.08, 0.2, 0.03, 0.33; mean 0.14 against 0.03 ordered | Supp. Table I | misleading, corrected |
| I-8 | reduced field 0.18 against 0.14 | 0.18; 0.14 | h = 2BMsA/D²: (0.14 T, 1e6 A/m, 1e-11, 3.93e-3); (0.025 T, 1.51e5 A/m, A = 5.1e-12 from D×121 nm/4π, 0.53e-3) | yes |
| E-01 | 4πA/D = 32 nm; period 121 nm | 32.0; 120.8 nm | 4π×1e-11/3.93e-3; 2π/0.0052 Å⁻¹ | yes |
| B-04 | about 2 × 140 nm | 2.0 | (300−15)/140 | yes |
| A-06 | 1.90, 7.62 µm | 1.90, 7.62 µm | 2π/(3.3 µm⁻¹×128) ×128, ×512 | yes |

Fig. 3 and Supp. Fig. 2 were viewed again for the Critical findings: slice depths, scale bars and charge thresholds are absent, and the marked dot pairs are a few voxels apart, as the review says.

## 3. Quotations

All 35 claim texts were matched against `paper_raw.txt`: 34 exact, 1 (F-04) not found because of subscripts and a line-break hyphen; checked by hand, verbatim at p.7. Quotations from the paper in the Critical and Major blocks are those claim texts. Outside quotations were matched against the downloaded text; those broken by two-column layout (C-001, C-006, C-008, C-009) were checked by hand.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. D-02 confidence was changed in both (High to Medium); `claims.json` was rebuilt.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01, C-01, C-02 | [21], which the paper relies on, says a reconstruction contains the types of structures common within the sample, and tested limited projections on phantoms | no | answered with evidence: phantoms score branching and segmentation densities only; no counts of skyrmioniums or merons | — |
| B-08 | same; [21] already sees bimerons | partly | answered as above | — |
| B-02 | "cylindrical" uniform shape is what the figure shows; higher harmonics give finer depth detail | partly | answered with evidence: 170 nm even at detector edge, above 72 nm | — |
| D-04 | "Changes in topology" means along the depth of strings, not in time (p.6) | no | answered with evidence: depth sequences not data-determined; pp.4-5 also claim field-induced transitions | — |
| F-01 | Skyrmioniums are known to be destroyed by tilted fields [66], so metastability is expected | yes, B-01/F-01: existence and occurrence not established | none | — |
| G-02 | The statement is about reconstructions obtained from neutron data | yes, a model is not the sample | none | — |
| G-03 | It is an outlook ("may be exploited in future frameworks", p.7) | yes, its premise is stated as fact in the abstract and is not established | none | — |
| A-01 | The sentence cites [21, 51], which state their own limits | yes | none | — |
| D-02 | p.15 names field proximity as a second factor, and the matched-field comparison goes the stated way; "tend to" is hedged | no (synthesis text was one-sided) | text corrected and confidence lowered; severity kept, since the trend rests on hand-picked regions and must be narrowed to them | p.15 answers the 0.035 T objection only |
| D-03 | Ordered states are visibly more saturated | yes, no total Q is given | none | — |
| D-05 | The supplement words it cautiously ("may act", p.15) | yes, the main text states it as fact | none | — |
| E-01 | Fig. 4 shows rings opening and closing | yes | none | — |
| E-02 | The result is stated in the text | yes, nothing is shown | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phantom-table error factor understated and without the source's own favourable assessment | "about 4 at the nearest weight, about 10 across all"; agreement for phantoms B and C noted | 06, group_B, ref_21, citations | B-01 | no |
| 2 | [21]'s statement that reconstructions contain common structure types was not answered | reply and answer added | 06, group_B | B-01 | no |
| 3 | "[21] already reports ... so 'unprecedented' is not shown" overreached: it does not report monopoles and bimerons coupled | reworded | group_C | C-02 | no |
| 4 | D-02 disordered 0.025 T values summarized one-sidedly; p.15's second factor omitted | full range and factor given; confidence Medium | 06, group_D, claims.json | D-02 | no (confidence only) |
| 5 | Along-depth reading of D-04 not addressed | added | 06, group_D | D-04 | no |
| 6 | Sample thickness used without saying it comes from [21] | stated | 06, 05 | B-01 | no |
| 7 | Depth estimate given only at first-order q | detector-edge value added | 06, 05 | B-02, C-01 | no |
| 8 | Sources unverified or without entry | opened and added | citations, 06, group_D, group_G | D-04, G-03, A-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong ratio and no source marked as an error still in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read at abstract level or as preprints (see `citations.json`). Two judgements rest on recollection of standard physics and are not citations: the invariance condition for topological charge (methods topic 4, P-19) and the field background (G-04).
