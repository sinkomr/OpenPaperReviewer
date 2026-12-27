# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (i) ARPES (soft x-ray / VUV, Scienta DA30); (ii) Ce 4d→4f resonant ARPES; (iii) DFT slab and bulk calculations (VASP, WannierTools; Ce 4f in the core); (iv) temperature-dependent ROI analysis of spectral weight. Ad hoc items were written for (i), (ii), (iii) and (iv), as P-23 to P-27 (five items, each technique's practice grouped by theme). No tag `user` items: standard review, no concerns.

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | whole paper; no statement given |
| P-2 | Is the analysis described well enough to repeat (ROIs, offsets, smoothing)? | C-AVAILABILITY 2 | Figs. 1–4; Methods |
| P-3 | Does each reported quantity (E_D, the 90 K scale, ROI ratios) carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | p. 3 (E_D), Fig. 4d |
| P-4 | Are uncertainties carried into derived quantities (ROI ratios, normalisation to 180 K)? | C-UNCERTAINTY 2 | Fig. 4d |
| P-5 | Is calibration described (energy/angle resolution, E_F, temperature at the sample, photon energy)? | C-UNCERTAINTY 3 | Methods p. 2 |
| P-6 | Is there a control in which the effect is absent, shown to be absent? (As1 termination, reference ROI) | C-CONTROLS 1 | Figs. 3a,b, 4d |
| P-7 | Were ordering, blinding or analysis fixed in advance (ROI choice, T-series order)? | C-CONTROLS 2 | Fig. 4 |
| P-8 | Is each ordinary alternative tested by a measurement, not argued only? | C-CONTROLS 3 | headline interpretations |
| P-9 | Is each processing step between raw data and plotted result described (second derivative, normalisation, ×8, Fermi-function treatment)? | C-PROCESSING 1 | Figs. 2d, 3, 4 |
| P-10 | Is the unprocessed data shown alongside for headline results? | C-PROCESSING 2 | Fig. 2d vs 2c; Fig. 4 |
| P-11 | Do the features survive reasonable changes in processing parameters? | C-PROCESSING 3 | Fig. 2d, Fig. 4d |
| P-12 | Is the evidence for the tier-3 claim (hybridization) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | D-04 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each conclusion in the abstract and the final section correspond to a result stated no more strongly? | C-EVIDENCE 3 | abstract; p. 5 |
| P-15 | Are the same samples/values named in every place; do samples carrying data appear in every list? | C-CONSISTENCY 1 | Figs. 1–4 |
| P-16 | Can derived numbers be recomputed (ROI ratios, Fermi-function effect)? | C-CONSISTENCY 2 | Fig. 4d |
| P-17 | Does each figure show what the text says, with units and labels? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3b/3d, 4a/3d |
| P-19 | Number of independent samples/cleaves behind each result? | C-STATISTICS 1 | all |
| P-20 | Effect sizes with uncertainties rather than threshold passing? | C-STATISTICS 2 | Fig. 4d |
| P-21 | Analysis choices (ROI, which spectrum is shown) disclosed? | C-STATISTICS 3 | Figs. 2–4 |
| P-22 | Is scatter consistent with the measurement (Fig. 4d near-smooth curves, tiny conduction-ROI scatter)? | C-STATISTICS 4 | Fig. 4d |

Dropped: C-EVIDENCE 4 (values beyond established limits): no quoted value lies near an established limit.

### Ad hoc items (each names a benchmark source)

| Id | Question | Technique | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | Is the intensity corrected for the Fermi–Dirac distribution and energy resolution, and is the temperature dependence of weight in a ROI that straddles E_F separated from thermal broadening of the Fermi edge? | ARPES, T-dependence | Fig. 4 | Damascelli, Hussain and Shen, Rev. Mod. Phys. 75, 473 (2003), Secs. II.B and II.D (the Fermi function f(ω) multiplying the spectral function, Eq. 12; finite-resolution effects); Chen et al., PRB 96, 045107 (2017) (ref. [44]), which divides by the resolution-convoluted Fermi function |
| P-24 | Is a hybridization demonstrated by its own signature (avoided crossing or gap, back-bending/kink, flattening and mass renormalisation of the dispersive band near the 4f level, momentum-dependent weight transfer), compared with a model fit, and not only by an energy–momentum overlap plus a weight increase? | Kondo-lattice ARPES | Fig. 3f; claims C-05, D-03, D-04 | Chen et al. (ref. [44]) (band hybridization followed through temperature and k with spectra divided by the resolution-convoluted Fermi function) |
| P-25 | Is a topological surface state identified by its own signature (odd number of surface-band crossings of E_F between time-reversal-invariant momenta, spin-momentum locking, or a surface-vs-bulk dependence on photon energy), and shown to lie in the bulk gap or outside the projected bulk continuum? | topological ARPES | Fig. 2, claims B-02, B-03 | Hasan and Kane, Rev. Mod. Phys. 82, 3045 (2010) (odd number of E_F crossings; spin-resolved photoemission of spin textures) |
| P-26 | Is the termination of each measured surface established by a probe independent of the fitted calculation (core-level intensity ratios, photon-energy-dependent surface/bulk weights, STM or LEED), and are the calculation's free offsets stated? | surface-resolved ARPES + DFT | Fig. 1; claim A-03 | Kim et al., PRB 90, 075131 (2014) (ref. [16]) (termination-dependent surface states in SmB6): unverified judgement for the paper's use |
| P-27 | Is the Ce 4d→4f resonance used to compare matched spectra (same k, termination, normalisation), with the contrasting off-resonance energy chosen so the other orbitals' cross sections are matched? | resonant ARPES | Fig. 3 | Chen et al. (ref. [44]) (121 eV on-resonance, 4f features near E_F identified with off-resonance comparison) |

