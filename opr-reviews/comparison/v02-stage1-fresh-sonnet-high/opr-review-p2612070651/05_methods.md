# Methods deep-dive

Eight topics, then the checklist close-out and the effect on verdicts. The Methods and Supplementary Information (SI) of the paper were read in full; the references were read to the access level recorded in `04_references/`.

## Topic 1: X-ray pump-probe geometry, time resolution and calibration

**What the paper does.** Two diffraction experiments probe the same film: an XFEL experiment (SACLA, about 30 fs pulses, -5 to 50 ps) and a synchrotron (SR) experiment (PF-AR, about 100 ps resolution, to 100 ns). Both pump at 1.55 eV at room temperature with 3.7 mJ cm-2 (Methods; Fig. 2 caption). The XFEL instrument response is quoted as about 30 fs and, for the SHG, about 100 fs (Fig. 2 captions). Peak positions and intensities come from Gaussian fits of the diffraction profiles (Figs. 1d,e; Methods). The film thickness is "about 100 nm" with no method stated (Methods).

**What standard practice requires.** A time-zero determination and an instrument response that are described for each setup, with an uncertainty, when features near the response time are interpreted; and a thickness with an uncertainty when a transit time is compared with a sound velocity (P-5, P-26; [C-013], abstract only).

**Assessment.** Gap. The XFEL response is stated, and my quadrature estimate of the combined response with the stated jitter terms is about 32 fs, which is consistent. What is missing is how time zero was set and fixed relative to the SHG and the SR delay scale, how thick the film is and with what uncertainty, and how the pump penetration depth at 1.55 eV (not stated in the paper) enters the strain-wave launch. The 15 ps transit comparison (B-04, B-05) therefore carries thickness and timing uncertainties of unknown size; against a literature velocity that could not be verified (ref. 42, abstract only [C-004]), the quoted agreement is 6 to 13% depending on whether 15 or 16 ps is used.

**Claims affected.** A-03, A-08, B-03, B-04, B-05, C-01.

**What would close it.** An X-ray reflectivity or cross-section thickness with its uncertainty; the procedure and uncertainty for time zero on each setup; the pump penetration depth at 1.55 eV and its effect on the transit time.

## Topic 2: Time-resolved SHG as a probe of the polarization

**What the paper does.** Reflected in-plane (d11) SHG intensity, with polarimetry on the static film establishing Cm symmetry (Methods; SI Note 2). The fractional SHG change is called a direct probe of the in-plane polarization (C-02) and the immediate collapse is taken as a measure of partial melting of the in-plane charge order η (C-03). The response saturates at ΔI/I about -0.26 above roughly 3 mJ cm-2, while the superlattice is linear to 5.1 mJ cm-2 (SI Note 4, Fig. 6).

**What standard practice requires.** Before a change of SHG intensity is read as a change of polar order, the linear optical response at the fundamental and second-harmonic wavelengths, and the probed depth, are measured or bounded under the same conditions; and polarization sensitivity of the signal to each coordinate is calculated (P-27; [C-014], abstract only). The same-group bulk study (ref. 22 [C-001], full text) includes a reflectance control at the probe wavelength.

**Assessment.** Gap. There is no transient reflectivity or absorption at the 1300 nm probe or the 650 nm SH wavelength for this film, so a resonant or absorptive change of the SH efficiency is not excluded. The probe is at about 1300 nm and the SH light at about 650 nm (Methods). The saturation at -0.26 versus a linear superlattice (C-06) is not discussed as evidence that the two observables differ. An amplitude drop of 14% for the -0.26 intensity change is small enough that a susceptibility change is a simpler account than a loss of polar order. The SHG trace shows a dip near 0.25 ps and a rebound of about 0.1 coinciding with the superlattice minimum and maximum, and was not analysed for the 1.4 THz oscillation (E-08). Ref. 25 [C-002] links bulk SHG to the c-axis correlation length, which the paper's separation of in-plane and c-axis responses does not take into account (F-04, D-08).

