# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: pulsed four-terminal I-V transport with magnetic preparation; micromagnetic simulation with stray-field reconstruction; magnetometry and MFM. Ad hoc items are written for the first two. All seven core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 15 |
| P-2 | Is the analysis and code described well enough to repeat? | C-AVAILABILITY | SI |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 4, 5 |
| P-4 | Are uncertainties and model assumptions carried into derived quantities? | C-UNCERTAINTY | p. 9-10 |
| P-5 | Are instruments and fields calibrated or zeroed? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 4, 5 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-8 | Is every processing step (criterion, extraction of Ic) described? | C-PROCESSING | Fig. 4 |
| P-9 | Do conclusions survive other processing choices (criterion)? | C-PROCESSING | Fig. 4 |
| P-10 | Is evidence in proportion to tier and conclusions matched to results? | C-EVIDENCE | Abstract |
| P-11 | Is more than one independent line of evidence offered for the mechanism? | C-EVIDENCE | Discussion |
| P-12 | Do samples and values agree everywhere? | C-CONSISTENCY | throughout |
| P-13 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | pp. 4-10 |
| P-14 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 1-5 |
| P-15 | Is the number of devices stated and shown? | C-STATISTICS | p. 14 |
| P-16 | Is the choice of the data shown explained? | C-STATISTICS | Figs. 4, 5 |
| P-17 | Is the efficiency shown against voltage criterion, or for switching currents too? Unverified judgement (no benchmark source checked). | ad hoc (transport) | Fig. 4 |
| P-18 | Is the edge-barrier / Meissner-current mechanism for uniformly in-plane magnetized films addressed? Benchmarks: Hou et al. (C-001), Gutfreund et al. (C-017). | ad hoc (transport) | Discussion |
| P-19 | Is a magnetization-controlled interface diode effect excluded? Benchmark: Narita et al. (C-016). | ad hoc (transport) | Discussion |
| P-20 | Is the depairing-current estimate applied within its form? Benchmark: Clem and Kogan (C-010). | ad hoc (transport) | p. 9 |
| P-21 | Are field profiles from the simulation consistent with magnetostatics and compared with measurement? Unverified judgement. | ad hoc (micromagnetics) | Fig. 2 |

Protection against expectation (blinding) was dropped as not applying to this kind of measurement.

## Part B: Reference triage

Records of all 26 main-text references and SI items S2 and S6 were checked by DOI: all match. No notice was reported by the lookup. Reference 26's DOI is broken across a line in the PDF; the rejoined DOI matches.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] Carapella 2010 | theoretical basis of the mechanism; comparison | pp. 2, 6, 11-13 | matches | high |
| [7] Hou 2023 | comparison (65%, 21%) | pp. 2, 13 | matches | high |
| [9] Touitou 2004 | source of a number | p. 2 | matches | medium |
| [10] Papon 2008 | source of numbers | p. 2 | matches | medium |
| [11] Carapella 2009 | precedent | p. 2 | matches | medium |
| [12] Zapata 2026 | benchmark (40%) | p. 3 | matches | medium |
| [13] Li 2026 | benchmark (54%) | p. 3 | matches | medium |
| [14] Haberkorn 2022 | source of ρ, D, Tc | pp. 3, 9, 12, 14 | matches | high |
| [15] Álvarez 2016 | 40 nm stripe onset; simulation parameters | pp. 3, 4, 14 | matches | high |
| [16] Voltan 2016 | Py stripe onset | p. 3 | matches | medium |
| [20] Bobba 2014 | nucleation argument | pp. 6, 12 | matches | medium |
| [22] Aladyshkin 2010 | precedent for vortex-free channels | p. 7 | matches | medium |
| [23] Dobrovolskiy 2019 | precedent for guiding | p. 8 | matches | medium |
| [24] Clem and Kogan 2012 | basis of depairing estimate | p. 9 | matches | high |
| [26] Dobrovolskiy 2020 | edge-barrier field scale | p. 12 | matches | medium |

Background, low priority, records match: [1], [2], [3], [4], [5], [8], [17], [18], [19], [21], [25].

Incomplete or placeholder citations: none. The value "≈ 700 emu/cm3 in Py" (p. 3) is given without a source.

Relevant work not cited (verified in Phase 4):
- Narita et al., field-free diode effect controlled by in-plane magnetization in superconductor/ferromagnet multilayers (arXiv:2206.00483): an alternative mechanism with the same symmetry.
- Gutfreund et al., imaging of the superconducting vortex diode in Nb/EuS (arXiv:2301.07121): direct precedent for edge-controlled entry from in-plane remanence without stripe domains.
