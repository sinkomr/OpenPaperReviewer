# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (`C-AVAILABILITY`, `C-UNCERTAINTY`, `C-CONTROLS`, `C-PROCESSING`, `C-EVIDENCE`, `C-CONSISTENCY`, `C-STATISTICS`), and ad hoc items for the techniques that carry the headline. There are no user concerns (standard review).

Techniques the paper uses: transient XUV reflection spectroscopy at 10° grazing incidence; DFT and Bethe–Salpeter (OCEAN) modelling of core-level spectra with a state-filling model; singular value decomposition of the transient map; exponential fits to kinetic traces; sine fit and Fourier transform of an oscillating trace. Ad hoc items were written for the XUV reflection measurement and its excitation regime (P-22 to P-25), the state-filling model (P-26, P-27), the SVD (P-28) and the coherent-phonon analysis (P-29 to P-31).

Dropped core items: `C-STATISTICS` item 2 (effect sizes, not only thresholds), because the paper applies no significance test; the blinding part of `C-CONTROLS` item 2, which has no counterpart in this kind of experiment (its randomisation part is kept as P-7, as scan ordering).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or the analysis described well enough to repeat (SVD, fits, FFT, modified OCEAN)? | C-AVAILABILITY 2 | SI Notes 3, 4 |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained (time constants, period, fluence, carrier density, energy shift)? | C-UNCERTAINTY 1 | pp. 4, 7, 8, 10 |
| P-4 | Are uncertainties carried into derived quantities (carrier density from fluence; frequency from period)? | C-UNCERTAINTY 2 | pp. 4, 10 |
| P-5 | Is the calibration described: XUV energy axis, time zero, instrument response, fluence? | C-UNCERTAINTY 3 | SI Note 2 |
| P-6 | Is there a comparison in which the claimed effect should be absent (pump-off stability, another spectral region or edge for the oscillation, another fluence)? | C-CONTROLS 1 | Figs. 2–4 |
| P-7 | Were delay points taken in an order, and scans repeated, so that drift cannot imitate dynamics? | C-CONTROLS 2 (randomisation part) | Figs. 2a, 3a, 4a |
| P-8 | Is each ordinary alternative to a headline interpretation tested by a measurement, not only argued? | C-CONTROLS 3 | pp. 6–11 |
| P-9 | Is each processing step described well enough to repeat (referencing, averaging windows, SVD truncation, weighting in Fig. S2b, normalisation in Figs. 2b, 3b)? | C-PROCESSING 1 | SI Notes 2, 3 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 2a, 3a |
| P-11 | Do the features that claims rest on survive reasonable changes of processing (energy window, fit range, number of SVD components)? | C-PROCESSING 3 | Figs. 2d, 3d, 4a, S2 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | none registered at tier 3; applied to the tier-2 headline interpretations |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each conclusion in the abstract and summary correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract; p. 11 |
| P-15 | Does any quoted value lie beyond an established limit or far from values reported by others, and is that addressed (carrier density per cluster; fluence)? | C-EVIDENCE 4 | p. 4 |
| P-16 | Are the same samples, values and units given everywhere (cutoff energies, period and frequency, edge labels)? | C-CONSISTENCY 1 | captions against text |
| P-17 | Can quoted derived numbers be recomputed (270 fs against 3.6 THz; 0.6 eV cutoff difference; carrier density)? | C-CONSISTENCY 2 | pp. 4, 9, 10 |
| P-18 | Does each figure show what the text says it shows, with axes that allow checking? | C-CONSISTENCY 3 | Figs. 2–4, S2 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2d and 4a (two windows of one map) |
| P-20 | Is the number of independent samples and scans stated? | C-STATISTICS 1 | SI Notes 1, 2 |
| P-21 | Are analysis choices disclosed (which delays and windows are shown, how "best" model cutoffs were chosen) and is the scatter in keeping with the measurement? | C-STATISTICS 3, 4 | Figs. 2b, 3b, 2d, 3d, 4a |
| P-22 | In a reflection geometry, are changes in both the real and imaginary parts of the refractive index treated, so that a change in reflectivity is not read directly as a change in absorption? Benchmark: C-004 | ad hoc | p. 5; SI Note 4.B |
| P-23 | Is the excitation density placed against the material's known density-dependent behaviour (polaron saturation, Auger recombination)? Benchmarks: C-002, C-006 | ad hoc | p. 4 |
| P-24 | Is the lattice temperature rise at the stated fluence estimated and compared with the material's thermal stability, and is a fluence dependence or damage check shown? Benchmark: C-003 | ad hoc | p. 4; SI Note 2 |
| P-25 | Is the time resolution (instrument response, time-zero uncertainty) stated and short against the dynamics claimed? Benchmark: C-007 (reports phase with uncertainty and a stated excitation pulse) | ad hoc | SI Note 2; Fig. 4a |
| P-26 | Is the set of modelled carrier occupations fine enough to discriminate between scenarios, and is the agreement with experiment quantified? Benchmark: C-004 (560 occupations) | ad hoc | Figs. 2b, 3b, S4, S5 |
| P-27 | Does the excited-state core-level model include density-dependent screening of the core exciton, not only state blocking? Benchmark: C-009 | ad hoc | SI Note 4.B |
| P-28 | Are singular values shown, and is the identification of orthogonal SVD components with physical processes justified? | ad hoc; unverified judgement (no benchmark source was opened) | SI Note 3, Fig. S2 |
| P-29 | Is the oscillation frequency resolved by the record length, shown above a noise floor, and consistent between the time-domain fit and the Fourier transform? | ad hoc; unverified judgement for the general practice; C-007 as an example of practice | Fig. 4 |
| P-30 | Is the oscillation phase quantified with an uncertainty that includes the time-zero uncertainty, before a displacive mechanism is inferred? Benchmarks: C-007; C-010 (unverified) | ad hoc | p. 10 |
| P-31 | Is the distinction between displacive and impulsive Raman generation valid for an absorbing material from phase alone? Benchmarks: C-010, C-011 (both unverified; this item is unverified judgement) | ad hoc | p. 10 |