**Claims affected.** C-02, C-03, C-06, D-08, E-08, F-01, F-02, F-03, F-04.

**What would close it.** Transient reflectivity at 1300 nm and 650 nm on the same film; the SHG trace analysed with the same oscillation fit as the superlattice; ac-plane SHG to reach the c-axis components, as in ref. 22.

## Topic 3: Extraction of the 1.4 THz oscillation

**What the paper does.** The oscillation is isolated as a residual after subtracting a fitted exponential background from the superlattice ΔI/I over about the first 3.5 ps (Fig. 3a), then fitted with a damped cosine (period T = 715.9 ± 13.2 fs, f = 1.397 THz, τ = 411.8 ± 29.3 fs, phase 26.6 ± 4.6 degrees; E-01), and Fourier transformed (Fig. 3b; Methods). The phase is taken as a displacive-excitation signature (E-09). The (0 0 9) reflection is said to show no oscillation, change of intensity or width (SI Note 3, SI Fig. 4) and breathing motion is excluded on that basis (B-06, E-05).

**What standard practice requires.** A phase read from a fit needs a time zero and background model that do not depend on the phase, with sensitivity reported (P-24; [C-005], abstract). A null for an oscillation requires sampling finer than the oscillation period and a stated detection limit.

**Assessment.** Gap. The recomputation of frequency from the period (1.397 THz) and the cosine phase equivalent to 53 fs are internally consistent. But (i) the fitted background time constant is not reported, and in Fig. 3a the positive first lobe of the oscillation exists only in the residual because the fitted background steps down faster than the data, so the apparent phase depends on the background model; (ii) the damping time is 0.575 of the period, so the Lorentzian width (0.77 THz) and the time-window resolution (about 0.29 THz) are comparable to the frequency, which limits what the FFT can establish about a "single, well-defined frequency" (E-02); (iii) the (0 0 9) intensity and width are shown only at about 2 ps spacing, which cannot test a 0.72 ps period, so the null for breathing motion is not supported by those data (B-06); (iv) the phase of 26.6 degrees is 53 fs, comparable to the 32 fs response and to any time-zero uncertainty, which is not stated, so the distance from a sine limit depends on how time zero was fixed (E-09).

**Claims affected.** B-06, E-01, E-02, E-05, E-09, E-10.

**What would close it.** The background model, its time constants and the fit-window dependence of the phase and frequency; the (0 0 9) trace at fine delay steps; the same analysis on the SHG; a fluence dependence of the amplitude and frequency of the oscillation.

## Topic 4: Pump absorption and heating as the alternative explanation

**What the paper does.** The superlattice decay to about 1 ns (ΔI/I about -0.6 at 1 ns, about -0.27 at 100 ns) is attributed to charge hopping between the Fe sheets, independently of the acoustic strain wave (D-05, D-06, D-07). The absorbed energy density and a transient temperature are not given. The static temperature dependence of the superlattice intensity is in SI Fig. 2b.

**What standard practice requires.** The temperature rise is estimated from absorbed fluence and heat capacity and compared with the static curve of the observable before a slow signal is attributed to a non-thermal process (P-28; no verified benchmark source was opened, so this is an unverified judgement).

**Assessment.** Gap, and one that matters. From SI Fig. 2b, the superlattice intensity is 11.5 (×10^3, arbitrary units) at 300 K, 4.8 at 340 K and 0.2 at 390 K. A change of -0.6 corresponds to about 41 K, and -0.27 to about 18 K. With a volumetric heat capacity of about 3.4 × 10^6 J m-3 K-1 (my assumption: 7 atoms per formula unit at 3R, 85.8 Å^3 per formula unit), 41 K in 100 nm needs about 1.4 mJ cm-2, i.e. about 38% of the 3.7 mJ cm-2 incident, and the implied c-axis expansion coefficients (1.2 × 10^-5 per K at 1 ns, 6 × 10^-6 per K at 100 ns) are of ordinary magnitude. This is an order-of-magnitude estimate with an assumed heat capacity and no absorption measurement; it shows that heating of the size needed is not excluded, not that it is the cause. A thermal account does not by itself predict the 1 ns rise time, and the SHG, nearly flat from 300 to 400 K in the bulk (ref. 25 [C-002]), does not follow the static temperature curve of the superlattice, which argues against a purely thermal account of the SHG fall. The lattice response is also inconsistent in size across setups: Δq is about -0.75 × 10^-3 Å-1 at 50 ps in the XFEL scan but -1.3 × 10^-3 at 0.2 ns and -1.15 × 10^-3 at 1 ns in the SR scan, so the lattice is still at about 88% of its maximum when the superlattice is at its minimum, which weakens the claim that the charge-order and lattice responses are "not correlated" (D-03, D-04).

