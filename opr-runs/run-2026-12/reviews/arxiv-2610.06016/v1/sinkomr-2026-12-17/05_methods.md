# Phase 5: Methods deep-dive

## Topic 1: The THG measurement and detection chain

**What the paper does.** A 0.35 THz multicycle drive (two bandpass filters, peak 65 kV/cm) from LiNbO3, a 100 fs 800 nm pump with tunable delay, electro-optic sampling in ZnTe, and two 1 THz bandpass filters before detection (pp. 1 to 2, Fig. 1b). The no-pump trace is flat (Fig. 1a).

**What standard practice requires.** Characterisation of the drive in the sample, of the detection band and the detector response at the harmonic, and of the fundamental leakage through the filters; in the group's earlier report [22] (C-001) the unfiltered emission spectrum and the fall of the 0.35 THz peak with pump fluence are shown (Fig. 4).

**Assessment.** Gap. The measurement is clean in the sense that the harmonic is absent without pump and the two filters make a narrow window. But the filter window (0.7 to 1.3 THz) is the only spectral selection, the pump-timed component is broadband (B-06), the drive field acting on the photoexcited layer is not measured at any fluence, and neither the transmitted fundamental nor the detector response at 1 THz is shown. These leave the interpretation of fluence dependences open (C-05).

**Claims affected.** B-03, B-06, C-05, D-01.

**What would close it.** The unfiltered spectrum and the transmitted 0.35 THz peak vs pump fluence, at one delay, with the filter and ZnTe responses.

## Topic 2: Separation of the two components and the processing to I_3f

**What the paper does.** (3f)_P and (3f)_E are "analysed separately" by Fourier transformation of the time-domain traces to give I_3f (p. 3). Fig. 3b and Fig. 4 give integrated values; in Fig. 4 "overall" intensity is plotted.

**What standard practice requires.** The windows, the treatment of overlap, the integration band and normalisation, and a test that the result survives other windows (P-8, P-10); raw traces next to the integrals.

**Assessment.** Gap. The raw traces are shown (Figs. 1, 2a, 3a), which is sound. The windows and the integration band are not stated, and the two components overlap in the time domain at delays near 30 ps (Fig. 1a). The fluence maximum (C-01) is a large effect (two orders) and is visible in the traces (Fig. 3a), so it is not a processing artefact; the exponent and the time evolution (B-05, D-04) are more sensitive.

**Claims affected.** B-02, B-05, C-01, D-04.

**What would close it.** The window and band stated and the exponent and the fluence maximum shown for two other window choices.

## Topic 3: Photoexcited density

**What the paper does.** One conversion from pump fluence to n at one fluence and one at 120 uJ/cm2 (p. 4).

**What standard practice requires.** Stated reflectivity, absorption coefficient, spot sizes (pump and THz), depth profile, and uncertainty; a thin sample or a depth-averaged density when the field samples the whole thickness, as in the opened [17] (C-002).

**Assessment.** Gap. The surface density is reproducible to about 10% from standard optical constants in my estimate (C-03), but with the 0.5 mm thickness and a penetration depth near 10 um the density is far from uniform, and the Mott comparison (C-04, C-05) needs a depth-resolved or averaged value. Residual carriers from earlier pulses (B-08) are not included.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** The conversion written out, or a thin uniformly pumped sample.

## Topic 4: Sample, characterisation and controls

**What the paper does.** One high-resistivity wafer (>1e5 ohm cm, 0.5 mm) (p. 1); no-pump trace; SHG said to be absent; no controls on surface condition, other wafers, other temperatures.

**What standard practice requires.** A control in which the claimed species is absent or present at known amounts (a doped wafer, temperature variation, a direct exciton probe) for an assignment of this size (P-6, P-12).

**Assessment.** Gap. The no-pump null is a good check of dark carriers. The SHG null is asserted without data (A-05). There is no check that the drive-locked signal is excitonic.

**Claims affected.** A-01, A-02, A-05, A-06, D-01.

**What would close it.** Temperature dependence or 1s-2p absorption on the same wafer; a surface-modified wafer for the negative-delay signal.

## Topic 5: Statistics, replication and uncertainty

