# Methods deep-dive

Where a standard-practice statement has no citation id it is the reviewer's own judgement, not checked against a source in this run.

## Topic 1: Sample preparation and the two film sets

**What the paper does.** Potentiostatic deposition at 0.30 V to 50 mC on about 0.5 cm2 of Au/Cr/Si (Sec. 2.1). "About 200 nm" films for electrochemistry and 0.6 to 1.7 µm films for structure, both said to follow that protocol (Sec. 2.3).

**What standard practice requires.** Thickness or deposited amount stated and measured for each film set.

**Assessment.** Gap. One protocol cannot give both thicknesses, no electrochemical film was measured, and structure and transport are read from films that are not the same specimens. A Faraday estimate (one electron per M[Fe(CN)6] unit, 155 cm3/mol, full efficiency, assumed) gives at most about 1.6 µm for 50 mC, so the thick films match the stated charge. The estimate scales linearly with charge and inversely with electrons per unit; two electrons per unit would halve it, which still leaves 0.8 µm.

**Claims affected.** A-05, A-06, E-11, F-03, G-05, G-13.

**What would close it.** Charge, time and measured thickness for every film; Raman and EIS on the same specimens.

## Topic 2: X-ray diffraction

**What the paper does.** Bragg-Brentano, Co K-alpha, 10 to 40 degrees; a from (111) only (Table 1); no peak fitting, zero correction or instrumental width is described.

**What standard practice requires.** Consistent indexing, lattice constants from several reflections with an internal standard, and widths corrected for the instrument before microstrain is discussed.

**Assessment.** Gap. Sound: raw patterns are shown for all ten films, and Table 1 agrees with the plotted (111) positions. The * peak at 38.65 degrees stays put in all patterns, which limits relative 2θ offsets between films to about 0.05 degrees if it is a fixed substrate feature (hypothesis). Gaps: indexing and reference ticks are wrong (B-02), widths contradict the broadening statement (B-08), and the doublets of NaCl CoHCF are not analysed (B-07).

**Claims affected.** B-01 to B-04, B-06 to B-09, B-12, G-03, G-04.

**What would close it.** Longer scans to (400)/(420), a substrate blank, Le Bail or Rietveld refinement, width analysis.

## Topic 3: Raman spectroscopy

**What the paper does.** 532 nm, 0.4 mW, 100x objective; frequencies and FWHM in Table 2; no fit procedure.

**What standard practice requires.** Stated line shape and component number, fitted curves over the data, several spots.

**Assessment.** Gap. Sound: low laser power is stated and spectra are shown over the full range. Table 2 omits visible third bands, two tabulated widths (269.2 and 137.7 cm-1) do not fit the plotted spectra, and width is used as the measure of disorder although oxidation state also moves and broadens CN bands.

**Claims affected.** C-01 to C-05, G-05, G-06.

**What would close it.** Published fit files; spot statistics; XPS or Mössbauer for oxidation state.

## Topic 4: SEM and EDS

**What the paper does.** Top-view and cross-section SEM under vacuum; EDS at 20 kV, one row per film (Table 4).

**What standard practice requires.** Low-dose imaging where beam damage is suspected, replicate EDS areas, stated accuracy, and water determined by a mass or spectroscopic method.

**Assessment.** Gap. Sound: all ten films are shown top and cross-section and the thickness table matches the images. Cracking is read as water without a water measurement, although beam-induced cracking is reported for such films [C-001, C-015]. EDS carbon-to-metal ratios far above the stoichiometric bound show that light-element numbers cannot carry compositional conclusions.

**Claims affected.** D-03, D-04, D-10 to D-13, G-02.

**What would close it.** TGA, ICP and CHN analysis; EDS maps and repeat areas.

## Topic 5: Voltammetry and scan-rate analysis

**What the paper does.** Electrolyte comparison from CVs in the deposition bath at one scan rate; b values from peak maxima without baseline correction on three KCl films.

**What standard practice requires.** Substrate blank, iR compensation or correction, resolved peaks for b, all rates used, fit quality shown.