P-26 stays on the list as an unverified judgement: ref. [16] was not opened (publisher page blocked by the proxy).

## Part B: Reference triage

References the argument leans on (identifier lookups run 2026-12-19 with `verify_citations.py`; Crossref record agrees with the cited text unless stated):

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] L. Chen et al., Innovation Materials 1, 100011 (2023) | Sole support for: TI-candidate classification, SOC global gap and indices, spin-glass-like behaviour below T_f ≈ 4.5 K; theoretical basis for "nontrivial bulk topology" | p. 1 (twice), p. 3 | matches (doi:10.59717/j.xinn-mater.2023.100011) | none found | high |
| [24] S. Datta et al., Appl. Phys. Lett. 123, 201902 (2023) | One of several supports: previous photoemission found surface–bulk differences; HAXPES sensitivity | p. 1, p. 2 | matches (doi:10.1063/5.0163712) | none found | medium |
| [36] S. Datta et al., J. Phys.: Conf. Ser. 2164, 012044 (2022) | Same use as [24] | p. 1, p. 2 | matches (record found; title not in reference text, first author and year agree) | none found | medium |
| [44] Q. Y. Chen et al., Phys. Rev. B 96, 045107 (2017) | Source for the "characteristic crossover" of 4f spectral weight with T (also [44–51] for "This hierarchy is consistent with the buildup of Kondo-derived 4 f quasiparticle weight") | p. 5 | matches (doi:10.1103/PhysRevB.96.045107) | none found | high |
| [17] Patil et al., Nat. Commun. 7, 11029 (2016); [20] Höppner et al., Nat. Commun. 4, 1646 (2013) | Basis of the hybridization picture (weight redistribution between hybridized branches) | p. 4 | [17] matches; [20] matches (doi:10.1038/ncomms2654, volume 4, article 1646) | none found | medium |
| [43] Danzenbächer et al., PRL 107, 267601 (2011) | Support that the near-E_F 4f quasiparticle band resembles heavy-fermion spectra | p. 4 | matches | none found | medium |
| [9], [19], [22] Dzero et al. (TKI theory) | Theoretical basis for topological Kondo insulators; not for CeCuAs2 | p. 1 | [9], [22] match; [19] not checked (no identifier looked up) | none found | medium (theoretical basis) |
| [16], [18] Kim et al. (SmB6 terminations); Poelchen et al. (CeRh2Si2 surface vs bulk) | Background on termination effects | p. 1 | [16] matches; [18] not checked | none found | low |
| [34], [35] M.Sc. thesis (SFU 2022) and diploma thesis (TU Wien 2019) | Cited as sources for early transport characterisation and TI-candidate motivation | p. 1 | not checked (theses, no identifier) | n/a | low |
| [31]–[33], [1]–[8], [10]–[15], [21], [25]–[30], [45]–[51] | Background | pp. 1–5 | background, low priority; no record found to mismatch among those checked; most not checked | none found | low |
| [37] Supplemental Material | Source of sample characterisation, calculation details, Figs. S2–S4, hybridization model | pp. 2–4 | not available | n/a | n/a |

Reading list for Phase 4: [23] (high), [44] (high). [24] and [36] are medium priority and share the HAXPES statement checked in claim A-06; I will attempt them if reachable.

### Incomplete or placeholder citations

None found: every in-text number has an entry. Refs. [38–42] are cited only inside the Supplemental Material note [37].

### Relevant work the paper does not cite

- Resolution-convoluted Fermi-function treatment of temperature-dependent 4f weight near E_F is standard in [44] (cited by the paper) but is not described for Fig. 4.
- A general reference on identifying topological surface states by an odd number of E_F crossings and spin texture: Hasan and Kane, Rev. Mod. Phys. 82, 3045 (2010), doi:10.1103/RevModPhys.82.3045, opened on arXiv:1002.3895 in this run. A reader would expect it for a claim of a "topological Dirac surface state", since the paper offers no spin-resolved data, no E_F-crossing count and no surface–bulk separation beyond a calculated overlay.
