# Phase 5: Methods deep-dive

## Topic 1: Correlating Laue, Raman and STEM on one crystal

**What the paper does.** A four-fold Laue reference frame is marked on the holder (Fig. 1b, p. 2); a 181-angle polarized Raman scan at 532 nm in that frame (Fig. 1e, 4a–c); two FIB lamellae cut at 45° and 135° to the same reference, imaged by HAADF-STEM along [100] and [010] (Fig. 2, Methods).

**What standard practice requires.** An orientation signal from one probe is validated by an independent structural probe on the same specimen (P-8), with the imaging conditions, dose and preparation given (P-25–P-27) and the relation of the probed regions stated.

**Assessment.** Sound in design: two physically independent probes give the same a/b assignment (C-03, C-05), and the STEM contrast matches the known projection geometry of a modulation along b* [C-002]. Gaps: where the lamellae were taken relative to the Raman spot is not stated; the electron dose is not given; the simulations and Fourier transforms are in missing SI S2–S3. None of these is likely to swap a and b.

**Claims affected.** C-01, C-02, C-03, C-05.

**What would close it.** Stating the lamella positions relative to the Raman spot; the dose; SI S2–S3.

## Topic 2: Polarization geometry of the Raman measurements

**What the paper does.** Fig. 1c caption: θ "denotes the rotation of the polarized light"; Fig. 1e caption: the photos show the sample orientation "with respect to the fixed laser polarization". The 532 nm setup is described as "polarized backscattering"; the 458/660 nm setup only as "backscattering". Whether an analyzer was used in the angle scans (parallel or unanalyzed detection) is not stated; Fig. 3 and Fig. 4d–f use polarizer–analyzer pairs (xx, yy, xy, x′y′).

**What standard practice requires.** P-23: the scattering geometry and the incident and analysed polarizations relative to the crystal axes for every dataset; the extinction ratio when crossed channels are interpreted.

**Assessment.** Gap. The extrema positions do not depend on the detail, but the anisotropy values r and the tensor ratios (E-02, E-06) do: parallel and unanalyzed detection give different intensity ratios for the same tensor. The presence of the A-type ~118 cm−1 band in both crossed channels (Fig. 3d, 3f) indicates finite polarization leakage, which is not quantified.

**Claims affected.** B-04, B-06, D-04, D-05, E-01–E-04, E-06.

**What would close it.** A statement of polarizer, analyzer and rotation scheme for each figure, and the measured extinction ratio.

## Topic 3: Comparing anisotropies across two instruments

**What the paper does.** 532 nm on a WITec Alpha 300; 458 and 660 nm on a HORIBA LabRAM HR Evolution (Methods). Laser power "adapted according to the laser wavelength", values not given. Anisotropies r from the two setups are compared directly in Table I and in the resonance argument (pp. 5–7).

**What standard practice requires.** P-5, P-24: when intensity ratios are compared across instruments or wavelengths, each setup's polarization-dependent response is calibrated (isotropic reference sample, polarization scrambler, or measuring the same reference mode); P-34: several excitation energies on one calibrated setup for a resonance profile. Cross-laboratory Raman comparisons find instrument-dependent relative intensities (card benchmark of T-VIBRATIONAL-SPECTROSCOPY; not opened in this run).

**Assessment.** Gap, and the one that matters most for the resonance claims. On the WITec setup, the near-isotropic ~61 and ~460 cm−1 modes (5% and 3%) act as an internal check that the instrument does not add large contrast at 532 nm. No such check exists for the HORIBA data, where precisely these modes show 25% and 22%. The difference between 532 nm and the other two wavelengths is therefore confounded with the change of instrument.

**Claims affected.** E-01, E-03, E-04, F-04, F-05, F-06, D-06.

**What would close it.** All three wavelengths on one setup, or an isotropic reference measured on both setups at each wavelength; repeated scans for uncertainties.

## Topic 4: Low-wavenumber cut-off and the modes that could be measured

**What the paper does.** The 27 cm−1 mode is reported only at 532 nm; at 660 nm only the ~118 cm−1 mode has a value (Table I). Fig. 4f shows a filter edge at about 70–100 cm−1 with the ~118 cm−1 band on the edge. The cut-off of each setup is not stated.

