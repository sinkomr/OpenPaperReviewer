# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses, in the order of how much a headline rests on them: (1) time-resolved Faraday rotation with helicity modulation; (2) optical-centrifuge excitation with time-resolved Raman readout of a phonon population; (3) circular-polarization-resolved magneto-Raman spectroscopy and the derived phonon magnetic moment; (4) first-principles (DFPT) phonon and Raman-tensor calculation (details only in the supplement, not supplied); (5) a rate-equation model of phonon and spin populations. Ad hoc items were written for (1), (2) and (3). None was written for (4), whose results are not in the main text, or for (5), which the core cards cover.

Core cards were all applied. No core item was dropped: the paper shows processed data (fits, a subtraction of single-beam signals, deconvolved lifetimes), so C-PROCESSING applies, and it reports measured and derived quantities, so C-UNCERTAINTY applies.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; p. 10 |
| P-2 | Is the analysis described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Eq. 1–2, fits, Figs. 2C, 3A, 4 |
| P-3 | Does each headline quantity (0.07 moment, 6 ps, 281 ps, 74 ps, 0.008 THz, 10 µT) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | pp. 3, 6, 8, 9–10 |
| P-4 | Are uncertainties propagated into derived quantities (moment, effective field, lifetimes, 20 mT)? | C-UNCERTAINTY 2 | pp. 3, 6, 9–10 |
| P-5 | Is calibration described: µrad to magnetization (Verdet constant), temperature, pump energy, spot size? | C-UNCERTAINTY 3 | Fig. 3, Fig. 4B, p. 10 |
| P-6 | Is there a control in which the effect should be absent, and is it shown? | C-CONTROLS 1 | Fig. 3A (1.96 THz), single-beam subtraction |
| P-7 | Were randomization, blinding or a fixed analysis protocol used or stated? | C-CONTROLS 2 | Figs. 3, 4 |
| P-8 | Is each ordinary alternative to PIFE excluded by a measurement, not only by argument? | C-CONTROLS 3 | pp. 7–8 |
| P-9 | Is each processing step described (single-beam subtraction, deconvolution, four-wave-mixing fit, boxcar and lock-in)? | C-PROCESSING 1 | pp. 3, 4, 6; Fig. 2A |
| P-10 | Are raw traces shown beside processed ones for the headline results? | C-PROCESSING 2 | Figs. 2C, 3A |
| P-11 | Does the result survive reasonable processing choices (fit window, model)? | C-PROCESSING 3 | Eq. 2 fits, τs |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | 281 ps lifetime; "never applied to solids"; PIFE assignment |
| P-13 | Do independent kinds of measurement support each headline claim? | C-EVIDENCE 2 | PIFE assignment; phonon lifetime |
| P-14 | Does each abstract and conclusion statement trace to a result, at the same strength? | C-EVIDENCE 3 | Abstract; p. 10 |
| P-15 | Does any value lie beyond established limits or far from others' values? | C-EVIDENCE 4 | 281 ps lifetime; 0.07 moment |
| P-16 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can the quoted numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | 0.07 moment vs Fig. 1B; 0.008 THz vs Fig. 4A; 2.5 τ = 350 ps; 47 GW/cm² |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate panels show separate data (no repeated traces)? | C-CONSISTENCY 4 | Figs. 3A, 3B, 4B |
| P-20 | Is the number of independent samples and repeats stated? | C-STATISTICS 1 | Figs. 2C, 3, 4 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 3B, 4B |
| P-22 | Are exclusions, representative-example choices and analysis choices disclosed? | C-STATISTICS 3 | Figs. 3, 4B |
| P-23 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Fig. 3A (smooth), Fig. 2C, Fig. 4B |

### User items

None (standard review; the intake question was not asked because the run is automated).

### Ad hoc items

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is a helicity-odd Faraday signal shown to come from spin magnetization, by a control with the same lattice and no 4f spins, or by a field-calibrated comparison? | Faraday rotation | Kirilyuk, Kimel, Rasing, Rev. Mod. Phys. 82, 2731 (2010), doi:10.1103/RevModPhys.82.2731 | Fig. 3; p. 7 |
| P-25 | Is the rotation converted to magnetization with a Verdet constant measured or tabulated at the probe wavelength and the sample temperature? | Faraday rotation | Vasyliev et al., Opt. Express 20, 14460 (2012), doi:10.1364/oe.20.014460; Leycuras et al., J. Appl. Phys. 55, 2161 (1984), doi:10.1063/1.333596 | p. 10; Fig. 4B |
| P-26 | Is a power law established over enough range, with the exponent and its uncertainty, and are multiphoton absorption and heating considered? | Pump-probe power dependence | Unverified judgement: standard nonlinear-optics practice (e.g. R. W. Boyd, Nonlinear Optics, 3rd ed., 2008; no identifier) | Fig. 3B |
| P-27 | Is a long phonon population lifetime backed by a temperature dependence, and are non-phonon contributions to the Raman signal excluded? | Time-resolved Raman of a phonon | Aku-Leh et al., Phys. Rev. B 71, 205211 (2005), doi:10.1103/physrevb.71.205211 (ref 43 of the paper) | Fig. 2C; p. 6 |
| P-28 | Is the phonon magnetic moment defined (what splitting corresponds to which μ), is it reported with its field and temperature, and is it compared with the established definitions? | Magneto-Raman | Chaudhary et al., Phys. Rev. B 110, 094401 (2024), doi:10.1103/physrevb.110.094401 (ref 14); Juraschek and Spaldin, Phys. Rev. Mater. 3, 064405 (2019), doi:10.1103/physrevmaterials.3.064405 (ref 42) | Fig. 1B; p. 3 |

