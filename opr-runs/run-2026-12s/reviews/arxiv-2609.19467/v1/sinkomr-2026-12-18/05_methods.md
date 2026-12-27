# Phase 5: Methods deep-dive

## Topic 1: Raman measurement design (laser dose, spots, repeats)

**What the paper does.** 532 nm, 3.2 mW at the sample, 50×/0.5 NA, Renishaw inVia (p. 14); each point of the air-exposure series is a "fresh spot" (p. 9); one spot is irradiated for 20 min (Fig. 5b). Acquisition time, accumulations, spot size and number of spots or films per point are not stated. A diffraction-limited 0.5 NA spot at 532 nm has a radius of ≈0.65 µm (0.61 λ/NA), so 3.2 mW is ≈2.4×10⁵ W cm⁻² (calculation; an upper bound, since an underfilled objective gives a larger spot); for comparison 1 mW into the ≈5 µm spot of [23] is ≈5×10³ W cm⁻² (calculation from the spot stated there) [C-001], a ratio of up to ≈48. No power series is shown, though NIST "power dependence measurements" are mentioned (p. 14).

**What standard practice requires.** For tellurides, which absorb strongly and decompose or segregate Te under excess laser power, a power series and a check for laser damage are standard before assigning extra bands [C-006]; [23] varies power and reports damage and a power-dependent shift [C-001].

**Assessment.** Gap. The fresh-spot design avoids accumulation of laser dose across the open symbols, which is sound. The dose per spectrum is high and undefined in time, the series is one film and one run without error bars, and Fig. 5c plots raw peak intensity without baseline subtraction (the baseline is ≈150–250 counts, as large as the 26 and 41 min "peaks").

**Claims affected.** C-02, C-07, C-04, G-01, G-03, G-05.

**What would close it.** Spectra at several powers (including ≲0.3 mW) and times, with acquisition parameters, on at least two films, and baseline-subtracted peak areas with uncertainties.

## Topic 2: Controls (capped film, vacuum, pristine)

**What the paper does.** An in-situ Al layer oxidized to ≈6 nm AlOx on one MnTe/GaAs film, measured at a different site (p. 13–14); a Te/GaAs film as the Te reference; as-grown XPS in UHV; an unshown vacuum-port Raman test and an unshown UHV-storage XPS test (p. 12).

**What standard practice requires.** A control in which the claimed effect should be absent, matched in everything but the variable (C-CONTROLS 1); the control's own effectiveness shown; alternatives tested by measurement (C-CONTROLS 3).

**Assessment.** Gap. The capped film is the right idea. It is single, unmatched in instrument and unstated in power/time/exposure, with no check that the cap blocks oxidation (the one citation does not contain the statement: [C-004]). The air-versus-laser control is described but not shown. No Raman of a never-air-exposed film is reported although the growth chamber is UHV-linked to XPS (a vacuum-transfer Raman cell would be the direct test).

**Claims affected.** D-01, D-02, D-03, C-05, G-01, G-03, G-05.

**What would close it.** Matched capped/uncapped pieces measured on one instrument at the same power and time; XPS of the capped surface; a vacuum or inert-gas Raman series of an air-exposed film at the same spot.

## Topic 3: XPS procedure and analysis

**What the paper does.** Nano-ESCA, monochromated Al Kα, as-grown film measured in UHV at ≈20 K, then air exposed for 1 min, 1 h and 10 days and re-measured (p. 5–7, 14); peak assignments from reported values; Te⁰ reference from one Te/GaAs film (Fig. S4).

**What standard practice requires.** Stated energy referencing and charging checks, fitted components with constrained widths, a measured reference spectrum, and quantification by areas with sensitivity factors (P-26, P-27; benchmark not opened, so this is an unverified judgement of standard practice).

**Assessment.** Gap with sound parts. The qualitative sequence (O 1s grows, the Mn 2p satellite goes, the Te 3d line shifts and falls) is clear and internally consistent, and a simple attenuation estimate reproduces the Te drop (E-05). Missing: how exposure and re-introduction were done and at what temperature, referencing, any fit, any areas (the paper declines to quantify them while using them in argument), and the 575–577 eV region where Te oxides occur (window ends at 576 eV).

**Claims affected.** E-02, E-04, E-06, F-04, G-03.

**What would close it.** Fitted Te 3d and Mn 2p spectra, stated referencing and temperature, the Te-oxide region, quantified areas.

## Topic 4: STEM-EDS

**What the paper does.** One lamella of a ≈47 nm film after several weeks in air, Pt capped after exposure, EDS maps and integrated profiles, with the ratio of Te to Mn counts (p. 8–9, 15). Instrument, voltage, detector, dwell, quantification, lamella thickness, repeat lamellae and beam-damage check are not stated.

**What standard practice requires.** Thin-film EDS composition needs sensitivity factors and thickness/absorption correction and a statement of uncertainty (P-28; benchmark not opened, unverified judgement); interface smearing through the lamella thickness needs checking.

**Assessment.** Gap. The surface-localized O (with the Pt cap applied after exposure) is a well-designed point (F-02). The "Te enrichment" is a ratio of raw counts of ≈1.5 against ≈1.1, produced by Mn depletion with no uncertainty (F-03); EDS cannot give chemical state, as the paper says.

**Claims affected.** F-01, F-03, F-04, G-04.

**What would close it.** Quantified atomic fractions with uncertainty across the transition, several line profiles, EELS or diffraction of the layer.

## Topic 5: Sample preparation and characterization

**What the paper does.** Four sample types from three growth sites plus a Te film: Northeastern MBE MnTe/GaAs (pyrometer ≈480 °C, 60 min), Notre Dame MnTe/SrF₂ and MnTe/GaAs, Sn-flux crystals; RHEED, XRD, SAED, HAADF-STEM, PEEM, momentum microscopy, susceptibility (T_N = 307 K) (pp. 4, 13–15; Figs. S3, S8). Lattice constants recompute (A-02).