**Claims affected.** C-05, D-03, D-04, D-05, D-06, D-07, D-09, F-03.

**What would close it.** Absorbed fluence and energy density with the optical constants of the film; a temperature-jump calculation set against SI Fig. 2b; a pump-probe measurement at a lower base temperature, or one that varies the base temperature, to test whether the 1 ns time scale and amplitude follow the static curve.

## Topic 5: Sample characterization

**What the paper does.** One film, about 100 nm, on YSZ(111), grown by reactive sputtering "previously shown to yield single-domain" films (ref. 35). SHG polarimetry gives Cm symmetry and a polar state (A-01). SI Notes 1 and 2 report a small minority fraction of 60-degree rotated twin domains and secondary phases (Fe3O4, YbFeO3), and a charge-order temperature and lattice constants close to bulk (A-02, A-04).

**What standard practice requires.** Phase purity and domain fractions stated with their detection limits, since secondary phases and twins can contribute to SHG and diffraction intensities (P-3, P-16).

**Assessment.** Mostly sound with gaps. The static characterization is more complete than is usual for a pump-probe study, and the film is placed on the steep part of the temperature curve of the superlattice at room temperature (A-07), which the paper acknowledges only implicitly. The text calls the film "nearly, but not fully" single-domain in the SI while the main text relies on ref. 35's "free of twin domains" (the cited abstract, [C-011], supports the growth process), and neither the fractions nor the possible magnetic Fe3O4 contribution to the SHG or the pump absorption is quantified. The thickness has no stated method (Topic 1).

**Claims affected.** A-01, A-02, A-03, A-07, G-02.

**What would close it.** Quantified twin and secondary-phase fractions; the thickness with its method; the same measurements on a second film.

## Topic 6: Consistency across the XFEL, SR and SHG datasets

**What the paper does.** The "femtosecond-to-nanosecond hierarchy" (Fig. 4) merges three datasets with different excitation geometry, fluence (3.7 mJ cm-2 for X-rays, 3.2 mJ cm-2 for SHG), probe depth and time resolution into one timeline (C-09, D-04). SI Fig. 7a gives the fluence dependence of the superlattice dynamics, but only over -0.6 to 3 ps.

**What standard practice requires.** Overlapping delays of two experiments should agree before they are joined, and matched or stated absorbed energy densities should be given for every dataset (P-5, P-16, P-19).

**Assessment.** Gap. The XFEL and SR panels overlap at tens of picoseconds, where the lattice signal differs by a factor of about 1.7 (Topic 4). The fluence independence of the dynamics is shown only to 3 ps, so it does not cover the 1 ns decay on which the "central result" (D-04) rests, and the SHG is at a different fluence from the X-ray data. The two experiments use different geometries, so differences in probed depth are possible. Within the XFEL data, the 3.7 mJ cm-2 trace of SI Fig. 7a has its minimum near -0.08 and a plateau near -0.06, while Fig. 2b at the same nominal fluence has a minimum of -0.10 and a plateau of -0.075 (readings from the plots), so one trace does not reproduce the other at the stated fluence.

**Claims affected.** C-09, D-01, D-03, D-04, F-03.

