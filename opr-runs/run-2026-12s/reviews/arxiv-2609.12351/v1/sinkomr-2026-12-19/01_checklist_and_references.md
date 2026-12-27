# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: single-crystal growth with EDX/EPMA, powder XRD, XPS; DFT band structure and topology; DFT+U moments; four-probe resistivity, Hall effect and magnetoresistance; specific heat with a three-term fit; dc and ac magnetometry and MOKE; DAC electrical transport to about 130 GPa with synchrotron XRD; derived quantities (Θ_D, McMillan λ_e-p, m*, T_F, Uemura plot).

Ad hoc items written for: specific heat, Hall effect, magnetometry (spin glass and ferromagnetic impurity), Kondo-type resistivity, DAC transport, DFT+U. Not written for: XPS, EDX mapping and XRD (the paper uses them only for sample characterization; core items P-16 and P-23 cover them), MOKE (single sample, covered by P-7 and P-12).

No user concerns (standard, automated run).

### Core cards

| # | Card item | Where it applies | Source |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is a location stated? | whole paper (no availability statement) | C-AVAILABILITY 1 |
| P-2 | Is the analysis described well enough to repeat (DFT settings, fit ranges, m* formula)? | pp. 4-5, 8; SI | C-AVAILABILITY 2 |
| P-3 | Does each headline quantity (x, Tc, γ, m*, n_e, Hc2) carry an uncertainty and its origin? | Fig. 2c,h,i; p. 10 | C-UNCERTAINTY 1 |
| P-4 | Are uncertainties carried into derived quantities (m*, T_F, λ_e-p, Θ_D)? | pp. 8-9 | C-UNCERTAINTY 2 |
| P-5 | Is calibration described (thermometry, pressure scale, field, geometric factors)? | pp. 6, 10 | C-UNCERTAINTY 3 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. pristine reference run in the same way, empty holder, gasket-only pressure run)? | Figs. 3e-g, 4 | C-CONTROLS 1 |
| P-7 | Is each headline interpretation tested against ordinary alternatives by measurement (not argued)? | Kondo, intrinsic WFM, spin glass, spin-fluctuation pairing, bulk SC | C-CONTROLS 3 |
| P-8 | Is every processing step described and are parameters stated (normalisation of M-H, fit windows, background subtraction)? | Figs. 2g, 3f; pp. 8-9 | C-PROCESSING 1 |
| P-9 | Are unprocessed data shown next to processed ones for the headline results (C/T, raw M-H, raw R(T))? | Figs. 2g, 3e,f | C-PROCESSING 2 |
| P-10 | Do the features survive reasonable changes in processing parameters (fit range for γ, ln T window)? | Fig. 2e,g | C-PROCESSING 3 |
| P-11 | Is each tier-3 claim backed by evidence that excludes ordinary explanations? | headline claims 2, 3, 6, 7, 9 | C-EVIDENCE 1 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | WFM, Kondo coherence, bulk SC | C-EVIDENCE 2 |
| P-13 | Does every conclusion in abstract and discussion trace to a result stated no more strongly? | abstract; pp. 12-13 | C-EVIDENCE 3 |
| P-14 | Does any value lie beyond an established limit or best previous value without comment (γ, Hc2 vs Pauli)? | pp. 8, 10 | C-EVIDENCE 4 |
| P-15 | Are the same samples and values named and shown everywhere (x list; x = 0.09 vs 0.10; Fig. S17)? | whole paper | C-CONSISTENCY 1 |
| P-16 | Can derived numbers be recomputed from stated inputs (Θ_D, λ, m*, T_F, Pauli 1.84 Tc, ratio γ_exp/γ_DFT)? | pp. 4, 8, 10 | C-CONSISTENCY 2 |
| P-17 | Do figures show what the text says, with axes and labels that allow checking? | Figs. 1-4 | C-CONSISTENCY 3 |
| P-18 | Do panels shown as separate measurements show different data? | Figs. 2-4 | C-CONSISTENCY 4 |
| P-19 | Is the number of independent samples per result stated? | whole paper | C-STATISTICS 1 |
| P-20 | Are conclusions based on effect sizes with uncertainties? | Hc2 vs Pauli; m* trend | C-STATISTICS 2 |
| P-21 | Are analysis choices disclosed (onset Tc criterion, fit windows, which crystals shown)? | Fig. 2c,g | C-STATISTICS 3 |
| P-22 | Is scatter in keeping with the measurement (C(T) fits, M-H loops)? | Figs. 2g, 3 | C-STATISTICS 4 |

