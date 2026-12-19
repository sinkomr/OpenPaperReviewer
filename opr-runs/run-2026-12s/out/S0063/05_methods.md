# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and the annealing comparison

**What the paper does.** Commercial 5 µm ZnO powder, split into an as-received reference and powders annealed in N2 and in air; N2 anneal fully described (evacuate to about 10 Pa, N2 flow 100 sccm, 1000 °C, 30 min); air anneal not described; an H2 sample from [5] added for comparison (Sec. 2, p. 4).

**What standard practice requires.** A comparison of atmospheres holds the thermal history fixed and states it for every sample; a population claim needs replicate samples (P-20, P-31). Janotti and Van de Walle [C-003] give the reason: defect energies depend on the chemical potential and the Fermi level, and Zn_i is mobile with a barrier as low as 0.57 eV, so the outcome of an anneal depends on the whole history.

**Assessment.** Gap. Sound: the N2 procedure is a good low-oxygen set-up (A-01: about 2 Pa O2 before flushing, about 1e-4 of air). Gap: air-anneal conditions missing, one sample per condition, no analysis of the powder (impurities, H content), no measurement of oxygen in the N2 stream, and the H2 sample is from a separate study.

**Claims affected.** A-03, F-01, F-02, E-03, D-03.

**What would close it.** The air-anneal conditions, a replicate powder per atmosphere, and a trace-element and hydrogen analysis of the starting powder and the annealed powders.

## Topic 2: Continuous-wave EPR measurement conditions

**What the paper does.** X-band Bruker E580 with a high-Q cavity, 0.3768 mW (26 dB), 0.1 mT modulation, 100 kHz, 5 to 297 K in thin fused-quartz tubes (Sec. 2, p. 4). The same single power is used at all temperatures.

**What standard practice requires.** A power series at the lowest and highest temperatures, or a power well below saturation, before temperature-dependent intensities are read as populations (P-24). [5] (C-001) found saturation behaviour of the spectrum on the same spectrometer and power range (0.015 to 15 mW).

**Assessment.** Gap. Sound: a high-Q cavity, a quartz tube without paramagnetic background in the field window, and a 5-297 K series with 14 temperatures. Gap: no saturation test is reported for the samples reviewed; Q falls by a factor of 3 over the series, so the microwave field at the sample changes too.

**Claims affected.** C-01, C-02, C-04, D-01, D-02.

**What would close it.** Power series for each component at 5, 20, 50 and 100 K.

## Topic 3: Spectral decomposition and assignment

**What the paper does.** EasySpin 'pepper' simulation with Lorentzian and Voigt components at each temperature, then assignment by g-values and "spectral characteristics" against [5] (Sec. 2-3, p. 4, 6). Fig. 3 shows fits at 5 K and 50 K only. Table 1 lists g_perp, g_par and g_av with (5) uncertainties.

**What standard practice requires.** A decomposition of overlapping lines states the components' lineshape and width, which parameters were shared across temperatures, the residuals and the parameter uncertainties, and shows that a different number of components does not fit equally well (P-26). An assignment to a defect rests on more than g (P-27: ENDOR in [9], C-002).

**Assessment.** Gap. Sound: the fits in Fig. 3 reproduce the spectra closely, and the fitted g-values are within about 1e-3 of those in [5] for most centers. Gap: no linewidths or fit uncertainties; the air Zn_i component changes from about 1 mT to 0.2 mT between 5 and 50 K; two components that the paper calls different in the two samples (shallow donor, H_i) have g_av equal within the stated uncertainty; [5] fitted its N2 spectrum with two components and no V_O+.

**Claims affected.** B-03, B-04, B-05, B-08, C-03, F-02.

**What would close it.** A table of linewidths, lineshapes and fit uncertainties for every component and temperature, the fit at every temperature in supplementary form, and a hyperfine or multi-frequency identification.

## Topic 4: Intensity normalisation (Q, Curie, double integration)

**What the paper does.** DI_corr = DI T Q(297 K)/Q(T) (Sec. 2, p. 4); plotted in Fig. 4.

**What standard practice requires.** The normalisation holds for unsaturated, critically coupled, Curie-law lines (P-25); otherwise the intensity must be modelled (C-001 reports non-Curie behaviour and loss of critical coupling above 80 K for a conducting sample). General cw-EPR practice, unverified judgement.

**Assessment.** Gap. The corrections are large (Q factor 3.4, T factor 59). The values I recomputed from the plots show that the V_O+ rise above 100 K in the N2 sample is created by the Q factor (C-04), and that the visible total spin number is not conserved on warming (D-02). The air normalisation reference Q(297 K) is not shown.

**Claims affected.** C-01, C-04, D-02, F-02.

**What would close it.** DI against T at a power in the linear regime with the cavity re-tuned, and DI plotted with and without the Q correction.

## Topic 5: Cavity Q as a microwave-loss proxy

**What the paper does.** Q "from the resonance response at a fixed attenuation of 33 dB"; Fig. 5 shows Q(T) for the empty tube, initial, N2, air and H2 ([5]) samples; Table 2 ranks "relative microwave conductivity" (Sec. 2-3, p. 4, 9-11).

**What standard practice requires.** A comparison of loaded Q between powders needs equal filling factor and the same tube, state of coupling and session, with the reproducibility stated (P-29, P-30). [5] derives conductivities from Q with a stated procedure (C-001).

