# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all seven entries match (Crossref, by DOI). C-001, C-002 and C-004 titles were compared by hand, because the records carry MathML. The C-001 preprint has a different title, as its note says.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Li et al. 2017 | full_text (arXiv v2) | error | unsupported | edge magnetoresistance called "far smaller": Fig. 4c shows about 6x in an in-plane field. Patched in E-02, E-03, I-2, ref_19 |
| C-005 | Akiho et al. 2016 | full_text (arXiv v2) | error | unsupported | called "XRD-informed strain states": no diffraction is reported; relaxation is inferred from carrier densities and k·p. Patched in B-04, checklist P-13, methods Topic 1 |

Valid: C-001, C-002, C-004, C-006, C-007 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, D-03 | bulk at most 200 kΩ | 200 kΩ | 1/(10 µS) = 100 kΩ; x 2 squares | yes, at 300 mK |
| C-03 | about 1000x less insulating than earlier work | not like for like | 100 MΩ is at 20-30 mK; C-002 supplement: about 300 kΩ at about 500 mK | no: comparison removed |
| C-03 | 0.26 e²/h | 0.258 | 10 / 38.74 µS | yes |
| D-03 | λ = 4.3 and 8.1 µm | 4.30, 8.06 | 12.9 kΩ x 50 µm / 150 and / 80 kΩ | yes |
| E-01, E-03 | 25x, 10.5x, 2.9x | 24.7, 10.6, 2.86 | 3580/145; 1530/145; 229/80 (read from Fig. 4) | yes |
| C-04, I-3 | local Δ 260 K (110-68 K), 120 K (68-42 K) | 260-360 K (100 to about 70 K), 140 K (about 70-45 K) | inset re-digitized at 1200 dpi: 4.4, 9.5, 16.6 kΩ; highest temperature is 100 K | no: corrected |
| B-04 | about 0.001 dislocations per image | 0.0013 | 10^8 cm^-2 x 26 nm x 50 nm | yes |
| C-05 | 17.6 % difference | 17.5 % | 244 K = 21.03 meV against 25.48 meV | yes, within rounding |
| methods Topic 3 | 1.6 of 6.3 µS | 1.61, 6.25 | 1/620 kΩ; 1/160 kΩ | yes; the assumption behind it is weak, now said |

## 3. Quotations

All 30 claim texts compared mechanically: 25 exact, 4 matching as words only (B-07, C-05, D-03, E-03), 1 not found (D-01, superscripts). All five were checked by hand against the text and are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks with build_claims.py; no problems reported. The synthesis table was updated for the changes below. The run record said citation verification "partial" while the synthesis said "all"; both now say "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | At Vback = +8 to +10 V the bulk is resistive and the Hall bar still reads 0.8-1.2 MΩ (Fig. 4b), so edges conduct | no | answered with evidence (I-1, E-04); severity kept | — |
| E-05 (Critical) | Positive magnetoresistance is what a helical edge should show (p. 9) | yes | none | — |
| B-04 (Major) | The claim says only "visible" dislocations, and p. 4 discloses threading dislocations | yes | none: headline abstract claim of exceptional quality ignores the disclosure | — |
| C-03 (Major) | p. 7 states the 10 µS itself, and the bulk is negligible at +8 V; strained bulks freeze out strongly below 500 mK | partly | comparison corrected; confidence High to Medium; severity kept: the edge analysis uses Vback = 0 V as if the bulk were insulating | — |
| C-04 (Major) | High-temperature Arrhenius slopes are usual and agree with the calculation | yes | numbers corrected | — |
| C-06 (Major) | p. 9 gives the theoretical expectation for the edges: a field opens a gap | partly | wording changed to "no quantitative prediction" | — |
| D-03 (Major) | λ is an estimate by a published method; at 30 mK the bulk is frozen out | partly | evidence added (300 mK Hall bar, Fig. 4b); confidence High to Medium | — |
| E-02 (was Major) | The sentence claims only that Rxx rises with field, as in Refs. [15, 19] | no | verdict raised to Supported, severity removed | p. 9, "the Rxx peak resistance increases with perpendicular magnetic fields B, agreeing with magneto transport result in previous studies": the agreement claimed is the direction, which both sources show. Attribution to edges is judged in E-03 |
| E-03 (Major) | A field localizes the bulk (Refs. [15, 19]), so the high-field resistance is the edge's | no | answered (E-03, I-2); confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Thousand times" comparison across different temperatures | Removed; temperatures and the 500 mK value stated | synthesis, group C, ref_15, citations | C-03 | no; confidence to Medium |
| 2 | 300 mK bulk applied to 30 mK data without saying so in the summary | Temperature stated; limit added | synthesis, groups D, E | D-03, E-04 | no; D-03 confidence to Medium |
| 3 | E-02 judged a stronger claim (size) than the paper wrote | Supported | group E, synthesis, ref_15, ref_19, methods, claims.json | E-02 | Partially Supported (Major) to Supported |
| 4 | C-003 misdescribed | See Sources | group E, synthesis, ref_19, citations | E-02, E-03 | no; E-03 confidence to Medium |
| 5 | C-005 misdescribed | See Sources | group B, checklist, methods, citations | B-04 | no |
| 6 | Arrhenius digitized values and top temperature | See Numbers | group C, synthesis | C-04 | no |
| 7 | "No edge prediction" overstated | "No quantitative edge prediction" | group C, synthesis | C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misdescriptions.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All seven were read as arXiv versions, not as published.
