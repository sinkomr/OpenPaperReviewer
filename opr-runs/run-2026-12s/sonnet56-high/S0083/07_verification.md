# Verification log

Done in a fresh context: yes
Web access: yes

The verifier had the phase files, the output folder, the paper and copies of sources, not the reasoning behind the draft.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Allain et al. 2015, ref [16] | abstract | error | unsupported | The abstract does not say that metals on 2D semiconductors form barriers. A-04 and 05_methods reworded; A-04 verdict rests on the paper and C-006, unchanged |
| C-013 | Molina-Sánchez et al., arXiv:1606.03017 | full_text | error | other | The 49 cm-1 gap is stated for bulk (single layer "very similar"), not single layer. D-01 reworded; verdict unchanged |
| C-024 | ref [14] as printed | none | could not open | | No record of the title; the pages lie inside another article. Kept as unverified |
| C-025 | ref [21] as printed | none | could not open | | No record of the title. Kept as unverified |
| C-026 | ref [28] as printed | none | could not open | | No record of the title. Kept as unverified |

Valid: C-001 to C-006, C-008 to C-012, C-014 to C-023 (21 sources). C-019 and C-020 had only a record in the draft; their abstracts were opened here and they are now confirmed. C-022 (ref [22]) and C-023 (ref [18]) were named in the draft without a table entry and were added. The record lookup gave 23 matches and 3 entries without an identifier. It was run with a generic user-agent string in place of the script's own; the script file was not changed.

Recorded quotations were matched against the reopened source. C-001, C-005 and C-013 failed the mechanical match on PDF layout and were found by hand.

The paper's references that the review only lists as record checks ([1]-[4], [11], [17], [19], [29], [30]) have no entries; no finding rests on them.

## 2. Numbers

All recomputed with new code from the images embedded in the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1: order of Fig. 4a and 4c | 30 nm fastest, 5 nm slowest; τph-ph 32, 45, 65 ps rising | same | legend and curves inspected; τ read from Fig. 4c | yes |
| D-06: times to half | 9, 22, 54 ps | 9.3, 22.5, 53.9 ps | first crossing of 0.5 | yes |
| D-06: long bi-exponential components | 115-175, 78-96, 36-54 ps | 110-175, 78-92, 38-64 ps | grid fit, start 2 or 5 ps, with and without constant | roughly; ranges and short components corrected |
| D-06: single exponentials from 20 ps | 141, 92, 54 ps | 135, 90, 68 ps without constant; 72, 80, 34 with | same | roughly; corrected, still no rise |
| D-02: Klemens energies | 2 × 29.2 = 58.4 meV > 48.6-50.9 meV | same | Table II of [6]: LA 29.2 (M), Γ optical 48.6, 48.9, 50.9 meV | yes |
| C-13, I-3: diffusion | 0.2 µm at 10 ps; 2000 cm2/s for 2 µm | 0.23 µm; 2000 cm2/s | sqrt(2 × 26 cm2/s × 10 ps); (2 µm)²/(2 × 10 ps) | yes; added D = 106 cm2/s for 410 cm2/Vs, 0.46 µm |
| C-13: signal at 2 µm | about 70% | 69% | 162/235 | yes |
| B-04: threshold in Fig. 1c | 0.50 | 0.50; lines at 4.4 and 7.6 GHz | log-axis pixel positions | yes |
| B-04: single-pole values | 3.3, 11.2; 5.7, 19 GHz; ratios 1.7, 3.4 | 3.28, 11.2; 5.68, 19.4; 1.70, 3.42 | 1/(2πτ), √3/(2πτ) | yes |
| B-04: Fourier transform of traces | MoS2 4.4/3.1, 5.4/3.7; MoSe2 8.4/3.7 GHz | MoS2 4.5/3.2, 5.4/3.7; MoSe2 8.1/3.7 GHz | digitised Fig. 1b, baseline 0 or 0.1 | yes, within digitising error |
| B-02: fit with plateau | 53 ps at 0.115; 47 at 0.15; 57 at 0.10; 80 at 0 | 54; 47; 57; 79 ps | one exponential from 3 ps | yes |
| B-03: range | 10-23 ps | 10.5-26 ps | constants 0.05-0.10, start 3 or 10 ps | roughly; now "about 10 to 25" |
| B-02: Fig. 2b replot | r = 0.99, shift 3.75 ps, plateau 0.115 | r = 0.987, 3.75 ps, 0.114 | correlation of digitised traces | yes; "fine structure" wording removed (that correlation alone is lower) |

Not in the draft: fitted fast components of Fig. 3a and 3c, digitised. Half height 39 and 27 ps after the peak; tail times about 40 and 21 ps. This changes C-10.

