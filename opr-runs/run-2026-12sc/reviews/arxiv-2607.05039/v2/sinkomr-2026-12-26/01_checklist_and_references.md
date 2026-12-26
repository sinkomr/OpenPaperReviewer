# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magnetotransport / quantum Hall analysis; differential resistance (I_dc); R(T) warming/cooling; superconductivity diagnosis by transport and BKT; continuum-model Landau levels. Ad hoc items written for the first four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do Hall values, n, nCDW and temperatures carry uncertainties, carried into derived quantities? | C-UNCERTAINTY | Figs. 2, M3, M7 |
| P-3 | Are n, D, T calibrations described? | C-UNCERTAINTY | methods |
| P-4 | Is there a control where hysteresis and nonlinearity should be absent? | C-CONTROLS | S7, S10 |
| P-5 | Are ordinary alternatives (heating, thermal lag, circuit, shifting phase boundaries, moiré) excluded by measurement? | C-CONTROLS | Figs. 2–4 |
| P-6 | Are processing steps (onset criteria, fits, guide lines, any symmetrization) described? | C-PROCESSING | Figs. 2e, M7, S3, S6 |
| P-7 | Does each headline claim rest on more than one independent probe? | C-EVIDENCE | all |
| P-8 | Do abstract and conclusions stay within the results, including novelty? | C-EVIDENCE | abstract, p. 2, p. 7 |
| P-9 | Do values agree between text, captions and figures; can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-10 | Are panels presented as separate measurements distinct, and reused data identified? | C-CONSISTENCY | Figs. 1–4 |
| P-11 | Number of devices, and which device each result comes from | C-STATISTICS | S16 |
| P-12 | Are Hall plateaus quantized to a stated tolerance, together with σxx → 0? | ad hoc (quantum Hall); benchmark: Liu et al., PRL 109, 036801 | Figs. 2, S11, S17 |
| P-13 | Is a negative differential resistance separated from circuit instability, and are the measurement-circuit details given? | ad hoc (nonlinear transport); benchmark: Csáthy et al., PRL 98, 066805 | Figs. 2f, M5, M6 |
| P-14 | Is temperature hysteresis shown to be independent of sweep rate? | ad hoc (R–T); benchmark: Kumar et al., arXiv:2411.05509 | Figs. 2g,h, 3f, 4e,f |
| P-15 | Superconductivity: zero resistance, critical current, and field response, with the measurement configuration checked (contacts, current direction)? | ad hoc (SC transport); benchmark: Han et al., Nature 643, 654 | Figs. 3, 4, M8, S16 |
| P-16 | Is magnetic-field hysteresis separated from orbital-magnetic domain switching in a quarter metal? | ad hoc (SC transport); benchmark: Han et al., Nature 643, 654 | Fig. M9b |

No core card was dropped. A benchmark for the β = 3 BKT criterion fit (Merchant et al., cited by the paper) could not be opened; the BKT check in Phase 3 is unverified judgement on that point.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Csáthy 2007 | sole support that NDR is a Wigner-solid hallmark | p. 4, p. 19 | matches | none found | high |
| [25] Liu 2012 (with [18–27]) | comparison: conventional RIQH states | p. 4, p. 16 | matches | none found | medium |
| [54] Chaudhary 2021 (with [49–53]) | theory allows SC in quantizing fields | p. 1 | matches (arXiv) | none found | medium |
| [58] Qin 2025 | zero-field phase diagram | p. 2 | matches (title differs from the cited one) | none found | medium |
| [59] Han 2025 | SC identification | p. 2 | matches | none found | medium |
| [67] Li 2025; [68] Bernevig 2025 | flat band at D ~ 1000 mV/nm | p. 2 | match | none found | medium |
| [79] Huang 2025 | Středa mismatch | p. 17 | matches (doi:10.1103/ml2q-39pp) | none found | medium |
| [84] Dong 2026; [85] Feng 2026 | theory of self-doped crystals | p. 5, p. 7 | match | none found | medium |
| [86] Merchant 2001 | BKT analysis | p. 7 | matches | none found | medium |

Background, low priority, record checked and matching: [27], [33] (journal name missing in the list: Solid State Commun.), [47], [48], [49], [50], [51], [64], [81]. Background not checked (no DOI or arXiv identifier printed and not looked up): the remaining references. The title given for [58] ("Extreme anisotropy in the metallic and superconducting phases…") is not the current arXiv title ("Stripe Order in the Metallic and Superconducting Phases…", v5).

Incomplete or odd citations: [33] lacks the journal; [56] has a garbled author name ("Takashi bag Taniguchi"); [38] garbled journal name; [46] "Pfieffer".

Relevant work not cited:
- R. Q. Nguyen et al., arXiv:2507.22026 (2025), "A Hierarchy of Superconductivity and Topological Charge Density Wave States in Rhombohedral Graphene": reports field-stabilized superconductivity coexisting with re-entrant quantum Hall states in moiré-less R6G. A reader would expect it because it reports the headline observation.
- Z. Zhou et al., arXiv:2607.15014 (2026): field-stabilized superconductivity next to RIQH states in rhombohedral pentalayer graphene (posted after v1 of this paper, before v2). Context only.
