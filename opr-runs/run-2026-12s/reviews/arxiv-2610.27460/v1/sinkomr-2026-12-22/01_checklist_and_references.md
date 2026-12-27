# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped: C-CONTROLS item 2 blinding, C-STATISTICS item 2 effect thresholds, not relevant to materials characterization).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p.7 |
| P-2 | Are XPS ratios, thickness, peak widths given with uncertainties and calibration? | C-UNCERTAINTY | Figs. 1a, 2, S1 |
| P-3 | Is there a control in which the c-BAs signature should be absent (bare GaAs under the same GIXRD/RHEED/XPS conditions)? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Are alternatives (amorphous B–As, B-rich phases, substrate or mounting reflections) tested? | C-CONTROLS | pp.4–6 |
| P-5 | Are processing steps (XPS fits, GIXRD fits, XRR model, EELS quantification) described? | C-PROCESSING | Figs. 1–3, S1 |
| P-6 | Is the number of samples behind each result stated? | C-STATISTICS | whole |
| P-7 | Does evidence for c-BAs synthesis use independent methods that agree? | C-EVIDENCE | abstract |
| P-8 | Do abstract statements match results? | C-EVIDENCE | abstract |
| P-9 | Do values agree between text, figures and captions? | C-CONSISTENCY | whole |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Eq. (1), mismatch |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2b, 3b, S5 |
| P-12 | XRD: is the phase identified by more than one reflection, against a powder/reference pattern? Benchmark: Bragg's law with the paper's own lattice constants; unverified judgement for the multi-reflection rule. | ad hoc (XRD) | Fig. 2c |
| P-13 | XRD texture: pole figure or ω rocking to get the orientation distribution; symmetry-equivalent peaks. Unverified judgement. | ad hoc (XRD) | Fig. 2d |
| P-14 | XRR: are fitted thickness, density and roughness reported and is the density that of the claimed phase? Benchmark: electron density from the paper's lattice constants. | ad hoc (XRR) | Fig. S1a |
| P-15 | TEM: lattice fringes, FFT or electron diffraction from the film matching c-BAs? Unverified judgement. | ad hoc (TEM) | Figs. 3, S5 |
| P-16 | XPS: are sensitivity factors and reference-crystal calibration described; does BE identify a compound? Benchmark [22] Shard, quantitative XPS (record checked; text not opened, so unverified judgement). | ad hoc (XPS) | Fig. 1 |

Techniques: XPS, AFM, RHEED, GIXRD, XRR, STEM/EDS/EELS. Ad hoc items written for XPS, XRD, XRR, TEM.

## Part B: Reference triage

Record checks with verify_citations.py (DOIs supplied by the reviewer).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 18 Cheng 2025 | prior MBE work; support for "amorphous" and As loss | pp.1, 3 | matches | none seen | high |
| 6 Niyikiza 2025 | upper value of κ | p.1 | matches (10.1016/j.mattod.2025.09.021, Crossref) | none seen | low |
| 13 Lee 2024 | source of 2θ 54.27° | p.4 | matches | none seen | medium |
| 21 Ziyaee 2019 | subarsenide preference at high T | p.3 | matches | none seen | medium |
| 7 Kang 2021 | lattice/interface compatibility with GaAs, GaN | p.1 | matches | none seen | medium |
| 11 Bushick 2020 | heterostructure platform | p.1 | matches | none seen | low |
| 22 Shard 2020 | single-crystal ratio 1.1 / matrix effects | p.3 | matches | none seen | low |
| 24 Singer 1981 | preferential sputtering | p.3 | matches (10.1116/1.570715, Crossref) | none seen | low |

Background, low priority, record matches: 1, 2, 3, 4, 5, 8, 9, 10, 14, 15, 16, 19, 20, 25, 26, 28, 31, 32, 33. Records found by Crossref search: 12, 17, 27, 30. Not checked (no identifier): 23, 29.

Reference 2's printed title ("Environmental footprints of computer chips") differs from the record's title ("The environmental footprint of data centers in the United States"): cosmetic mismatch.

Incomplete citations: ref 6 gives "A. B. Niyikiza et al." with a full title; none are placeholders. Uncited relevant work: none that the review can name with an opened source.