Benchmarks that are not in the paper (Kirilyuk RMP, Boyd) are recalled and go through Phase 7. P-26 is marked as an unverified judgement.

## Part B: Reference triage

Record checks come from a Crossref/arXiv lookup of 29 references that have an identifier (`verify_citations.py`), run on 2026-12-18: all 29 records match as cited. One record carries a notice (ref 44).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 8 Luo et al., Science 382, 698 (2023) | Basis of the method (Eq. 1–2, effective field, spin/phonon lifetimes); comparison for the 0.6 ps IR-mode lifetime; source of "longer spin relaxation lifetime observed at 1.4 K" | pp. 3, 6, 7, 9 | matches (doi:10.1126/science.adi9601; arXiv:2306.03852) | none | high |
| 21 Zalewski et al., arXiv:2607.08519 | Cited for polaritonic IR-phonon behaviour; reports a competing crystal-field route to helicity-dependent magnetization in CeF3 | p. 2 | matches | none (preprint) | high |
| 33 Wefers, Kawashima, Nelson, J. Chem. Phys. 108, 10248 (1998) | Prior rotational control in crystalline solids (bears on "never applied to solids") | p. 2 | matches | none | high |
| 34 Korobenko, Milner, Milner, PRL 112, 113004 (2014) | Optical centrifuge and Stokes/anti-Stokes selection rule | pp. 2, 4 | matches | none | high |
| 53 Milner et al., PRL 127, 073901 (2021) | Mechanical Faraday effect (basis for the 10^-8 rad estimate) | p. 7 | matches | none | high |
| 70 Leycuras et al., J. Appl. Phys. 55, 2161 (1984); 71 Vasyliev et al., Opt. Express 20, 14460 (2012) | Source of the Verdet constant and its relation to susceptibility; "Faraday constant of CeF3" | p. 7, p. 10; Supplementary Sec. 6 (not cited in main text) | match | none | high (key number) |
| 41 Gerlinger, Schaack, PRB 33, 7438 (1986); 23 Schaack, J. Phys. C 9, L297 (1976); 24 Schaack, Phys. B+C 89, 195 (1977) | Zeeman splitting of other Eg modes; earlier CeF3 magneto-Raman ("previously been overlooked") | pp. 2, 3 | match | none | high (bears on novelty of the mode) |
| 14 Chaudhary et al., PRB 110, 094401 (2024); 55 Thalmeier, Fulde, Z. Phys. B 26, 323 (1977); 45 Thalmeier, Fulde, Z. Phys. B 22, 359 (1975) | Theoretical basis of the phonon magnetic moment from CEF coupling | pp. 3, 8 | 14 matches; 55 and 45 have no identifier (not checked) | none | medium |
| 57 Battiato et al., PRB 89, 014413 (2014); 72 Pershan et al., Phys. Rev. 143, 574 (1966) | Theory of the optical inverse Faraday effect | pp. 8, Sec. 6 | match | none | medium |
| 50 Savinkov et al., J. Low Temp. Phys. 185, 603 (2016); 56 Baker, Rubins, Proc. Phys. Soc. 78, 1353 (1961) | Susceptibility and g-factor of Ce3+ | pp. 6, 8 | 50 matches; 56 no identifier | none | medium |
| 44 Lin et al., PRL 136, 116903 (2026); 43 Aku-Leh et al., PRB 71, 205211 (2005) | Why a low-frequency shear mode may live long; decay rate increases with acoustic phonon population | pp. 3, 9 | match | 44: Crossref lists a publisher correction (doi:10.1103/qysd-d6rn, 2026-04-22) | medium (44 carries a correction notice; the claim leaning on it is secondary, so it goes on the list only for a notice check) |
| 48 Maehrlein et al., PRL 119, 127402 (2017) | Basis of Eq. 1 | p. 6 | matches | none | medium |
| 58 Wang et al., PRA 112, 053102 (2025) | Source for the frequency drift in the centrifuge | p. 10 | matches | none | low |
| 10, 42, 66 Juraschek et al.; 12, 17, 18 | Theory of phonon magnetic moments and effective fields | p. 2 | 10, 42, 66 match; 12, 17, 18 not checked | none | low |
| Background (1–7, 9, 11, 13, 15, 16, 19, 20, 22, 25–32, 35–40, 46, 47, 49, 51, 52, 54, 59, 60–65, 67–69, 73) | Background, methods, supplement-only references | various | all with identifiers match (see above); the rest not checked | none | low |

### Incomplete or placeholder citations

- References 60–73 appear in the list but are not cited anywhere in the 10 pages of main text (their numbers run past the last in-text citation, 59). They presumably belong to the supplement, so the main-text list is incomplete as given.
- Supplementary Sec. 3, Sec. 6, Figs. S2–S4, Table S1 are cited but not supplied.
- Ref 21 is cited with only the arXiv identifier and "[Preprint] (2026)", acceptable for a preprint.

### Relevant work not cited

- R. Merlin, "Magnetophononics and the chiral phonon misnomer", PNAS Nexus 4, pgaf002 (2025). It is cited by ref 21 and questions the interpretation of phonon magnetic moments inferred from magneto-Raman Zeeman splittings. A reader would expect it in a paper whose first result is a phonon magnetic moment inferred this way. It goes through verification in Phase 7 (its record is checked in Phase 4).
- Zalewski et al. (ref 21) is cited, but only for polaritons; its main finding is not discussed (see Q-12).

## Reading list for Phase 4

High priority: 8, 21, 33, 34, 53, 70/71, 41/23/24. Of these, the ones that can be opened and are open in this run are listed in Phase 4. Ref 44 is also checked for its notice. Refs 55 and 45 (Z. Phys. B) have no accessible full text.