**What the paper does.** Error bars on a few points of Fig. 2b; the exponent 2.9 +- 0.1; none on Figs. 3b and 4. No statement of repeat scans, wafers or spots.

**What standard practice requires.** The number of independent repeats, error bars, and a stated fit method (P-3, P-19, P-20).

**Assessment.** Gap. The large effects (Fig. 3b maximum, Fig. 4 shapes) are visible without statistics. The exponent is from 5 to 6 points over a factor of 2 in I_f, with the lowest at the noise, and its uncertainty cannot be checked (B-05). Point-to-point scatter in Fig. 3b (about +-0.03 on 0.2) is of the size a noisy measurement gives (P-22).

**Claims affected.** B-04, B-05, C-01, C-03.

**What would close it.** Repeats, error bars and the fit details.

## Topic 6: Consistency of the descriptions

**What the paper does.** Abstract, text and conclusion describe the excitonic field dependence differently (B-07). Numbers in the text agree with each other and with the figures within reading error: 170 K, n at 12.4 and 120 uJ/cm2, the field values and I_f normalisation, the 8 ps and 30 ps scales. Fig. 2b has more points than Fig. 2a has traces.

**What standard practice requires.** One description per quantity (P-15, P-16).

**Assessment.** Sound for the numbers; a gap for the word "nonperturbative".

**Claims affected.** B-07, B-05.

**What would close it.** Reconcile the abstract and conclusion with p. 3; state the origin of the extra points in Fig. 2b.

## Topic 7: Availability

**What the paper does.** No statement on data or code; funding acknowledged.

**What standard practice requires.** A repository or a stated reason, and the analysis described well enough to repeat (P-1, P-2).

**Assessment.** Gap. Data for Figs. 2 to 4 are not available as stated and the analysis is not detailed enough to repeat.

**Claims affected.** none directly; limits reproduction of every quantity.

**What would close it.** Deposit the traces and the integration script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topic 2 |
| P-3 | Uncertainty on reported quantities | departs | B-05, C-03; Topic 5 |
| P-4 | Uncertainty carried into derived numbers | departs | C-03, C-04; Topic 3 |
| P-5 | Calibration of field, fluence, detector | not enough detail to tell | Topic 1 |
| P-6 | A control without the claimed effect | departs | A-02, A-05, B-08; Topic 4 |
| P-7 | Ordinary alternatives tested | departs | C-05, D-01; Topic 4 |
| P-8 | Each processing step described | not enough detail to tell | B-02, B-03; Topic 2 |
| P-9 | Raw data alongside processed | complies | B-01, B-08; Topic 2 |
| P-10 | Robustness to processing choices | not enough detail to tell | C-01; Topic 2 |
| P-11 | Evidence strong enough for tier 3 | departs | D-01, D-03 |
| P-12 | Independent lines of evidence | departs | D-01, D-05, E-03 |
| P-13 | Conclusions matched to results | departs | B-07, D-04 |
| P-14 | Values beyond established limits | complies | C-04, E-02 |
| P-15 | Same quantity, same value | departs | B-07; Topic 6 |
| P-16 | Derived numbers recompute | complies | A-03, C-03, E-01 |
| P-17 | Figures show what the text says | complies | B-01, B-03, C-02 |
| P-18 | Separate panels show different data | complies | C-02 |
| P-19 | Independent repeats stated | departs | B-04, B-05, C-01; Topic 5 |
| P-20 | Effect sizes with uncertainties | departs | B-04, B-05 |
| P-21 | Analysis choices disclosed | not enough detail to tell | D-04; Topic 2 |
| P-22 | Scatter fits the measurement | complies | C-01; Topic 5 |
| P-23 | Exponent vs the perturbative value | departs | B-05, B-07, D-06 |
| P-24 | Field acting on the layer vs fluence | departs | C-05, D-01 |
| P-25 | Plasma component: harmonic or transient | departs | B-06 |
| P-26 | Density from stated inputs | departs | C-03, D-07; Topic 3 |
| P-27 | Independent exciton signature | departs | D-01, D-05 |
| P-28 | Carrier temperature for "nonthermal" | departs | D-03 |

## Effect on verdicts

No verdict changed.
