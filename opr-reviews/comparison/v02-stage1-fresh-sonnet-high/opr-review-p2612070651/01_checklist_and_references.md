# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: time-resolved X-ray diffraction (XFEL and synchrotron, Bragg and superlattice reflections), time-resolved second-harmonic generation (SHG), SHG polarimetry, static X-ray diffraction and X-ray fluorescence, coherent-phonon analysis (damped-sinusoid fit, Fourier transform, displacive-excitation model), strain-wave (picosecond acoustics) analysis. Ad hoc items are written for four of them: coherent-phonon analysis, strain-wave analysis, time-resolved SHG and pump-probe heating. Sputter growth and static XRD are routine and get no ad hoc items.

No user concerns (standard review). Core-card items dropped as plainly not applicable: the random-allocation and blinding parts of C-CONTROLS item 2 are kept only as the question "was the analysis fixed in advance", because there are no subjects or allocation; C-STATISTICS item 1 is kept in its sample-count form (independent samples = films).

### Core cards

C-AVAILABILITY
- P-1. Are the data behind the main results available, with an identifier? (Applies to all figures; Data Availability, p. 28.)
- P-2. Is the analysis described well enough to repeat? (Fits and FFT in Methods pp. 27-28; Figs. 2-3.)

C-UNCERTAINTY
- P-3. Does each headline quantity carry an uncertainty, and how was it obtained? (Fit parameters p. 15; Δq, ΔI/I and SHG points in Fig. 2; film thickness p. 10; Δc/c p. 21.)
- P-4. Are uncertainties carried into derived quantities (strain velocity, Δc/c, frequency, phase)? (pp. 14, 15, 19, 21.)
- P-5. Is calibration described (time zero and relative time zero between XFEL, SR and SHG setups; q scale; fluence and absorbed fluence)? (Methods pp. 25-27.)

C-CONTROLS
- P-6. Is there a measurement in which the claimed effect should be absent (a control sample or condition: above the ordering temperature, substrate only, off-resonant pump)? (Whole paper.)
- P-7. Was the analysis fixed before the data were seen (fit model, windows, choice of delay for fluence scans)? (Methods p. 27; SI Note 4.)
- P-8. For each headline interpretation, is each ordinary alternative tested by a measurement (heating, resonant optical response, in-plane vs out-of-plane displacement, other phonon modes, twin domains, secondary phases)? (pp. 14-23.)

C-PROCESSING
- P-9. Is each step between raw data and plotted result described (Gaussian peak fit, region-of-interest integration, background subtraction, FFT)? (Methods pp. 27-28; Figs. 2-3.)
- P-10. Are unprocessed data shown next to the processed version for the headline results? (Fig. 3a shows measured and residual; Fig. 1d,e show profiles.)
- P-11. Do the features the claims rest on survive reasonable changes in processing (background model for the oscillation, fit window, FFT window)? (Fig. 3; pp. 15-19.)

C-EVIDENCE
- P-12. For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? (Headline 6 and 8 of Phase 0: general conclusions and the speed-limit statement.)
- P-13. Does more than one independent kind of measurement support each headline claim? (SHG, XRD; no resonant, spectroscopic or lattice-dynamical second line for the mode assignment or ns mechanism.)
- P-14. Does each conclusion in the abstract and final section correspond to a result in the body, stated no more strongly than that result? (Abstract; p. 23-24.)
- P-15. Does any quoted or plotted value lie beyond an established limit? (Strain velocity, frequency, polarization numbers, SHG saturation.)

C-CONSISTENCY
- P-16. Is each quantity the same wherever it appears (instrument response 30 fs vs 100 fs; 15 vs 16 ps; "single-domain" vs twin fraction; Fig. 2b vs SI Fig. 7a at the same fluence)?
- P-17. Can the quoted numbers be recomputed (f from T, Δc/c from Δq, Vs from d/t, acoustic frequency, q(009))?
- P-18. Does each figure show what the text says it shows (Fig. 2, Fig. 3a, SI Fig. 4)?
- P-19. Where two panels are presented as separate measurements, do they show different data (XFEL and SR panels, SI Fig. 7a against Fig. 2b)?

