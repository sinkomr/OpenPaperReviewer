# Phase 5: Methods deep-dive

## Topic 1: BLS measurement as used

**What the paper does.** Backscattering BLS at room temperature with a single-mode 532 nm laser, vertical polarization, temperature-controlled etalon, 40 µm spot, TFP-2 HC tandem Fabry-Pérot (3 × 3 pass), mirror spacing 0.20 mm; incidence angle varied to set k (Methods p. 5; p. 2).

**What standard practice requires.** The wave vector follows from the angle (k = 4π sinθ/λ in backscattering) and is stated with its aperture and calibration; instrument settings and laser power are given, and a new peak is shown to be independent of them [C-011 ([21]), C-012 ([23])].

**Assessment.** Gap. The method is standard, and the k values shown (to 23 rad/µm) lie below the ceiling 23.6 rad/µm. Not stated: laser power and heating, angle range, aperture and k resolution, the rotation axis relative to the field, acquisition time and repeats, the frequency-axis calibration at 0.5 THz (free spectral range 750 GHz at 0.20 mm, so the peak is at 0.7 of it), polarization settings of the analyser. Independence of the peak from the mirror spacing is not shown.

**Claims affected.** A-02, A-03, B-09, D-05, C-01.

**What would close it.** A table of the settings, the peak at two mirror spacings, and power and wavelength dependence of f(k).

## Topic 2: Samples and the control sample

**What the paper does.** A 50 nm sputtered polycrystalline Py/Ta film on Si, and a 20 nm single-crystal Py/Al film on MgO as control (p. 5).

**What standard practice requires.** Thickness and magnetization of each film, and the sample behind every panel, are stated; a control that carries an argument is shown [P-6, P-9].

**Assessment.** Gap. Neither film is characterized, no figure panel names its sample, and the control is described only in prose: "the same peak is observed" (p. 3) and "similarly large enhancement" (p. 4), with no data. The two arguments that the control is meant to settle (standing waves and acoustic modes depend on thickness; the inertial mode should not) are strong in principle, which is why their absence matters.

**Claims affected.** B-08, D-06, B-09, D-05, A-01.

**What would close it.** Spectra and f(k) for the control film, and a table of thickness, Ms and Dω per sample.

## Topic 3: Frequency against field and the secular-equation fit (Fig. 1c)

**What the paper does.** Eleven field values from 0.17 to 1.9 T, peak frequency from about 503.5 to 540.5 GHz, compared with an orange band called the secular-equation fit (p. 2).

**What standard practice requires.** The model parameters, which are fixed and which fitted, the wave vector of the series, and error bars; the fit compared with data by residuals [P-3, P-31; C-002].

**Assessment.** Gap in detail, sound in kind. The field dependence is large, monotonic and magnetic (B-04). [25] predicts the sign and a size of about 14 GHz/T for an isotropic film; the data slope is 21 ± 2 GHz/T and the band about 12 GHz/T, with the end points 4 to 8 GHz outside the band. The agreement is qualitative.

**Claims affected.** B-04, B-05, B-07, B-09.

**What would close it.** The fit parameters, error bars on the points and the wave vector of the series.

## Topic 4: Peak fitting, uncertainties and the dispersion fit (Figs. 1d, 1e, 2a)

**What the paper does.** Lorentzian curves are fitted to the spectra (Fig. 1d, e); peak frequencies with error bars are plotted against k and a parabola fitted (Fig. 2a); the group velocity is the derivative of that fit (Fig. 2b).

**What standard practice requires.** The fitting function, how error bars were obtained, the fit uncertainty on the curvature and on derived quantities, alternatives tested [P-8, P-10, P-28; C-013 JCGM, not opened].

**Assessment.** Gap. My refit of values read from Fig. 2a gives a = 0.0508 ± 0.0072 GHz µm² with χ² = 4.8 for 12 dof; a straight line gives 9.5, so the form is not decided by the data. The error bars are not explained; the χ² of the parabola is lower than expected for 12 dof, which is compatible with conservative error bars. Stokes and anti-Stokes points share k and sample, so are not independent. The group velocity of Fig. 2b is a derived curve shown without uncertainty; the same for the factor of about 100 and ℓη. The fit curves in Fig. 1d for Stokes(+H) and anti-Stokes(−H) look identical, which suggests shared fit parameters; this is not stated.

