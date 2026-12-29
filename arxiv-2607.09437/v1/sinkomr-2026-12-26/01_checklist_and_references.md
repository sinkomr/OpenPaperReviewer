# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dc-biased differential resistance at mK temperature; magnetotransport critical fields; Drude-type transport estimates; diffuse x-ray scattering. Ad hoc items written for the first three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | data statement |
| P-2 | Do quoted quantities carry uncertainties, propagated? | C-UNCERTAINTY | Tc, Hc2, ratios, l, ξ |
| P-3 | Are instruments and excitation conditions described? | C-UNCERTAINTY | p. 6 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | SC, asymmetry |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | asymmetry, anisotropy, SOS |
| P-6 | Is each processing step and criterion described? | C-PROCESSING | Tc, Hc2 |
| P-7 | Is evidence in proportion to each headline claim? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do quantities agree across abstract, text, figures? | C-CONSISTENCY | Tc, ratios, S3 |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | l, τ, d_sc, ξ, H_P |
| P-10 | Are sample and device numbers stated? | C-STATISTICS | all |
| P-11 | Are sweep-direction and bias-history effects separated from intrinsic nonreciprocity (switching vs retrapping)? Benchmark: Courtois et al., PRL 101, 067002 (2008). | ad hoc | Fig. 2, 3 |
| P-12 | Are Tc and Hc2 taken with the same resistive criterion when their ratio is formed? Benchmark: the single 50 % criterion of Ruf et al. (2021). | ad hoc | Fig. 4 |
| P-13 | Is a spin-orbit scattering attribution supported by a fit giving τ_so and compared with τ_tr? Benchmark: Kim et al., PRB 86, 085121 (2012). | ad hoc | p. 6 |
| P-14 | Are directional comparisons made between devices of known geometry at a stated field angle? | ad hoc (no external benchmark; unverified judgement) | Fig. 3 |

Dropped from the core cards: blinding/randomisation and significance thresholds (no statistical test or subjective scoring).

## Part B: Reference triage

All 68 records were checked by identifier (`verify_citations.py`): 68 match; no retraction or correction was reported. DOIs for [7] and [8] in the source .bib file are the same wrong value; the printed references are correct.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [11] Ruf 2021 | prior SC, growth, Tc | p. 1–3 | high |
| [12] Wadehra 2025 | SC on (100), defects, thickness | p. 1–5 | high |
| [13] Uchida 2020 | prior SC, null substrates | p. 1–3 | high |
| [32] Ma 2025, [33] Prozorov 2009 | origin of asymmetric Ic | p. 3 | medium |
| [34] Peng 2025 | source of n | p. 3 | high (key number) |
| [35] Wu 2025 | source of m* | p. 3 | high (key number) |
| [37] Klemm 1975, [61]–[63] | SOS mechanism | p. 6 | high |
| [59] Gor'kov–Rashba | √2 bound | p. 6 | high |
| [38]–[40] | Pauli violation benchmark | p. 4 | medium |
| [16], [28], [43]–[46] | magnetism, symmetry, relaxation | p. 1–6 | medium |

Background, low priority, records match: [1]–[10], [14], [15], [17]–[27], [29]–[31], [36], [41], [42], [47]–[58], [60], [64]–[68].

**Incomplete citations:** none with a missing entry.

**Relevant work not cited:** Courtois et al. (2008) on thermal hysteresis in superconducting weak links, which bears directly on the reading of Fig. 2.
