# 01 Checklist and reference triage

## Part A: Checklist
Ad hoc items were written for: infrared reflectivity with Kramers-Kronig analysis; extended Drude analysis; Weyl interband optical conductivity; DFT+DMFT comparison.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do σ1, m*, 1/τ, v_F carry uncertainties and propagation? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is absolute reflectivity calibrated and its repeatability stated? | C-UNCERTAINTY | Fig. 1, SM |
| P-4 | Is there a control where the claimed effect is absent (LaAlSi, T > T_C)? | C-CONTROLS | Figs. 2b, 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-6 | Are Drude subtraction, extrapolation and fits described? | C-PROCESSING | Figs. 2–4 |
| P-7 | Do features survive changes in processing choices? | C-PROCESSING | KKA, extended Drude |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, summary |
| P-9 | Is each headline claim supported by independent evidence? | C-EVIDENCE | headline claims |
| P-10 | Are samples and values consistent throughout, figures included? | C-CONSISTENCY | all |
| P-11 | Can quoted numbers be recomputed (v_F, slopes)? | C-CONSISTENCY | p.4 |
| P-12 | Number of samples and surfaces behind each result? | C-STATISTICS | all |
| P-13 | Is a Weyl linear interband term consistent with Pauli blocking (onset 2\|E_W − E_F\|, shifted by tilt) and with a stated N? Benchmark: Kunze et al., eq. (1) (arXiv:2404.16002) | ad hoc | p.4 |
| P-14 | Is the interband/ε∞ contribution removed before extracting m*(ω), 1/τ(ω)? Benchmark: none opened (unverified judgement; follows from σ = σ_Drude − iωε0(ε∞ − 1)) | ad hoc | Fig. 4 |
| P-15 | Is the carrier density in m* measured on the same crystals at each T? Benchmark: none (logic: optics fixes n/m*) | ad hoc | Fig. 4 |
| P-16 | Is theory compared with experiment on the same axes, temperatures and quantities? Benchmark: none (logic) | ad hoc | Figs. 2–4 |

No core card was dropped. Randomisation and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage
Records were looked up by DOI with `verify_citations.py` (22 match; [37] year flagged for the arXiv record; [22] DOI guess not found, the work located as arXiv:2510.13635).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Piva 2023 | source of n | p.4 | matches | none | high |
| [22] Piva 2025 | source of σDC | p.2, SM | not checked by DOI; arXiv:2510.13635 opened | none seen | high |
| [43] Kimura 2025 | sole support for fluctuation reading | p.5 | matches | none | high |
| [16] Kunze 2024 | prior optics, ω-linear | p.2, 4 | matches | none | high |
| [10] Cheng 2024 | ARPES, magnetic dependence | p.1 | matches | none | high |
| [14] Meena 2025 | SdH mass, 1.7 μB | pp.4–5 | matches | none | medium (no open copy) |
| [26] Yang 2021 | structure, magnetic order | p.2 | matches | none | medium |
| [13] Morita 2025 | localized-4f band structure | p.1 | matches | correction on record | medium |
| [42] Kimura 2006 | heavy-fermion contrast | p.4 | matches | none | medium |

Background (low), records match: [1]–[3], [5]–[9], [12], [17], [38]–[41]; notices: corrections on [5], [6], [9]. [37] arXiv:2607.04805 (method basis for the Weyl search). [4], [11], [18]–[21], [23]–[25], [27]–[36] not checked (background or no identifier run).

- Placeholder citation: [23] gives "https://xxx".
- Uncited relevant work: none named beyond the above. A web search found no earlier temperature-dependent optical study of CeAlSi.