Dropped: C-CONTROLS item 2 (randomization and blinding), not applicable to a materials-physics measurement; C-STATISTICS item 2 is kept only where a conclusion rests on a small difference (P-20).

### Ad hoc items

| # | Question | Technique | Benchmark |
|---|---|---|---|
| P-23 | Is the Sommerfeld coefficient extracted from a window and with a model that excludes magnetic (spin-glass), nuclear and Schottky contributions, and are the fit uncertainties given? | specific heat, Fig. 2g,h | Prior Fe-doped Rh17S15 heat capacity [C-002]; standard practice, no single verifiable standard (unverified judgement) |
| P-24 | Is γ compared between compounds on a common basis (per mole of the relevant transition-metal atom, or per atom), and is a correct source given for the comparison values? | γ ranking vs LiV2O4 | LiV2O4 γ ≈ 0.42 J/mol K² [C-004] |
| P-25 | Is a one-band formula n = 1/(e R_H) justified for a multiband semimetal with a sign-changing Hall coefficient and a possible anomalous Hall term in magnetic samples? | Hall effect, Fig. 2b,c | Prior Rh17S15 Hall data [C-001, C-008]; textbook (unverified judgement) |
| P-26 | Are carrier-density changes with doping consistent with the electron count expected from the substitution (Fe for Rh)? | Fig. 2c | unit-cell volume and valence counting (calculation) |
| P-27 | For a spin-glass assignment: frequency dependence quantified (Mydosh parameter), plus a second criterion (aging, memory, non-linear susceptibility, or a distinct field dependence of Tf)? | Fig. 3a,b | Binder and Young [C-009] (unverified judgement on content) |
| P-28 | For a claimed intrinsic ferromagnet at ppm-level moment: is the absolute saturation moment compared with what a ferromagnetic impurity (Fe, Rh-Fe, flux or holder contamination) at the ppm level would give, and is a non-magnetic-handling control reported? | Fig. 3e,f,g | Prior Rh17S15 impurity argument [C-001]; Fe saturation magnetisation about 218 emu/g (textbook, unverified judgement) |
| P-29 | Is the ln T resistivity upturn compared with disorder-induced quantum corrections (T^1/2, ln T in 2D) and spin-disorder scattering, over a sufficient temperature range, in samples with a high residual resistivity? | Fig. 2e | Prior Fe-doped Rh17S15 [C-002] |
| P-30 | Is Kondo-lattice coherence supported by more than a resistivity maximum (e.g. scaling with the single-ion Kondo function, Hall, thermopower, optical or ARPES hybridisation gap)? | Fig. 2e,f | Prior heavy-fermion practice; no single standard (unverified judgement) |
| P-31 | Is pressure calibrated on a stated scale, the medium and hydrostaticity stated, and the electrode and gasket materials given? | Fig. 4a | Mao, Xu and Bell 1986 [C-010]; Akahama and Kawamura 2006 [C-011] |
| P-32 | Is superconductivity in the DAC shown to be bulk (ac susceptibility or equivalent), and are the superconducting transitions of gasket and electrode materials and of decomposition products ruled out? | Fig. 4f-h | no verifiable benchmark in this run (unverified judgement) |
| P-33 | Is the claim that a structural transition does not occur backed by diffraction at the pressure and for the sample where transport changes? | Fig. 4, S17 | SI not available |
| P-34 | Is the U used in DFT+U within the range supported for the element (Rh 4d), and is the experimental moment compared with the right quantity (ordered vs effective paramagnetic)? | pp. 12, S17-S18 | Dudarev et al. [ref. 61, C-012]; the effective moment 0.16 µB/Rh from [C-001] |
| P-35 | Is the McMillan λ_e-p computed from Tc independent of what it is used to explain? | Eq. 3, Fig. 2i | McMillan [C-013] |

