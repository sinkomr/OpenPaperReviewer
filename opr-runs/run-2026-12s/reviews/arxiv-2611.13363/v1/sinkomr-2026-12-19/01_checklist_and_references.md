# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: transient XUV reflection–absorption spectroscopy (HHG probe, 10° grazing incidence); singular value decomposition of the transient spectrum; DFT (PBE) band structure; BSE core-level spectra with an excited-state "state-filling" model (OCEAN); fitting of kinetic traces and of a coherent oscillation; FFT; crystal growth by chemical vapour transport. Ad hoc items were written for the five techniques that carry the headline claims (coherent-phonon analysis, XUV state-filling interpretation in reflection, SVD assignment, BSE-to-experiment comparison, DFT electronic structure against known values of the material).

Core cards dropped: C-CONTROLS item 2 (randomisation, blinding) because it plainly does not apply to a spectroscopic measurement on one crystal. All other core items are kept.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (raw and processed transient spectra) available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; end matter |
| P-2 | Is the analysis code available or the analysis (SVD, kinetic fits, FFT, BSE state-filling construction) described precisely enough to repeat? | C-AVAILABILITY 2 | SI Notes 3–4; Figs. 2–4 |
| P-3 | Does each reported quantity (τ values, 270 fs period, 0.4 eV shift, 0.6 eV cutoff difference, 4.1 × 10^21 cm^-3) carry an uncertainty with its origin stated? | C-UNCERTAINTY 1 | pp. 4–10, Figs. 2d, 3d, 4 |
| P-4 | Are uncertainties carried through to derived quantities (carrier density, cutoff energies, phase, assignments)? | C-UNCERTAINTY 2 | p. 4, SI p. 16, Sec. on BSE |
| P-5 | Are calibrations described: XUV energy axis, time zero and instrument response, fluence and spot size? | C-UNCERTAINTY 3 | SI Note 2 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. unpumped reference, fluence/polarisation dependence, a second sample or spot)? | C-CONTROLS 1 | Figs. 2–4 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Secs. on hole transfer, flat CBs, DECP |
| P-8 | Is each step from raw data to the plotted ΔOD, SVD components, kinetic traces and FFT described well enough to repeat? | C-PROCESSING 1 | SI Notes 2–3; Fig. 4 |
| P-9 | For the headline results, are raw and processed data shown side by side or available? | C-PROCESSING 2 | Figs. 2–4, S2 |
| P-10 | Do the features the claims rest on (46.5 eV BGR, 57.5 eV rise, 3.6 THz oscillation) survive reasonable changes to averaging windows, fit ranges, number of SVD components, FFT parameters? | C-PROCESSING 3 | Figs. 2d, 3d, 4, S2 |
| P-11 | For each tier-3 or exceptional claim, is the evidence stronger than for routine results? (No tier-3 claim was registered; applied to tier-2 headline claims.) | C-EVIDENCE 1 | headline claims |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | abstract, p. 11 |
| P-13 | Does each conclusion in the abstract and the final section correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | abstract; pp. 10–11 |
| P-14 | Does any quoted value lie beyond an established limit or far from reported values (band gap, carrier density, phonon frequencies)? | C-EVIDENCE 4 | pp. 4, 10 |
| P-15 | Are the same sample, conditions and values given consistently in abstract, text, captions and SI (cutoff energies, time constants, mode frequencies)? | C-CONSISTENCY 1 | pp. 5–10, SI p. 19 |
| P-16 | Can the numbers be recomputed from the inputs given (carrier density from fluence, period from frequency, 0.6 eV cutoff difference)? | C-CONSISTENCY 2 | pp. 4, 7–10; SI p. 16 |
| P-17 | Does each figure show what the text says it shows, with readable axes, units and labels? | C-CONSISTENCY 3 | Figs. 2d, 3b, 4a, S2 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2a/S2c, 2d/4a, 3a/3d |
| P-19 | Is the number of independent samples (crystals, spots, delay scans) stated, with what counts as one? | C-STATISTICS 1 | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties and not only on visual agreement? | C-STATISTICS 2 | BSE comparison; FFT peak |
| P-21 | Are analysis choices (which windows, which cutoff "best agrees", which FFT peak, number of SVD components) disclosed or fixed in advance? | C-STATISTICS 3 | Figs. 2–4, S2, S4–S5 |
| P-22 | Is the scatter consistent with the measurement (noise of kinetic traces, smooth theory curves vs data)? | C-STATISTICS 4 | Figs. 2d, 3d, 4a |
| P-23 | (ad hoc, coherent phonons) Is a coherent oscillation identified by a fit that reports frequency, damping and phase with uncertainties, using the instrument response and t0, and is the DECP-versus-ISRS call based on a phase that the time resolution can distinguish? Benchmark: Stevens, Kuhl, Merlin, PRB 65, 144304 (2002) [38]; Adelman et al., PRB 111, 184315 (2025) [39]. | ad hoc | p. 10, Fig. 4 |
| P-24 | (ad hoc, XUV state filling in reflection) Is the interpretation of a grazing-incidence reflectivity signal as absorption state-filling justified, and are carrier-density-dependent effects (core-exciton screening, band-gap renormalisation) considered at the density used? Benchmark: Rossi et al., Commun. Mater. 6, 191 (2025) [35]; Molesky et al., J. Phys. Chem. C 125, 9319 (2021) [34]. | ad hoc | pp. 4–7; SI p. 19 |
| P-25 | (ad hoc, SVD) Is the number of SVD components justified (singular values, residuals), and is the physical assignment of components supported by time-dependent weights as well as spectral shapes? Benchmark: SVD of XUV transient absorption with justified component count in [39]. | ad hoc | p. 6; SI Note 3, Fig. S2 |
| P-26 | (ad hoc, BSE vs experiment) Is the ground-state BSE spectrum validated against the measured static spectrum, is the excited-state comparison quantified, and are free parameters (cutoffs, scaling, offsets) declared? Benchmark: Klein et al., J. Phys. Chem. C 127, 1077 (2023) [33]; Vinson et al., PRB 83, 115106 (2011) [32]. | ad hoc | pp. 6–9; SI p. 18–20 |
| P-27 | (ad hoc, electronic structure of the material) Are the DFT gap and band widths consistent with measured values and prior work on Re6Se8Cl2 (gap, flatness, polaronic band flattening)? Benchmark: Tulyagankhodjaev et al., Science 382, 438 (2023) [17]. | ad hoc | pp. 3–4, 11; Fig. 1 |

