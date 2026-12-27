# Phase 5: Methods deep-dive

## Topic 1: Excitation conditions across the spectrum

**What the paper does.** FELIX pulses (3-120 µm, bandwidth 0.5-2%, 25 MHz micropulses in 8 µs macropulses every 100 ms) excite two orthogonally polarised beams at a crossing angle; the grating is swept at 20 µm/s (10 µm/s for α-SiO2) (Sec. II, p. 2). LiNbO3 uses a quarter-waveplate scheme with the fluence tuned per wavelength (p. 4). Pulse energy, fluence, spot size, crossing angle and temperature are not reported for any sample.

**What standard practice requires.** A spectral comparison of a threshold-and-heating-limited response needs fixed or normalised dose per wavelength, or fluence series showing where the dose matters. The paper's own earlier work shows the dependence: repetition rate 25 versus 50 MHz and a 400 K sample change the efficiency [C-002]; Ref. [11] shows near-independence of fluence above a threshold at one wavelength [C-001].

**Assessment.** Gap. The spectral positions of the maxima (C-02) and the magnitude comparisons (E-04, E-06) depend on conditions the reader cannot see.

**Claims affected.** A-05, C-02, C-04, E-04, E-06.

**What would close it.** A table of pulse energy, spot size, repetition rate and temperature per point, and fluence series at several wavelengths.

## Topic 2: The switching-efficiency metric

**What the paper does.** Peak-to-valley contrast of column-summed ROIs relative to full-contrast lines (Fig. 1c); the worked example reproduces the MgO values in Fig. 2a. Error bars are the s.d. across tracks.

**What standard practice requires.** A defined zero level and the sensitivity to analysis choices. Ref. [12] states that irregular images led to using only the two largest extrema deltas, with a possible understatement of uncertainty [C-002].

**Assessment.** Sound for large values (the 96% and 10% examples are visible by eye in Fig. 1c); gap for low values, because transparent-region points of 13-33% (KTaO3, MgO) show a floor that is not stated.

**Claims affected.** A-02, A-04, B-01 (low-efficiency substrates), E-02.

**What would close it.** The estimator applied to unswitched images and the effect of ROI and extrema choices.

## Topic 3: Replication and statistics

**What the paper does.** One sample per substrate; error bars from tracks within a sweep (number not given); no error bars for LiNbO3; maxima in Table II without uncertainties; no significance test.

**What standard practice requires.** The number of independent units, run-to-run repeats and uncertainties on quantities that are compared.

**Assessment.** Gap. The one visible reproducibility test, the re-measurement of the Al2O3 sample, differs by about 45-50 points at 17 µm (A-06). Rank correlations computed in this review from Table II give ρ = 0.41 (absorption, n = 11) and ρ = 0.12 (LO-TO, n = 12), neither significant.

**Claims affected.** A-04, E-01, E-02, E-06, C-02.

**What would close it.** Replicate samples and run-to-run repeats with a table of maximum positions and heights with uncertainties.

## Topic 4: Sample preparation and characterisation

**What the paper does.** Magnetron-sputtered Si3N4 (60 nm)/Gd24FeCo (20 nm)/Si3N4 (5 or 10 nm) on seven substrates (Sec. II). One stack design is used throughout, which makes the substrate the main variable.

**What standard practice requires.** Magnetic characterisation of each film (composition, coercivity, compensation point), since growth on different surfaces can change the film.

**Assessment.** Sound as a design (one stack, substrate varied); gap in that the films are not characterised and the Fe:Co ratio is not stated. Film differences cannot be separated from substrate effects (E-06).

**Claims affected.** A-01, E-06, F-03.

**What would close it.** Hysteresis loops or Faraday coercivity for each sample, and the Fe:Co ratio.

## Topic 5: Controls and attribution to phonons

**What the paper does.** Compares the efficiency spectrum of each substrate with its absorption and Reststrahlen band. No sample without a pumped phonon mode is measured here. The switching beyond the last TO mode of KTaO3, Al2O3, ZnO and MgO is reported as unexplained.

**What standard practice requires.** A same-setup null sample and a check that the helicity dependence follows the polarisation state. Ref. [11] provides a silicon null for sapphire and glass-ceramic [C-001].

**Assessment.** Gap for the generality claims. Spectral association supports a relationship to the substrate's optical response; it does not separate phonon-driven fields from heating by absorbed light, optical-field effects or other substrate properties.

**Claims affected.** F-03, F-04, F-08, D-06.

**What would close it.** A phonon-free substrate measured under the same conditions and an ellipticity series on one new substrate.

## Topic 6: Optical simulation

**What the paper does.** pyGTM transfer-matrix calculation at normal incidence for air/Si3N4/GdFeCo/Si3N4/substrate, with a Drude GdFeCo permittivity set by qualitative comparison with reflectance of reference stacks on MgO and Al2O3, and substrate permittivities from the literature (SI S2). Code is printed.

**What standard practice requires.** Validation against measurement of the actual stacks, sensitivity to the fitted parameters and a statement of the substrate permittivity sources [C-004, record only].