C-STATISTICS
- P-20. Is the number of independent samples stated (one film; number of scans)? (Whole paper.)
- P-21. Are conclusions based on effect sizes with uncertainties (ΔI/I, Δq with bands) rather than thresholds? (Fig. 2; SI Figs. 4-7.)
- P-22. Are analysis choices disclosed (which traces are shown, exclusions, fit ranges, fluence for each figure)?
- P-23. Does the scatter fit the measurement (SHG scatter about ±0.02 with no stated errors; Fig. 2b smoothness)?

### Ad hoc items

Coherent-phonon analysis
- P-24. Is the phase of a coherent oscillation (cosine or sine) taken from a fit whose time zero and background model are independent of the phase, and are the fit sensitivity and time-zero uncertainty stated? Source: Zeiger et al., Phys. Rev. B 45, 768 (1992) [C-005] (cosine dependence is the displacive-excitation signature, with t = 0 the pump arrival). Applies to pp. 15, 19, Fig. 3a.
- P-25. Is the symmetry or character of an assigned mode fixed by something beyond a frequency coincidence (Raman or THz data on the same compound, a lattice-dynamics calculation, polarization or geometry dependence)? Source: the same displacive-excitation theory applies only to fully symmetric modes [C-005]; for the assignment itself no verified benchmark source was opened, so this item is an unverified judgement. Applies to p. 17.

Strain-wave analysis
- P-26. Is a transit-time versus sound-velocity comparison made with the film thickness and the timing read from the data, each with an uncertainty, and with the penetration depth of the pump accounted for? Source: Thomsen et al., Phys. Rev. B 34, 4129 (1986) [C-013] (relation of the stress pulse shape to the optical and acoustic properties). Applies to pp. 12-14.

Time-resolved SHG
- P-27. Is an SHG intensity change interpreted as a change of polar order only after the linear optical response (reflectivity or absorption at the probe and SH wavelengths, probed depth) has been measured or bounded for the same sample and conditions? Source: Fiebig, Pavlov and Pisarev, J. Opt. Soc. Am. B 22, 96 (2005) [C-014]; the same-group LuFe2O4 paper gives a reflectance control at 1300 nm for the bulk crystal [C-001]. Applies to pp. 14, 21, 27.

Pump-probe heating
- P-28. Is the transient temperature rise estimated from the absorbed fluence and heat capacity, and compared with the static temperature dependence of the observable, before a slow signal is attributed to a non-thermal process? No verified benchmark source was opened; this item is an unverified judgement. Applies to pp. 15, 21-23, SI Fig. 2b.

## Part B: Reference triage

Record check: every reference with a DOI or arXiv identifier (54 DOIs, 1 arXiv identifier, all 55 references) was looked up with `scripts/verify_citations.py` (Crossref; arXiv API for ref. 29). The identifiers were found by me (Crossref bibliographic search and the arXiv API) because the paper prints none. All 55 match the reference text in first author, year and title (the script reports title "not found in the reference text" for refs 27, 28, 35, 37, 45, 53 only because of subscripts or chemical formulae in the printed titles; compared by hand, they agree).

