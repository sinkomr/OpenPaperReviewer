# Phase 5: Methods deep-dive

## Topic 1: Time-resolved X-ray diffraction at the XFEL (SACLA)

**What the paper does.** 10-keV XFEL pulses below 10 fs; (0 0 9) from θ-2θ scans fitted with Gaussians; (1/3 1/3 14.5) from the raw region-of-interest intensity at a fixed angle; 30-Hz pump on a 60-Hz XFEL for alternating on/off shots; 30-fs pump, pump spot about 500 µm against an X-ray spot about 50 µm; arrival-time jitter suppressed to about 50 fs and corrected shot-by-shot to about 7 fs rms by a spatial-encoding monitor (pp. 25-26). Per-point uncertainties are shown for (0 0 9) (SI Fig. 4); the superlattice trace has none.

**What standard practice requires.** A stated time zero, rise-time and fit uncertainties, number of shots per point, and a check that the ROI intensity is not affected by shifts of the peak (here a possible concern, since the (1/3 1/3 14.5) peak is monitored without a profile fit while the lattice moves by about 0.05%). The Gaussian-fit approach for (0 0 9) is standard. Ref. 54-55 describe the timing tools; they were not opened (record only).

**Assessment.** Sound for the lattice channel and for the principal timing hardware (a 7-fs rms timing accuracy and a spot-size ratio of 10 give a uniformly excited probed region). Gap for the superlattice trace: no error bars, no shot statistics, no stated t0, and the ROI treatment is not shown to be insensitive to the lattice shift or to the small q shift of the superlattice (SI Fig. 5d).

**Claims affected.** D-01, E-01, E-03, F-04, F-09.

**What would close it.** Error bars on Fig. 2b, the raw on and off ROI intensities, the fitted t0, and the number of shots per delay.

## Topic 2: Time-resolved X-ray diffraction at the synchrotron (PF-AR)

**What the paper does.** 15-keV, 100-ps pulses; rocking scans with the EIGER2 double-gating mode alternating on and off counters on consecutive X-ray pulses; 100-fs pump at 945 Hz, incidence about 15°, pump spot about 1500 × 800 µm against X-ray spot about 300 × 450 µm (p. 26).

**What standard practice requires.** The pump-off reference should not carry heat from the preceding pump pulse; at 945 Hz the interval is about 1 ms, which is long compared with the 100-ns window, but the average heating of the film and the pump-off/pump-on interleaving (the "off" pulse follows the "on" pulse within the gating scheme) should be addressed. A fluence series at the nanosecond delays.

**Assessment.** Gap. The interleaving, repetition rate and incidence angle are stated; no check on heat accumulation, no fluence dependence at ns delays (D-05), and an incidence of 15° against 1° at the XFEL changes the pump penetration profile, so the film is not excited identically at the two sources, though the paper presents the data as one continuous dataset at "the same fluence".

**Claims affected.** G-01, G-02, G-03, G-06, D-05.

**What would close it.** Fluence series at about 0.5 and 1 ns; a statement of the average heating; the fluence expressed per absorbed energy at each incidence angle.

## Topic 3: Time-resolved SHG as a probe of polarization

**What the paper does.** 800-nm, 100-fs pump; about 1300-nm probe; SH at 650 nm detected with a photomultiplier; pump and probe parallel to a; reflection geometry; 1 kHz; fluence 3.2 mJ cm^-2 (p. 27). Static polarimetry on the same film (SI Note 2). Fluence dependence at 0.4 ps (SI Fig. 6c). Intensity is the only quantity recorded.

**What standard practice requires.** Time-resolved SHG as a measure of polarization is normally supported by polarimetry in the pumped state (as in ref. 22 Fig. 3b, C-002), a stated probe depth, error bars, and a statement of which tensor elements change [C-001, C-002].

**Assessment.** Gap. The d11 configuration, the Cm tensor form and the geometry are stated and sound; the traces have no error bars, the probe penetration at 1.3 µm and 650 nm is not given, the SHG response saturates above 3 mJ cm^-2 so the measurement is made in a nonlinear regime where the X-ray response is linear, and the pumped state is not characterized by polarimetry.

**Claims affected.** B-04, B-05, D-02, F-04, F-06, G-04, H-01.

**What would close it.** Rotational-anisotropy SHG of the pumped film; a statement of probe depth; error bars; measurements below the saturation fluence.

## Topic 4: Sample preparation and characterization

**What the paper does.** One film grown by reactive RF sputtering on YSZ(111); thickness about 100 nm; Fe/Yb 1.94 by XRF; lattice constants from synchrotron XRD; orientation, minority 60° twin, Fe3O4 and h-YbFeO3 secondary phases; the T dependence of the superlattice reflection from 80 to 390 K; SHG polarimetry (SI Notes 1-2, Methods pp. 24-25).

