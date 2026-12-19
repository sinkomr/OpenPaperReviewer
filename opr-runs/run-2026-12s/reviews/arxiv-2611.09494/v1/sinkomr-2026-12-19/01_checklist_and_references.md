# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) DC magnetic susceptibility with Curie–Weiss analysis (MPMS3 VSM); (2) EDX composition analysis; (3) synchrotron powder x-ray diffraction; (4) DFT+U calculations; (5) interpretation of FC–ZFC splitting as short-range order. Ad hoc items were written for all five, because each carries a headline claim.

Core cards used: all seven in `references/checklists/INDEX.md`. No core item was dropped. C-CONTROLS-2 (randomization, blinding) is a poor fit for a materials series and is answered as not applicable in Phase 5.

### Core items

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY-1 | whole paper (no statement) |
| P-2 | Is the analysis detailed enough to repeat (fits, TN, DFT inputs)? | C-AVAILABILITY-2 | Sec. III.C, III.D |
| P-3 | Does each headline quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY-1 | Table 1, Fig. 4 |
| P-4 | Are uncertainties (composition, mass, fit) carried into µeff, θCW, χ0? | C-UNCERTAINTY-2 | Fig. 4, Table 1 |
| P-5 | Is calibration described (EDX standards, magnetometer, mass)? | C-UNCERTAINTY-3 | Sec. II, III.A |
| P-6 | Is there a control in which the effect is absent? | C-CONTROLS-1 | Sec. III.C; Sec. IV |
| P-7 | Were expectation-protecting steps used or their absence stated? | C-CONTROLS-2 | Sec. II |
| P-8 | Is each ordinary alternative tested by a measurement, not argued? | C-CONTROLS-3 | Sec. IV (mechanism) |
| P-9 | Is each processing step between raw and plotted data described? | C-PROCESSING-1 | Fits above 200 K, XRD normalization |
| P-10 | Are unprocessed data shown or available for headline results? | C-PROCESSING-2 | Fig. 2, Fig. 4 |
| P-11 | Do features survive reasonable changes to processing (fit window)? | C-PROCESSING-3 | Fig. 4(b)–(d) |
| P-12 | Is evidence for each tier-3 claim stronger than for routine ones? | C-EVIDENCE-1 | mechanism claims |
| P-13 | Does more than one independent method support each headline claim? | C-EVIDENCE-2 | order, moment, charge transfer |
| P-14 | Does each conclusion trace to a result with the same scope? | C-EVIDENCE-3 | Abstract, Sec. V |
| P-15 | Is any value beyond established limits accounted for? | C-EVIDENCE-4 | µeff < S = 1/2, θCW −400 K |
| P-16 | Are the same samples and values named consistently everywhere? | C-CONSISTENCY-1 | Abstract, Table 1, Figs. 1–4, text |
| P-17 | Can quoted derived numbers be recomputed? | C-CONSISTENCY-2 | Table 2, χ0 estimate, Pauli term |
| P-18 | Do figures show what the text says? | C-CONSISTENCY-3 | Figs. 3, 4, A1, B1 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY-4 | Fig. 3, Fig. 4(a) |
| P-20 | Number of independent samples (batches) per result? | C-STATISTICS-1 | Table 1, Fig. 4 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS-2 | regime boundaries |
| P-22 | Are selection and analysis choices disclosed (best-TN batch)? | C-STATISTICS-3 | Sec. II |
| P-23 | Is scatter in line with the measurement? | C-STATISTICS-4 | Fig. 4(b)–(d), Table 1 |

### Ad hoc items (technique-specific)

Benchmarks are listed in the table at the end of this part. Items are tagged `ad hoc`.

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Curie–Weiss analysis | Is the fit window wide enough to separate C, θCW and χ0, given |θCW| of 130–400 K and a 200–300 K window? | B-1 | Eq. (1), Fig. 4 |
| P-25 | Curie–Weiss analysis | Are χ0 contributions (core, Pauli, Landau, Van Vleck) estimated consistently, including for the parent compound? | B-1, B-2 | Sec. IV (χ0) |
| P-26 | Susceptibility | Is TN defined by a stated criterion, and is "long-range AFM" supported by more than a susceptibility anomaly (M(H), specific heat, neutron)? | B-3 | Sec. III.C, IV |
| P-27 | FC–ZFC splitting | Is short-range order of ferromagnetically correlated clusters distinguished from spin-glass or superparamagnetic behaviour by ac susceptibility, relaxation or M(H)? | B-4 | Sec. IV, App. B |
| P-28 | EDX | Is the quantification uncertainty at low Ni content realistic, and is x defined and cross-checked? | B-5 | Sec. III.A, Fig. 1 |
| P-29 | EDX | Does the composition uncertainty enter µeff (µeff² ∝ 1/x)? | B-5 | Fig. 4(b) |
| P-30 | Powder XRD | Do the data support "random" Ni distribution, or only the absence of superlattice reflections? | B-6 | Sec. III.B |
| P-31 | DFT+U | Is the result (moment, charge transfer) tested against U and against the projection scheme? | B-7, B-8 | Sec. III.D |
| P-32 | DFT+U | Is the magnetic configuration used in the calculation tested against the observed order, and are disordered Ni arrangements calculated? | B-6 (judgement, see note) | Sec. III.D, IV |
| P-33 | DFT vs experiment | Is the comparison µeff(DFT) vs µeff(experiment) made with parameters fixed independently (g, S, cluster)? | none (unverified judgement) | Table 2, Sec. IV |

