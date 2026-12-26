# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) time-resolved X-ray diffraction of a Bragg and a charge-order superlattice reflection at an XFEL and a synchrotron; (2) time-resolved second-harmonic generation (SHG); (3) damped-sinusoid fitting of a coherent oscillation and its interpretation by the displacive-excitation (DECP) model with a Landau free energy; (4) the acoustic strain-wave (transit-time) reading of the (0 0 9) shift; (5) static XRD and SHG polarimetry of the film. Ad hoc items are written for (1), (2), (3) and (4); (5) is a routine characterization and gets no ad hoc item.

Dropped core-card items: C-CONTROLS.2 (randomization and blinding: not applicable to a single-sample pump-probe measurement; the related question of whether the fit model was fixed before seeing the data is kept under P-21). The user-concern source is empty (standard review). All other core-card items are kept.

### Core cards

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-3 and the SI figures deposited or available, and where? | C-AVAILABILITY.1 | Data Availability, p. 28 |
| P-2 | Is the analysis (Gaussian fits, background-plus-oscillation fit, FFT, ROI treatment) described well enough to repeat, or is code available? | C-AVAILABILITY.2 | Methods pp. 27-28; Figs. 2-3 |
| P-3 | Does each headline quantity (time constants, f, T, τ, φ, Δq, ΔI/I plateaus, strain-wave velocity) carry an uncertainty and a stated origin? | C-UNCERTAINTY.1 | pp. 14-15, 21; Figs. 2-3 |
| P-4 | Are uncertainties carried into derived quantities (Δc/c, Vs, the ~100-fs and ~1-ns timescales, "no shift" limits)? | C-UNCERTAINTY.2 | pp. 14, 17, 21 |
| P-5 | Is calibration described (time zero and jitter, fluence, q scale, intensity normalization on/off, pump-spot overlap)? | C-UNCERTAINTY.3 | Methods pp. 25-27 |
| P-6 | Is there a comparison in which each effect should be absent and is shown absent (e.g. negative delays; pump off; a probe not coupled to the claimed mode)? | C-CONTROLS.1 | Figs. 2-3; SI Figs. 4, 6, 7 |
| P-7 | For each headline interpretation (electronic drive; displacive shear mode; charge hopping; polarization rotation), is each ordinary alternative tested by a measurement and not only argued? | C-CONTROLS.3 | Figs. 3-4; pp. 17-23 |
| P-8 | Is each processing step (background subtraction, ROI, Gaussian fits, FFT, baseline subtraction) described with parameters? | C-PROCESSING.1 | pp. 27-28; SI p. 9 |
| P-9 | Are unprocessed data shown or available for the key results (raw on/off intensities; raw ROI trace)? | C-PROCESSING.2 | Figs. 2b, 3a |
| P-10 | Do the oscillation and its phase survive changes to the background model, fit window and t0? | C-PROCESSING.3 | Fig. 3a,b; p. 15 |
| P-11 | For each tier-3 claim (H-4, H-5, H-7, H-9, H-10, H-11), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE.1 | pp. 17-24 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE.2 | Abstract; pp. 21-24 |
| P-13 | Does each conclusion in the abstract and Discussion correspond to a specific result, with the same scope? | C-EVIDENCE.3 | Abstract; pp. 19-24 |
| P-14 | Is any quoted or plotted value beyond a limit set by established knowledge (e.g. speed limits; sound velocity; known phonon energies)? | C-EVIDENCE.4 | pp. 14, 17 |
| P-15 | Does each quantity have the same value wherever it appears (abstract, text, figures, SI)? | C-CONSISTENCY.1 | e.g. ΔI/I values in Fig. 2b vs SI Fig. 7a |
| P-16 | Can derived numbers be recomputed (f from T; Vs; Δc/c from Δq; q positions; frequency analogies)? | C-CONSISTENCY.2 | pp. 14, 15, 17, 21 |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY.3 | Figs. 1-4; SI Figs. 4-7 |
| P-18 | Where two panels are presented as separate measurements, do they show different data? | C-CONSISTENCY.4 | Fig. 2b vs 3a vs SI Fig. 7a; Fig. 2e vs SI Fig. 5b |
| P-19 | Is the number of independent samples, scans and shots stated for each trace? | C-STATISTICS.1 | Methods; Figs. 2-3 |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS.2 | pp. 14-15, 21 |
| P-21 | Were analysis choices (fit model, window, t0, which scans are shown) fixed in advance or disclosed? | C-STATISTICS.3 | pp. 15, 27-28 |
| P-22 | Is the scatter in the data compatible with the stated uncertainties (Figs. 2b,c; SI Figs. 4-5)? | C-STATISTICS.4 | Figs. 2-3; SI Figs. 4-7 |

