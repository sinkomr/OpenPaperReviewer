# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: DC magnetron sputtering on polyimide; bending strain by molds (post-deposition bending and pre-strained deposition); SEM, AFM; EDXS composition; longitudinal MOKE microscopy; SQUID-VSM magnetometry; anisotropy and magnetostriction extraction; DFT+U (VASP) with strain; phonons; a two-sublattice Landau model. Ad hoc items were written for the four the headline rests on: magnetometry of Ms under strain, anisotropy/magnetostriction extraction on flexible substrates, EDXS composition of a thin film, and DFT+U of strained magnetic alloys.

Core-card items dropped: C-CONTROLS 2 (randomization and blinding; not a practice in this kind of thin-film measurement, and nothing in the paper turns on it); C-STATISTICS 2 (significance thresholds; the paper uses none).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code or enough detail to redo the analysis available (Ms, Ku, λ extraction; DFT inputs)? | C-AVAILABILITY 2 | SM S7, S8; p. 2 |
| P-3 | Does each reported quantity (Ms, Ku, λ, composition, strain, Mr/Ms) carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Figs. 3, 4; S5 |
| P-4 | Are uncertainties carried into derived quantities (Ms from moment and volume; Ku from Hs and Ms; λ from Ku and σ)? | C-UNCERTAINTY 2 | Fig. 4; SM S8 |
| P-5 | Is calibration described (SQUID moment, film volume, EDXS quantification, strain from mold radius)? | C-UNCERTAINTY 3 | p. 2; SM S2, S4, S7 |
| P-6 | Is there a comparison in which the claimed effect should be absent (a stoichiometric Co2FeAl film; an unstrained repeat; the same film before and after strain)? | C-CONTROLS 1 | Fig. 4(a) |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | Fig. 4(a); pp. 4–6 |
| P-8 | Is every step from raw data to the plotted Ms, Ku and λ described (substrate subtraction, definition of Hs, normalisation of MOKE loops)? | C-PROCESSING 1 | SM S7, S8; Figs. 2, 4 |
| P-9 | Are unprocessed data shown for the headline results (raw moment loops for all seven strain states)? | C-PROCESSING 2 | Fig. S8 |
| P-10 | Do the results survive reasonable changes in processing (choice of Hs, of saturation window)? | C-PROCESSING 3 | Fig. 4(b,c) |
| P-11 | For the tier-3 claims (Ms inversion; its electronic origin), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Fig. 4(a); Fig. 5; Table I |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each conclusion in the abstract and summary correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; summary |
| P-14 | Does any value lie beyond an established limit or far from values reported by others (Ms for a 53 at.% Al alloy; the strain sensitivity of Ms), and is this addressed? | C-EVIDENCE 4 | Fig. 4(a) |
| P-15 | Are the same samples, compositions and values given everywhere (composition; ν; strain sign convention; Mr/Ms; total moments)? | C-CONSISTENCY 1 | whole paper and SM |
| P-16 | Can derived numbers be recomputed (λ from Fig. 4c; σ from ε; Ku from Hs and Ms; total moment from Table I)? | C-CONSISTENCY 2 | Fig. 4; Table I; Fig. 5 |
| P-17 | Does each figure show what the text says, with axes and units that allow a check? | C-CONSISTENCY 3 | Figs. 2–5, S8 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2, S6, S8 |
| P-19 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | Fig. 4 |
| P-20 | Are the choices of which loops and samples to show disclosed ("representative" loops)? | C-STATISTICS 3 | p. 2; SM S5 |
| P-21 | Is the scatter what the measurement should give (smoothness of Ms and Ku against strain with one point per strain)? | C-STATISTICS 4 | Fig. 4 |
| P-22 | Ad hoc, magnetometry under strain: is Ms compared on the same film with and without strain, or, if on different films, are thickness, area and composition of each film measured? Benchmark: the bending study of Co2FeAl on Kapton that the paper cites as [47] measures one film at several bending radii and uses a single Ms for all stress states [C-001]. | ad hoc | Fig. 4(a); SM Table S1 |
| P-23 | Ad hoc, magnetoelastic anisotropy: is the strain-induced in-plane anisotropy field taken from in-plane data (hard-axis loop or resonance) and does it grow linearly with stress with slope 3λ/Ms, as in [C-001]? | ad hoc | Fig. 4(b,c); SM S8 |
| P-24 | Ad hoc, size of the effect: how does the measured relative change of Ms per unit strain compare with calculated values for Co2FeAl in the paper's own reference [24] [C-003]? | ad hoc | Fig. 4(a) |
| P-25 | Ad hoc, out-of-plane loops: does the out-of-plane saturation field of a continuous film equal about µ0Ms, as thin-film shape anisotropy requires? Benchmark: textbook magnetostatics; no source was opened for it in this run, so this item is unverified judgement. | ad hoc | Fig. S8 |
| P-26 | Ad hoc, EDXS of a buried 25 nm layer: are beam energy, the lines used, peak overlaps (Al K beside Ta M or Si K near 1.7 keV) and a standard or uncertainty reported? No benchmark source was opened; unverified judgement. | ad hoc | Fig. S5 |
| P-27 | Ad hoc, DFT+U for a magnetic intermetallic: are competing magnetic solutions compared in total energy at each strain, and is the sensitivity to U shown? Benchmark: the DFT study of Co2XAl the paper cites as [48] reports that adding U changes the magnetostriction by about half [C-002]. | ad hoc | Table I; Fig. 5; p. 2 |
| P-28 | Ad hoc, model against sample: does the magnetization implied by the model cell match the measured one? Benchmark for the upper bound of moment per transition-metal atom in Fe–Co alloys: [C-006]. | ad hoc | Fig. 4(a); Fig. 5(b) |

