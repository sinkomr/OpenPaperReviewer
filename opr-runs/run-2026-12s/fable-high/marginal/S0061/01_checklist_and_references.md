# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: flux growth; EDS; Laue and θ–2θ x-ray diffraction; dc magnetometry (M(T), M(H)); ac susceptibility with a critical-slowing-down fit; specific heat with a Debye–Einstein lattice fit and magnetic entropy; longitudinal and transverse magnetoresistance; Hall effect with an anomalous-Hall scaling analysis.

Ad hoc items were written for the four techniques the headline rests on: dc magnetometry of a high-moment metamagnet (P-22), the anomalous-Hall analysis (P-23 to P-25, P-28), the ac-susceptibility dynamics (P-26) and the magnetic entropy (P-27). None were written for growth, EDS and diffraction, which the headline does not turn on.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or the analysis described well enough to redo? | C-AVAILABILITY 2 | fits on p. 4, 7, 9–10 |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | T_N, θ, μeff, lattice parameters, γ, θD, θE, Tg, zν, τ0, AHC, A, B |
| P-4 | Are uncertainties propagated into derived quantities, including model assumptions? | C-UNCERTAINTY 2 | Smag; τ0; AHC; skew and quadratic terms |
| P-5 | Is the calibration of each instrument described, and how it enters the result? | C-UNCERTAINTY 3 | magnetization per formula unit (mass); resistivity (geometry) |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | H ⊥ c versus H ∥ c; non-magnetic reference for specific heat |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | AFM order; spin-flop; glassy dynamics; intrinsic AHE |
| P-8 | Is each step between raw data and plotted result described well enough to repeat? | C-PROCESSING 1 | Cmag subtraction; Hall antisymmetrization; ordinary-Hall subtraction; ρAyx |
| P-9 | For headline results, is the unprocessed data shown or available? | C-PROCESSING 2 | Fig. 8(a), (b) versus (c)–(i) |
| P-10 | Do the features a claim rests on survive reasonable changes of processing? | C-PROCESSING 3 | fit ranges for Cp, Curie–Weiss, σyx, scaling fit, Tg |
| P-11 | For each tier-3 claim, does the evidence exclude ordinary explanations? | C-EVIDENCE 1 | intrinsic AHE and topology (p. 10) |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Does each conclusion in the abstract and final section match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract; Conclusion |
| P-14 | Does any value lie beyond an established limit or far beyond the best values of others, and is that addressed? | C-EVIDENCE 4 | μeff; Smag; skew and quadratic AHC terms |
| P-15 | Are the same samples, values and units given everywhere? | C-CONSISTENCY 1 | sample list; T_N; AHC between text and Fig. 8 panels |
| P-16 | Can the quoted statistics and derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | μeff, 3NR, entropy, σyx, skew and quadratic terms, τ0 |
| P-17 | Does each figure show what the text says, with axes and units that allow a check? | C-CONSISTENCY 3 | Figs. 2–8 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2(a) versus 2(c); Fig. 6(b) versus (e), (f); Fig. 8(c) versus (f) |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | whole paper |
| P-20 | Are the choices that affect the result (data excluded, examples shown, fit ranges) disclosed? | C-STATISTICS 3 | Fig. 6(g), (h); Fig. 8(g)–(i) |
| P-21 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Fig. 6(g), (h); Fig. 8(h), (i) |

Dropped: C-CONTROLS 2 (randomization and blinding), because the outcomes are instrument readings on a crystal with no allocation to groups and no scoring by a person; C-STATISTICS 2 (effect sizes versus significance thresholds), because the paper uses no significance test.