### Ad hoc items

| Id | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-23 | Is the contribution of the electronic (valence-contrast) term to the superlattice structure factor separated from the contribution of the structurally coupled ionic displacement, for instance by energy-resolved resonant diffraction or a structure-factor calculation, rather than argued from a second probe? | Superlattice XRD | Rettig et al., Phys. Rev. B 99, 134302 (2019) [C-007, abstract and arXiv preprint: separates charge order from structural dynamics using resonant diffraction at and below the Mn K edge] | p. 11-12, 17-18, 20-21 |
| P-24 | Is the heating (Debye-Waller factor and thermally reduced order) contribution to the superlattice and Bragg intensities estimated, for example from an absorbed energy density, a temperature rise and the static temperature dependence of the same reflection, before the ns-scale decay is assigned to an electronic mechanism? | Pump-probe XRD | Hoang et al., Nat. Commun. 16, 7966 (2025) [C-003, full text: two-temperature model and thermoelastic stress used to separate thermal strain from electronic contributions]. Using a static T-dependence to calibrate is judgement, marked unverified. | p. 14-15, 21-22; SI Fig. 2b |
| P-25 | Is the link between the SHG intensity and the polarization or charge-order parameter established for this geometry (tensor component, probe depth), and are the SHG traces fitted with uncertainties and a stated sampling of fast features? | Time-resolved SHG | Fujiwara et al., Sci. Rep. 11, 4277 (2021) [C-001, full text: SHG correlates with charge-order coherence length along c]; Yu et al., Phys. Rev. Mater. 8, 064402 (2024) [C-002, full text] | p. 14, 20-21 |
| P-26 | Is the oscillation phase measured against a defined t0, with the fit's sensitivity to t0, and is the proposed mode's symmetry consistent with the DECP selection rule (A1-type modes only)? | Coherent-phonon analysis | Zeiger et al., Phys. Rev. B 45, 768 (1992) [C-006, abstract: only A1 modes; cos(ω0 t) dependence with t = 0 at pump peak arrival] | p. 15, 18-19 |
| P-27 | Is the 1.4-THz mode assigned using an independent measurement or calculation of the phonon spectrum of this or a closely related compound (Raman, THz, DFT), not only an analogy to other layered materials? | Mode assignment | Zhao et al., Nano Lett. 13, 1007 (2013) [C-008, abstract and arXiv preprint: interlayer shear modes identified from Raman and first-principles calculation] | p. 16-18 |
| P-28 | Is the strain-wave reading of the 15-ps rise compared with an independently derived sound velocity and a depth-resolved strain simulation, and is the velocity's origin and uncertainty given? | Transit-time strain analysis | Hoang et al. (2025) [C-003: strain-wave equation modelling of the strain profile] | p. 13-14 |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 27 references that have DOIs or an arXiv identifier (DOIs were found through Crossref; the paper prints none). All 27 records match the first author, year and (where the reference text gives one) the title. Two carry notices. Output: `work/2612.07065v1/verify1.txt`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 22 Yu 2024 PRMaterials (LuFe2O4 tr-SHG) | Basis of the SHG method and excitation scheme; benchmark for the in-plane SHG response; source for "persistently suppressed" SHG | p. 9-10, 14, 27 | matches | none found | high |
| 25 Fujiwara 2021 Sci. Rep. (YbFe2O4 neutron + SHG) | Theoretical/experimental basis: polar Cm ground state, superlattice reflections, SHG correlation with charge-order correlation length, high-temperature decorrelation analogue, 12.9 μC cm^-2 | p. 7, 11, 17, 19, 21-22 | matches | none found | high |
| 42 Lee 2015 APL (LuFe2O4 acoustic phonons) | Sole source of the sound velocity 5.88 nm ps^-1 used to confirm the strain-wave reading | p. 14 | matches | none found | high |
| 47 Zeiger 1992 PRB (DECP) | Theoretical basis of the displacive-excitation argument and the cosine-phase criterion | p. 18-19 | matches | none found | high |
| 8 Hoang 2025 Nat. Commun. (BaTiO3) | Support for the statement that above-gap excitation reduces polarization faster than ions move; part of the evidence that conventional ferroelectrics are lattice-limited (refs. 8-15) | p. 4, 23 | matches | none found | high (tier-3 significance claim H-11 leans on refs. 8-15) |
| 46 Liu 2017 pss RRL (THz of LuFe2O4) | Supports coupling of the shear mode to charge order ("a collective charge-density excitation at a similar frequency (0.85-1.15 THz)") | p. 18 | matches | none found | medium |
| 44 Tan 2012 Nat. Mater.; 45 Zhao 2013 Nano Lett.; 43 Pizzi 2021 ACS Nano | Frequency analogy for the 1.4-THz shear-mode assignment (graphite 43 cm^-1, MoS2 32 cm^-1) | p. 17 | match | none found | medium |
| 48 Rettig 2019 PRB (PCMO) | Comparison: coherent lattice mode launched by charge-order suppression without modulating it | p. 18-19 | matches | none found | medium |
| 51 Amano 2024 Nat. Phys. (V2O3) | Comparison for a strain-paced transition | p. 23 | matches | Publisher Correction, doi:10.1038/s41567-024-02699-3 (content not read) | medium |
| 37 Wang 2025 JPSJ (YbFe2O4 SHG) | Supports film retaining Cm symmetry ("consistent with previous reports on nominally identical films") | p. 10 | matches | Erratum, doi:10.7566/jpsj.94.118001 (title only: "Erratum: Polarization Structure Probed by Incident Angle Dependence of Second Harmonic Generation in Electronic Ferroelectric YbFe2O4"; content not read) | medium |
| 35 Sakagami 2021; 36 Yu 2023 | Basis of film growth; one of several supports for film quality | p. 10, 24 | match | none found | medium |
| 29 Kikkawa 2026 arXiv:2607.09425 | Background (electric-field reversal of polarization) | p. 7 | matches (first author, year, title) | none found | low |
| 32 de Jong; 33 Beaud; 34 Collet; 31 Buzzi; 9-15; 16-21; 23-24; 26-28; 30; 38-41; 49-50; 52-55 | Background or instrument references | various | 9, 10, 16, 19, 26, 27, 28, 30, 32, 33, 41 match; others have no DOI printed and were not checked | none found for those checked | low |

Records not found or mismatching: none. Background references without an identifier (1-7, 11-15, 17, 18, 20, 21, 23, 24, 31, 34, 38-40, 49, 50, 52, 54, 55) were not checked.

### Incomplete or placeholder citations

- None found. Ref. 27 is printed without a space ("27.de Groot") on p. 31, cosmetic. Ref. 29 is a 2026 arXiv preprint; its record exists.
- The text cites ref. 42 for the sound velocity measured "via coherent acoustic-phonon oscillations in bulk LuFe2O4" while the velocity is used for YbFe2O4 films; a different compound and a bulk crystal.

### Relevant work not cited

- Standard coherent-phonon theory beyond DECP is not needed. No specific uncited source that a reader would expect is named here; a reader might expect a calculated or measured phonon spectrum of RFe2O4, but no particular source was opened for this, so none is listed.