Notices found:
- Ref. 31 (Buzzi et al., Nat. Rev. Mater. 2018): a Publisher Correction exists (doi:10.1038/s41578-018-0028-5). Background reference only.
- Ref. 37 (Wang et al., J. Phys. Soc. Jpn. 94, 094802): an Erratum exists (doi:10.7566/jpsj.94.118001, 2025-11-15). Its content could not be opened (publisher host not reachable). Ref. 37 is one of two references for "nominally identical films" (p. 10) and for the SHG tensor ratio comparison in SI Note 2.
- Ref. 51 (Amano et al., Nat. Phys. 2024): a Publisher Correction exists (doi:10.1038/s41567-024-02699-3). Used only as a comparison.
- Ref. 11 (Chen et al., Phys. Rev. B 94, 180104): a published Comment exists (Durbin, Phys. Rev. B 97, 226101 (2018)) [C-017]. Ref. 11 is background in the Introduction.
- No retraction or expression of concern was found on any reference.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 22 Yu 2024 | Comparison and source of the excitation scheme; sole support for the LuFe2O4 TR-SHG precedent and the 200-ps SHG persistence | pp. 7, 10, 14, 27 | matches | none | high |
| 25 Fujiwara 2021 | Theoretical and structural basis: Cm polar ground state, 12.9 µC cm-2, 16.5°, 400 K, SHG vs charge-order correlation length, high-temperature decorrelated phase | pp. 7, 11, 16, 19, 21, 22 | matches | none | high |
| 47 Zeiger 1992 | Theoretical basis of the displacive-excitation argument and the cosine-phase test | pp. 18, 19 | matches | none | high |
| 42 Lee 2015 | Source of a key number (Vs = 5.88 nm ps-1) | p. 14 | matches | none | high |
| 48 Rettig 2019 | Comparison supporting "follows, not drives" | pp. 18-19 | matches | none | medium |
| 46 Liu 2017 | One of several supports for the mode-charge-order coupling | p. 18 | matches | none | medium |
| 43 Pizzi 2021, 44 Tan 2012, 45 Zhao 2013 | Source of numbers (shear-mode frequencies, 100 cm-1 boundary) behind the mode assignment | p. 17 | matches | none | medium |
| 8 Hoang 2025 | Comparison for conventional ferroelectrics (polarization and strain) | pp. 4, 23 | matches | none | medium |
| 35 Sakagami 2021 | Basis of the growth method and the single-domain claim | pp. 10, 24 | matches | none | medium |
| 36 Yu 2023, 37 Wang 2025 | One of several supports for "nominally identical films" and the SHG tensor ratio | pp. 10, SI p. 7 | matches | 37: erratum (C-016) | medium (36), medium (37) |
| 51 Amano 2024 | Comparison (strain-wave-paced IMT in V2O3) | p. 23 | matches | publisher correction (C-019) | low |
| 10 Daranciang 2012, 9 von Korff Schmising 2007, 11 Chen 2016, 12 Mankowsky 2017, 13 von Hoegen 2018, 14 Li 2019, 15 Kozina 2019 | Background (ferroelectric dynamics literature) | pp. 4-5 | matches | 11: comment (C-017) | low |
| 16 Ikeda 2005, 23 Nagano 2007, 24 Ishihara 2010, 26 Angst 2008, 27 de Groot 2012, 28 Konishi 2023, 29 Kikkawa 2026 (arXiv), 30 Itoh 2025 | Background (RFe2O4 literature) | pp. 5-8 | matches | none | low |
| 1-7, 17-21, 31-34, 38-41, 49-50, 52-55 | Background and instrument references | pp. 1-9, 25-27 | matches | 31: correction (C-020) | low |

Background references with a record that does not match: none. References that could not be found: none.

Incomplete or placeholder citations in the text: none found. Every numbered citation in the text has an entry; ref. 29 is an arXiv preprint dated 2026 (record confirmed; its abstract reports current-pulse modulation of non-reciprocal resistivity with sign reversal in LuFe2O4 [C-018], a statement about the charge-ordering direction rather than the polarization as such).

Relevant work not cited:
- H. Itoh et al., Ultrafast melting of charge ordering in LuFe2O4 probed by terahertz spectroscopy, J. Lumin. 133, 149-151 (2013) [C-015]: an earlier ultrafast study of charge-order melting in the same family, cited in the LuFe2O4 TR-SHG paper (ref. 22) but not here. Its content was not opened (record only), so what it reports is unverified. A reader of the Introduction's account of "initial ultrafast studies" (p. 7) would expect it to be named.
- Time-resolved structural work on RFe2O4 compounds: none was found by a title search in the OpenAlex index, other than the paper under review.

## Reading list carried to Phase 4 (fixed after Phase 2)

Refs 22, 25, 42, 47, 48, 46, 43, 44, 45, 8, 35, 51. Ref. 37's erratum was not reachable.