**What would close it.** An overlay of the XFEL and SR traces in the shared range with an explanation of the difference; the fluence dependence of the 1 ns signal; SHG and diffraction at one fluence.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** Fit parameters carry standard errors (E-01); the Δq, ΔI/I and SHG traces are shown without per-point error bars, and SI Fig. 6 states that no per-point uncertainty is available for the SHG fluence points (scatter about ±0.02). The strain velocity, Δc/c (0.049%, which I recompute as Δc = 0.0123 Å) and the transit time are given without uncertainty. One film is measured; the number of scans and averaging are not stated.

**What standard practice requires.** An uncertainty for every headline quantity and one that carries into derived values, and a stated number of independent samples (P-3, P-4, P-20, P-21, P-23).

**Assessment.** Gap. The numbers recompute correctly (Vs 6.67 nm ps-1 from 100 nm and 15 ps; q(009) = 2.252 Å-1; acoustic fundamental about 29 GHz), so the arithmetic is sound; the issue is that effect sizes are compared to thresholds on trace shape (for example "no resolvable" shift or oscillation) without detection limits, and that all generalizations rest on a single film.

**Claims affected.** B-01, B-04, B-06, B-07, E-01, F-03, G-01, G-02.

**What would close it.** Error bars on the traces; detection limits for the null results in the (0 0 9) reflection; a second film.

## Topic 8: Data and code availability

**What the paper does.** "Available from the corresponding authors upon reasonable request" (Data Availability). No repository and no raw detector data; the paper states that no custom code central to the conclusions was used (standard curve-fitting software).

**What standard practice requires.** Data behind the main figures deposited with an identifier (P-1), and enough description of the fits to repeat them (P-2).

**Assessment.** Gap. The fits (damped cosine, exponential background, FFT window) are described in words in the Methods, but the background time constant, the fit window and the window function are not all reported, so the oscillation analysis cannot be repeated from the text alone.

**Claims affected.** E-01, E-02, E-09.

**What would close it.** A data deposit with the traces and the fit parameters, including the background term.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 8; E-01 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; A-02, B-04 |
| P-4 | Uncertainty carried into derived values | departs | Topic 7; B-04 |
| P-5 | Calibration, time zero, fluence | departs | Topics 1, 6; A-08, C-09 |
| P-6 | A condition without the effect | departs | Topics 2, 4; C-02 |
| P-7 | Analysis fixed beforehand | not enough detail to tell | Topic 3 |
| P-8 | Ordinary alternatives tested | departs | Topic 4; D-05, D-08 |
| P-9 | Each processing step described | departs | Topic 3; E-09 |
| P-10 | Raw shown beside processed | complies | Topic 3; Fig. 1d,e, Fig. 3a |
| P-11 | Robust to processing changes | departs | Topic 3; E-09 |
| P-12 | General claims excluded alternatives | departs | F-03, G-01 |
| P-13 | Independent kinds of measurement | departs | Topic 2; E-04, F-03 |
| P-14 | Conclusions match body results | departs | F-01, F-02, G-01 |
| P-15 | Values beyond established limits | complies | Topic 7; B-04 |
| P-16 | Same quantity everywhere | departs | Topics 1, 5, 6; A-02 |
| P-17 | Numbers recomputable | complies | Topic 7 |
| P-18 | Figures show what text says | departs | Topic 3; B-06, E-09 |
| P-19 | Panels show different data | not enough detail to tell | Topic 6; D-03 |
| P-20 | Number of samples stated | departs | Topic 7; G-02 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7; C-04 |
| P-22 | Analysis choices disclosed | departs | Topics 3, 8; A-01 |
| P-23 | Scatter fits the measurement | not enough detail to tell | Topic 7; B-06 |
| P-24 | Phase from a fit independent of time zero | departs | Topic 3; E-09 |
| P-25 | Mode character beyond a frequency coincidence | departs | E-04, E-06 |
| P-26 | Transit time against sound velocity with uncertainties | departs | Topic 1; B-04 |
| P-27 | Linear optics before SHG interpretation | departs | Topic 2; C-02 |
| P-28 | Heating estimate against the static curve | departs | Topic 4; D-05 |

## Effect on verdicts

No verdict changed.