**Claims affected.** D-01, D-02, D-05, E-04, E-05, C-04.

**What would close it.** Fit functions and uncertainties, the full spectra for each k, and the data in a repository.

## Topic 5: Exchange stiffness and the baseline for the velocity

**What the paper does.** Dω ≈ γ · 2·10⁻¹⁷ T m² from "precessional standing spin waves" (p. 3); the baseline velocity 2Dω k (Fig. 2b).

**What standard practice requires.** Mode indices, boundary conditions, field and the fit are given, with an uncertainty [P-29; C-014 ([24]), not opened].

**Assessment.** Gap. The extraction is not shown; the spacing of the peaks of Fig. 1b, read as n = 1, 2, 3 of an unpinned film, gives 3.6·10⁻¹⁷ T m², a factor 1.8 higher, which would make the ratio about 50 instead of 100. This may be my reading. The baseline is the denominator of the headline number D-05.

**Claims affected.** D-04, D-05, E-04, E-05.

**What would close it.** The mode assignment and fit for Fig. 1b, per sample.

## Topic 6: Theory and the nonlocal parametrization

**What the paper does.** The inertial LLG equation (Eq. 1), dynamic dipole interaction by "extending Kalinikos' formalism" giving surface-localized waves (Eq. 2), the dispersion 2πf = η⁻¹ + O(H) + Dω k², and the nonlocal η(k) = η0 + η2 k² (Eq. 3, 4) (pp. 3 to 4).

**What standard practice requires.** A derivation or a reference that contains it, the mode profile, the dipolar contribution calculated, and for a model parameter an independent estimate or a test that separates it from alternatives [P-30, P-33; C-003, C-004, C-005].

**Assessment.** Gap. The algebra of Eqs. 3 and 4 is correct (checked) and the numbers follow from Fig. 2a (η2 ≈ −3·10⁻²⁹ s m², ℓη ≈ 10 nm). The derivation of Eq. 2 and the dipolar terms are not shown, and references [30] to [32] do not contain the film result; the nearest paper that does (C-010) is not cited. The nonlocal inertia of [9] is for a light-driven chain model with lattice-scale nonlocality; no source gives a 10 nm scale. A k-dependent damping enters the inertial coefficient in the convention of [19] and is not separated.

**Claims affected.** C-05, C-06, C-07, D-03, E-02, E-03, E-05, E-07.

**What would close it.** The derivation and mode profile, the dipolar contribution to f(k), and a discriminating measurement (thickness, material or damping dependence).

## Topic 7: Controls and alternative explanations

**What the paper does.** (i) A k ∥ M geometry with no asymmetry (Fig. 1e), (ii) field dependence against phonons, (iii) a thickness/substrate control (asserted), (iv) polarization selection against phonons (asserted), (v) intensity decay of standing waves (Fig. 1b).

**What standard practice requires.** For each ordinary alternative a measurement whose outcome differs [P-6, P-7].

**Assessment.** Mixed. Sound: the k ∥ M null result is shown and clean, and the field dependence argument against acoustic modes holds. Gaps: the control sample is not shown; polarization-resolved spectra are not shown; the exchange standing-wave alternative (n ≈ 11 to 15 for 50 nm) is answered by intensity only and was not discussed quantitatively; instrument ghost or order overlap, heating, and a field-odd magneto-optic asymmetry that does not need surface localization are not addressed; the k-dependence has no check at a second laser wavelength.

**Claims affected.** A-03, B-03, B-07, B-08, B-09, C-05, C-07, D-05.

**What would close it.** The control data, mirror-spacing and wavelength checks, polarization-resolved spectra.

## Topic 8: Availability of data, code and uncertainty reporting

**What the paper does.** "Available from the corresponding authors upon reasonable request" (p. 5); no code statement; no supplementary material; one sample and one control; no repeat measurements stated.

**What standard practice requires.** Data for the main results in a repository or a reason; analysis described well enough to repeat [P-1, P-2; C-015, C-016 (Wilkinson et al.; Munafò et al.), from the card, not opened].

