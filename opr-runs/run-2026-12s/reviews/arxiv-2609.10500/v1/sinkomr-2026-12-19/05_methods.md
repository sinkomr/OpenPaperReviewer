# Phase 5: Methods deep-dive

## Topic 1: On-chip sampling readout

**What the paper does.** An LT-GaAs photoconductive switch (2 µm, grown at ≈300 °C, carrier lifetime <2 ps) in the readout circuit is triggered by a delayed probe; the pump is chopped at 1 kHz and detected by a lock-in; the delay line is a Thorlabs DDS220; operation at ambient, zero bias (pp. 4, 12). Fig. 1a shows the layout; the 80 MHz repetition rate gives a 12.5 ns pulse spacing.

**What standard practice requires.** The instrument response function of the chain (switch, line, pads) is measured and deconvolved, the readout's R·C and any line dispersion are quantified, and linearity in power is shown [C-006]; Smith et al. 1988 is the basis of the switch (C-014, record only, unverified judgement).

**Assessment.** Gap. The technique is established and the trace amplitudes in Figs 1–3 are consistent with a working sampler. But no IRF, no circuit parameters, no pad geometry or line impedance and no power dependence are given. The rise in Fig. 1b is ≈10 ps (±3 ps), not sub-ps, and a tentative R·C of tens of ps follows from a 10 kΩ channel and 5 fF (speculation; neither is reported). The residual pedestal in the MoS2/Au trace (≈0.12 at 150 ps) is not explained, though with a 12.5 ns repetition period a 1 kHz chopper and lock-in the signal is the difference between pumped and unpumped states.

**Claims affected.** A-01, A-02, B-02, B-03, B-04, C-03.

**What would close it.** A measured IRF (for example from direct illumination of a reference photoconductor in the same circuit), a decay-time versus gate-voltage dataset for the same device, and a pump-power series.

## Topic 2: Contacts and device characterisation

**What the paper does.** Exfoliated flakes on 285 nm SiO2/Si; EBL contacts; thermal evaporation (Ni 10 nm/Au 200 nm for MoS2, Ag 150 nm for MoSe2) at <1×10⁻⁴ Pa, rates 0.05 and 0.03 nm/s (p. 11); contacts called Ohmic or, for a WSe2/Au device, Schottky. The text names the sample as "MoS2/Au" although the semiconductor interface is Ni.

**What standard practice requires.** I–V characteristics (two-terminal and, ideally, gated), contact resistance and barrier extraction on the measured devices [C-004 for deposition effects; Allain et al. 2015, C-015, record only, unverified judgement].

**Assessment.** Gap. None of the devices are electrically characterised in the paper. Device dimensions (channel length, width, thickness) for Figs 1–3 are not stated, nor the number of devices. The Schottky comparison device (WSe2/Au) has no fabrication detail.

**Claims affected.** A-03, A-04, A-05, C-06, D-01.

**What would close it.** I–V (with temperature) and geometry for every device shown.

## Topic 3: Position-resolved and bias-dependent photocurrent

**What the paper does.** A spot (focused through a 0.5 NA objective) is stepped across the contact over ±4 µm (Fig. 2c,d, 13 positions shown in the inset); bias from −1 to +1 V is applied (Fig. 3); traces are decomposed into fast and slow channels with a model that is not written (p. 6).

**What standard practice requires.** The spot size and its position uncertainty, a fit model with parameters and uncertainties, and a lifetime-versus-bias dataset; a gate dependence for PV versus PTE [C-005].

**Assessment.** Partly sound. The data show a clear linear-in-bias slow component (Fig. 3f) and a fast component of nearly constant sign and amplitude, which are real observations. Gaps: no fit model or uncertainties; the Fig. 3e axis disagrees with its caption; at −0.3 V the fast amplitude in Fig. 3c (≈127 pA) differs from Fig. 3e (≈150–155 pA); the spatial profile on the Au side is not discussed and is ≈7× wider than the diffraction-limited spot (FWHM ≈5 µm against ≈0.7 µm; the actual spot size is not stated); the gate (shown in Fig. 1a) is never varied.

**Claims affected.** C-01 to C-06, D-01.

**What would close it.** A fit table for each bias and position, the spot profile, a gate series and a control with the spot on a metal-only region.

## Topic 4: Pump–probe ΔR/R and the definition of τph-ph

**What the paper does.** 400 nm pump, 680 nm probe (resonant with the A exciton), 80 MHz, 50× objective; pump fluence ten times the probe; bi-exponential fits; data at 5, 13 and 30 nm (Fig. 4a, p. 12).

**What standard practice requires.** The signal's physical meaning is established (carrier population versus lattice temperature), the fluence stated, fits with parameters given, and a phonon-specific measurement if a phonon lifetime is claimed [Shi et al. 2013, C-016, record only, unverified judgement].

**Assessment.** Gap. The data are plausible kinetics. But absolute fluences are not given; the definition of τph-ph is missing; the decays shorten with thickness while the plotted τph-ph lengthens; no phonon-specific probe; the excitation differs from the electrical experiment.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** The fit parameters, the extraction of τph-ph, fluence-matched measurements and a phonon-sensitive probe.

## Topic 5: Excitation conditions

**What the paper does.** Electrical: 680 nm, 1 mW average, 80 MHz, 50× NA 0.5 (p. 12). Optical: 400 nm pump.