## Part B: Reference triage

Record check: `verify_citations.py` on the 60 references that carry a DOI (list built from the reference list). Result: 58 match; 2 mismatch in the author-name form only. [43] the printed first author "Xiao-Wen, J." is the given name followed by the family name (record: Jia); [56] "I., A. V." for V. I. Anisimov. DOIs resolve to the right works. No correction, retraction or expression of concern was reported for any record. References 6, 32, 60 are books with no identifier (not checked).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Xu et al., Phys. Rev. B 111, L161113 (2025) | source of pristine weak ferromagnetism, Curie-Weiss moment, pristine pressure data; basis of "intrinsic" argument | pp. 3-4, 9, 10, 12 | matches (arXiv v1 2502.12416 opened) | none | high |
| [46] Kondo et al., PRL 78, 3729 (1997) | sole source of the LiV2O4 γ = 420 mJ/mol K² used for the ranking | p. 8 | matches | none | high |
| [45] Nie et al., PRB 111, 174505 (2025) | γ of the pristine compound; "previously reported values" | pp. 8 | matches (arXiv 2405.08633 opened) | none | medium |
| [18] Naren et al., PRL 100, 026404 (2008) | γ and Hc2 of pristine, strong-correlation context | pp. 3, 8 | matches | none | medium |
| [9] Nakatsuji et al., PRL 90, 137202 (2003) | one of the d-electron heavy-fermion comparators (also [7, 8]) | pp. 2, 8 | matches | none | medium |
| [17] Kim et al., Commun. Mater. 5, 17 (2024) | natural-mineral status; nodal pairing; effect of disorder | p. 3 | matches | none | medium |
| [61-63] Dudarev; Feiner; Kisan | cited together for the DFT+U moment result | p. 12 | match (62 title concerns cuprates) | none | medium |
| [47] McMillan 1968 | basis of eq. 3 | p. 8 | matches | none | medium |
| [48, 49] Shibauchi; Uemura | T_F and Uemura plot | p. 8 | match | none | medium |
| [50] Binder and Young 1986 | spin-glass fingerprints | p. 9 | matches | none | medium |
| [34-37, 30-33, 38-44] | Kondo magnetoresistance and resistivity-upturn background | p. 7 | match except [43] (author name form) | none | low |
| [14, 15, 64] Ye; Wakefield; Crispino | comparison materials | pp. 3, 12-13 | match | none | low |
| [20-24, 28] | prior Rh17S15 work and structure | pp. 2-3 | match | none | low |

Background references (all other entries: [1-5, 7, 8, 10-13, 16, 20-29, 30-44 except as above, 51-60]) were record-checked together; those not named above match, except [43] and [56] (author-name form), and carry no notice. Books [6, 32, 60] not checked.

### Incomplete or placeholder citations

- "As depicted in Fig. S17 61-63" (p. 12): Fig. S17 is also cited (p. 10) for the synchrotron XRD; one of the two references is mis-numbered.
- Eq. 4 is cited to [48, 49]; the formula as printed is garbled in the PDF text layer (renders correctly in the figure image).
- The m* formula is not written out; it is cited as "19,24,45".
- [43] and [56] have the author name in the wrong order.

### Relevant work not cited

- H. R. Naren, A. Thamizhavel and S. Ramakrishnan, "Effect of chemical substitution in Rh17S15", arXiv:1011.4746 (2010/2011), opened in full [C-002]. It studies Fe, Pd, Ir and Ni on the Rh site and Se on the S site, reports spin-glass formation with Fe (ac susceptibility frequency dependence, ZFC/FC) and a resistivity minimum attributed to disorder, and a γ of 223 mJ/mol K² in an Fe-doped sample. The paper under review cites the same group's other Rh17S15 papers [18, 22] but not this one, although it bears directly on the Fe-substitution, spin-glass, resistivity-upturn and γ results.

## Reading list for Phase 4

[19] (high), [46] (high), [17] (headline support), [62] (record oddity), [9] and [45] (comparison sources), [18] (abstract level), and the uncited Naren et al. 2011 paper [C-002].
