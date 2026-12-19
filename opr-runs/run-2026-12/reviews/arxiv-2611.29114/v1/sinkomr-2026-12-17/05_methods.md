# Phase 5: Methods deep-dive

## Topic 1: Laser delivery and optical hardware

**What the paper does.** Seven-fibre bundle (1+6), KF-40 feedthrough, fixed-focus collimation to a 2.5 mm waist, 940 nm (3 W) or 975 nm (1 W) diodes, 100 kHz modulation, NIR spectrometer or photodiode on six return fibres (Sec. II.A, Fig. 1, Fig. 2A).

**What standard practice requires.** Delivered power at the sample, fibre transmission at the working temperature, the absorption of the sample at the pump wavelength and a measured beam profile (P-28, P-3, P-5). The laser-pump neutron-probe studies opened for this review give laser parameters (wavelength, pulse energy, pulse width, repetition, beam size) in full [C-004, C-001].

**Assessment.** Gap. The hardware is described in useful detail for a two-page paper, and the choice of fibre delivery into a standard Orange cryostat is a real difference from the free-space setups [C-004]. The numbers that decide the physics are missing: power at the sample, whether 2.5 mm is a radius or a diameter (mean irradiance about 15 or 61 W/cm² for 3 W), the wavelength used for Fig. 2, the pulse length and duty cycle, any measured optical signal.

**Claims affected.** A-03, A-04, A-05, F-01, F-03.

**What would close it.** Delivered power and pulse parameters for the Fig. 2D run, a beam profile, and one backscatter trace.

## Topic 2: Cryogenics and sample temperature under illumination

**What the paper does.** An "Orange" He-4 cryostat with a base temperature of about 1.6 K "without laser excitation" (Sec. II.A); maps labelled "6K" and "10K" (Fig. 2B, C); no sample temperature for the pumped run.

**What standard practice requires.** A thermometer at the sample and a statement of the temperature rise under light. The HYSPEC study opened controls laser power "to prevent sample overheating" and infers the bulk temperature from the unchanged creation side [C-001, C-004]. The only external value for the cryostat, a base temperature of 1.5 K, came from a page that could not be opened [C-008].

**Assessment.** Gap. Several watts of light entering a pumped-helium cryostat make the sample temperature under illumination the central uncertainty; the paper states only the no-load value.

**Claims affected.** A-01, D-01, F-03, F-04.

**What would close it.** The sample (or holder) thermometer reading during the pumped cycle, with and without the laser.

## Topic 3: Timing, synchronisation and event-mode acquisition

**What the paper does.** TTL trigger synchronised with SNS pulses and the data-acquisition time structure; event-mode time stamps referenced to the laser; stroboscopic or multi-frame schemes at SNS and continuous resampling at HFIR (Sec. II.A, II.B); an 8-frame cycle in Fig. 2D.

**What standard practice requires.** The laser pulse length and its position relative to the frames, the trigger delay and jitter, and the neutron pulse width at the instrument setting (P-24, P-25). The HYSPEC laser-pump papers state the pulse width as about 60 microseconds and describe the synchronisation firmware [C-004, C-001].

**Assessment.** Sound in approach, with gaps in detail. The multi-frame scheme is standard and Fig. 2D is consistent with working synchronisation. The paper's "20~50 microseconds" lacks a source and differs from the roughly 60 microseconds reported for HYSPEC (B-03); the labels in Fig. 2D (16 ms steps, to 112 ms) differ from the 16.67 ms spacing of 60 Hz frames by 4 percent (C-06); the laser timing within the cycle is not given.

**Claims affected.** B-01, B-02, B-03, B-04, C-06, D-01.

**What would close it.** The laser timing diagram relative to the frames, and the neutron pulse width for the settings used.

## Topic 4: Processing of the Fig. 2D spectra

**What the paper does.** Event data are time-split into frames, integrated along the wave-vector direction and shown "as a difference over the last neutron pulse before the next firing of the laser" (Sec. II.C).

**What standard practice requires.** The integration range, normalisation, background handling and the exact subtraction, with the unprocessed spectra beside the differences (P-8, P-9, P-10). The HYSPEC studies show the equilibrium and the laser-excited spectra themselves, and compare creation and annihilation sides [C-001, C-004].

**Assessment.** Gap. Only differences from the last frame are shown, the last frame is zero by construction, no raw frame spectrum is shown, and the integration range and normalisation are not given. Because every trace shares one reference frame, its noise is common to all traces and error bars are not independent; whether they include the reference is not stated. The robustness of the sign reversal between 64 and 80 ms to the choice of reference cannot be judged.

**Claims affected.** C-06, C-07, D-01, F-04.

**What would close it.** The raw frame spectra, the integration range and the error-bar definition; the same analysis with another reference frame.

## Topic 5: Controls and alternative explanations

**What the paper does.** No laser-off cycle, no creation versus annihilation comparison, no thermometry and no discussion of heating are shown; two mechanisms (spinon-assisted laser cooling; Yb-Fe entropy transfer) are named as possibilities (Sec. II.C).

**What standard practice requires.** The HYSPEC studies separate laser heating from nonequilibrium populations by comparing creation and annihilation intensities and by a laser-off equilibrium reference [C-001, C-004]; the same logic applies to a cooling claim (P-6, P-7, P-23, P-27).

**Assessment.** Gap, and the main one for the paper's physical conclusion: the interpretation (cooling) rests on the sign of a shift relative to an unstated reference, and none of the ordinary alternatives (heating with delayed relaxation, non-thermal populations, Fe-sublattice changes near the 7.6 K transition [C-003], frame-dependent background) is excluded by a measurement.

**Claims affected.** C-07, D-01, D-02, F-04.

**What would close it.** A laser-off run with the same 8-frame cycle; sample thermometry; a creation versus annihilation analysis.