**Assessment.** Gap. The data statement is the weakest form; without the spectra the claims behind the figures (peak positions and widths, intensity ratios) cannot be rechecked, and the control data and the theory derivation that the review has to take on trust are in the same position. Number of independent samples: one plus a described control; the number of repeats is not given.

**Claims affected.** All of group D, B-08, C-08.

**What would close it.** A repository with the spectra for Figs. 1 and 2 and the control sample, and a description of the fit routines.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 4, 6; D-05, C-06 |
| P-3 | Uncertainties stated | departs | Topics 3, 4; D-01, D-05, E-05 |
| P-4 | Uncertainties carried through | departs | Topic 4; D-05, E-04, E-05 |
| P-5 | Calibration described | departs | Topic 1; A-02, D-05 |
| P-6 | Control shown | departs | Topic 2, 7; B-08, D-06; the k ∥ M control complies (C-09) |
| P-7 | Alternatives tested | departs | Topic 7; B-09, C-05, E-03 |
| P-8 | Processing steps described | departs | Topic 4; B-01 |
| P-9 | Unprocessed data available | complies in part | Fig. 1d, 1e show raw points; Fig. 2a shows extracted values only; C-04, D-01 |
| P-10 | Robustness to processing choices | departs | Topic 4; D-01 |
| P-11 | Evidence proportional to claim | departs | D-05, E-03, C-01, F-04 |
| P-12 | Independent lines of evidence | departs | B-09 (frequency, field, asymmetry are separate lines; the control is not shown), E-03 (one number) |
| P-13 | Conclusions matched to results | departs | F-04, F-05, E-07, C-01 |
| P-14 | Values beyond established limits | complies | D-05: 15 km/s is far above the exchange velocity but below antiferromagnetic values; no physical limit is exceeded |
| P-15 | Same value everywhere | complies in part | f0 ≈ 0.5 THz agrees in text and figures; ℓη 10 to 20 nm against about 10 nm on refit (E-05); the peak frequency in Fig. 1e differs from Fig. 1d (C-09) |
| P-16 | Numbers recomputable | complies in part | the ratio of about 100 and vg at 24 rad/µm recompute (D-05); ℓη upper range does not (E-05); Dω not reproducible (D-04) |
| P-17 | Figures show what the text says | complies in part | Figs. 1c to 1e match the text; the k dependence of the asymmetry and the control are in the text only (C-08, B-08) |
| P-18 | Separate measurements, separate data | complies | Fig. 1d versus 1e, and Stokes versus anti-Stokes points of Fig. 2a, show different noise; the fitted curves of Fig. 1d are shared in shape (C-04) |
| P-19 | Samples and replication | departs | Topic 8; one sample and one undocumented control |
| P-20 | Effect sizes with uncertainties | departs | D-05, E-05 |
| P-21 | Analysis choices disclosed | not enough detail to tell | which spectra and which k were selected for Figs. 1d, 2a (Q-1) |
| P-22 | Scatter fits the measurement | complies | Figs. 1c, 1d, 2a; the χ² of 4.8 for 12 dof in Fig. 2a is low but within chance for conservative error bars (D-01) |
| P-23 | k assignment | complies in part | A-02; Topic 1 |
| P-24 | Peak independent of interferometer settings | not enough detail to tell | Topic 1; B-09 |
| P-25 | Asymmetry compared with calculated cross-section | departs | C-05, C-07 |
| P-26 | Heating and laser power | not enough detail to tell | Topic 1; D-05 |
| P-27 | Phonon exclusion by polarization | departs | A-03 |
| P-28 | Functional form and curvature uncertainty | departs | D-01, D-05 |
| P-29 | Exchange stiffness extraction | departs | D-04 |
| P-30 | Dipolar contribution computed | departs | D-03, C-06 |
| P-31 | Secular-equation fit specified | departs | B-05 |
| P-32 | Linewidth and propagation length | departs | C-01, B-09, F-04 |
| P-33 | Nonlocal inertia versus damping | departs | E-03 |

## Effect on verdicts

No verdict changed.