## Part B: Reference triage

Record check: all 41 main-text references and seven of the SI references with titles were looked up by DOI with the method's record script; all 48 records match (first author, year, title). No correction or retraction notice was returned for the records examined in detail below. Access to the sources themselves was limited in this run to arXiv, Crossref and Semantic Scholar records, and nature.com.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [18] Lee et al., Adv. Mater. 2019 | Sole support for the phonon-mode assignment; one of three for DECP | pp. 2, 3, 10 | matches | none found | high |
| [5] Zhong et al., Nano Lett. 2018 (also SI ref 6) | Comparison for the band gap; source for the carrier density | pp. 3, 4; SI p. 16 | matches | none found | high |
| [24] Shih & Berkelbach, J. Chem. Phys. 2024 | Source for VBM at Γ and CBM at T | pp. 2, 4 | matches | none found | high |
| [17] Tulyagankhodjaev et al., Science 2023 | Background for transport; basis of the significance statement | pp. 2, 3 | matches | none found | high |
| [39] Adelman et al., Phys. Rev. B 2025 | Sole support for "DECP is hole-mediated" | p. 10 | matches | none found | high |
| [37] Zeiger et al., Phys. Rev. B 1992 | Theoretical basis for DECP | p. 10 | matches | none found | high |
| [38] Stevens et al., Phys. Rev. B 2002 | Theoretical basis for the DECP/ISRS distinction | p. 10 | matches | none found | high |
| [36] Clancy et al., Phys. Rev. B 2012 | Sole support for the Se 3d spin–orbit spacing | p. 8 | matches; the title concerns iridium compounds | none found | high |
| [35] Rossi et al., Commun. Mater. 2025 | Sole support for the band-gap-renormalisation mechanism | p. 7 | matches | none found | high |
| SI [3] Liu et al., J. Phys. Chem. Lett. 2023 | Basis of the method (same spectrometer and modelling) | SI p. 16 | matches | none found | high |
| [9] Telford et al., Nano Lett. 2020 | Significance (superconductivity on doping) | pp. 2, 11 | matches | none found | medium |
| [6] Kim et al., Appl. Phys. Lett. 2020 | Background on carrier dynamics in this material | p. 2 | matches | none found | medium |
| [33] Klein et al., J. Phys. Chem. C 2023 (also SI ref 14) | Basis of the excited-state BSE method | pp. 6, 8; SI p. 18 | matches | none found | medium |
| [34] Molesky et al., J. Phys. Chem. C 2021 | Support for the state-filling reading | pp. 6, 8 | matches | none found | medium |
| [27] Zong et al., Nat. Rev. Mater. 2023 | Support for the technique | p. 4 | matches | none found | medium |
| [28]–[32] | Software (Quantum ESPRESSO, OCEAN) | p. 6 | match | none found | medium |
| [25], [26] | Significance (thermal transport) | p. 3 | match | none found | low |

