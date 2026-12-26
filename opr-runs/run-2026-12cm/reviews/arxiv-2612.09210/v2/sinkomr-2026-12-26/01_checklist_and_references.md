# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: wet-chemical synthesis, STEM/EELS, XANES, Raman, four-probe transport with model fit, DFT. Ad hoc items were written for STEM/EELS, XANES, Raman, transport fitting and DFT.

- P-1 (C-EVIDENCE): Do headline claims have more than one independent line of evidence, per material?
- P-2 (C-EVIDENCE): Is each conclusion stated no more strongly than its result?
- P-3 (C-CONTROLS): Is there a control for the metal iodide signal (rGO reference; precursor salt without HI)?
- P-4 (C-CONTROLS): Are ordinary alternatives (post-synthesis heating, beam effects, residual precursor, oxides, iodine species) tested?
- P-5 (C-CONSISTENCY): Same samples and values everywhere?
- P-6 (C-CONSISTENCY): Do figures show what the text says?
- P-7 (C-STATISTICS): Are sample sizes and replicate batches stated?
- P-8 (C-STATISTICS): Are "typical" and "almost invariably" statements backed by counts?
- P-9 (C-UNCERTAINTY): Do quantities carry uncertainties and calibrations?
- P-10 (C-PROCESSING): Are processing steps (EELS background, spectrum averaging, fits) described?
- P-11 (C-AVAILABILITY): Are data and code available?
- P-12 (ad hoc, STEM/EELS): Are structure assignments tested against image simulation or diffraction, and is composition quantified? Benchmark: Wang et al., ACS Nano 2026, doi:10.1021/acsnano.5c19196 (compares graphene-encapsulated diiodide images with simulations).
- P-13 (ad hoc, XANES): Is each L-edge spectrum compared with measured iodide, chloride and oxide references on a calibrated energy scale? Benchmarks: Pathiraja et al., doi:10.1103/jdxn-5lw4 (CrCl3, CrBr3, CrI3); Çaha et al., doi:10.1038/s42004-025-01550-x.
- P-14 (ad hoc, Raman): Are sample peaks separated from polyiodide peaks by a reference? Benchmark: Chen et al., doi:10.1038/s41467-025-56621-3.
- P-15 (ad hoc, transport): Are fit parameters identifiable over the measured range, with uncertainties? Benchmark: unverified judgement (no source opened).
- P-16 (ad hoc, DFT): Do the magnetic configurations used match the predicted ground states, and is a graphene-only reference given? Benchmark: the paper's own Table 1; otherwise unverified judgement.

No core card was dropped. The image-duplication item was checked by eye on Figs. 2 and 4 only.

## Part B: Reference triage

Record check by `verify_citations.py` on 51 references with DOIs: all 51 match. Notices: [25] has a correction (doi:10.1039/d3ma90086j); [30] carries a correction notice on the record (listed under its own DOI, doi:10.1103/physrevx.14.031007). [16], [37], [39], [44], [51] were not in that run; [16] resolves to doi:10.1016/j.carbon.2017.09.054 and [37] to doi:10.1038/s41467-025-56621-3 (Crossref), both matching.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [14] | prior CuI result; method origin | Intro, Sec. 2, 3.1 | matches | high |
| [19], [20] | CrI3 XANES benchmark | Sec. 3.2 | matches | high |
| [18] | CrI3 XANES benchmark | Sec. 3.2 | matches | high |
| [28] | octahedral Co2+ assignment | Sec. 3.2, S1.5 | matches | high |
| [29] | CoI2 versus CoO | Sec. 3.2, S1.5 | matches | medium |
| [30]-[32] | NiI2 XANES | Sec. 3.2 | matches ([30] notice) | medium |
| [33], [34] | CuI XANES | Sec. 3.2 | matches | medium |
| [35] | Raman of metal iodides | Sec. 3.3 | matches | medium |
| [37] | AgI Raman and iodine | Sec. 3.3 | matches | medium |
| [3] | pores in encapsulated iodides | Sec. 3.1 | matches | medium |
| [16] | GO interlayer contraction | Sec. 2 | matches | medium |
| [38] | transport model | Sec. 5 | matches | medium |

Background, low priority: [1], [2], [4]-[13], [15], [17], [21]-[27], [31], [36], [39]-[56].

No placeholder citations. Relevant uncited work: none named.
