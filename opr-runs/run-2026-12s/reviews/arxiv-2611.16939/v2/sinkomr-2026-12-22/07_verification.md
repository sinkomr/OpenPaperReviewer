# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in `citations.json` ended as error or could not open. Records: C-001, C-002, C-003, C-004, C-006, C-007, C-009, C-010 matched by the record lookup; C-005 and C-008 failed with HTTP 429 there and were confirmed through OpenAlex, as were C-011 and C-012 (added in this phase). Quotations from the full texts were matched mechanically against the downloaded arXiv versions; abstracts of C-005, C-006, C-008 were fetched again.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). Weak supporting quotations (not errors in the source) were replaced for C-002, C-003 and C-005.

Background references that appear only as record checks in `01_checklist_and_references.md` ([13], [18], [21]) support no statement about their content and have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 slope to A | 3.6 (or 1.8) kOe/µB | 3.60 (1.80) | 600 ppm / 9.3e-4 = 0.645 mol/emu; × 5585 Oe mol/emu; halved if the mole is a formula unit | yes |
| C-05 A from in-plane χ | ≈ 5 | Aiso 4.9–5.1, Aaniso 4.6–4.8 | 530 and 495 ppm × 5585 / (2 × 2.9e-4 to 3.0e-4) | yes; Aaniso added |
| C-05 values read from C-001 Fig. 2a | ≈ 2.8e-4 at 300 K, falls to about zero | 2.8e-4 at 300 K, about −0.2e-4 at 2 K; powder minimum about −1.3e-4; c-axis minimum about −2.4e-4 | read from a 400 dpi rendering | yes, but negative values also occur in the powder curve (corrected) |
| B-03 | C doublet broad at 45 K, Fig. 3a; wider at 45 and 70 K, Fig. 2a | same | figure re-read at 400 dpi | yes |
| B-05 | 5 % / 10 % Lorentzian, 7–14 % Gaussian; synthesis 5–10 % | 5.3 / 10.5 % (half maximum), 6.6 / 13 % (single-line fit); Gaussian 7.0 / 14 % | split δ solving 4.22→5.17 ppm (and 8.44→10.34), Δρ = δ/31.4 | block yes; synthesis range widened to 5–15 % |
| C-08 site factors | A 1.01, B 0.89, C 1.09 | 1.012, 0.889, 1.086 | (aiso_i + f·aaniso_i) / (3.54 + f·4.825), f = 1.96, 1.30, 1.95 | yes |
| C-08 at 295 K | C ≈ A | 3.94 vs 3.93 | 4.3/1.086, 3.97/1.012 | yes |
| C-03 ET isotropic couplings | 3.54, 2.80, 4.29 | 3.54, 2.80, 4.29 | mean of Table II principal values | yes |
| E-08 gap ratio | about a tenth of 18 meV | 2 / 18.1 = 0.11 | 210 K × 0.08617 meV/K | yes |
| D-04 refit | 215–260 K | 215–250 K | Arrhenius slope over six ranges | minor correction |
| E-06 | about 10³ | 970 | 1.85 / 0.0019 | yes |

## 3. Quotations

All 36 claim texts were matched against `paper_raw.txt`: 33 matched (16 of them as words only), and C-06, E-01 and E-08, not matched because of a figure break and hyphenation, were checked by hand and are verbatim. Numbers in the symbol-only matches behind Major findings (C-05, B-05) were checked. The short paper quotations in the synthesis (cross-references, typos, "Demonstrate", "rare") agree with the text. The E-08 block had misdescribed Sec. V: the paper says the findings "are consistent with" a gapped Dirac state due to spin–orbit coupling, not that the state is due to it.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The C line narrows again by 30 K, so this is not static order; the conclusion drawn from the sentence holds. | partly (static order already set aside) | none; closest call. The sentence "linewidths remain nearly constant" is a headline statement that holds only in narrower form, and the cause is not discussed | — |
| C-03 | The coupling is set by the molecular orbital; [28] used the same first approximation. The site differences in χ are large. | no | answered with evidence; severity lowered to Minor | Sec. III C ("primarily determined by the molecular orbital") and Fig. 8(a): B stays lowest and C/A ≈ 1.5 at 100 K, larger than ET-like factors of about ±10 %. The one affected statement, C above A at room temperature, is carried by C-08 |
| C-05 | A is a slope, so constant core or chemical-shift terms cancel; K and χ are linear above 45 K. With a unit-cell mole the units are consistent. | partly | answered with evidence; range and factor restated; verdict and severity kept | — (published in-plane data give A about 1.4 times larger and reverse C-06) |
| C-08 | Ordering is meant where the susceptibilities are finite, and the paper says all approach zero at low T. | yes | none: "down to 2 K" and the room-temperature margin still need narrowing | — |
| E-01 | NMR at 6 T is the stated condition; no splitting and no T1 peak. | yes | none; Konoike's torque change at the crossover added | — |
| E-03 | Fig. 8(a) shows BETS below ET at all sites. | yes | answered with evidence (holds only for the calibration used; published bulk data support it); kept | — |
| E-07 | Sec. V says "consistent with". | yes | none: the abstract says "demonstrate" | — |
| E-08 | The paper says NMR cannot identify the origin; Sec. V says only "consistent with"; the abstract claims no mechanism; [22] enlarges the gap by repulsion. | no | headline set to no; severity lowered to Minor; confidence Medium | Sec. IV C ("NMR alone cannot uniquely identify the microscopic origin of the gap") and Sec. V ("are consistent with"): the conclusion as written claims compatibility, which stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the conclusion states the state is due to spin–orbit coupling | Quoted as "consistent with"; headline and severity changed | E block, registry, synthesis | E-08 | no (severity Major→Minor) |
| 2 | Gap-scale comparison omitted the paper's ref. [22], which finds the gap enlarged by repulsion | Added, with C-011 | E and F blocks, synthesis, citations | E-08, F-02 | no |
| 3 | Said minimum and negative values occur for field along c only | They also appear in the powder curve | C block, ref_F, synthesis | C-05 | no |
| 4 | "Factor of order 2" for the susceptibility scale | About 1.4 from in-plane data; 1.8 reading stated as less likely; effect on C-06 added | C block, synthesis | C-05, C-06, E-03 | no |
| 5 | C-03 did not answer the paper's second argument; garbled sentence | Rewritten; severity Major→Minor | C block, synthesis | C-03 | no |
| 6 | Charge-bound range 5–10 % in synthesis, factor 2–4 | 5–15 %, factor 2–5 | B block, synthesis | B-05 | no |
| 7 | Weak or off-point quotations | Replaced | citations, ref_3, ref_28 | C-03, C-08, C-10 | no |
| 8 | Loose wording on site densities of states and BETS bandwidth; D-04 range; unopened Moriya mention | Reworded | D and E blocks | E-02, E-03, D-02, D-04 | no |
| 9 | Record statement on ref. [11] had no table entry | C-012 added | citations, synthesis | — | no |

`00_extraction.md` still lists the spin–orbit attribution among headline claims; it is left as the Phase 0 record.

Final sweep: after corrections, no source is marked as an error.

## 7. Outcome

Citation verification: all (7 of 12 sources read in full text, arXiv versions; 5 in abstract).
Sources still unverified and the statements that rest on them: none.