## Part B: Reference triage

Record check: the paper's 47 references with a DOI in its bibliography file were run through `verify_citations.py` once (43 matched; see below for the others). Reference [27] is the Supplemental Material.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Ahmad, Srivastava, Das, J. Phys.: Condens. Matter 32, 415606 (2020) | One of three supports for the "conventional" trend against which the result is called unconventional | pp. 1, 3 | matches | none found | high |
| [25] Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) | As [24] | pp. 1, 3 | matches | none found | high |
| [26] Oh, Kim, Ha, npj Spintronics 4, 3 (2026) | As [24] | pp. 1, 3 | matches | none found | high |
| [47] Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) | Comparison value for λ; source of E_f and ν in the SM | p. 3; SM S2 | matches | none found | high |
| [48] Mahfouzi, Carman, Kioussis, Phys. Rev. B 102, 094401 (2020) | Comparison value for λ; source of E_f and ν in the SM | p. 3; SM S2 | matches | none found | medium |
| [30] Tang et al., Appl. Phys. Lett. 105, 103504 (2014) | Basis of the magnetoelastic energy expression and stress formula | pp. 2, 3; SM S2 | matches | none found | medium |
| [41] Cullity and Graham, Introduction to Magnetic Materials | Basis of E_ME = 3/2 λσ sin²θ | p. 3; SM S5 | mismatch: year printed 2011, registry record 2008 (second edition is dated 2009 in print); no volume or publisher printed | none found | low |
| [37] Dudarev et al., Phys. Rev. B 57, 1505 (1998) | Basis of the DFT+U scheme | p. 2 | matches | none found | low |
| [38] Nawa and Miura, RSC Adv. 9, 30462 (2019) | Justifies the U values | p. 2 | not checked by the script on the first pass (HTTP 429), matched on the second | none found | medium |
| [39] Capdevila-Cortada et al., ACS Catal. 6, 8370 (2016) | Justifies the U values | p. 2 | matches (title: "Performance of DFT+U Approaches in the Study of Catalytic Materials") | none found | low |
| [40] Şaşıoğlu et al., Phys. Rev. B 88, 134402 (2013) | Justifies the U values | p. 2 | matches (the script's first-author mismatch is an encoding difference in the name) | none found | medium |
| [42]–[46] | Support for "strain alters hybridization and exchange" (Co-doped WS2, Co2FeSi films, Al-doped WS2, a spintronics review, cobalt ferrite) | p. 3 | [42], [44], [46] match; [43] mismatch: printed "Adv. Electron. Mater. 31, 2007211 (2021)", record is Advanced Functional Materials 31, 2007211; [45] matches as printed (J. Magn. Magn. Mater. 509, 166711), but the DOI in the bibliography file is that of [47] | none found | low |
| [21]–[23] | Background on inverse-Heusler Fe2CoAl | p. 1 | match | none found | low |
| [32]–[36] | DFT code and functional; [36] is the PBEsol paper, cited for PBE | p. 2 | match | none found | low |

All other references ([1]–[20], [28], [29], [31]) are background, low priority: records match, except [9] (Zhao et al., ACS Nano 12, 7167 (2018)), for which the DOI in the bibliography file (10.1021/acsnano.8b03153) has no registry record; not pursued, since nothing leans on it.

### Incomplete or placeholder citations

- [27] "Supplemental material" has no location; it was found in the arXiv source package.
- [41] is printed with a year and a DOI only.
- "Table I in SM" (p. 4) does not exist in the SM.

### Relevant work not cited

None named: no specific uncited source was opened in this run that a reader would need.