**What standard practice requires.** Samples identified per figure with history; phase purity where a secondary phase is part of the debate.

**Assessment.** Sound for structure and magnetic quality; gap for traceability. Which sample, site and exposure underlies each Raman panel (Fig. 1, S2, S5–S7) is not stated, and phase purity against MnTe₂ is shown only by XRD on one film. The Te reference film's growth is not described.

**Claims affected.** B-01, B-02, G-07.

**What would close it.** A table of sample, growth site, exposure history and instrument per panel.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** Every spectrum is a single trace; no repeats, error bars or fits are given; peak positions carry ±3 and ±5 cm⁻¹ tolerances without a stated basis (Abstract); the Fig. 5c intensities have no uncertainties; one film each for XPS, STEM-EDS and the capped control.

**What standard practice requires.** Uncertainties on reported quantities and the number of independent samples (C-UNCERTAINTY 1, C-STATISTICS 1).

**Assessment.** Gap, but mostly minor in effect: the dominant qualitative observations (strong time dependence of the Te-like lines, loss of the satellite, oxide layer) are large compared with plausible noise. The quantitative comparisons (acceleration by laser ≈4×, Te:Mn +36 %, position offsets ≈2 cm⁻¹) cannot be judged against an uncertainty.

**Claims affected.** C-04, F-03, B-02.

**What would close it.** Replicates (several spots and films) with uncertainties.

## Topic 7: Consistency between techniques and timescales

**What the paper does.** XPS covers 1 min to 10 days, STEM-EDS "several weeks", Raman 26–150 min; the three are said to be "consistent" (p. 9). Raman shows no distinct Te lines at 26–41 min, whereas XPS shows oxidation at 1 min.

**What standard practice requires.** Techniques compared at matched conditions.

**Assessment.** The sequence is coherent (oxidation within a minute; Te-like Raman lines after tens of minutes; a few nm of oxide after weeks; the attenuation estimate fits), but the techniques are not compared on one specimen at one exposure, and the 26-minute statement in the introduction does not match Fig. 5a (C-02).

**Claims affected.** C-02, G-04, F-01.

**What would close it.** XPS, Raman and EDS on pieces of one film at matched exposures.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "available within the article and its supporting information" (p. 16); SI is complete for every cited supplementary item; no raw spectra, no repository, no analysis code.

**What standard practice requires.** Data for the main results in a repository or with a stated reason (C-AVAILABILITY 1).

**Assessment.** Gap (minor): spectra in the figures cannot be re-analysed (baseline, peak fits) without a data deposit, and the "data not shown" items remain unavailable.

**Claims affected.** A-05, C-05.

**What would close it.** Deposit of the raw spectra for Figs. 1, 3, 5 and S2–S7, and the unshown control data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; A-05, C-05 |
| P-2 | Analysis repeatable | departs | Topics 1, 3, 4; E-04, F-03 |
| P-3 | Uncertainty on quantities | departs | Topic 6; B-02, F-03 |
| P-4 | Uncertainty carried through | departs | Topic 6; F-03, E-06 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 3: Raman axis and XPS energy scale calibration are not described |
| P-6 | Control where effect absent | departs | Topic 2; D-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1: choice of spots and spectra shown is not described |
| P-8 | Alternatives tested | departs | Topic 2; G-01, G-03, G-05 |
| P-9 | Processing steps described | departs | Topics 1, 3; E-06 |
| P-10 | Raw data shown or available | departs | Topic 8; Fig. 5c plots uncorrected intensities |
| P-11 | Robustness to processing | not enough detail to tell | Topic 3; E-04 |
| P-12 | Evidence matched to tier 3 | departs | G-01, G-05, G-10 |
| P-13 | Independent lines of evidence | complies | Raman, XPS and STEM-EDS agree qualitatively; Topic 7 |
| P-14 | Conclusions match results | departs | G-10, G-08, D-03, H-01 |
| P-15 | Values beyond established limits | complies | Te modes and Te 3d energies are in the ranges of the sources opened [C-006], [C-001] |
| P-16 | Same samples and values everywhere | departs | C-02 (26 min), D-01 ("films"), D-03 vs A-01 |
| P-17 | Recomputable numbers | complies | A-02, C-06, E-05 recompute |
| P-18 | Figures show what text says | departs | D-01 (Fig. 5d y-axis), E-06 (Fig. 3b), B-03 |
| P-19 | Separate panels show different data | complies | Fig. 5a (fresh spots) and 5b (one spot) have different noise and intensities; Fig. S6 differs in sign and scale |
| P-20 | Independent samples per result | departs | Topic 6; C-07, D-01, F-01 |
| P-21 | Effect sizes with uncertainty | departs | C-04 |
| P-22 | Analysis choices disclosed | departs | Topic 1; B-01, B-04 |
| P-23 | Scatter fits the measurement | not enough detail to tell | Fig. 5c has no repeats |
| P-24 | Laser power and air-free comparison | departs | Topics 1, 2; C-04, C-05, G-03, G-05 |
| P-25 | Te line positions, polarization, 90 cm⁻¹ | departs | B-02, B-03, G-02 |
| P-26 | XPS component fits and references | departs | Topic 3; E-04 |
| P-27 | XPS attenuation argument | complies | E-05 (estimate reproduces the drop); the Mn-area side departs, E-06 |
| P-28 | EDS quantification and artefacts | departs | Topic 4; F-03 |
| P-29 | Capped film matched | departs | D-01, D-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in `07_verification.md` (D-03 lowered from Contradicted to Partially Supported with Minor severity; F-04, D-02 and D-03 confidence changed).