## 3. Quotations

All 37 claim texts were matched against the paper's text: 34 exactly; B-05, D-04 and E-06 are split by page numbers and were confirmed after removing them. Page numbers: E-04 is on p. 3 (was p. 2) and E-05 on p. 11 (was p. 10); both corrected. Other quotations from the paper were not all checked mechanically.

## 4. Consistency

claims.json was built from the registry and blocks with no problems reported. The synthesis appendix was compared with it row by row: 37 claims, no difference in tier, verdict, severity or confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | Legend swapped, or τph-ph is one component of the fit | yes | none; refit repeated | — |
| D-07, E-06 (Critical) | τPTE itself rises with thickness, and MoSe2 is faster than MoS2 | yes (shared causes, one device each) | none | — |
| D-02 (Critical) | "Impedes", not "forbids"; coupling may still be weak | yes | none | — |
| C-13 (Critical) | Position and bias independence leave only hot carriers | yes; strengthened by C-10 | none | — |
| A-04 (Critical) | Linear slow current (Fig. 3f), near-constant fast current (Fig. 3e), contrast with WSe2 (Fig. 2b) | partly | answered with evidence (Fig. 3e point added). Severity re-rated: kept, because none of these measures a junction field or barrier and no narrower form of "no built-in field" is shown | — |
| A-01 (Major) | Different devices give different times on one platform, so the readout does not set them | no | answered in the block: device R and C differ | — |
| A-03 (Major) | Slow deposition avoids damage; [12] may not transfer | partly | answered: [12] used rates from well below to about twice the paper's; Ni/Au difference now stated. Verdict kept | — |
| B-04 (Major) | Half current is the optical 3-dB convention | yes | none | — |
| B-06, C-03 (Major) | Speed is far above cold diffusion; WSe2 behaves differently | yes | none | — |
| C-09, C-11 (Major) | Fig. 3e varies by about 10% only | yes | text updated for the lifetime difference | — |
| C-10 (Major) | The lifetime is unchanged | the draft said "not shown" and missed Fig. 3a against 3c | verdict raised to Contradicted, confidence Medium; severity kept | Fig. 3a, 3c |
| C-12, E-03, D-03, D-04 (Major) | Enhanced hot-carrier diffusion is established elsewhere | yes | none | — |
| D-05, D-08 (Major) | Thickness and mass trends fit phonon decay | yes | D-05: noted that [C-010] trends opposite to Fig. 4a | — |
| E-04 (was Major) | The "elusive" questions are about hot-carrier extraction, which [7] and [15] did not test | no | verdict lowered to Partially Supported, severity to Minor | p. 3, the same sentence: "whether photoexcited hot carriers can be extracted prior to complete energy dissipation". The paper's results do not depend on priority |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fitted fast lifetimes at ±0.3 V differ; not noticed | C-10 rewritten; I-8, summary and headline table updated | group_C, 05_methods, 06 | C-10, C-09, C-11 | C-10 Unsupported to Contradicted |
| 2 | E-04 judged more broadly than the sentence reads | lowered; I-9 moved to minor points | group_E, ref_15, 06 | E-04 | Contradicted/Major to Partially Supported/Minor |
| 3 | [12] applied to these contacts without saying the MoS2 contact has Ni | stated | group_A, ref_12, 06 | A-03 | no |
| 4 | C-007 misused | reworded | group_A, 05_methods | A-04 | no |
| 5 | C-013 value given as single layer | reworded | group_D | D-01 | no |
| 6 | Surface-recombination source cited without its direction | direction stated | group_D, 06 | D-05 | no |
| 7 | Fit ranges, "fine structure" r = 0.99, MoSe2 range | corrected | 00, group_B, group_D, 06 | B-02, B-03, D-06 | no |
| 8 | [18] not opened; its abstract concerns silicon-on-sapphire | added | group_A, 06 | A-02 | no |
| 9 | Diffusion estimate used only the range E-01 disputes | 410 cm2/Vs case added | group_C, 06 | C-13 | no |
| 10 | Sources with record only; missing entries | opened or added | citations.json, ref_14, ref_21, ref_28, 06 | — | no |
| 11 | Two page numbers; a 5.5 ps description; "speed at zero bias" for [7]; a loose statement of [15] on bias | corrected or made precise | registry, group_B, group_C, group_E, 06 | E-04, E-05, B-06, C-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: refs [14], [21] and [28] as printed (C-024 to C-026) could not be found. No verdict relies on their content. The statements that they were not found rest on Crossref and web searches, and bear on C-12, C-13, E-03 and D-08.

Not verified here: no raw data exist, so all values read from figures carry digitising error; [6], [15] and [5] were read as arXiv versions.
