# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply):
- P-1 (C-AVAILABILITY) Are data and every cited supplementary item available? Whole paper.
- P-2 (C-UNCERTAINTY) Do lattice parameters, angles, displacements, polarization, bandgap, Ec and Ue carry calibration and uncertainties? Figs 2-5.
- P-3 (C-CONTROLS) Are there controls: unthinned or bulk region, bare substrate, non-ferroelectric film, SHG reference? Figs 2-4, S14.
- P-4 (C-PROCESSING) Are scan distortion, tilt, EELS subtraction and fitting choices stated and tested? Figs 2, 3.
- P-5 (C-EVIDENCE) Is the evidence in proportion to a new antiferroelectric and a record energy density? Abstract, conclusion.
- P-6 (C-CONSISTENCY) Do numbers agree between text, figures and supplement? Throughout.
- P-7 (C-STATISTICS) How many regions, lamellae and films were measured? Figs 2-4.

Techniques and ad hoc items (written for HAADF/ABF-STEM metrology, PFM, SHG, DFT slabs, antiferroelectric energy storage):
- P-8 (ad hoc) Are STEM lattice parameters and angles corrected for drift and scan distortion? Benchmark: Jones & Nellist, Microsc. Microanal. 2013, doi:10.1017/S1431927613001402.
- P-9 (ad hoc) Is specimen/beam mistilt excluded as a source of apparent column shifts? Benchmark: Zhou et al., Ultramicroscopy 2016, doi:10.1016/j.ultramic.2015.10.008.
- P-10 (ad hoc) Are PFM hysteresis and written contrast separated from electrostatics and charge injection? Benchmark: Balke et al., ACS Nano 2015, doi:10.1021/acsnano.5b02227; Vasudevan et al., arXiv:1701.01128.
- P-11 (ad hoc) Is antiferroelectricity shown by a field-induced polar phase with a double loop? Benchmark: the conventional criterion as stated in Tolédano & Guennou, arXiv:1601.05687 (which also proposes a symmetry-based definition allowing a latent loop).
- P-12 (ad hoc) Is the SHG signal shown to be bulk second-harmonic (power law, spectrum, centrosymmetric reference, symmetry fit)? Benchmark: none opened; unverified judgement.
- P-13 (ad hoc) Is the DFT stability crossover compared with the experimental thickness, with terminations stated? Benchmark: none; unverified judgement.

No core card was dropped.

## Part B: Reference triage

Record check: verify_citations.py on the 54 references with DOIs: all records match as cited except [41] (first-author string "L.-M. Wang" against "Li-Mo Wang"; the venue printed as "Microelectronics 36 (2006) 702" is the 25th International Conference on Microelectronics). No retraction or correction notice was reported. [32] has no identifier in the parsed list (not checked). [4] and [22] are the same work listed twice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 18 (Chen 2025) | prior DyScO3 result; basis of the size-effect mechanism | pp. 4, 6, 10 | matches | high |
| 41 (Wang 2006) | source of the Eb formula | p. 12 | mismatch (see above) | high |
| 37 (Nelson 2011) | basis of the 2.5 polarization coefficient | p. 10 | matches | high |
| 38 (Wei 2017) | source of PbTiO3 c/a and P used for 65.4 | p. 10 | matches | high |
| 42 (Yao 2023) | PbZrO3 transition slope used to build P-E | p. 12 | matches | high |
| 24 (Xu 2023) | analogy for size-induced AFE-FE | p. 4 | matches | medium |
| 11 (Mani 2015) | chemical doping window (as cited) / size effect | pp. 3, 4 | matches | medium |
| 15 (Liferovich 2004) | structural motifs of RScO3 | pp. 4, S12 | matches | medium |
| 49 (Wei 2025) | cited for size-induced AFD-FD in LaAlO3 | p. 14 | matches | medium |
| 14 (Yang 2025) | comparison value PZH-LS | pp. 3, 13 | matches | low |
| 48 (Liu 2025) | comparison value (Al,Sc,B)N | p. 13 | matches | low |

Background, low priority, records match: 1-10, 12-13, 16-17, 19-23, 25-31, 33-36, 39-40, 43-47, 50-56.

Incomplete citations: none as placeholders. Figures S15 and S16 are cited and do not exist.

Relevant work not cited: Tolédano & Guennou (arXiv:1601.05687), on what an antiferroelectric transition requires, since the paper's central label rests on that definition.