**What standard practice requires.** Pulse fluence or carrier density stated, and linearity or the dependence of the lifetime on density shown, since recombination in 2D semiconductors is density-dependent (Auger) [C-003].

**Assessment.** Gap. 1 mW at 80 MHz is 12.5 pJ per pulse and a peak fluence of ≈2 mJ/cm² for a diffraction-limited spot (my estimate, factor 2–3 uncertain: spot and sample-plane power not given), which implies ≈10¹⁵ absorbed photons/cm² per pulse (about 4×10¹⁴ for a monolayer to a few 10¹⁵ for tens of nm, from an assumed 5–60 % absorption). The lifetimes may depend on this density; no power series is shown. Photon energy is 1.82 eV, which the Methods (p. 12) call resonant with the MoS2 A exciton for the probe of the pump–probe experiment.

**Claims affected.** B-02, B-03, D-01, D-03, E-07.

**What would close it.** A power and photon-energy series for the electrical decay.

## Topic 6: Data processing and uncertainty

**What the paper does.** "Deconvolution", "background-subtracted", FFT, bi-exponential fits (pp. 4, 6, 12). The Fig. 4c error bars "are extracted from exponential fits".

**What standard practice requires.** Each step described, the IRF given, raw and processed traces side by side and an uncertainty on the headline numbers (JCGM 100:2008 principle).

**Assessment.** Gap. No uncertainty on 48.5, 14.2, 44.6 ps or on the bandwidths; the −3 dB convention differs from the plotted 0.5 guide; no description of the deconvolution; τph-ph has no error bar. The bandwidth recomputation (B-03) shows a mismatch with the lifetimes.

**Claims affected.** B-02, B-03, C-01, C-05, E-02.

**What would close it.** Fit parameters with uncertainties, the deconvolution kernel and raw traces.

## Topic 7: Statistics, replication and internal consistency

**What the paper does.** No replicate devices or repeat runs are described; one device appears per figure except Fig. 4 (three thicknesses). Lifetimes quoted for MoS2/Au: 48.5 ps (Fig. 1), 44.6 ps (Fig. 2), ≈20–40 ps for the fast component (Fig. 3, by reading).

**What standard practice requires.** A stated number of independent devices, whether the devices in different figures are the same, and a representative-device selection rule (P-20, P-22).

**Assessment.** Gap. Whether Figs 1, 2 and 3 describe one device is not stated; the thicknesses of those devices are not stated. Fig. 3e's axis and caption disagree; Fig. 4 is described with panel letters that do not exist.

**Claims affected.** B-02, C-05, E-02, E-08.

**What would close it.** A device table (thickness, geometry, contact, which figures).

## Topic 8: Availability of data and code

**What the paper does.** "available from the corresponding author upon reasonable request" (p. 13); no code statement; no supplementary material.

**What standard practice requires.** Deposited data or a stated reason for not depositing (FAIR principles; Munafò et al. 2017).

**Assessment.** Gap (minor). The raw time-domain traces and fits are small files and could be deposited.

**Claims affected.** All quantitative claims (reproducibility).

**What would close it.** A repository with raw traces, fits and IRF data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described to repeat | departs | Topics 1, 6; B-02 |
| P-3 | Uncertainty on headline quantities | departs | Topic 6; B-02, B-03 |
| P-4 | Uncertainty carried to derived numbers | departs | B-03; E-02 |
| P-5 | Calibration of timing and current | not enough detail to tell | Topic 1; A-01 |
| P-6 | Control where effect should be absent | departs | A-01; D-01 |
| P-7 | Protection against expectation bias | not applicable | Topic 7 |
| P-8 | Alternatives tested by measurement | departs | D-01; B-04 |
| P-9 | Each processing step described | departs | Topic 6 |
| P-10 | Raw alongside processed data | departs | B-01; E-03 |
| P-11 | Robustness to processing choices | not enough detail to tell | A-04; B-02 |
| P-12 | Evidence proportionate to tier-3 claims | departs | D-01; E-01; E-09 |
| P-13 | Independent lines of evidence | departs | E-04; E-08 |
| P-14 | Conclusions match results | departs | E-09; F-04 |
| P-15 | Values beyond established limits | complies | B-02, B-03 (values within the ranges of [7] and [15]) |
| P-16 | Same samples and values everywhere | departs | Topic 7; C-01; C-05 |
| P-17 | Derived numbers recomputable | departs | B-03 |
| P-18 | Figures show what the text says | departs | C-01; C-05; E-05; Fig. 4 panels |
| P-19 | Separate panels show separate data | complies | E-01 (no duplicate trace found; the two lifetime series coincide: see P-23) |
| P-20 | Number of independent devices | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | C-05; C-06 |
| P-22 | Selection of devices and traces disclosed | departs | Topic 7 |
| P-23 | Scatter fits the measurement | departs | E-01 |
| P-24 | IRF measured and deconvolved | departs | A-01; Topic 1 |
| P-25 | Response independent of circuit R·C | departs | A-01; B-04; C-03 |
| P-26 | Linear in power; excitation density stated | departs | Topic 5; D-03 |
| P-27 | PTE versus PV discriminated (gate) | departs | C-06; A-05 |
| P-28 | Contact class supported by I–V | departs | A-03; Topic 2 |
| P-29 | Pump–probe signal assigned correctly | departs | E-03 |
| P-30 | Optical-phonon decay derived with energy conservation | departs | E-06 |
| P-31 | Excitation conditions matched | departs | D-03; E-03 |

## Effect on verdicts

No verdict changed.