**What standard practice requires.** Phase fractions and thickness with uncertainty, because they feed the transit-time and probed-volume arguments; reproducibility across samples for a conclusion about a class of materials.

**Assessment.** Sound for the demonstration that the film is predominantly Cm-polar, charge-ordered and oriented (A-01, H-04). Gap for the quantitative inputs: the secondary-phase and twin fractions, and the thickness uncertainty are not given; one film is used throughout.

**Claims affected.** A-02, A-03, C-04, H-03.

**What would close it.** Phase fractions, the thickness method and uncertainty, and a second film.

## Topic 5: Excitation conditions, energy deposition and heating

**What the paper does.** 1.55 eV pump at 30 or 100 fs; fluence 3.7 mJ cm^-2 for XRD and 3.2 mJ cm^-2 for SHG; room temperature; linear response checked at fixed delays (SI Note 4).

**What standard practice requires.** The absorbed fraction, optical penetration depth, absorbed energy density and the resulting temperature rise, with a comparison with the static temperature dependence of the observables, especially when the sample is within about 100 K of the transition (SI Fig. 2b) and a result is assigned to a nonthermal mechanism at 1 ns [C-003 uses a two-temperature treatment for this].

**Assessment.** Gap. None of the absorption parameters or a temperature estimate is given. With assumptions of mine (30-90% absorbed in 100 nm, Dulong-Petit heat capacity of 140-175 J mol^-1 K^-1, density 6.75 g cm^-3 from the lattice constants) the temperature rise is about 30-120 K, and the static curve (SI Fig. 2b) falls from about 11e3 at 300 K to about 3e3 at 360 K; the 1-ns suppression of 65% corresponds to the static intensity at about 350 K. The assumed absorption makes this an order-of-magnitude statement, which shows that the thermal alternative cannot be set aside from the paper's data.

**Claims affected.** D-05, G-02, G-03, G-06, H-01.

**What would close it.** Optical reflectance and absorption at 800 nm for the film, the absorbed energy density, a temperature estimate and a fluence series at the ns delays.

## Topic 6: Oscillation analysis and the displacive model

**What the paper does.** Subtracts a fitted smooth background A_bg[1 - exp(-t/τbg)] + const from the superlattice trace, fits a damped sinusoid A exp(-t/τ) cos(2πt/T + φ), both convolved with a 30-fs Gaussian; reports T, τ, φ with statistical standard errors; an FFT of the residual (Methods pp. 27-28; Figs. 3a,b). The model is a Landau-type expansion with no fitted parameters (p. 18).

**What standard practice requires.** The fit repeated with alternative backgrounds, windows and t0, with the spread reported; the number of resolved periods; the mode symmetry against the DECP rule (A1) [C-006]; the possibility of a mixed impulsive/displacive drive [C-010].

**Assessment.** Gap. The model is simple and described, and the oscillation feature is reproduced at three fluences (SI Fig. 7b). The record contains about one dip and one rebound with Q ≈ 1.8, τbg and t0 are not reported, the quoted uncertainties are statistical only, the 26.6° phase departs from the cosine limit by 5.8 standard errors, and a two-exponential relaxational background is not compared.

**Claims affected.** D-01, E-01, E-03, E-04, F-09.

**What would close it.** Fits with alternative backgrounds and windows, t0 as a free parameter, and a longer, finer scan.

## Topic 7: Consistency between techniques

**What the paper does.** Compares XRD at the XFEL (3.7 mJ cm^-2, 30-fs pump, 1° incidence), XRD at the SR (3.7 mJ cm^-2, 100-fs pump, 15°), and SHG (3.2 mJ cm^-2, 100-fs pump) in terms of timescales and of η.

**What standard practice requires.** Same fluence in absorbed terms, common time zero, same probed volume, or a quantitative cross-calibration, so that amplitudes and scaling can be compared.

**Assessment.** Gap. The timescales are compared; the amplitudes (SHG -0.25 to -0.35, superlattice -0.07 to -0.10 at 150 fs and -0.65 at 1 ns), fluence scalings (SHG saturating at 3 mJ cm^-2, X-rays linear), probed depths and time origins are not reconciled, and Fig. 2b and SI Fig. 7a differ by about 0.01-0.02 for the same nominal fluence (Q-17).

**Claims affected.** B-05, D-02, F-04, F-06, H-01.

**What would close it.** Quantitative cross-calibration of the three experiments (time zero, absorbed energy, probed depth), or a model predicting both observables from one η.

## Topic 8: Statistics, uncertainties and replication