**What standard practice requires.** P-20: the spectral range and cut-off of each setup, so that a missing mode can be distinguished from an absent one.

**Assessment.** Gap. The abstract's "in-plane contrast ... nearly vanishes at 660 nm" rests on one mode measured on a filter edge. The dashes in Table I are instrumental, not evidence about the sample, and the paper does not say so.

**Claims affected.** E-03, E-04, F-10, D-06.

**What would close it.** Stating the cut-off of each setup; 660 nm data with a notch or volume Bragg filter.

## Topic 5: Data processing and fitting

**What the paper does.** Sinusoidal fit y = y0 + A sin(π(x − xc)/w) to raw angle data (Eq. 1), extrema from xc + w/2 (Eq. 2), uncertainty by fit-parameter propagation (Eq. 3). r = |Ixx − Iyy|/(Ixx + Iyy) on "background subtracted spectra" (Eq. 4). Fig. 1e shows fits without data. Origin software.

**What standard practice requires.** P-2, P-21: background method and intensity definition (height or area); P-10: data shown with fits; P-31, P-32: whether the period was fixed, residuals, correlated parameters; P-3, P-4: total uncertainty including systematic angular errors.

**Assessment.** Gap in reporting. The background method, the intensity definition and whether w was fixed are not given. The ±1.1° and ±4.7° are statistical only and omit the holder-mark and stage uncertainties. A pure sinusoid of period 180° is an adequate description for locating extrema of a diagonal tensor but not for extracting r; r is instead computed from separate xx/yy spectra. No r has an uncertainty, which matters most for 95% (weak 27 cm−1 peak near the noise) and 9% (noisy 660 nm spectrum). The arithmetic linking r, intensity factors and tensor ratios is correct (E-05, E-06).

**Claims affected.** B-04, E-02, E-03, E-06.

**What would close it.** Raw data and residuals (SI S1), the background procedure, and r with uncertainties from repeated scans or spots.

## Topic 6: Samples and replication

**What the paper does.** One bulk crystal (Tc ~91 K, ΔTc ~2 K, citing earlier papers), one exfoliated flake (~100 nm). Doping, oxygen content, the origin of the flake, its thickness measurement, processing and air exposure are not stated.

**What standard practice requires.** P-16: number of independent samples; P-33: properties that could change the result (doping changes the electronic structure and so any resonance); P-28, P-30: flake thickness and history, given the known degradation of Bi-2212 flakes, which the paper itself stresses (p. 1).

**Assessment.** Gap. The bulk assignment is a statement about one crystal and stands as such. The method claims (G-01, G-02) generalize from one crystal and one flake, and the resonance claims from one crystal.

**Claims affected.** A-05, C-05, D-02, G-01, G-02, G-03.

**What would close it.** Several flakes of measured thickness from more than one crystal, with the 118 cm−1 sign checked independently on at least one.

## Topic 7: Laser exposure and sample integrity

**What the paper does.** "the laser power was adapted according to the laser wavelength to not burn the sample" (Methods), values not given for the bulk scans; ~3 mW, 60 s × 3 for the flake.

**What standard practice requires.** P-19: power at the sample, spot size, and a check that spectra do not change with power or exposure.

**Assessment.** Gap. Bi-2212 is known to degrade at the surface and lose oxygen (p. 1). 3 mW focused by a 100× objective is a substantial power density on a 100 nm flake. "Non-destructive" (G-01, G-02) is not tested.

**Claims affected.** G-01, G-02, E-01–E-04.

**What would close it.** Power values and spot size per wavelength; spectra repeated at lower power; before/after spectra or Tc.

## Topic 8: Controls for the SM-induced resonance

**What the paper does.** Uses the ~61 and ~460 cm−1 modes at 532 nm as near-isotropic references (Table I) and argues from the 0.3% orthorhombicity (p. 5). No sample without SM, no optical-constant measurement.

**What standard practice requires.** P-6, P-7: a comparison where the claimed cause is absent, and measurements testing ordinary alternatives; P-35: account for anisotropic absorption and complex tensor elements in absorbing crystals (ad hoc item; its benchmark could not be opened, so it stands as unverified judgement).