All ad hoc benchmarks were opened in this run except [38] (judgement only; marked unverified).

## Part B: Reference triage

Reference record checks were done with `verify_citations.py` on 37 references for which a DOI could be found through Crossref (matches against the paper's reference text: first author, year, title). 36 matched; one lookup (ref. 21) failed with HTTP 429 and is marked not checked. References 13, 25, 28 and 29 were looked up by hand in Crossref (13, 28: match; 25: record found, a supplementary-information DOI; 29: not located by the automated query, marked not checked). Several matches for references 7, 8, 9, 20, 21, 23, 25 and 34 were to the supplementary-information record of the article DOI (title agrees, no authors in that record); for 34 the article record itself (doi:10.1021/acs.jpcc.1c02101) was read separately: authors Molesky et al., J. Phys. Chem. C 125, 9319 (2021), as cited.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Zhong et al., Nano Lett. 18, 1483 (2018) | source of a number (band gap "similar to measured and reported values"); crystal structure | p. 4; SI [6] | matches (doi:10.1021/acs.nanolett.7b05278) | none seen | medium (abstract elided by the publisher; full text not available) |
| [17] Tulyagankhodjaev et al., Science 382, 438 (2023) | background and comparison (exciton transport; flat bands); alternative-explanation source (polarons) | pp. 2, 3 | matches (doi:10.1126/science.adf2698; arXiv:2306.07808) | none seen | high |
| [18] Lee et al., Adv. Mater. 31, 1903209 (2019) | theoretical/experimental basis for the assignment of the 3.6 THz oscillation to the cluster-twisting mode and its frequency range; DECP versus ISRS | p. 4, p. 10 | matches (doi:10.1002/adma.201903209) | none seen | high |
| [39] Adelman et al., PRB 111, 184315 (2025) | sole cited support for "DECP is hole-mediated"; XUV-phonon analogue | p. 10 | matches (doi:10.1103/physrevb.111.184315; arXiv:2411.09035) | none seen | high |
| [35] Rossi et al., Commun. Mater. 6, 191 (2025) | sole cited support for band-gap renormalisation by Coulomb screening | p. 6 | matches (doi:10.1038/s43246-025-00909-w) | none seen | high |
| [34] Molesky et al., J. Phys. Chem. C 125, 9319 (2021) | support for state-filling interpretation of XUV spectra | pp. 6 | matches (doi:10.1021/acs.jpcc.1c02101) | none seen | medium |
| [33] Klein et al., J. Phys. Chem. C 127, 1077 (2023) | basis of the excited-state BSE method (self-cite) | pp. 6, 8; SI [14] | matches (doi:10.1021/acs.jpcc.2c06548) | none seen | medium (not opened) |
| [30]–[32] OCEAN/BSE codes | basis of the BSE method | p. 6 | match | none seen | low |
| [36] Clancy et al., PRB 86, 195131 (2012) | source of the ~1 eV Se 3d spin–orbit spacing | p. 8 | matches (doi:10.1103/physrevb.86.195131) | none seen | medium (cited for a number; title concerns Ir 5d compounds) |
| [37] Zeiger et al., PRB 45, 768 (1992); [38] Stevens, Kuhl, Merlin, PRB 65, 144304 (2002) | theoretical basis for cosine versus sine phase as DECP versus ISRS | p. 10 | match | none seen | medium (not opened) |
| [24] Shih, Berkelbach, J. Chem. Phys. 160, 204705 (2024) | band-structure statement (VBM at Γ, CBM at T) | p. 4 | matches | none seen | low |
| [40], [41] Li et al. (2020); Mozafari, Stafström (2013) | listed in references, never cited in the text | none | match | none seen | low (incomplete citation; see below) |

Background references, low priority, no mismatch, no notice: [1]–[4], [6]–[16], [20]–[23], [25]–[32] (21 and 29 not checked); [19] Xing et al., Phys. Rev. X 12, 041034 (2022), carries a correction notice on its record (Crossref lists "correction", doi:10.1103/physrevx.12.041034); it is cited only as background for "carrier, and phonon dynamics" (p. 3), so no claim leans on it. The references [3], [4], [11], [12] are dated 2026, which is consistent with the paper's submission date (9 Nov 2026).

Incomplete or placeholder citations in the text:
- [40] and [41] (polaron papers) are in the reference list but are not cited anywhere in the main text or SI.
- The SI cites "(cited SI ref. 6)" for the carrier-density value on p. 16 (SI ref. 6 is the Zhong et al. Nano Lett. paper), which does not obviously contain a calculation for this fluence; the calculation is not shown.

Relevant work the paper does not cite (only where a specific source can be named):
- Tulyagankhodjaev et al. [17] is cited, but its result that excitons in Re6Se8Cl2 form exciton-polarons with a ≈1.5 ps spectral redshift and saturate at 0.45–1.8 × 10^18 cm^-3 is not discussed; the polaronic response is the ordinary alternative for sub-ps to ps spectral evolution in this material. (Opened: arXiv:2306.07808.)

Reading list fixed after Phase 2 is in `02_claims_registry.md`.