**Assessment.** Gap. Sound: the paper states that peaks are uncorrected, that b is empirical and that films degrade on cycling. The currents in Fig. 7 do not match Fig. 6 for NiHCF, the CoHCF anodic points are not peaks, the window differs from the methods (-0.2 against 0.0 V), and the peak-separation ranking ignores resistance, which for the large KCl FeHCF currents is of the size of the separation itself.

**Claims affected.** E-01 to E-11.

**What would close it.** Blank CVs, iR-corrected data, a table of peak currents and potentials, repeat films.

## Topic 6: Impedance spectroscopy

**What the paper does.** 100 kHz to 0.1 Hz, 5 mV, at the formal potential (values not stated), Rs + (R||CPE) + W on three films.

**What standard practice requires.** Elements with units, parameter uncertainties and residuals, a consistency check of the data (Kramers-Kronig), and a model the spectrum can constrain. A semi-infinite Warburg is a 45 degree line [C-013].

**Assessment.** Gap, the largest in the paper. Sound: raw Nyquist curves and a parameter table are given. The tabulated parameters cannot reproduce the plotted NiHCF or CoHCF spectra under any reading tried (F-04); as labelled, the Warburg term contributes milliohms (F-08); Table 5 and Fig. 8a disagree for NiHCF (F-10); the 45 degree guide has a slope near 3.5 rather than 1; no arc is resolved, so R, Q and n are poorly constrained. The raw data do support a large difference in low-frequency impedance among the three films.

**Claims affected.** F-04 to F-09, G-06, G-09, G-10.

**What would close it.** Data and fit files; refit with errors; spectra at several potentials; normalization by charge.

## Topic 7: Replication and uncertainty

**What the paper does.** Thickness carries ± values (meaning not stated); χ2 is given for EIS fits. No other value in Tables 1, 2, 4, 5 or the b values has an uncertainty, and the number of films per condition is not stated.

**What standard practice requires.** Independent films per condition and their spread.

**Assessment.** Gap. Several rankings rest on differences the size of plausible film-to-film variation.

**Claims affected.** B-06, C-01, D-10, E-05, E-06, F-03.

**What would close it.** At least three films per condition.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; no supplementary material.

**What standard practice requires.** Deposited raw data for fitted quantities.

**Assessment.** Gap. The fits that carry the conclusions cannot be checked from the paper.

**Claims affected.** E-06 to E-08, F-04, F-07.

**What would close it.** A data repository with raw patterns, spectra, voltammograms and impedance files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 8 |
| P-2 | Uncertainties on quantities | departs | Topic 7; B-06, E-08, F-07 |
| P-3 | Instrument calibration described | departs | Topic 2; B-10 |
| P-4 | Blanks and repeat films | departs | Topics 5, 7; E-01, B-03 |
| P-5 | Ordinary alternatives tested | departs | E-11, D-03, G-10 |
| P-6 | Processing steps described | departs | Topics 3, 5, 6 |
| P-7 | Independent support per conclusion | departs | G-02, G-07 |
| P-8 | Conclusions within results | departs | G-07 to G-09 |
| P-9 | Text, tables, figures agree | departs | A-06, C-02, F-10, E-08 |
| P-10 | Derived numbers recomputable | departs | F-04, C-02, E-06, D-07 |
| P-11 | Panels show different data | complies | Figs. 1, 2, 5, 6 compared; no repeats seen |
| P-12 | Sample and repeat counts | departs | Topic 7; E-05 |
| P-13 | XRD indexing consistency | departs | B-02, B-03 |
| P-14 | Width analysis for microstrain | departs | B-04, B-08 |
| P-15 | Raman fit and component rule | departs | Topic 3; C-02, C-03 |
| P-16 | EDS stoichiometry and limits | departs | D-12, D-11; light-element limit is stated in the Table 4 note |
| P-17 | b from resolved peaks | departs | E-06 to E-08 |
| P-18 | EIS parameters reproduce data | departs | F-04, F-08, F-09 |
| P-19 | CPE ambiguity acknowledged | complies | F-07; Sec. 3.2 and 3.5 state it |

## Effect on verdicts

No verdict changed.