**Assessment.** Sound for the depth profile of the loss in the substrate (it follows from 1/α, D-02). Gap for quantities that depend on the film: the simulated reflectance is 0.15-0.2 above the measured one, the colour scale saturates in the film, one Drude pair is used for all substrates, the code (SI S2) simulates a 5 nm interlayer for every substrate although the Al2O3 sample has 10 nm (Fig. 3 caption), and the incidence geometry of the experiment (crossed beams) is not modelled.

**Claims affected.** D-01, D-02, D-03, D-06.

**What would close it.** The simulation repeated with several Drude parameter sets, absorbed power integrated per layer and plotted against wavelength, and the substrate permittivity file.

## Topic 7: Phonon parameters and LO-TO analysis

**What the paper does.** TO and LO positions in Table I come from the Materials Project reports and from the cited ellipsometry and reflectance papers; LO-TO splitting is normalised per mode and compared with maximum efficiency (Table II).

**What standard practice requires.** Experimental reflectance or ellipsometry data for the substrates actually used, and a per-mode definition that respects mode mixing in multi-mode crystals.

**Assessment.** Gap. The Materials Project entries are computed data, and per-mode splittings follow from interval pairing; the Table II correlation does not support the stated tendency (E-02). The TO positions agree with the absorption peaks plotted in Fig. 3 to within about 0.4 µm, which checks the literature values for the substrates used (readings from Fig. 3).

**Claims affected.** E-02, E-03, C-02.

**What would close it.** FTIR reflectance spectra of the actual substrates, and a mode-resolved phonon-moment calculation.

## Topic 8: Consistency between datasets and tables

**What the paper does.** Table II reports the maximum efficiency and the peak absorption per mode; Fig. 3 shows the spectra.

**What standard practice requires.** Table values reproducible from the plots, with the same samples throughout.

**Assessment.** Sound with small gaps. Readings of Fig. 3 give TiO2 ≈ 97 (table 95), α-SiO2 ≈ 27 (30), ZnO ≈ 76-79 (76), MgO ≈ 98 (98), LiNbO3 ≈ 82, 91, 68 (82, 91, 68); all agree within the reading uncertainty (±3 points, upper error bar included). Two points need clarification: the Al2O3 values 59 and 63 describe one peak at ≈ 16 µm that lies between two TO modes (15.8 and 17.6 µm); and the KTaO3 entry "92" belongs to the ≈ 29 µm recovery, which the text does not mention when comparing KTaO3 with LiNbO3 (E-04). The Fig. 1 caption does not name its sample.

**Claims affected.** C-02, E-04.

**What would close it.** A table of λ_max, height and mode assignment per peak.

## Topic 9: Availability of data and code

**What the paper does.** Data "available from the corresponding author upon reasonable request"; simulation code printed, substrate permittivity file not supplied; supplementary images for all samples.

**What standard practice requires.** Archived data with an identifier, or a stated reason for withholding [P-1, P-2].

**Assessment.** Gap for data; partly sound for code. The images are shown for every point, which allows a reader to judge the efficiency visually.

**Claims affected.** none directly.

**What would close it.** Deposit of the images, the extracted profiles and the permittivity file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code and analysis detail | departs | Topics 2, 9; A-02 |
| P-3 | Uncertainty on quantities | departs | Topic 3; A-04, C-02 |
| P-4 | Uncertainty carried into comparisons | departs | C-02; Topic 3 |
| P-5 | Calibration (FEL, polarisation, null) | not enough detail to tell | Topic 1; A-05 |
| P-6 | Control without the effect | departs | Topic 5; F-03 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2 |
| P-8 | Alternatives tested | departs | D-05, D-06, F-03 |
| P-9 | Processing steps described | departs | Topic 2; A-02 |
| P-10 | Raw images shown | complies | Topic 9; Figs. S1-S7 |
| P-11 | Robustness to processing choices | not enough detail to tell | Topic 2; A-02 |
| P-12 | Evidence scaled to claim | departs | F-04 |
| P-13 | Independent lines of evidence | departs | D-06, F-03 |
| P-14 | Conclusions match results | departs | D-06, F-04, F-10 |
| P-15 | Values beyond limits | complies | Topic 8 (efficiencies ≤ 100%, reflectance ≤ 1) |
| P-16 | Same samples and values everywhere | complies | Topic 8; A-01 |
| P-17 | Recomputable derived numbers | complies | Topic 8; E-01, E-02 |
| P-18 | Figures show what text says | complies | A-03; Fig. 1 sample unnamed (cosmetic) |
| P-19 | Separate measurements, separate data | complies | Figs. 2-3, S1-S7 (no duplication seen) |
| P-20 | Number of independent samples | departs | Topic 3; A-04 |
| P-21 | Effect sizes with uncertainty | departs | E-02, Topic 3 |
| P-22 | Analysis choices disclosed | departs | C-02; Topic 2 |
| P-23 | Scatter fits the measurement | not enough detail to tell | A-04; Fig. 3 |
| P-24 | Excitation conditions per wavelength | departs | Topic 1; A-05 |
| P-25 | Noise floor of the metric | departs | Topic 2; A-02 |
| P-26 | Control without phonons | departs | Topic 5; F-03 |
| P-27 | Optical model validated | not enough detail to tell | Topic 6; D-01 |
| P-28 | Heating hypothesis tested | departs | D-03, D-05, F-06 |

## Effect on verdicts

No verdict changed.
