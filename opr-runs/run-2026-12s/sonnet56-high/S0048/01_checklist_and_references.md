# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS). Dropped: the randomisation and blinding item (C-CONTROLS 2), which does not apply to these spectroscopy and transport measurements; its "analysis fixed in advance" part is kept in P-21. No user concerns (the intake question was not asked).

Techniques the paper relies on: temperature-dependent Raman spectroscopy of CrPS4; temperature-dependent Raman spectroscopy of a CrPS4/In2Se3 heterostructure; photoluminescence (PL) vibronic analysis; transport and photoconductivity; magnetometry; Cr L-edge XAS. Supporting only: XRD, STEM, EDS, AFM. Ad hoc items are written for all six of the first list; none for the supporting techniques.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY | whole paper |
| P-2 | Are the fitting and analysis procedures described well enough to rewrite them? | C-AVAILABILITY | Eqs. [1]-[3], PL fits, Curie-Weiss fit |
| P-3 | Does each reported quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Table 1, T*, T_N, S, vibronic spacing, peak shifts, thicknesses |
| P-4 | Are uncertainties carried into derived quantities, including model assumptions? | C-UNCERTAINTY | λ (Table 1), Huang-Rhys S |
| P-5 | Are the instrument calibrations described? | C-UNCERTAINTY | Raman wavenumber, PL response, XAS energy, susceptibility units |
| P-6 | Is there a comparison where the claimed effect should be absent, shown to be absent? | C-CONTROLS | Fig. 8 (isolated In2Se3); PS4 modes in Figs. 2, 3, S5 |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS | heterostructure, PL, transport, Raman |
| P-8 | Is every processing step from raw data to plot described? | C-PROCESSING | Raman, PL, XAS, photocurrent difference |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. S4, S10, S11 |
| P-10 | Do the features survive reasonable changes of fit range and parameters? | C-PROCESSING | T*, anharmonic baseline, Curie-Weiss line, S(T) |
| P-11 | Is the evidence strong enough for the size of the claim? | C-EVIDENCE | H9 (tier 3) |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | H1-H9 |
| P-13 | Does each abstract and conclusion statement match a result, no stronger? | C-EVIDENCE | abstract, section 6 |
| P-14 | Is any value beyond established limits or far from published values, without comment? | C-EVIDENCE | χ magnitude, XAS energy, linewidths below resolution, Fig. 2 curve shapes |
| P-15 | Same samples, values and names everywhere? | C-CONSISTENCY | T*, T_N, mode labels and wavenumbers, captions, STEM sample |
| P-16 | Do quoted numbers follow from the paper's own inputs? | C-CONSISTENCY | Table 1 from Fig. S6, vibronic spacing, Eq. [1] curves |
| P-17 | Do the figures show what the text says, with labels and units? | C-CONSISTENCY | Figs. 1(f), 2, 4, 8, S3, S6, S8 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 7/8, S4/S10/S11 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS | all measurements; one heterostructure |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | "significant", "clear", "sudden" changes |
| P-21 | Are choices of fit window, excluded points and representative data disclosed? | C-STATISTICS | anharmonic fits, S(T), Curie-Weiss fit |
| P-22 | Is the scatter in keeping with the stated resolution and noise? | C-STATISTICS | Figs. 2, 3, 7, 8 |
| P-23 | Is the anharmonic baseline computed with each mode's own frequency, fitted only above the claimed onset over a stated range, with parameters given, and does the onset survive other reasonable baselines (including four-phonon terms)? | ad hoc (Raman), benchmark B-1 | Figs. 2, 3, S5 |
| P-24 | Is the low-temperature residual tied to the spin correlation (for example followed against the magnetisation or a correlation function), and is λ given with units, uncertainty and a form valid over the temperature range used? | ad hoc (Raman), benchmarks B-2, B-3 | Table 1, Fig. S6 |
| P-25 | Are non-magnetic causes of the residual (baseline choice, thermal expansion, laser heating at 3-4 mW and 4 K) excluded? | ad hoc (Raman), unverified judgement for the heating check; B-1 for the baseline | Figs. 2, 3 |
| P-26 | Is a proximity effect separated from strain, heating, charge transfer and substrate effects, for example with a spacer or a non-magnetic reference stack? | ad hoc (heterostructure), benchmark B-4 | Figs. 6-8 |
| P-27 | Is the probed volume consistent with an interfacial effect (thickness series, depth sensitivity)? | ad hoc (heterostructure), benchmark B-5 | Fig. 6; 96 nm In2Se3 |
| P-28 | Does the claimed effect exceed the point-to-point scatter and the difference already present in the control at the same temperature? | ad hoc (heterostructure), unverified judgement | Figs. 7, 8 |
| P-29 | Is the progression assigned to a mode by a test that can separate candidates (energy resolution, symmetry selection rules, polarisation, excitation or isotope dependence)? | ad hoc (PL), benchmark B-6 | Fig. 5 |
| P-30 | Is the Huang-Rhys factor extracted the same way at every temperature, with the fit model justified where the lines are not resolved? | ad hoc (PL), unverified judgement | Fig. 5(f) |
| P-31 | Is the PL set-up stated (excitation, power, detector, spectral response correction)? | ad hoc (PL), unverified judgement | section 2, Fig. 5 |
| P-32 | Are the electrical anomalies located by a stated criterion on densely sampled data, with contact geometry and number of devices? | ad hoc (transport), unverified judgement | Fig. 4, Fig. S7 |
| P-33 | Is the susceptibility magnitude and Curie-Weiss fit consistent with Cr3+ (S = 3/2) and with published CrPS4 data, with C, θ and the fit range given? | ad hoc (magnetometry), benchmark B-7 | Fig. 1(f), Fig. S3 |
| P-34 | Is the XAS energy scale calibrated and the change between temperatures larger than what normalisation and drift can produce? | ad hoc (XAS), benchmark B-8 | Fig. S8 |

