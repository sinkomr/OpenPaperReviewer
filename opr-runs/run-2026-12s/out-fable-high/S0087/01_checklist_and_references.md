# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (`C-AVAILABILITY`, `C-UNCERTAINTY`, `C-CONTROLS`, `C-PROCESSING`, `C-EVIDENCE`, `C-CONSISTENCY`, `C-STATISTICS`); no user concerns (standard review); ad hoc items for the techniques the headline rests on.

Dropped core-card items: `C-CONTROLS` item 2 (randomisation and blinding) and `C-STATISTICS` item 2 (effect sizes against significance thresholds). The paper reports instrument-recorded measurements on a small set of crystals and uses no significance tests, so neither question has an object here. The choice of which crystals and curves to show is covered by P-19.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis (fits, DFT) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Eq. 1 to 4; DFT, Z2, DFT+U (p. 5, 12) |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | x, Tc, n_e, γ, m*, Θ_D, λ, T_F, Hc2(0), Tf, pressures |
| P-4 | Are uncertainties carried into derived quantities (m*, T_F, λ, Hc2(0))? | C-UNCERTAINTY 2 | Fig. 2h to 2j; Fig. 4g |
| P-5 | Is the calibration of each instrument described (EDX/EPMA standards, thermometry, pressure gauge, magnetometer background)? | C-UNCERTAINTY 3 | Experimental Section (not available) |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | ferromagnetism (impurity-free reference, non-magnetic dopant); Kondo upturn (non-magnetic dopant); MOKE (reference sample) |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | impurity ferromagnetism; magnetic specific heat; disorder-driven upturn; second phase under pressure |
| P-8 | Is every step between raw data and plotted result described (offsets, normalisation, background subtraction, "×10" scaling, fits)? | C-PROCESSING 1 | Fig. 2a, 2d, 2g, 3e, 3f, 4b to 4k |
| P-9 | Are unprocessed data shown for the results that carry the headline? | C-PROCESSING 2 | Fig. 3f (normalised M); Fig. 2g (C not C/T); Fig. 3e (after any background removal) |
| P-10 | Do the features survive reasonable changes of processing (fit range for γ; extrapolation model for Hc2)? | C-PROCESSING 3 | Fig. 2g, 2h; Fig. 4g |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | intrinsic ferromagnetism; "second only to" LiV2O4; spin-fluctuation pairing |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | heavy masses (C only, with Hall); bulk superconductivity under pressure (R only) |
| P-13 | Does each conclusion in the abstract correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract against Results |
| P-14 | Does any value lie beyond an established limit or far beyond values reported by others, and is that addressed? | C-EVIDENCE 4 | γ = 312 mJ mol^-1 K^-2; m* = 45 m0; Hc2(0) above the Pauli limit; U = 6 eV |
| P-15 | Are the same samples, compositions and values given everywhere? | C-CONSISTENCY 1 | x = 0.09 or 0.10; pressures 85.57/85.75, 121.91/121.92; "x ≤ 0.67"; Fig. S17 |
| P-16 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | n_e from Fig. 2b; m*, T_F; λ; Pauli limit; γ ratios |
| P-17 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Fig. 2d, 2g, 2j, 3f, 3g, 4e |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b (four coincident Hall curves); Fig. 4c and 4k; Fig. 1g |
| P-19 | Is the number of independent samples stated for each result, and how the shown ones were chosen? | C-STATISTICS 1, 3 | every measurement; pressure runs |
| P-20 | Were data exclusions, fit ranges and shown examples disclosed? | C-STATISTICS 3 | heat-capacity fit ranges; pressure points |
| P-21 | Is the scatter of the data what the measurement should give? | C-STATISTICS 4 | Fig. 1g XRD; Fig. 2h error bars; Fig. 4 phase diagrams |

### Techniques the paper uses

Self-flux crystal growth; EDX, EPMA, XPS, powder XRD; DFT band structure, Wannier-charge-centre Z2 calculation, symmetry indicators, DFT+U; four-probe resistivity, Hall effect and magnetoresistance; relaxation heat capacity with polynomial fits; dc magnetisation (ZFC/FC, M-H), ac susceptibility, MOKE; diamond-anvil-cell resistance, Hall, MR, critical field and I-V to 131 GPa; synchrotron XRD under pressure (Supplementary Information only).

Ad hoc items were written for heat capacity, Hall analysis, magnetometry of a weak ferromagnetic signal, spin-glass identification, the resistivity upturn, the Z2 calculation, the critical-field comparison and high-pressure superconductivity. None was written for XPS, EDX/EPMA or crystal growth, which the headline does not turn on beyond what the core items ask.

### Ad hoc items