**Assessment.** Sound in part: the mode-selective anisotropy at 532 nm is a genuine internal control against a uniform instrumental artefact on that setup. Gap: nothing distinguishes an SM-induced resonance from other causes of a wavelength-dependent a/b contrast.

**Claims affected.** F-01, F-03, F-05, F-06, F-07.

**What would close it.** Pb-substituted (SM-suppressed) Bi-2212 measured identically; a- and b-polarized reflectivity or ellipsometry at the three wavelengths.

## Topic 9: Availability of data and supplementary material

**What the paper does.** Refers to SI S1 (raw angle data), S2–S3 (STEM details), S4 (flake angle scan); none is in the arXiv submission and there are no ancillary files. No data or code availability statement.

**What standard practice requires.** P-1, P-2: data behind main results available with an identifier.

**Assessment.** Gap. The only flake angle data (S4) are missing, which leaves D-01 Cannot Evaluate.

**Claims affected.** B-04, C-01–C-03, D-01, D-02.

**What would close it.** Posting the SI and the spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; D-01 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topic 5 |
| P-3 | Uncertainties on quantities | departs | Topic 5; B-04, E-02 |
| P-4 | Systematic angular uncertainty | departs | Topic 5; A-02, B-04 |
| P-5 | Instrument polarization calibration | departs | Topic 3; E-01, E-04 |
| P-6 | Control where effect absent | departs | Topic 8; F-06 (in part complies at 532 nm via isotropic modes) |
| P-7 | Alternatives tested | departs | Topic 8; F-01, F-03, F-06 |
| P-8 | Independent lines of evidence | complies for bulk, departs for flake and mechanism | Topic 1; C-03, D-02, F-06 |
| P-9 | Conclusions match results | departs | G-01, G-02, E-04, F-11 |
| P-10 | Unprocessed data shown | departs | Topic 5; B-04 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 5 |
| P-12 | Same value everywhere | departs | A-03, A-04, E-02, F-11 |
| P-13 | Derived numbers recomputable | complies | E-05, E-06 |
| P-14 | Figures show what text says | departs | D-02 (Fig. 3b), D-04, D-05, Fig. 1d axis label |
| P-15 | Separate panels separate data | complies (Fig. 2c reuses Fig. 1e fits, presented as the same measurement) | B-05 |
| P-16 | Number of independent samples | departs | Topic 6 |
| P-17 | Selection of shown spectra disclosed | not enough detail to tell | D-05; Topic 6 |
| P-18 | Scatter against fit uncertainty | not enough detail to tell | B-04; SI S1 missing |
| P-19 | Laser power and heating | departs | Topic 7 |
| P-20 | Calibration and cut-off | departs | Topic 4 |
| P-21 | Background and intensity definition | departs | Topic 5 |
| P-22 | Mode assignments | not enough detail to tell | B-01, B-02, B-03, D-04 |
| P-23 | Polarization geometry stated | departs | Topic 2 |
| P-24 | Other causes of band change excluded | departs | Topic 3, Topic 8; F-01 |
| P-25 | FIB preparation effects | not enough detail to tell | Topic 1; C-03 |
| P-26 | Electron dose | departs | Topic 1 |
| P-27 | HAADF contrast interpretation | not enough detail to tell | Topic 1; C-01 (SI S2–S3 missing) |
| P-28 | Flake thickness method | departs | A-05 |
| P-29 | Clean probed region | complies (Fig. 3a shows a uniform flake region) | Fig. 3a |
| P-30 | Flake processing and exposure | departs | Topic 6, Topic 7 |
| P-31 | Fit model justified, residuals | departs | Topic 5 |
| P-32 | Parameter correlations and errors | not enough detail to tell | Topic 5 |
| P-33 | Sample properties reported | departs | Topic 6 |
| P-34 | Resonance profile on one setup | departs | Topic 3; F-04 |
| P-35 | Complex tensor and optical anisotropy | departs | Topic 8; F-01, E-06 |

## Effect on verdicts

No verdict changed.