Benchmarks:

| # | Source | Identifier | Status in this run |
|---|---|---|---|
| B-1 | M. Mugiraneza and A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) | doi:10.1038/s42005-022-00853-y | see Phase 7 |
| B-2 | G. A. Bain and J. F. Berry, Diamagnetic corrections and Pascal's constants, J. Chem. Educ. 85, 532 (2008) | doi:10.1021/ed085p532 | see Phase 7 |
| B-3 | M. E. Fisher, Relation between the specific heat and susceptibility of an antiferromagnet, Philos. Mag. 7, 1731 (1962) | doi:10.1080/14786436208213705 | see Phase 7 |
| B-4 | J. A. Mydosh, Spin glasses: redux: an updated experimental/materials survey, Rep. Prog. Phys. 78, 052501 (2015) | doi:10.1088/0034-4885/78/5/052501 | see Phase 7 |
| B-5 | D. E. Newbury and N. W. M. Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141 (2013) | doi:10.1002/sca.21041 | see Phase 7 |
| B-6 | N. S. Dhami et al., Ni ordering in the van der Waals gap of Ni-intercalated 2H-NbS2, arXiv:2611.05699 (the paper's own Ref. [44]) | arXiv:2611.05699 | opened in Phase 4 |
| B-7 | M. Cococcioni and S. de Gironcoli, Linear response approach to the calculation of the effective interaction parameters in the LDA+U method, Phys. Rev. B 71, 035105 (2005) | doi:10.1103/PhysRevB.71.035105 | see Phase 7 |
| B-8 | I. Timrov, N. Marzari and M. Cococcioni, Hubbard parameters from density-functional perturbation theory, Phys. Rev. B 98, 085127 (2018) (the paper's Ref. [51]) | doi:10.1103/PhysRevB.98.085127 | record matches |

Note on P-32 and P-33: no verifiable benchmark was chosen, so these stay as unverified judgement. P-32 uses the paper's own companion [44] only for what the structural data can show.

## Part B: Reference triage

Record check was made by DOI lookup with `verify_citations.py` (Crossref; arXiv API for [44]); for [41] the DOI was taken from the publisher's page found by web search. No correction, expression of concern or retraction was reported on any record checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [44] Dhami et al., arXiv:2611.05699 | basis of the structural claims (Ni order per sample) | Sec. I, III.B, IV; Abstract | matches | none found | high |
| [28] An et al., PRB 108, 054418 | comparison for TN (84 K), source of "1.05 µB ordered moment", DFT-without-U comparison | Sec. III.C, IV | matches | none found | high |
| [59] Mehlawat et al., PRB 105, 214427 | source of the key number g = 2.2 | Sec. III.D, Table 2 | matches | none found | high |
| [67] Tanaka et al., PRB 105, L121102 | sole support for the statement that NiNb3S6 ARPES shows a hole pocket nearly as large as in 2H-NbS2 | Sec. IV | matches | none found | high |
| [34] Utsumi Boucher et al., PRB 109, 085135 | support for the statement that the band is shifted, consistent with the DFT band filling, and for the DFT picture | Sec. IV | matches | none found | high |
| [43] Wadge et al., PRB 112, 235129 | support for the statements of a Ni valence between 1+ and 2+ and a VHS shift of ≈50 meV | Sec. IV | matches | none found | high |
| [42] Ramakrishna et al., Chem. Asian J. 20, e00796 | comparison of TN (78.5 K) and 2H/3R mixing at x ≲ 0.15 | Sec. I, III.B, III.C | matches | none found | medium |
| [40] Hu et al., New J. Phys. 27, 063501 | analogy: Fe moments vs x (4.77, 1.76, 2.8, 4.5 µB) | Sec. IV | matches | none found | medium |
| [20] Parkin and Friend, Philos. Mag. B 41, 65 | comparison: TN 90 K for Ni1/3NbS2 | Sec. III.C | matches | none found | medium |
| [36] Sas et al., PRB 114, 165104; [41] Li et al., PRL 136, 216503 | analogies for reduced charge transfer | Sec. IV | match | none found | medium |
| [64] Nobukane et al.; [65] Grüner and Zawadowski; [66] Hewson | basis of the Kondo-screening alternative | Sec. IV | [64] matches; [65], [66] not checked | none found | medium |
| [38] Xu et al., PRB 113, 134420; [63] Liu et al., PRR 4, 013048 | analogies for moment decrease at low x | Sec. IV | match | none found | low |

Background, low priority: [1]–[19], [21]–[27], [29]–[33], [35], [37], [39], [45]–[58], [60]–[62], [68]. Where a DOI lookup was made ([20], [27], [32], [35], [39], [51], [56], [57], [60], [68]) all records match. [1]–[19], [29]–[31], [33], [37], [45]–[50], [52]–[55], [58], [61], [62] were not checked. Ref. [60] (Hubbard and Marshall) supports the statement on neutron form factors and covalency and matches its record. Reference [67] is a paper on CoNb3S6 whose title does not mention Ni; it does contain ARPES of NiNb3S6 (confirmed in Phase 4).

Incomplete or placeholder citations in the text: none found. All citation numbers in the text have an entry.

Relevant work not cited, only where a specific source can be named: none added. (The review makes no claim that depends on uncited literature beyond the benchmarks above.)

Reading list for Phase 4 (high priority): [44], [67], [43], [34], [59], and [28] (the last cannot be opened in full from this environment; it will be recorded at the access level reached).
