# Phase 5: Methods deep-dive

## Topic 1: ARPES at the Fermi edge: resolution, E_F reference and the Fermi factor

**What the paper does.** He I (21.218 eV) ARPES with a DA30 analyser, a 1 mm^2 spot, 10-300 K (Methods p. 11). Fermi-edge fits of Lorentzian times Fermi function (SI Eq. S3, Fig. S3) for a sharp-edge EDC; a 10-90 % width W for all others (Figs. 2j-m, 3, S4, S5). Energy resolution and the E_F reference are not stated.

**What standard practice requires.** The photoemission intensity is the spectral function times the Fermi function, convoluted with the resolution; spectra near E_F are analysed by dividing by f convoluted with a resolution Gaussian (C-001); a He Iα ARPES study of bulk TiSe2 reports an overall resolution better than 10 meV and includes the Fermi-Dirac cutoff in its fits (C-003).

**Assessment.** Gap. The central observable of the paper is the Fermi edge of the even-layer films, and the three ingredients that give it meaning are missing: the resolution, a metal reference edge on the same system and conditions, and an analysis that separates the Fermi function from the line shape. A signal at +0.1 eV at 10 K is outside what a Fermi edge can give. The width W is defined on peaked EDCs for odd layers and on monotonic EDCs without a marked baseline for even layers.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, C-06, D-02, D-03, D-04, E-03.

**What would close it.** A reference Fermi edge; the resolution; fits of f(E, T) convoluted with the resolution times a model line shape to all EDCs, with fitted widths and errors.

## Topic 2: Sample preparation, thickness control and homogeneity

**What the paper does.** MBE of 1L to 4L films (5L, 6L in the SI) on Nb-doped SrTiO3(111); RHEED lattice constants; RT-STM images of separate samples (Methods p. 10; Fig. 1, S1, S2).

**What standard practice requires.** Area fractions of each thickness for the film measured and the number of independent films per condition; a spot size matched to the domain statistics.

**Assessment.** Sound in part, gap in part. The RHEED and STM data show epitaxy with islands and holes; thickness-controlled growth is clearly good. The 4L film has sizable 3L regions by eye (Fig. 1i); no area fractions; the 1 mm^2 beam averages over many islands; the 5L notch is attributed to mixed thickness by the paper itself (SI part D). The 1L lattice constant recomputes to 3.514 Å, not 3.57 Å (A-02).

**Claims affected.** A-01, A-02, A-03, C-08, B-02.

**What would close it.** STM area fractions, ARPES on films whose coverage was measured, and repeated growths.

## Topic 3: Calibration, controls and the odd layers as the null

**What the paper does.** The odd layers 1L and 3L serve as the control: same substrate, same instrument, sharp VB and edge. Fig. 3d and S5 show 3L and 1L temperature series.

**What standard practice requires.** A control in which the effect is absent (C-CONTROLS) and tests of each alternative by a measurement.

**Assessment.** Sound in part. The odd-layer comparison is a real strength: the same growth, substrate, analyser and temperature give a sharp edge for 1L and 3L, which makes the even-layer difference a property of the films and not of a common instrument setting, at the level of one film per thickness. Gap: no control tests for the alternatives (CDW stacking with a two-layer period, interlayer subbands, thickness mixing, E_F offset); the temperature series cannot separate exciton from CDW because both change at 200-250 K.

**Claims affected.** B-02, C-01, D-05, F-01, E-05.

**What would close it.** Thickness-resolved CDW measurements, a repeat film per thickness, a measurement of the Fermi level of the film against the reference at each temperature.

## Topic 4: Data processing and figure presentation

**What the paper does.** Second-derivative images, Lorentzian fits of EDCs, 10 %/90 % points. Colour scales are not stated; the second-derivative smoothing is not stated.

**What standard practice requires.** Steps and parameters for each processing stage; raw data shown next to processed data for the headline results; robustness to the processing choice (C-PROCESSING).

**Assessment.** Gap. The notch is "more obvious in the corresponding second-derivate spectra" (p. 4), which are the most processing-dependent display; raw EDCs or MDCs at 10 K with the dip quantified are not shown (Fig. 3b shows EDCs at Γ, with a feature marked at high temperature). The Fig. 3g legend labels of the two Fermi-function curves look interchanged; SI captions (S4, S5) do not match their panels; the panel labelled 2L in Fig. S3 does not match Fig. 2k.

**Claims affected.** B-02, C-01, C-04, D-03, D-07.

**What would close it.** Raw and processed images side by side with scale bars, a table of smoothing parameters, and corrected captions and legends.

## Topic 5: Statistics, replication and uncertainties

**What the paper does.** One film per thickness (1L-6L); one temperature series per film for 2L and 4L; no error bars on Fig. 3g or S5h; no repeat cooldown.

**What standard practice requires.** Number of independent samples; uncertainties on extracted widths and transition temperatures.

**Assessment.** Gap. The 250 K transition rests on one point of a 20 K step; the odd-even difference rests on one film per thickness; W values have no stated uncertainty. The point-to-point scatter in W(2L) between 70 and 230 K (about 4-6 meV) gives an informal scale that supports the reality of the 27 meV step, but not the temperature of a transition to better than ±10 K.