| Item | Question | Benchmark | Where it applies |
|---|---|---|---|
| P-22 | In samples that freeze magnetically, is the magnetic contribution to C separated before the T-linear coefficient is called electronic, and does the fit follow the data over its range? | [C-003]: an earlier Fe-substituted Rh17S15 sample showed C/T linear in T^2 only above 14 K, with entropy loss below 6 K assigned to spin freezing | Fig. 2g, 2h; γ(x) |
| P-23 | In a metal with electron and hole pockets, is 1/(eR_H) used as a carrier density, and are quantities derived from it treated as model-dependent? | [C-002]: Rh17S15 has electron-like and hole-like pockets and a sign-changing Hall coefficient | Fig. 2b, 2c, 2h, 2j |
| P-24 | For a weak ferromagnetic signal, is the saturated moment given per formula unit and compared with what a trace of a ferromagnetic impurity would give, and was the impurity content measured at that level? | [C-009] for the magnetisation of iron used in the conversion; the practice itself is unverified judgement | Fig. 3e, 3f; p. 9 |
| P-25 | Is spin-glass freezing told apart from cluster or blocking behaviour (frequency shift per decade quantified, more than one composition, dynamic scaling or ageing)? | [C-011] (abstract only: canonical behaviour is characterised by several experimental properties together); the numerical ranges are unverified judgement | Fig. 3a, 3b |
| P-26 | Is the low-temperature resistivity upturn tested against disorder-driven forms and against samples with non-magnetic dopants before it is assigned to Kondo scattering? | [C-003]: resistivity minima of the same kind in Pd-, Ir-, Se- and Ni-substituted Rh17S15, described there with a −T^0.5 term | Fig. 2e; p. 6, 7 |
| P-27 | Are Z2 indices computed for a band manifold that is gapped on every time-reversal-invariant plane, and do the weak indices respect the crystal symmetry? | [C-008]: the weak indices are Miller indices of a reciprocal-lattice vector | p. 5; Fig. 1b, 1d |
| P-28 | Does a comparison with the Pauli limit rest on measured fields or on an extrapolation, and is spin-orbit scattering considered? | [C-010] (abstract): spin-orbit scattering counteracts paramagnetic limiting | Fig. 4g; p. 10 |
| P-29 | Under pressure, is a superconducting volume shown (magnetic screening), is the structure followed through the onset pressure on the same composition, and are the pressure medium and gauge stated? | unverified judgement (no benchmark source opened) | Fig. 4; p. 10 |

## Part B: Reference triage

Record check: the 61 references with a DOI were looked up with `verify_citations.py` (Crossref). 59 match on first author, year and title. Two mismatch on the first author only: [43] is printed "Xiao-Wen, J." where the record gives Jia (X.-W. Jia), and [56] is printed "I., A. V." where the record gives Anisimov (V. I. Anisimov); in both the given name and family name are interchanged. No record carries a correction, retraction or expression of concern in the lookup output. [6], [32] and [60] are books without a DOI: not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Xu et al., PRB 111, L161113 (2025) | sole outside support for weak ferromagnetism of the parent and for its reentrant superconductivity; source of the m* method | p. 3, 4, 8, 9, 10 | matches | none | high |
| [22] Naren et al., SUST 24, 105015 (2011) | source of γ, of the "3-5 times" band comparison, of Hc2 against the Pauli limit | p. 3 | matches | none | high |
| [46] Kondo et al., PRL 78, 3729 (1997) | source of the benchmark number γ = 420 mJ mol^-1 K^-2 for LiV2O4 | p. 8, 11 | matches | none | high |
| [8] Okamoto et al., JPSJ 79, 093712 (2010); [9] Nakatsuji et al., PRL 90, 137202 (2003); [7] Hopkinson and Coleman | comparison set for "remarkably large among d-electron based materials" | p. 3, 8 | match | none | medium ([8] read for the ranking) |
| [17] Kim et al., Commun. Mater. 5, 17 (2024) | miassite as a natural superconductor | p. 3 | matches | none | medium |
| [45] Nie et al., PRB 111, 174505 (2025); [18] Naren et al., PRL 100, 026404 (2008); [24] Koyama et al. | previously reported γ; m* method | p. 3, 8 | match | none | medium ([45] read) |
| [29] Vergniory et al., Science 376, eabg9094 (2022) | theoretical basis of the "enforced semimetal" classification | p. 5 | matches | none | medium |
| [47] McMillan (1968) | basis of λ_e-p | p. 8 | matches | none | medium |
| [48] Shibauchi et al. (2014); [49] Uemura et al. (1989) | basis of T_F and of the Uemura plot | p. 8 | match | none | medium |
| [50] Binder and Young (1986) | "hallmark feature of spin glass states" | p. 9 | matches | none | medium |
| [30] to [44] | Kondo scattering, negative MR, coherence in Kondo lattices | p. 6, 7 | match, except [43] first author | none | medium as a group |
| [14] Ye et al. (2024); [15] Wakefield et al. (2023); [64] Crispino et al. (2025) | analogies for d-electron heavy fermions | p. 3, 11, 13 | match | none | low |
| [61] to [63] | DFT+U method | p. 12 | match | none | low |

All other references ([1] to [6], [10] to [13], [16], [20], [21], [23], [25] to [28], [51] to [60]) are background, low priority; records match except [56] (first author, above); [6], [32], [60] not checked.

### Incomplete or placeholder citations

None in the reference list. In the text, "Fig. S17" is cited for two different things (p. 10 and p. 12), and the sentence on p. 6 ends "(x = 0.48). ." with a stray full stop.

### Relevant work not cited

- H. R. Naren, A. Thamizhavel and S. Ramakrishnan, "Effect of chemical substitution in Rh17S15", arXiv:1011.4746 [C-003]. It reports Fe, Pd, Ir, Ni and Se substitution in Rh17S15: loss of superconductivity down to 1.5 K with Fe, spin-glass freezing in the Fe-substituted sample, a T-linear specific-heat coefficient of 223 mJ mol^-1 K^-2 from a fit above 14 K, and resistivity minima in samples with non-magnetic dopants that it assigns to disorder. A reader would expect it because the introduction states what "is not evident from previous studies" about doping Rh17S15, and because it bears on the Kondo reading of the resistivity minimum and on the origin of the enhanced γ.
