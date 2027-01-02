# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanning photocurrent microscopy (SPCM), photothermal/Shockley-Ramo modelling, thin-film optical modelling. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are models and processing described well enough to repeat? | C-AVAILABILITY | Methods, SI S5 |
| P-3 | Do headline quantities carry uncertainties, carried through derived ratios? | C-UNCERTAINTY | Figs. 2-5, zT |
| P-4 | Are power and frequency response calibrations described? | C-UNCERTAINTY | Methods, Fig. 2K-L |
| P-5 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | devices A, B |
| P-6 | Are the alternatives to each headline interpretation tested by measurement? | C-CONTROLS | BPVE, edge-allowed tensors, instrument response, contact effects |
| P-7 | Are processing and extraction steps for ratios stated? | C-PROCESSING | Figs. 3I-J, 4C |
| P-8 | Do conclusions rest on more than one line of evidence? | C-EVIDENCE | headline claims |
| P-9 | Are abstract and conclusion statements traceable to results at the same scope? | C-EVIDENCE | abstract, discussion |
| P-10 | Do values and samples agree across text, captions and figures; can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-11 | How many devices stand behind each result? | C-STATISTICS | devices A, B |
| P-12 | SPCM: is linearity in power checked (thermal against threshold or nonlinear response)? Benchmark: power dependence in J. Ma et al., arXiv:1806.08508 [C-006]. | ad hoc | Figs. 2, 3, 5 |
| P-13 | SPCM: is the time response compared with the thermal model and the electronics bandwidth? Benchmark: unverified judgement. | ad hoc | Fig. 2K-L |
| P-14 | Thermal model: are boundary conductances measured, or taken from the same materials? Benchmark: unverified judgement. | ad hoc | Table S2 |
| P-15 | PTE modelling: are predicted absolute currents compared with measured ones? Benchmark: unverified judgement. | ad hoc | Figs. 2H, 5H, 5L |
| P-16 | Optical model: are the anisotropic permittivities measured on these samples? Benchmark: unverified judgement. | ad hoc | Fig. S3 |

No user concerns (standard review). No core card was dropped.

## Part B: Reference triage

Record check: the DOIs were taken from the Crossref reference list of the published version and checked with `verify_citations.py` against authors, venue and year as printed here; [8] and [33] by arXiv id. Refs. [1]-[50] match. [51] (WTe2 strain Raman) was looked up with an identifier that turned out to belong to another work, so it is recorded as not checked. No correction or retraction was reported for the matched records.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [8] Mutch (Seebeck) | source of key numbers, basis of zT | pp. 4-6, SI S5-S6 | high |
| [26] Manako (LaPt2B) | benchmark for "large" | p. 5 | high |
| [27] Zhang (σa, σb) | source of key numbers | p. 4, Table S2 | high |
| [33] Zhu (κa, κb) | source of key numbers | Table S2 | high |
| [2] Q. Ma 2017 | attribution of anomalous currents; thin-flake studies | pp. 2, 9 | medium |
| [50] J. Ma 2019 | thin-flake IR measurements | SI S7 | high |
| [40] Lai 2018 | thin-flake IR measurements | p. 9, SI S7 | medium |
| [6] Wang 2023 | theoretical basis (anisotropic PTE) | pp. 2, 4, SI | high |
| [12] Shao 2021 | prior interpretation; IR permittivity | pp. 2, 6, 8 | high |
| [14] Xing 2020 | Weyl-node energy | p. 2 | medium |
| [32] Liu 2018 | Raman axis assignment | p. 5 | medium |
| [35] Hunter, [49] Kimling | thermal boundary conductances | Table S2 | high |
| [42] Frausto-Avila | two-order TBC reduction | p. 10 | high |
| [41] Hopkins | evaporated SiO2 lower TBC | p. 10 | high |
| [13] Deng | prior PTE range; thickness | pp. 2, 9 | medium |

Background, low priority (records match): [1], [3]-[5], [7], [9]-[11], [15]-[25], [28]-[31], [34], [36]-[39], [43]-[48].

**Placeholder or incomplete citations:** none found. [50] and [51] appear in the reference list after SI-only entries; [50] has no volume number.

**Relevant work not cited:** none named.