**Claims affected.** D-02, D-04, D-06, C-08.

**What would close it.** Error bars, finer temperature steps, a second film per thickness.

## Topic 6: Consistency between techniques and between figures

**What the paper does.** Widths are given in text (~40, ~140 meV), in panels (42, 36; 135, 147 meV) and in Fig. 3g (36, 141 meV): these agree within the reading error. The VB peak in Fig. 3b is quoted at "-0.15 eV" while the arrows are at about -0.1 eV. The text says W(2L) is unchanged from 10 to 230 K while Fig. 3g and the text on BEC show a 24 meV change below 70 K. The model CB k_F (0.089 Å^-1) differs by a factor of about 3 from the experimental value (0.25-0.3 Å^-1), and the model apex energy differs from the data by of order 0.1-0.2 eV (E-02). The STS study of the bilayer [28] is cited as supporting electron-exciton coupling but is a different probe.

**What standard practice requires.** Agreement of the same quantity across figures, text and theory (C-CONSISTENCY).

**Assessment.** Sound for the widths; gap for the others as listed.

**Claims affected.** D-01, D-02, E-02.

**What would close it.** A single definition of each width, a common energy axis for theory and data, and parameters mapped to the measured band structure.

## Topic 7: Theory and modelling

**What the paper does.** A two-band continuum model for the bilayer with an RPA-screened interlayer interaction, an RPA instability condition, an imposed LO order parameter with Δ_eff = 0.2 eV, and phenomenological damping Γ = η_c = 0.2 eV (SI G).

**What standard practice requires.** A self-consistent gap equation, parameters fixed independently of the data compared with, competing orders in the same calculation, and a quantitative comparison with the photoemission intensity including f(ω) (C-002 sets this standard for the bulk).

**Assessment.** Gap. The model is a reasonable idealisation for a mechanism proposal, and the SI is transparent about its inputs. The comparison with data is qualitative, the damping and order parameter are set to match, no 3L or 4L result is given, and the Fermi factor is absent from the calculated spectra.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, B-05.

**What would close it.** See E-02 and E-04.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code availability statement. The SI is bound into the PDF and complete for the items the text cites.

**What standard practice requires.** A statement of where data and code are (C-AVAILABILITY).

**Assessment.** Gap (data and code are not stated as available), minor for the conclusions; the SI is available and read in full.

**Claims affected.** none directly.

**What would close it.** A deposition of the raw ARPES data and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Code or analysis repeatable | departs | Topics 1, 7 |
| P-3 | Uncertainty on headline quantities | departs | D-02, D-04, C-03; Topic 5 |
| P-4 | Uncertainty carried into derived quantities | departs | A-02, D-03; Topic 5 |
| P-5 | Instrument calibration described | departs | C-04; Topic 1 |
| P-6 | Control comparison present | complies | B-01, B-04; Topic 3 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested by measurement | departs | B-02, D-05, E-04, E-05, F-01 |
| P-9 | Processing steps described | departs | B-02, C-01; Topic 4 |
| P-10 | Unprocessed data shown | departs | B-02; Topic 4 |
| P-11 | Robustness to processing choices | departs | B-02; Topic 4 |
| P-12 | Evidence proportionate to tier-3 claims | departs | B-03, C-05, F-01, F-02 |
| P-13 | Independent lines of evidence | departs | F-01, F-02 |
| P-14 | Conclusions match results | departs | F-02, F-03, F-04 |
| P-15 | Values beyond established limits | departs | C-05 (intensity at +0.1 eV at 10 K); D-04, F-03 (250 K above the bulk 190 K) |
| P-16 | Same samples and values everywhere | departs | C-04, D-02, D-07; Topic 6 |
| P-17 | Numbers recomputable | departs | A-02, D-03; Topic 6 |
| P-18 | Figures show what the text says | departs | C-04, D-03, D-07; Topic 4 |
| P-19 | Separate measurements show different data | complies in what could be compared; S3a vs 2k not resolved | C-04, C-01 |
| P-20 | Number of independent samples stated | departs | C-08, D-07; Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | D-02, D-04 |
| P-22 | Analysis choices disclosed | departs | C-01, D-02; momentum cuts chosen at M - 0.25 and M - 0.20 Å^-1 |
| P-23 | Scatter consistent with measurement | not enough detail to tell | D-02, D-04, D-06 |
| P-24 | Fermi factor applied to the intensity | departs | C-05, C-06, E-03; Topic 1 |
| P-25 | Resolution and E_F reference stated and shown | departs | C-02, C-04; Topic 1 |
| P-26 | Width method separates band line shape, resolution and temperature | departs | C-03, D-03; Topic 1 |
| P-27 | Sample temperature read on sample; series repeated | not enough detail to tell | D-01, D-02 |
| P-28 | Area fractions of each layer number | departs | A-01, C-08; Topic 2 |
| P-29 | Substrate doping and layer dependence characterised | departs | A-03, B-03 |
| P-30 | Model parameters independent of the data | departs | E-01, E-02, E-03 |
| P-31 | Order parameter self-consistent | departs | E-01 |
| P-32 | Model includes competing order and photoemission intensity factor | departs | B-05, E-02, E-03 |

## Effect on verdicts

No verdict changed.