### Ad hoc items

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-22 | For magnetization of a high-moment sample, are sample shape and demagnetizing factor given and the internal field H = H0 − NM used where it matters? | ad hoc | [C-005] Prozorov and Kogan give H = H0 − NM and an approximate N for cuboids | Figs. 2, 4, 5, 6; switching fields |
| P-23 | Is the skew/quadratic separation of the anomalous Hall resistivity done at fixed magnetization (well below the ordering temperature) or normalized by M(T)? | ad hoc | [C-002] Nagaosa et al., Sec. on Mn5Ge3: a(M), b(M); plot of ρAH/(M ρxx) for T < 0.8 T_C | Fig. 8(h), (i) |
| P-24 | Does the scaling separate residual from temperature-dependent resistivity, as the corrected scaling requires? | ad hoc | [C-003] Tian, Ye and Jin | Eq. (7); Fig. 8(h) |
| P-25 | Is the size of each fitted contribution consistent with the conductivity regime of the sample? | ad hoc | [C-001] Onoda et al.; [C-002] Nagaosa et al. | p. 10; Fig. 8(i) |
| P-26 | Is the frequency shift of the ac peak quantified, are zν and τ0 compared with the ranges for spin glasses, and is a long-range-order origin excluded? | ad hoc | [C-004] Roy-Chowdhury, Seehra and Thota | Fig. 6(e)–(h) |
| P-27 | Is the lattice specific heat fixed independently of the magnetic term (non-magnetic isostructural reference, or a fit that cannot absorb magnetic contributions)? | ad hoc | none opened: unverified judgement | Fig. 3; entropy argument |
| P-28 | In the hysteretic field range, is the Hall signal separated from longitudinal pickup, for example by antisymmetrizing a sweep against the opposite-direction sweep at −H? | ad hoc | none opened: unverified judgement (follows from the inversion symmetry of the loop) | Fig. 8(a), (b) |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` against Crossref on 2026-12-21. The printed reference list gives no DOIs; identifiers were found by a Crossref bibliographic search or taken from the arXiv source's `.bib` file, then looked up.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Wolff et al., J. Magn. Magn. Mater. 223, 1 (2001) | Sole support for the structure type and space group (with [26]); source of the comparison lattice parameters; prior magnetic work on the family | p. 1, p. 3 | matches | none found | high |
| [9] Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) | Basis of Eq. (6) and of the intrinsic/extrinsic reading of the AHE | p. 1, p. 9, p. 10 | matches | none found | high |
| [40] Onoda et al., Phys. Rev. Lett. 97, 126602 (2006) | Basis of Eq. (7), the side-jump estimate and the intrinsic reading | p. 10 | matches | none found | high |
| [21] Roychowdhury et al., PNAS 121, e2401970121 (2024) | Sole support for the HoAgGe comparison that motivates the Berry-curvature reading | p. 1 | matches | none found | medium |
| [26] Karakchieva et al., Materials 15, 8584 (2022) | One of two supports for the structure type and space group | p. 3 | matches | none found | medium |
| [23] Niemann and Jeitschko, J. Solid State Chem. 116, 131 (1995) | Prior work on the family (with [22]) | p. 1 | matches | none found | medium |
| [24] Kangas et al., J. Solid State Chem. 197, 523 (2013) | Single-crystal growth of the family | p. 1 | matches | none found | medium |
| [25] Maurya et al., AIP Conf. Proc. 1591, 1642 (2014) | Anisotropy in Dy6Cr4Al43 | p. 1 | matches | none found | medium |
| [27] Bouvier et al., Phys. Rev. B 43, 13137 (1991) | Basis of the Debye–Einstein weighting in Eq. (1) | p. 4 | matches | none found | medium |
| [28] Khan et al., Phys. Rev. Mater. 3, 114411 (2019); [29] Tamura et al., Phys. Rev. B 82, 220201 (2010) | Support for the reduced-entropy, crystal-field reading | p. 5 | both match | none found | medium |
| [30] Manekar et al., Phys. Rev. B 64, 104416 (2001); [31] Mukherjee et al., Phys. Rev. B 81, 184434 (2010); [32] Roy, J. Phys.: Condens. Matter 25, 183201 (2013) | Support for "metastability and phase coexistence" when the envelope loop lies inside the virgin curve | p. 5 | [31] matches; [30] and [32] mismatch in title (see below) | none found | medium |
| [34] Mydosh, Spin Glasses (2014); [35] Lipika et al., Phys. Rev. B 113, 104406 (2026); [36] Manna et al., J. Phys.: Condens. Matter 26, 016002 (2013); [37] Manna et al., J. Phys. Chem. C 115, 13985 (2011) | Basis of the critical-slowing-down analysis | p. 7 | [35], [36], [37] match; [34] is a book with no identifier, not checked | none found | medium |
| [38] Berger, Phys. Rev. B 2, 4559 (1970); [39] Karplus and Luttinger, Phys. Rev. 95, 1154 (1954) | Cited for Eq. (6) and Eq. (7) | p. 9, p. 10 | both match | none found | medium |
| [41] Nozières and Lewiner, J. Phys. (Paris) 34, 901 (1973); [42] Liu and Petrovic, Phys. Rev. B 98, 195122 (2018); [43] Xu et al., Adv. Funct. Mater. 36, e11059 (2026) | Side-jump estimate | p. 10 | all match | [42]: Crossref lists a correction relation on the record; its content was not opened | medium |
| [18]–[20] Gorbunov et al. (R3Ru4Al12) | Comparison systems | p. 1 | all match | none found | low |

Title mismatches:

- [30] is cited as "Metastability at the magnetostructural transition in Ce(Fe0.96Al0.04)2". The record for Phys. Rev. B 64, 104416 has the same authors, journal, volume and year, with the title "First-order transition from antiferromagnetism to ferromagnetism in Ce(Fe0.96Al0.04)2".
- [32] is cited as "First-order magnetic transition and kinetic arrest". The record for J. Phys.: Condens. Matter 25, 183201 has the same author and year, with the title "First order magneto-structural phase transition and associated multi-functional properties in magnetic solids".

Both are errors of citation form only.

### Background references

[1]–[8], [10]–[17]: background, low priority. [3]–[5], [7], [8], [11], [12], [14]–[17] match their records. [1], [2] and [6] were found by Crossref bibliographic search with matching author, title, journal, volume and pages; the identifier lookup itself was rate-limited. [10] was not checked (lookup rate-limited). [13] was not checked: the reference prints no identifier, and the DOI given for it in the arXiv source's `.bib` file resolves to an unrelated conference paper, so the record for J. Appl. Phys. 138, 183904 (2025) was not confirmed. No notice was found on any background reference that was reached.

### Incomplete or placeholder citations

- [33] is the paper's own supplementary material, not an outside source.
- [34] gives no chapter or page for the critical-slowing-down law.
- No citation in the text lacks an entry in the list.

### Relevant work not cited

- Y. Tian, L. Ye and X. Jin, "Proper Scaling of the Anomalous Hall Effect", Phys. Rev. Lett. 103, 087206 (2009) [C-003]. The paper separates skew from intrinsic terms with ρAyx = Aρxx + Bρ²xx and temperature as the implicit variable. This work argues that exactly this plot is flawed, because phonon scattering and residual scattering do not enter the skew term in the same way, and gives a scaling in terms of the residual resistivity. A reader would expect it to be addressed.

### Sources brought in by this review

| Id | Source | Used for | Access |
|---|---|---|---|
| C-001 | S. Onoda, N. Sugimoto, N. Nagaosa, Phys. Rev. Lett. 97, 126602 (2006), arXiv:cond-mat/0605580 (the paper's [40]) | P-25; ref file | full text |
| C-002 | N. Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154 (the paper's [9]) | P-23, P-25; ref file | full text |
| C-003 | Y. Tian, L. Ye, X. Jin, Phys. Rev. Lett. 103, 087206 (2009), arXiv:0903.5360 | P-24 | full text |
| C-004 | M. Roy-Chowdhury, M. S. Seehra, S. Thota, "Optimized Analysis of the AC Magnetic Susceptibility Data in Several Spin-Glass Systems using the Vogel-Fulcher and Power Laws", arXiv:2310.13706 | P-26 | full text |
| C-005 | R. Prozorov, V. G. Kogan, Phys. Rev. Applied 10, 014030 (2018), arXiv:1712.06037 | P-22 | full text |
| C-006 | S. Roychowdhury et al., PNAS 121, e2401970121 (2024) (the paper's [21]) | ref file | full text (PMC) |
| C-007 | N. Karakchieva et al., Materials 15, 8584 (2022) (the paper's [26]) | ref file; Tb–Tb geometry | full text (PMC) |
| C-008 | M. W. Wolff et al., J. Magn. Magn. Mater. 223, 1 (2001) (the paper's [22]) | ref file | metadata only: the publisher's page could not be reached |