**What the paper does.** Standard errors of Gaussian fits on (0 0 9) (shaded bands) and of the oscillation fit; fit uncertainties on fluence slopes; no error bars on the SHG traces or the superlattice delay scans; one film; no statement of independent scans.

**What standard practice requires.** The number of independent scans, error bars on every delay trace that carries a headline number, and uncertainties on the reported timescales ("~100 fs", "~15 ps", "~1 ns").

**Assessment.** Gap. Timescales are quoted as approximate numbers without uncertainties; where uncertainties exist (T, τ, φ) they are the statistical errors of one model. This is not a problem for the (0 0 9) timescale, which is wide compared with its error band.

**Claims affected.** C-02, D-01, D-02, E-01, E-03, G-01.

**What would close it.** Fit uncertainties for each timescale, scan counts and error bars on Fig. 2b,c.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** Data "available from the corresponding authors upon reasonable request"; fits with commercial software, models described; full SI supplied (Notes 1-4, Figs. 1-7) with the arXiv PDF.

**What standard practice requires.** A repository for the delay scans, the fit parameters and the figure source data, with the fit code or the fit equations and starting values (the core card C-AVAILABILITY; its benchmark sources were not opened in this run).

**Assessment.** Gap for data (on request only); sound for the supplementary material, which is complete and makes the (0 0 9) fit channels, the fluence series and the static characterization visible.

**Claims affected.** None directly; it limits reanalysis of E-01, E-03, D-01.

**What would close it.** Deposition of the delay scans and fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited or available | departs | Topic 9; Q-16 |
| P-2 | Analysis described or code available | departs | Topics 1, 6; E-01 |
| P-3 | Uncertainty on each headline quantity | departs | Topic 8; D-01, E-01, G-01 |
| P-4 | Uncertainty carried into derived quantities | departs | C-04; D-01; E-01 |
| P-5 | Calibration (time zero, fluence, q, normalization) | departs | Topics 1, 3, 5; D-01, D-02 |
| P-6 | Control where effect should be absent | departs | D-05 (no ns fluence control; negative delays present) |
| P-7 | Alternatives tested by measurement | departs | F-01, F-04, F-06, G-03, H-01 |
| P-8 | Each processing step described | departs | Topic 6; E-01 |
| P-9 | Unprocessed data shown or available | departs | Topic 1; D-01 |
| P-10 | Robustness to processing choices | departs | E-01, E-03; Topic 6 |
| P-11 | Evidence matched to tier-3 claims | departs | F-01, F-09, G-03, H-01 |
| P-12 | More than one independent line of evidence | complies in part | Abstract claims rest on two probes (XRD, SHG) that are not cross-calibrated; Topic 7; H-01 |
| P-13 | Conclusions matched to results | departs | H-01, H-02, G-06 |
| P-14 | Values beyond established limits | not applicable | no value beyond a known limit found; sound velocity and frequencies checked in C-04, E-02 |
| P-15 | Same value everywhere | complies in part | Fig. 2b against SI Fig. 7a (about 0.01-0.02); main text 15 ps against SI 16 ps; Q-17 |
| P-16 | Derived numbers recomputable | complies | B-01, C-04, C-05, E-01, F-05 |
| P-17 | Figures show what the text says | complies in part | B-03 (superlattice position); Fig. 2c saturating "collapse" (D-02) |
| P-18 | Separate panels show different data | complies | Fig. 2b and SI Fig. 7a show different scans (different noise and dip depth); Fig. 2e and SI Fig. 5b are declared the same |
| P-19 | Number of independent samples and scans stated | departs | Topic 8; one film |
| P-20 | Effect sizes with uncertainties | departs | Topic 8; D-01, D-02 |
| P-21 | Analysis choices disclosed | departs | Topic 6; E-01, E-03 |
| P-22 | Scatter fits the stated uncertainty | not enough detail to tell | Fig. 2b,c have no bands; SI Fig. 4 bands are 2-3% per point |
| P-23 | Charge and displacement terms separated | departs | B-02, B-05, F-03, F-04, F-09 [C-007] |
| P-24 | Heating estimated and removed | departs | Topic 5; A-03, D-05, G-02, G-03, G-06 [C-003] |
| P-25 | SHG link to polarization/charge order established | departs | Topic 3; B-04, F-06 [C-001, C-002] |
| P-26 | Phase tied to t0; mode symmetry vs DECP rule | departs | E-03, F-01 [C-006, C-010] |
| P-27 | Mode assigned from a phonon spectrum | departs | F-01, F-07 [C-005, C-008] |
| P-28 | Strain-wave timing vs independent sound velocity and simulation | complies in part | C-03, C-04 [C-003, C-004] |

## Effect on verdicts

No verdict changed.
