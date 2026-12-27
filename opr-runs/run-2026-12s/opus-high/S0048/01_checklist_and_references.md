# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, not interactive). All seven core cards apply; none dropped. C-CONTROLS item 2 (blinding/randomisation) is kept but is expected to be answered "not addressed", as is usual for condensed-matter measurements.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (Raman spectra and fits, χ(T), R(T), I–V, PL spectra, heterostructure spectra) available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the fitting (Eqs. 1–3, Lorentzian/Gaussian decompositions, S extraction) described well enough to reproduce the numbers? | C-AVAILABILITY 2 | Figs. 2, 3, 5, 7, 8, S6; Table 1 |
| P-3 | Do T*, TN, the Table 1 λ values, the PL spacing and the In₂Se₃ RT shifts carry uncertainties, and how were they obtained? | C-UNCERTAINTY 1 | Table 1, Figs. 2–8 |
| P-4 | Are fit uncertainties propagated into the "deviation from anharmonic" (Δω) and into λ? Is the extrapolation uncertainty of the anharmonic baseline below 120 K considered? | C-UNCERTAINTY 2 | Figs. 2, 3, S5, S6 |
| P-5 | Are calibrations described: Raman frequency calibration and resolution; sample temperature (laser heating; XAS "expected ~100 K"); SQUID sample mass; PL spectral response? | C-UNCERTAINTY 3 | Methods, Figs. 1f, 2, 5, S8 |
| P-6 | Is there a control in which the T* effect should be absent and is shown absent (e.g. modes not coupled to Cr; isolated In₂Se₃; CrPS₄ in the heterostructure itself)? | C-CONTROLS 1 | Figs. 2, 7, 8, S5 |
| P-7 | Were analysis choices (fit ranges, where T* is placed, which modes are shown in the main text) fixed before seeing the data, or disclosed? | C-CONTROLS 2 | Figs. 2, 3, S5 |
| P-8 | For each headline interpretation, are the ordinary alternatives tested by measurement (non-magnetic lattice anomaly / thermal expansion; generic short-range correlations; PL channel crossover; extrinsic transport; strain or heating in the heterostructure)? | C-CONTROLS 3 | Discussion, Sections 3–4 |
| P-9 | Is the tier-3 proximity claim supported by evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Section 4, Conclusion |
| P-10 | Does more than one independent technique support each headline claim, and do the techniques agree on the same T*? | C-EVIDENCE 2 | Figs. 1f, 2–5 |
| P-11 | Does each abstract/conclusion statement correspond to a result stated no more strongly ("unequivocally", "establish", "confirms", "demonstrate")? | C-EVIDENCE 3 | Abstract, pp. 12, 15–16 |
| P-12 | Does any value lie beyond established limits (e.g. measured FWHM below instrumental resolution; μ_eff implied by χ; λ requiring φ > 1; an unusually large spin-phonon shift of A3)? | C-EVIDENCE 4 | Figs. 1f, 2c, 3, Table 1 |
| P-13 | Are samples, values and units the same everywhere (T* value; TN 38 vs 40 K; B4 231 vs 234 cm⁻¹; measurement ranges)? | C-CONSISTENCY 1 | whole paper |
| P-14 | Can derived numbers be recomputed (29 meV ↔ 234 cm⁻¹; λ from Δω and S; Γ(T) shape from Eq. 2; μ_eff from χ)? | C-CONSISTENCY 2 | Eqs. 1–3, Table 1, Fig. 5 |
| P-15 | Does each figure show what the text says (anomaly "at T*"; "sudden" changes; "cusp suppressed")? | C-CONSISTENCY 3 | Figs. 1f, 3–5, 7, 8, S3 |
| P-16 | Are panels presented as separate measurements genuinely different data? | C-CONSISTENCY 4 | Figs. 7, 8, S10, S11 |
| P-17 | How many independent samples (crystals, heterostructures) and temperature sweeps underlie each result? | C-STATISTICS 1 | whole paper |
| P-18 | Are effects quantified with sizes and uncertainties (e.g. Δω at T* vs scatter above T*) and not only described as "deviation"? | C-STATISTICS 2 | Figs. 2, 3, 7, 8 |
| P-19 | Are choices disclosed: why these six modes in Fig. 2, how many of the 19 modes deviate at T*, why the T* line sits at different temperatures in different figures? | C-STATISTICS 3 | Figs. 2–8, S5 |
| P-20 | Is the scatter above T* compatible with the error bars, so that a deviation of a given size below T* can be judged against it? | C-STATISTICS 4 | Figs. 2, 3, 7, 8 |