Benchmarks for the ad hoc items. Access levels are those reached in this run; Phase 7 checks them.

| Id | Source | Identifier | What it supplies | Access so far |
|---|---|---|---|---|
| B-1 | M. Balkanski, R. F. Wallis, E. Haro, Phys. Rev. B 28, 1928 (1983) | doi:10.1103/physrevb.28.1928 | three- and four-phonon anharmonic forms | abstract |
| B-2 | E. Granado et al., Phys. Rev. B 60, 11879 (1999) | doi:10.1103/physrevb.60.11879 | spin-phonon renormalisation through phonon modulation of superexchange | abstract |
| B-3 | D. J. Lockwood, M. G. Cottam, J. Appl. Phys. 64, 5876 (1988) | doi:10.1063/1.342186 | spin-phonon coupling coefficients from anomalous phonon shifts at magnetic ordering | abstract |
| B-4 | S. Maity et al., arXiv:2212.12772 | arXiv:2212.12772 | an AFM/TI Raman proximity study that uses an hBN spacer as a control | full text |
| B-5 | D. Zhong et al., arXiv:2001.03861 | arXiv:2001.03861 | magnetic proximity is usually short-ranged; layer-resolved measurement | full text |
| B-6 | P. Wójcik et al., arXiv:2510.22388 | arXiv:2510.22388 | non-totally-symmetric modes are inactive in an uncoupled Franck-Condon simulation | full text |
| B-7 | Q. L. Pei et al., arXiv:1602.08174 | arXiv:1602.08174 | published Curie constant and θ of CrPS4 single crystals | full text |
| B-8 | G. Buccoliero et al., arXiv:2602.16083 | arXiv:2602.16083 | Cr L-edge energies of CrPS4 | full text |

## Part B: Reference triage

Record check: the 62 entries were resolved to a DOI or arXiv identifier and compared with the record by script (first author, year, title). 61 match. One does not: ref. 7. No correction, expression of concern or retraction was reported for any of the records found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 28 Pandey (ACS AMI) | source of mode assignments; spin-phonon coupling near T_N | pp. 2, 5, 6, Table S1 | matches | none found | high |
| 29 Fąs | sole support for the b-lattice anomaly and lattice parameters; basis of the structural-distortion argument | pp. 2, 4, 14 | matches | none found | high |
| 30 Budniak | support for the 120-140 K absorption-edge slope change and S enhancement | pp. 2, 15 | matches | none found | high |
| 31 Kim (ACS Nano) | support for PL origin and dual-band behaviour | pp. 2, 10 | matches | none found | high |
| 45 Balkanski | basis of the anharmonic model, hence of T* | p. 5 | matches | none found | high |
| 59 Baral | sole outside support for correlations persisting far above T_N | p. 15 | matches | none found | high |
| 24 Peng | T_N and magnetic structure | pp. 2, 4 | matches | none found | medium |
| 25 Calder | magnetic exchange and lattice link | p. 2 | matches | none found | medium |
| 49 Lockwood | basis of Eq. [3] | p. 6 | matches | none found | medium |
| 50 Hung | order-parameter form of φ(T) | p. 6 | matches | none found | medium |
| 51 Araújo | definition of λ | p. 6 | matches | none found | medium |
| 52 Pei | semiconducting transport | p. 9 | matches | none found | medium |
| 55 Riesner | PL 2E to 4A2 assignment | p. 10 | matches | none found | medium |
| 57 Zhang | Franck-Condon relation | p. 10 | matches | none found | medium |
| 58 Jangra | In2Se3 Raman assignments | p. 11 | matches | none found | medium |
| 60 Buccoliero | interpretation of the XAS changes | p. 15 | matches | none found | medium |
| 61 Stavitski | interpretation of the XAS changes (multiplet program) | p. 15 | matches | none found | medium |
| 40 Nguyen | earlier temperature-dependent Raman; ARPRS comparison | p. 4 | matches | none found | medium |
| 43 Li | mode count comparison | p. 5 | matches | none found | medium |
| 47 Ghosh, 48 Granado | spin-ordering contribution to phonon frequency | p. 6 | match | none found | medium |

Background, low priority (record checked; only mismatches or problems named): refs 1-6, 7 (mismatch: the paper lists "X. Wang, F. Wang, H. Xiang"; the record for that title, doi:10.1007/s11434-014-0628-4, has Fang as first author), 8-23, 26, 27, 32-39, 41, 42, 44, 46, 53, 54, 56, 62.

### Incomplete or placeholder citations

- p. 5: a stray "[45,46]" stands between two sentences, attached to no statement ("... are presented in Figures 2 and 3, respectively. [45,46] and the remaining Raman mode frequencies ...").
- Ref. 44 is listed with authors and journal but no title; ref. 59 and 60 give "et al." author lists. No "[ref]" placeholders found.

### Relevant work not cited

| Source | Why a reader would expect it | Access so far |
|---|---|---|
| J. T. Baillie et al., arXiv:2512.09838 | analyses the CrPS4 PL fine structure and vibronic progression and reaches a different mode assignment, with short-range magnetic order | full text |
| D. Zhong et al., arXiv:2001.03861 | benchmark for the range of magnetic proximity effects in vdW heterostructures | full text |
