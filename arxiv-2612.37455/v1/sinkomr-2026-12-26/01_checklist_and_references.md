# Phase 1: Checklist and reference triage

Techniques: low-temperature high-field magnetotransport (SdH, Hall, QHE), Landau fan/Berry-phase analysis, tilted-field coincidence method. Ad hoc items are written for the last three.

## Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data availability |
| P-2 | Do derived values carry propagated uncertainties? | C-UNCERTAINTY | Table I, Eq. 3 |
| P-3 | Is there a control where the claimed TSS effect is absent? | C-CONTROLS | 100 vs 4 BL |
| P-4 | Are ordinary alternatives (conventional 2DEG, parallel conduction, contact mixing) tested? | C-CONTROLS | Sec. III–IV |
| P-5 | Are processing steps (symmetrization, indexing, fits) described and robust? | C-PROCESSING | Figs. 2d, 3, 7 |
| P-6 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Are values consistent across text, figures, table, and recomputable? | C-CONSISTENCY | throughout |
| P-8 | Do separately labelled traces come from separately identified measurements? | C-CONSISTENCY | Figs. 4, 6, 7 |
| P-9 | Number of devices and the basis of replication | C-STATISTICS | Sec. II |
| P-10 | Are SdH indices assigned from σxx (or ρxx with |ρxy| ≫ ρxx), and is the intercept fitted with free frequency and quoted uncertainty? | ad hoc (Ando review, C-001) | Fig. 2d |
| P-11 | Do the Hall data and Onsager relation ρxx(B) = ρxx(−B) support a reliable resistivity tensor? | ad hoc (unverified judgement: Onsager reciprocity) | Figs. 3 |
| P-12 | Is the coincidence-method level assignment established, with angle calibration? | ad hoc (unverified judgement) | Sec. III B |
| P-13 | Is a topological (non-degenerate Dirac) origin distinguished from a spin-degenerate 2DEG? | ad hoc (Ando review, C-001) | Sec. III, IV |

No core card was dropped.

## Reference triage

Record check by DOI/arXiv lookup (`verify_citations.py`, OpenAlex). No retraction flag was returned for the looked-up records.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 14 | sole support: band structure of these films, S1 pockets, gap vs thickness | pp. 5–6, 12 | matches | high |
| 13 | support for S1/S2 properties | pp. 5, 6 | matches | medium |
| 16 | support for two surface states, 0.07<x<0.20 | p. 5 | matches | medium |
| 28 | sole support: TSS density equals quantum-well density | p. 9 | matches | high |
| 33 | basis of g and m* comparison | p. 15 | matches | high |
| 9 | theory basis of surface semimetal | pp. 4–5 | matches | medium |
| 27 | mobility ratio; bulk SdH thickness independence | pp. 8–9, 14 | matches | medium |
| 30 | comparison: QHE from two surfaces | p. 14 | matches | medium |
| 15 | InSb interface, inversion breaking, fractal wetting layer | p. 6 | matches | medium |
| 22 | wetting-layer fractal | p. 6 | matches | medium |
| 11, 12 | ARPES confirmation; spin texture | pp. 4–5 | 12: volume cited 322, record 323 | medium |
| 18 | L gap ~30 meV | p. 5 | matches | medium |
| 19 | SM–SC transition in Bi | p. 5 | matches | low |
| 34 | comparison: field-induced transition in Bi0.96Sb0.04 | p. 15 | matches | low |

Background, low priority: 1 (page cited 19, record 79), 2, 3, 4, 6, 7 (not checked), 8, 10, 17, 20, 21, 24 (web page, not checked), 25, 26, 29, 31, 32; 5 and 23 (no record found under the DOI tried; the paper gives no DOI, so this is not evidence that they do not exist).

Incomplete citations: none seen in the text. Uncited work a reader would expect: Y. Ando, "Topological insulator materials", on how to index SdH oscillations and tell Dirac from ordinary carriers (C-001).