Background, low priority, records match: [1]–[4], [7], [8], [10]–[16], [19]–[23]; SI [1], [2], [4], [5], [7], [8].

Incomplete or placeholder citations:
- References [40] and [41] are in the list but are not cited anywhere in the text.
- Reference [3] is printed as "Chem. Soc. Rev. 55, 5642–5668 (2026)" and [4], [11] as "Adv. Funct. Mater. 36 ... (2026)"; the records exist (Crossref gives online years 2025–2026).
- Reference [19] (Xing et al., "a layered metallic superatomic crystal") is cited on p. 2 among studies "in Re6Se8Cl2"; by its title it concerns a metallic compound, not this semiconductor. Not checked beyond the record.

Relevant work the paper does not use where a reader would expect it:
- Its own SI reference [3] (C-004) and reference [35] (C-009) both say that carrier-density-dependent screening and the real part of the refractive index shape transient core-level spectra; the model in this paper leaves both out (see P-22, P-27).
- Its own reference [17] (C-002) reports a saturation density for the transport behaviour that the paper's significance statements invoke; the experiment is run more than three orders of magnitude above it (see P-23).
- Its own reference [9] (C-003) reports thermally driven loss of surface chlorine from this compound (see P-24).

## Citations opened in this phase

| Id | Source | Access | Used for |
|---|---|---|---|
| C-001 | Shih & Berkelbach, J. Chem. Phys. 160, 204705 (2024); arXiv:2401.14312 | full text | [24] |
| C-002 | Tulyagankhodjaev et al., Science 382, 438 (2023); arXiv:2306.07808 | full text | [17]; P-23 |
| C-003 | Telford et al., Nano Lett. 20, 1718 (2020); arXiv:1906.10785 | full text | [9]; P-24 |
| C-004 | Liu et al., J. Phys. Chem. Lett. 14, 2106 (2023); arXiv:2108.02262 | full text | SI [3]; P-22, P-26 |
| C-005 | Lee et al., Adv. Mater. 31, 1903209 (2019) | abstract | [18] |
| C-006 | Kim et al., Appl. Phys. Lett. 116, 201109 (2020) | abstract | [6]; P-23 |
| C-007 | Adelman et al., Phys. Rev. B 111, 184315 (2025); arXiv:2411.09035 | full text | [39]; P-25, P-29, P-30 |
| C-008 | Clancy et al., Phys. Rev. B 86, 195131 (2012); arXiv:1205.6540 | abstract | [36] |
| C-009 | Rossi et al., Commun. Mater. 6, 191 (2025) | abstract | [35]; P-27 |
| C-010 | Zeiger et al., Phys. Rev. B 45, 768 (1992) | metadata | [37]; P-30, P-31 (unverified) |
| C-011 | Stevens, Kuhl & Merlin, Phys. Rev. B 65, 144304 (2002) | metadata | [38]; P-31 (unverified) |
| C-012 | Zhong et al., Nano Lett. 18, 1483 (2018) | metadata | [5] (unverified) |
| C-013 | Klein et al., J. Phys. Chem. C 127, 1077 (2023); arXiv:2209.06347 | abstract | [33] |