### Ad hoc items

Techniques that carry the headline: (1) temperature-dependent Raman with anharmonic-baseline and spin-phonon analysis; (2) dc magnetisation with Curie–Weiss analysis; (3) low-temperature PL with Huang–Rhys analysis; (4) dc transport and two-probe photoconductivity; (5) Raman of a vdW heterostructure as a probe of interlayer coupling. Items were written for (1), (2), (3) and (5). For (4) no ad hoc item was written: the core cards (P-5, P-8, P-17) cover what matters (geometry, contacts, alternatives).

| Id | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-21 | Is the anharmonic (three-phonon) baseline fitted only in a range free of magnetic effects, with stated range and parameters, and is the inference of a spin-phonon term robust to that range? | ad hoc (Raman) | Balkanski et al., PRB 28, 1928 (1983) [paper ref 45]; Granado et al., PRB 60, 11879 (1999) [ref 48] | Figs. 2, 3, S5, S6 |
| P-22 | Is the spin-phonon term modelled with a spin-correlation function appropriate to the temperature range (⟨Si·Sj⟩ ∝ order parameter below TN; a short-range correlation function above TN)? | ad hoc (Raman) | Lockwood & Cottam, J. Appl. Phys. 64, 5876 (1988) [ref 49]; Granado et al. 1999 [ref 48] | Eq. 3, Table 1, Fig. S6 |
| P-23 | Is laser heating controlled (power density, Stokes/anti-Stokes or an internal thermometer such as the TN anomaly)? | ad hoc (Raman) | unverified judgement (standard practice; no benchmark opened) | Methods, Figs. 2, 7, 8 |
| P-24 | Is the Curie–Weiss fit range stated and well above |θ_CW|, and are θ_CW and μ_eff reported and compared with the free-ion value? | ad hoc (magnetisation) | Mugiraneza & Hallas, Commun. Phys. 5, 95 (2022), doi:10.1038/s42005-022-00853-y | Fig. 1f, S3 |
| P-25 | Is the Huang–Rhys factor extracted from a consistent vibronic decomposition at all temperatures (same ZPL/replica identification, same phonon energy), with area intensities? | ad hoc (PL) | Y. Zhang, J. Semicond. 40, 091102 (2019) [ref 57] | Fig. 5 |
| P-26 | Are known changes in the emitting state of CrPS₄ PL with temperature (2E vs 4T2 channels) considered when interpreting spectral-shape changes? | ad hoc (PL) | Kim et al., ACS Nano 16, 16385 (2022) [ref 31] | Fig. 5, S11 |
| P-27 | In the heterostructure, are strain, thickness, substrate and laser-heating differences between the overlap and isolated regions controlled, so that a Raman difference can be attributed to interlayer coupling to the magnetic layer? | ad hoc (heterostructure Raman) | unverified judgement (standard practice; no benchmark opened) | Figs. 6–8 |

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on all 62 references, with DOIs found by a Crossref bibliographic search and arXiv identifiers taken from the reference list (references 59, 60). Result: 61 `matches`, 1 `mismatch`. No correction, retraction or expression of concern was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [29] Fąs et al., Adv. Opt. Mater. 13 (2025), doi:10.1002/adom.202402948 | Sole support for the b-lattice-parameter anomaly near 120–140 K (minimum near 130 K) and for the lattice parameters; motivates T* | pp. 2, 4, 14 | matches (record year 2024 online / 2025 issue) | none | high |
| [30] Budniak et al., Small 16, 1905924 (2020), doi:10.1002/smll.201905924 | Sole support for the absorption-edge slope change at 120–140 K (1.30 eV at 300 K → 1.48 eV at 15 K) and for "a similar enhancement of S around T*" | pp. 2, 15 | matches (2019 online / 2020 issue); text misspells "Budnaik" | none | high |
| [31] Kim et al., ACS Nano 16, 16385 (2022), doi:10.1021/acsnano.2c05600 | PL assignments (2E→4A2; 4T2→4A2 at 1.1 eV) and "fluorescence behaviour dominates above 130 K"; also an alternative explanation of the PL change | pp. 2, 10 | matches | none | high |
| [59] Baral et al., arXiv:2605.16541 (2026) | Main outside support for the mechanism: "ferromagnetic intrachain correlations persist far above TN" | p. 15 | matches | none | high |
| [28] Pandey et al., ACS AMI 18, 19797 (2026), doi:10.1021/acsami.5c25896 | Source of Raman mode symmetries and atomic-motion assignments (Table S1) on which the CrS₆/PS₄ selectivity argument rests; TN anomalies "similar to the earlier reports" | pp. 5, 19 | matches | none | high |
| [40] Nguyen et al., J. Mater. Chem. C 12, 12468 (2024), doi:10.1039/d4tc01201a | Prior T-dependent Raman of CrPS₄; comparison for ARPRS and for what was seen above TN | p. 4 | matches | none | high |
| [24] Peng et al., Adv. Mater. 32, 2001200 (2020), doi:10.1002/adma.202001200 | TN ≈ 38 K, A-type AFM | pp. 2, 5 | matches | none | medium |
| [45] Balkanski et al., PRB 28, 1928 (1983), doi:10.1103/physrevb.28.1928 | Basis of Eqs. 1–2 | p. 5 | matches | none | high |
| [49] Lockwood & Cottam, J. Appl. Phys. 64, 5876 (1988), doi:10.1063/1.342186 | Basis of Eq. 3 (Δω = −λS²φ) | p. 6 | matches | none | high |
| [50] Hung et al., J. Nanosci. Nanotechnol. 10 (2010), doi:10.1166/jnn.2010.1703 | Basis of φ(T) = (1 − T/TN)^γ | p. 6 | matches | none | medium |
| [48] Granado et al., PRB 60, 11879 (1999), doi:10.1103/PhysRevB.60.11879 | Δω_spin ∝ ⟨Si·Sj⟩ decomposition | p. 5 | matches | none | medium |
| [51] Araújo et al., J. Appl. Phys. 127 (2020), doi:10.1063/1.5143347 | Definition of λ = (1/2μω)∂²J/∂u² | p. 6 | matches | none | low |
| [57] Zhang, J. Semicond. 40, 091102 (2019) | Franck–Condon relation used to extract S | p. 10 | matches | none | medium |
| [62] Huang & Rhys, Proc. R. Soc. A 204, 406 (1950) | Definition of S | p. 15 | matches; in-text citation printed as "[ ]" with a stray superscript 62 | none | low |
| [56] O'Donnell & Chen, APL 58, 2924 (1991) | Cited for "electron-phonon coupling strength … in the form of the Huang–Rhys factor S" | p. 10 | matches | none | low |
| [58] Jangra et al., ACS AMI 17, 22903 (2025), doi:10.1021/acsami.4c23001 | In₂Se₃ mode assignments | p. 11 | matches | none | medium |
| [36] Ding et al., Nat. Commun. 8, 14956 (2017) | In₂Se₃ is a 2D ferroelectric | p. 2 | matches | none | low |
| [25] Calder et al., PRB 102, 024408 (2020) | Magnetic structure, exchange (bears on "in-plane FM exchange stronger") | p. 2 | matches | none | medium |
| [52] Pei et al., J. Appl. Phys. 119, 043902 (2016) | Semiconducting transport of CrPS₄ | p. 9 | matches | none | low |
| [41], [42], [43] Kim 2021; Lee 2017; Li 2025 | Phonon count (36 modes, 17A+19B) and 19 observed modes | p. 5 | matches | none | low |
| [60] Buccoliero et al., arXiv:2602.16083 (2026) | XAS line-shape origins | p. 15 | matches by first author/year; arXiv title reads "Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4", the paper prints "Ligand-mediated magnetoelectronic coupling …" | none | low |
| [61] Stavitski & de Groot, Micron 41, 687 (2010) | XAS line-shape parameters | p. 15 | matches | none | low |

### Background references (low priority)

[1]–[6], [8]–[23], [26], [27], [32]–[35], [37]–[39], [44], [46], [47], [53]–[55]: records match. One mismatch: **[7]** "X. Wang, F. Wang, and H. Xiang, First-principles studies of multiferroic and magnetoelectric materials, Science Bulletin 60, 156–181 (2015)": the record at doi:10.1007/s11434-014-0628-4 has first author Fang (and 7 more); the authors printed in the paper do not match the record.

### Incomplete or placeholder citations

- p. 15: the Huang–Rhys definition is followed by "[ ]" with the number 62 typeset below the line; the intended citation is [62].
- p. 5: "presented in Figures 2 and 3, respectively. [45,46]" — the citation stands alone after the sentence.
- [59], [60]: "et al." with no full author list (acceptable for arXiv).
- [56] prints "K. P. O. Donnell" for K. P. O'Donnell.

### Relevant uncited work

- A standard reference on interpreting Curie–Weiss deviations would let readers judge whether a departure near 2θ_CW is distinctive: Mugiraneza & Hallas, Commun. Phys. 5, 95 (2022), doi:10.1038/s42005-022-00853-y (to be verified in Phase 4 if relied on).
