# Checklist and reference triage

## Part A: Checklist

Techniques that matter: RMCD magnetometry, STM defect counting, magnetotransport (QAH/Chern quantization), in situ thermal treatment. Ad hoc items are written for the first three; for the fourth the core cards suffice.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the source data and analysis available? | C-AVAILABILITY | p. 11 |
| P-2 | Are supplementary items needed for claims available? | C-AVAILABILITY | Supp. Figs. 1-6 |
| P-3 | Do derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 4 |
| P-4 | Are the definitions and calibration of extracted quantities (Hc1, Hc2, remnant RMCD) given? | C-UNCERTAINTY | Fig. 4e-g |
| P-5 | Is there an unheated or repeat control measured over the same time and thermal cycles? | C-CONTROLS | Fig. 4 |
| P-6 | Are alternatives to heating during evaporation (metal-atom or radiation damage, mask contact, grease, exposure) tested? | C-CONTROLS | Results, devices |
| P-7 | Are alternatives to anti-site density (other growth-dependent differences) tested? | C-CONTROLS | Fig. 2 |
| P-8 | Are extraction steps (background, symmetrization, loop analysis) described? | C-PROCESSING | Methods |
| P-9 | Is the evidence proportionate to each headline claim? | C-EVIDENCE | abstract |
| P-10 | Is more than one line of evidence offered for each headline claim? | C-EVIDENCE | Figs. 2-4 |
| P-11 | Do conclusions match results? | C-EVIDENCE | Conclusions |
| P-12 | Do text, figures and captions agree? | C-CONSISTENCY | whole paper |
| P-13 | Do quoted numbers follow from the plots? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | Are separate panels separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-15 | Are numbers of independent flakes, devices and STM areas stated? | C-STATISTICS | whole paper |
| P-16 | Are the shown examples' selection and scatter disclosed? | C-STATISTICS | Figs. 2-4 |
| P-17 | Is RMCD treated as proportional to magnetization only as far as shown (gate, doping, thickness)? Benchmark: Cai et al., doi:10.1038/s41467-022-29259-8; Ovchinnikov et al., doi:10.1021/acs.nanolett.0c05117 | ad hoc (RMCD) | Fig. 3c,i |
| P-18 | Are the RMCD signatures used for parity and quality benchmarked against other flakes and groups? Benchmark: Ovchinnikov et al. | ad hoc (RMCD) | Figs. 2, 4 |
| P-19 | Is defect density sampled over enough areas, given that it is non-uniform? Benchmark: Garnica et al., doi:10.1038/s41535-021-00414-6 | ad hoc (STM) | Fig. 2c,d |
| P-20 | Is a claim of quantization backed by Ryx at h/e² and Rxx against a zero level? Benchmark: Guo et al., arXiv:2507.03342 | ad hoc (transport) | Fig. 3a,b |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) do not apply to this kind of measurement.

## Part B: Reference triage

Record checks were run with verify_citations.py on the identifiers used. "Matches" means first author, year and title or venue agree with the registry record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20 Cai 2022 | gate-tuned Chern insulator, RMCD | intro | matches | none found | high (added: bears on the RMCD-gate claim) |
| 26 Ovchinnikov 2021 | prior even-layer loops | p. 4, 5 | matches | none found | high |
| 27 Li 2024 | fabrication effect (polymer) | p. 3 | matches | none found | high |
| 28 Yang 2021 | prior RMCD odd-even | p. 3, 5 | matches | none found | high |
| 29 Chen 2024 | prior loops; stencil devices | p. 3, 7 | matches | none found | high |
| 37 Lai 2021 | defect ferrimagnetism mechanism | p. 5 | matches | none found | high |
| 48 Guo 2025 | type-A growth recipe | p. 10 | matches | none found | high |
| 32 Huang 2020, 33 Garnica 2022 | defect identification | p. 5 | matches | none found | medium |
| 36 Islam 2023 | defect magnetism | p. 5 | matches | none found | medium |
| 41 Zhang 2020 | AHE sign reversal | p. 6 | matches | none found | medium |
| 24 Wang 2025 | non-quantization; prior fabrication mitigation | p. 3 | matches | none found | medium |
| 42, 43 Sass 2020 | domains in bulk | p. 6 | matches | none found | medium |
| 44 Yang 2024 | pinning | p. 8 | matches | none found | medium |

Background, low priority: refs 1-19, 21-23, 25, 30, 31, 34, 35, 38-40, 45-47. Records checked by identifier for 1, 5, 6, 7, 11, 12, 16, 17, 30, 35, 38 (all match); the rest, including ref. 31, were not checked. No notice was found on those checked.

**Placeholder citations:** none in the text.

**Relevant uncited work:** none named beyond what the paper cites. Refs 20, 24, 27, 29 and 48 are in the list but their findings that bear on the paper's claims (gate dependence of RMCD; damage from polymers; stencil-mask devices; heating avoided during exfoliation) are not discussed.
