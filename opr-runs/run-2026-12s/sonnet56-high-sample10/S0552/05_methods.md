# Phase 5: Methods deep-dive

## Topic 1: sample identity and characterization

**What the paper does.** Sec. II: a polycrystalline sample "synthesized by the hydrothermal method37", with ref. 37 "to be published". Fig. 1 shows a structure. No diffraction pattern, magnetization, susceptibility or specific heat is shown, and no sample mass is given.

**What standard practice requires.** For a new compound, evidence of phase identity and purity, in the paper or in a citable source (unverified judgement).

**Assessment.** Gap. Every result assumes one phase. A 2:1 intensity ratio of two 31P lines (claim A-02) and β ≈ 1 (A-03) are not a purity test, and no β values are shown.

**Claims affected.** A-01, A-02, A-03, and through them all others.

**What would close it.** Powder X-ray diffraction with refinement, bulk magnetization and specific heat on the same batch.

## Topic 2: NMR spectra as evidence of static order

**What the paper does.** Frequency-swept spectra of a powder (Figs. 2a, 4, 6); order is read from broadening at 0.5 T and from arrows on shoulders at 8 and 15.5 T.

**What standard practice requires.** A powder pattern model that separates site inequivalence and anisotropic shifts from static internal fields, for which antiferromagnetic powder-pattern analysis exists [C-001] (record only, not read).

**Assessment.** Partly sound. The broadening at 0.5 T below about 2 K is visible in the traces (width about 0.10 to 0.15 MHz), and the 26 T series up to 30 K is a good control showing that two lines come from two site groups. No line-shape model is given, temperature series exist for two of the intermediate fields only, and the plotted FWHM at 0.5 T stops near 2 K although spectra reach 0.06 K.

**Claims affected.** B-02, B-04, C-01, C-02, D-01.

**What would close it.** Simulated powder patterns for the two sites with and without order; temperature series at 6, 10, 13.5 and 18 T.

## Topic 3: relaxation analysis

**What the paper does.** Inversion recovery with a stretched exponential; TN from peaks or kinks in 1/T1; gaps from activated fits (Figs. 3, 5, 7).

**What standard practice requires.** Report β where it departs from 1, state fit windows and uncertainties, and compare activation with the power laws of magnon processes [C-002].

**Assessment.** Gap. The wide temperature range and the many fields are a strength. β below TN is not given, so it is unknown whether 1/T1 there describes one relaxation time or a broad distribution. Fit windows are not stated in the text; they are drawn as the solid lines of Fig. 7b and reach above the TN arrows of Fig. 5. Refits made here show that activation is the better description over those windows. The choice is open only when the data are cut at the Fig. 5 TN (11.5 T) or extended below the window (8 T).

**Claims affected.** B-05, B-06, C-05, C-06, D-02, D-07.

**What would close it.** Recovery curves and β(T); windows stated with uncertainties; power-law and activated fits side by side; data to lower temperature at 8–18 T.

## Topic 4: determination of TN, Tx and critical fields

**What the paper does.** TN from spectral splitting and from 1/T1; Tx from maxima of Kn and 1/T1; critical fields from Fig. 9.

**What standard practice requires.** A stated criterion, uncertainty and one value per quantity.

**Assessment.** Gap. No criterion is stated. At 8 T the paper has 1.6, about 1.85, 2.0 ± 0.2, 2.5 and 2.7 K for TN in different places; Fig. 9 and Fig. 5 differ at 10 and 11.5 T; no TN is measured between 2 and 6 T or above 15.5 T, where the two critical fields are drawn.

**Claims affected.** B-07, B-08, C-02, C-03, C-04, D-07, D-08.

**What would close it.** A table of every TN with method and uncertainty, and points at 3, 3.5, 5, 16 and 17 T.

## Topic 5: magnetization from the NMR shift

**What the paper does.** Fig. 8: f, the "average frequency of the NMR spectra" at 1.6 K, minus γH, is normalized at 26 T; a smooth curve is drawn through 15 points and differentiated. The text calls the derivative "only as a guide to the eye".

**What standard practice requires.** A stated averaging and interpolation method, defined error bars, removal of the Van Vleck term, and a check of the NMR proxy against bulk magnetization [C-003].

**Assessment.** Gap. Using an average frequency of a powder spectrum is a reasonable proxy and the hedge about high-field magnetization is appropriate. But the headline features come from the derivative of an unspecified interpolation: a one-step logistic fit made here describes the points to within 1.3 bars. No Van Vleck term is considered, and saturation is taken at 26 T while the points still rise.

**Claims affected.** D-03, D-04, D-05, D-06, D-07.

**What would close it.** Pulsed-field magnetization of the same powder to above 30 T, or Δf on a 0.5 T grid from 8 to 22 T, with the averaging method and errors stated.

## Topic 6: calibration and measurement conditions

**What the paper does.** Field calibrated with 27Al foil (Sec. II). Two set-ups: a 12 T magnet to 0.06 K, and a high-field magnet "down to 1.8 K", while high-field data are shown at 1.6 K.

**What standard practice requires.** Calibration of each set-up; temperature thermometry and RF heating checks below 1 K (unverified judgement).

**Assessment.** Field calibration is sound. Temperature calibration and heating checks are not mentioned, and the 1.8 K statement conflicts with the data.

**Claims affected.** A-05.

**What would close it.** A correct statement of the temperature range and how temperature was measured.

## Topic 7: availability

**What the paper does.** No data, code or supplementary material statement.

**What standard practice requires.** A statement of where data can be obtained (unverified judgement).

**Assessment.** Gap. The values used in this review had to be read from the figures.

**Claims affected.** None directly.

**What would close it.** Deposit of spectra, recovery curves and fitted values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 7 |
| P-2 | Uncertainties and method stated | departs | Topics 3, 4; C-02, C-05 |
| P-3 | Calibrations stated | departs (field stated, temperature not) | Topic 6; A-05 |
| P-4 | Feature-absent comparison | departs (only the 26 T series) | Topics 2, 5; D-01, D-04 |
| P-5 | Ordinary alternatives tested | departs | B-02, B-03, B-07, D-07 |
| P-6 | Processing described and robust | departs | Topics 3, 5; D-04 |
| P-7 | Tier-3 claims backed independently | departs | B-06, D-05, D-06 |
| P-8 | Abstract matches body | departs (summary's 5–18 T gap; hedges differ) | C-06, D-06 |
| P-9 | One value per quantity | departs | Topic 4; A-05, C-02, C-04 |
| P-10 | Quoted ratios recomputable | departs (52.3/1.8 is about 29, not 20) | B-08 |
| P-11 | Figures show what text says | departs | C-01, C-03, D-06, D-08 |
| P-12 | Scatter matches error bars | not enough detail to tell | Topic 5; D-04 |
| P-13 | Windows and selection disclosed | departs (gap windows drawn in Fig. 7b, not stated) | Topics 1, 3 |
| P-14 | Order separated from site and anisotropy | departs | Topic 2; C-01 |
| P-15 | Activation against power law | departs | Topic 3; C-05 |
| P-16 | Plateau as dM/dH minimum, Van Vleck removed | departs | Topic 5; D-06 |
| P-17 | Evidence for supersolid order | departs | B-06 |
| P-18 | Phase identity and purity shown | departs | Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised several verdicts; see 07_verification.md.