## Topic 6: Sample and material identification

**What the paper does.** YbFeO3 is named as the sample for Fig. 2B-D; the Yb-Al-O perovskite and garnet are named as test materials; the transition is "near 8K"; no sample details (Sec. II.A, II.C).

**What standard practice requires.** Crystal source, size, orientation and mounting, and the properties of the material relevant to the pump (absorption at the wavelength used). The published YbFeO3 spectra give the transition at 7.6 K and the Yb mode at about 1 meV below and 0.5-0.6 meV above it [C-003].

**Assessment.** Sound for the spectra: Fig. 2B, C agree in energy and temperature trend with the published YbFeO3 spectra, which gives independent evidence that the maps show the Yb chain excitations. Gap for the pump: no sample dimensions, no absorption, no statement of which wavelength was used on YbFeO3.

**Claims affected.** C-03, C-04, C-05, F-03.

**What would close it.** Sample description and the absorption spectrum near the pump wavelength.

## Topic 7: Statistics and uncertainty

**What the paper does.** Error bars appear in Fig. 2D without a definition; no uncertainties are given on any quoted value (1.6 K, 2.5 mm, 20~50 microseconds, 8 K); no statement of counting time, number of cycles or number of samples.

**What standard practice requires.** Uncertainty on each headline quantity and a statement of the number of independent runs (P-3, P-4, P-19, P-20, P-22).

**Assessment.** Gap, in proportion to a two-page instrument paper but important for the tier-3 cooling claim. Read from the plot, the lobes at 32-80 ms (about 0.0004-0.0007) exceed the error bars of about 0.0002-0.0003 on the peak bins, so the delay dependence is visible; the significance of the shift itself, and of the sign change, is not quantified.

**Claims affected.** C-07, D-01, F-04.

**What would close it.** A fit of the Yb mode position per frame, with uncertainties, and the number of laser cycles summed.

## Topic 8: Internal consistency of text and figure

**What the paper does.** The text cites "Figs. 2 D-G" for the time evolution; the figure has panels A to D. The text says the transition is "near 8K"; maps are at 6 K and 10 K; the caption says the maps are "at YbFeO3 spin-reorientation transition". The text says laser every "8 neutron pulses (spaced 16 ms apart)", the traces are labelled in 16 ms steps. Panel D's y-axis is "Intensity (cts)" with values near 0.001-0.006, and the maps use "a.u." with a similar range. Two statements describe the first measurements differently: "We demonstrate it" (abstract) and "the accompanying presentation will demonstrate the first measurements" (Sec. I). Ref. [4] is listed and not cited; [2] is cited for statements it does not contain.

**What standard practice requires.** One value per quantity and text that matches the figure (P-15, P-16, P-17).

**Assessment.** Gap (minor in effect, several points). Recomputed: 8 pulses at 60 Hz span 133 ms and 7 intervals 116.7 ms, against 112 ms in the labels.

**Claims affected.** C-02, C-06, F-04.

**What would close it.** A corrected figure and reference list.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; no supplement; the platform description is deferred to an unpublished reference [6] and an accompanying presentation (Sec. I, ref. list).

**What standard practice requires.** A location for the data of the main figure, or a reason (P-1, P-2). The HYSPEC study opened points to a public data record for its data [C-001].

**Assessment.** Gap. A reader cannot repeat the analysis or check the platform description.

**Claims affected.** F-01, C-02, C-01.

**What would close it.** A data location for Fig. 2D and publication or posting of [6].

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; C-02 |
| P-2 | Analysis described to repeat | departs | Topic 4, 9; B-02 |
| P-3 | Uncertainties on quantities | departs | Topic 7; A-01, A-03, B-03 |
| P-4 | Uncertainty carried to conclusion | departs | Topic 7; D-01 |
| P-5 | Calibration described | departs | Topic 1, 2; A-03 |
| P-6 | Control with effect absent | departs | Topic 5; C-07, D-01 |
| P-7 | Alternatives tested | departs | Topic 5; C-04, D-01 |
| P-8 | Processing steps described | departs | Topic 4; C-06 |
| P-9 | Unprocessed data shown | departs | Topic 4; A-05, B-05 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 4 |
| P-11 | Evidence matches tier-3 claim | departs | D-01, F-04 |
| P-12 | Independent lines of evidence | departs | A-05, B-04, C-01, F-01 |
| P-13 | Conclusions match results | departs | F-01, F-04, E-01 |
| P-14 | Values beyond established limits | complies | none found; Topic 6 |
| P-15 | One value per quantity | departs | Topic 8; C-05, C-06 |
| P-16 | Numbers recomputable | departs | Topic 8; C-06 |
| P-17 | Figures show what text says | departs | Topic 8; C-04, C-06 |
| P-18 | Separate panels, separate data | complies | C-03 |
| P-19 | Number of independent samples | not enough detail to tell | Topic 7 |
| P-20 | Effect sizes with uncertainty | departs | Topic 7; D-01 |
| P-21 | Analysis choices disclosed | departs | Topic 4; C-06 |
| P-22 | Scatter fits measurement | not enough detail to tell | Topic 7; C-07 |
| P-23 | Heating vs nonequilibrium separated | departs | Topic 5; D-01 |
| P-24 | Sample temperature and laser timing | departs | Topic 2, 3; B-01 |
| P-25 | Time resolution tied to pulse width | departs | Topic 3; B-03 |
| P-26 | Mode shift tied to calibrated temperature | departs | Topic 5; D-01 |
| P-27 | Laser-off same-cycle control | departs | Topic 5; C-07 |
| P-28 | Absorption, power, fibre transmission | departs | Topic 1, 6; A-03, F-03 |

## Effect on verdicts

No verdict changed.