**Assessment.** Mostly sound, with gaps. Sound: the empty tube is measured as a baseline (scatter about 5% SD, ±8% full range), the paper hedges Table 2 ("qualitatively inferred"), the ordering initial > N2 > H2 at 295 K is consistent with [5]. Gap: no mass or fill, the H2 series is from an earlier study, no repeat, "a.u." on a dimensionless Q, and no Q point for air above 200 K.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, A-02.

**What would close it.** All samples re-measured in one session and one tube with stated fill, with a repeat packing.

## Topic 6: Calibration and uncertainty

**What the paper does.** DPPH g = 2.0036 as reference; microwave frequency "about 9.4 GHz"; g-values with "(5)" in the last digit; no uncertainty on DI, Q or temperature (Sec. 2, Table 1, Figs. 4 and 5).

**What standard practice requires.** A stated combined uncertainty on each headline quantity (P-3, P-4, P-5; JCGM 100:2008 is the benchmark of the core card, not opened in this run).

**Assessment.** Gap. g to 1e-4 needs the frequency to the same relative precision, which "about 9.4 GHz" does not give; the (5) is not derived and is smaller than the observed 2.6e-3 spread of V_O+ g-values across samples (B-04). I recomputed the g_av column: 9 of 11 rows agree to the last digit, 2 differ by 1e-4.

**Claims affected.** B-06, B-04, C-02, C-03, F-02.

**What would close it.** The frequency, the calibration procedure, and fit-based or replicate-based uncertainties on g, DI and Q.

## Topic 7: Relation to the authors' earlier study [5]

**What the paper does.** H2 data (Fig. 1d, Fig. 5, Table 1 H2 rows, Table 2) from [5], stated; N2 and initial data not stated as new or reused.

**What standard practice requires.** Reused data are labelled, and differences from the earlier analysis of the same data are explained (P-16, P-19).

**Assessment.** Gap. In [5] (full text, C-001) the N2 sample has Q(295 K) = 1300 and the initial sample 8000, equal to the values in the present Fig. 5, and the intensity ratios 0.003:0.06:1 resemble the present Fig. 1 scale factors. [5] fits the N2 spectrum at 5 K with two components and no V_O+; the present paper fits three, with V_O+ dominant. Whether these are the same data is not stated.

**Claims affected.** B-05, B-08, E-03.

**What would close it.** A statement of which spectra and Q series are reused, and why the decompositions differ.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement; no supplementary material (Sec. "CRediT", p. 12).

**What standard practice requires.** A repository or a stated reason (P-1, P-2; the core card benchmarks are FAIR and the reproducibility manifesto, not opened in this run).

**Assessment.** Gap. Without the spectra and fit parameters, the Fig. 4 curves cannot be checked or refitted.

**Claims affected.** all of group C, D and F-02.

**What would close it.** Deposit the raw spectra at each temperature, the Q values, and the EasySpin scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 8 |
| P-3 | Uncertainty on headline quantities | departs | B-06; Topic 6 |
| P-4 | Uncertainty carried through | departs | D-02; Topic 4, 6 |
| P-5 | Calibration described | departs | Topic 6 |
| P-6 | Control where effect absent | complies | B-08; initial powder and empty tube are included; no anneal-without-atmosphere control (optional) |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | B-05, D-01, D-02, E-04 |
| P-9 | Processing steps described | departs | C-01; Topic 3, 4 |
| P-10 | Raw data beside processed | complies | Fig. 2 shows all raw spectra; Fig. 4 shows the processed values |
| P-11 | Robustness to processing | departs | C-01, C-04 |
| P-12 | Evidence for tier-3 claims | not applicable | no tier-3 claim registered |
| P-13 | Independent lines of evidence | departs | B-04, B-05, D-02 |
| P-14 | Conclusions match results | departs | F-01, F-02, E-03 |
| P-15 | Values beyond established limits | complies | no value found beyond a limit (checked g-values, Q values) |
| P-16 | Same samples and values everywhere | departs | A-03, C-04; Topic 7 (abstract names N2 and air, Fig. 4b stops at 200 K) |
| P-17 | Numbers recomputable | complies | Table 1 g_av recomputed (9 of 11 rows to the last digit; 2 within 1e-4) |
| P-18 | Figures show what the text says | departs | C-04 (Fig. 4b to 200 K), Fig. 5 "Q (a.u.)" |
| P-19 | Separate measurements, separate data | not enough detail to tell | Topic 7 |
| P-20 | Number of independent samples | departs | A-03, F-01; Topic 1 |
| P-21 | Effect sizes with uncertainty | departs | F-02 |
| P-22 | Analysis choices disclosed | departs | B-03; Topic 3 (fits shown at two temperatures) |
| P-23 | Scatter fits the measurement | departs | C-03 (air Zn_i), E-01 (empty tube scatter about 5% SD) |
| P-24 | Saturation checked | departs | C-01, D-01; Topic 2 |
| P-25 | Curie and Q normalisation valid | departs | C-01, C-04, D-02; Topic 4 |
| P-26 | Decomposition unique, parameters shown | departs | B-03, C-03; Topic 3 |
| P-27 | Assignment beyond g-values | departs | B-04, B-05 |
| P-28 | g stated with calibration and comparison | departs | B-04, B-06; Topic 6 |
| P-29 | Equal sample volume and tube | not enough detail to tell | A-02; Topic 5 |
| P-30 | Q reproducibility | departs | E-01, E-03; Topic 5 |
| P-31 | Anneal conditions stated and equal | departs | A-03; Topic 1 |
| P-32 | Plausibility of the defects for the anneal | departs | B-05; Zn_i after 1000 °C in air is not discussed (C-003) |

## Effect on verdicts

No verdict changed. The verdicts in Phase 3 were written with the methods topics and the reference files open.
