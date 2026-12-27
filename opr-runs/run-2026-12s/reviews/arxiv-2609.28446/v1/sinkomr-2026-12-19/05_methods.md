# Phase 5: Methods deep-dive

## Topic 1: Ambient-pressure magnetotransport (S1, S2)

**What the paper does.** Four-probe ac resistivity (1 mA) on Hall-bar crystals in a PPMS to 16 T with both field polarities, H ∥ c (Methods, p. 8; Fig. 2a, b). Characteristic temperatures (Ts, Tc, Ton, TMI, Tρ*) are defined by derivative rules with a 0.5 K systematic.

**What standard practice requires.** For a low-temperature resistive upturn in a high-mobility multiband metal in field, standard practice tests the usual alternatives: orbital magnetoresistance scaling, weak localisation, Kondo scattering, magnetic freezing, superconducting fluctuations [C-002]; the group's own earlier work shows Kohler's rule fails in this family [C-001]. Current-dependence and a repeat on a second crystal are routine.

**Assessment.** Gap. The measurement itself is standard and the upturn is clearly visible in two compositions (B-01). The methods give no uncertainty on TMI, no current-dependence test and no scaling test, and 16 T does not fully suppress superconductivity at the lowest temperature (Fig. 2a, b).

**Claims affected.** B-01, B-02, F-01, F-07.

**What would close it.** TMI with error bars from the feature width; resistivity at two currents; a field-scaling analysis of ρ(T, H) at 5–16 T.

## Topic 2: Pulsed-field resistivity and the isotherm slicing

**What the paper does.** Resistance sweeps to 68 T at 1.4–6 K (Fig. 2d), a constant 32.7 µΩcm subtracted, then isotherms sliced into ρ(T) at fixed field with "polynomial interpolation" (Fig. 2c). The slicing gives ρ(T) at 60 T at about ten temperatures spaced ≈ 5 K above 10 K.

**What standard practice requires.** In pulsed fields, sample temperature, eddy-current heating, up- and down-sweep agreement, excitation and the offset's origin are stated, and raw traces are shown. A sliced ρ(T) from sweeps at several temperatures requires each sweep to be isothermal.

**Assessment.** Gap. None of these is given (Q-4); the offset equals twice the residual resistivity and Fig. 2c at 60 K differs from Fig. 2b by ≈ 11 µΩcm (A-04). TMI at high fields is not plotted in Fig. 4 (Q-18).

**Claims affected.** A-04, A-05, B-03, B-04.

**What would close it.** Raw pulse traces, an up/down comparison, the origin of the offset and a stated temperature uncertainty in each pulse.

## Topic 3: Tunnel diode oscillator

**What the paper does.** A self-resonant circuit with the crystal in the coil (S4, x ∼ 0.13, to 15 T; P2 under pressure) (Methods, p. 8; Fig. 2e, 3b). The local maximum Tp is read from raw data.

**What standard practice requires.** The frequency shift is a mix of skin-depth (resistive) and susceptibility terms [66, not opened]; a TDO is used for a transition temperature in superconducting or magnetic samples when its normal-state response can be separated, or when frequency and field orientation are varied.

**Assessment.** Sound as a contactless confirmation that the resistive feature is a bulk property; gap as evidence of order, since the paper itself reads Tp as a skin-depth effect (C-02). TDO and transport are on different crystals.

**Claims affected.** C-01, C-02, E-02.

**What would close it.** TDO on the same crystal as transport and a separation of the two contributions.

## Topic 4: Torque magnetometry

**What the paper does.** Piezocantilever torque on T1 (x ∼ 0.17) at 15 T, rotation in the (ac) plane, two-fold amplitude A2 against T (Fig. 2f), with absolute calibration from the sample weight (p. 8).

**What standard practice requires.** An anomaly in A2 is shown at several fields and compared with a low-field reference and with the transport of the same crystal; the susceptibility anisotropy's temperature dependence in the paramagnetic state is subtracted or modelled [43, not opened].

**Assessment.** Gap. One field, one crystal, plateau of ≈ 0.3 % (C-03); the "calculated" bound is not described and is within 13–19 % of the data (C-04). The calibration approach is a sound idea.

**Claims affected.** C-03, C-04, C-05, F-01.

**What would close it.** A2(T) at several fields with error bars, and the calculation of the bound.

## Topic 5: Quantum oscillations (analysis and window)

**What the paper does.** Slow oscillations in pulsed-field (to 68 T, S2) and resistive-magnet (to 41 T, P3) sweeps; F and m* are reported from the supplement only (S11, S12). Fig. 2d, 3c show the raw data with small wiggles and a shoulder.

**What standard practice requires.** The field window, background removal, FFT or fit window, the temperatures used for the mass and the number of periods are given. For a slow orbit of 70–83 T over 20–68 T or 20–41 T there are ≈ 2.9 and ≈ 1.8 periods (B-04, E-04); the first paper on this orbit in FeSe under pressure states that the fundamental has "less than two oscillation periods" [C-005].

**Assessment.** Gap. Nothing about the analysis is in the main text; frequency resolution is ≈ 28–39 T, so 83 and 70 T cannot be told apart (E-06), and no test across TMI or between samples with and without the feature is made (D-01).

**Claims affected.** B-04, E-04, D-01, E-05, E-06.

**What would close it.** The supplementary figures, the Fourier or fit analysis with windows, and the orbit followed across TMI.

## Topic 6: Sample characterisation, composition and pressure

**What the paper does.** Crystals from chemical vapour transport [21, 64]; x from Ts and the earlier calibration (no EDX), no uncertainty on x; BeCu cells with Daphne 7373, pressure from tin Tc (10.5, 12(1), 11.5 kbar) (Methods, p. 8).

**What standard practice requires.** Composition measured on the crystals or the Ts–x relation with its uncertainty; pressure with uncertainty; a table of samples with the technique each was used for.

**Assessment.** Mixed. The pressure method is standard; the composition is by proxy and the sample list is inconsistent (0.11–0.17(5) against 0.13–0.175; S3 unnamed; seven samples, no one sample with more than one technique) (A-01, A-03, A-06).

**Claims affected.** A-01, A-03, A-06, F-01, F-03.

**What would close it.** A sample table with composition and Ts per crystal, and each probe on at least one common sample.

## Topic 7: Phase-diagram construction and characteristic temperatures

**What the paper does.** TMI from the maximum of the second derivative; Tp, Tτ from local maxima; Tρ* from the first derivative; temperatures normalised by Ts to t = T/Ts for Fig. 4b, c (Methods, p. 8).

**What standard practice requires.** A definition for each, its uncertainty and a check that the definition does not move the phase boundary when varied (P-10).

**Assessment.** Gap. The definitions are given but the supplementary figure that shows them (S5) is missing; Fig. 4b, c show no error bars; the quoted slopes of the boundaries disagree (E-07). The reduced-temperature plot is a clear way to compare two systems but its dependence on Ts is not tested (F-03).

**Claims affected.** B-02, E-07, E-08, F-02, F-03, F-07.

**What would close it.** Error bars on all plotted temperatures and a robustness check of TMI to the derivative window.

## Topic 8: Replication, statistics and cross-technique consistency

**What the paper does.** Each probe is shown on one or two crystals; no number of independent crystals is given. Cross-technique consistency is claimed by comparing TMI, Tp and Tτ of different crystals.

**What standard practice requires.** The number of independent crystals per result; the same crystal measured by more than one probe where a claim relies on agreement between them [C-EVIDENCE 2].

**Assessment.** Gap. Agreement is shown between different crystals of the same nominal x; temperatures agree to within a few K (Tp ≈ 9.6 K, TMI ≈ 10 K, Tτ ≈ 10 K), which is as expected for a feature near the zero-field Tc, whether or not it is an order.

**Claims affected.** C-02, C-03, F-01.

**What would close it.** Each probe on a common crystal.

## Topic 9: Data, code and supplementary material

**What the paper does.** "All data are available in the manuscript or the supplementary materials. Data supporting the findings of this study will be available through the open-access data archive at the University of Oxford (ORA)." No code statement.

**What standard practice requires.** A repository with an identifier at publication, and the supplementary material available to the reader [C-AVAILABILITY].

**Assessment.** Gap for this review: the supplement (13 figures and a table) was not available; the archive is stated in the future tense.

**Claims affected.** A-02, A-03, B-04, E-04, E-09, D-01, E-11.

**What would close it.** The supplement and the archive deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and where | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topic 5, 7; B-04, E-09 |
| P-3 | Uncertainty on headline quantities | departs | Topic 1, 7; A-05, B-02 |
| P-4 | Uncertainty carried into derived values | departs | E-07, E-08 |
| P-5 | Calibrations described | not enough detail to tell | Topic 4, 6; A-01, A-06 |
| P-6 | Control where effect absent | departs | F-01, F-07 |
| P-7 | Alternatives tested by measurement | departs | F-01, D-01, C-02 |
| P-8 | Processing steps described | departs | Topic 2; A-04 |
| P-9 | Unprocessed data shown | departs | Topic 2; A-04 |
| P-10 | Features robust to processing | not enough detail to tell | Topic 7 |
| P-11 | Evidence in proportion to tier 3 | departs | F-01, F-02, F-03, D-01 |
| P-12 | Independent lines of evidence | departs | C-02, F-01 |
| P-13 | Conclusions match results | departs | F-03, F-04, F-05 |
| P-14 | Values beyond established limits | complies | B-03 (values are large but follow the zero-field scale) |
| P-15 | Same samples and values everywhere | departs | A-03; Topic 6 |
| P-16 | Quoted numbers recomputable | departs | E-03, E-07, C-04 |
| P-17 | Figures show what the text says | departs | C-03; Q-15 |
| P-18 | Separate panels, separate data | complies | B-01 (S1, S2, S4 and P1–P3 traces differ in shape and noise) |
| P-19 | Independent samples stated | departs | Topic 8 |
| P-20 | Effect sizes with uncertainty | not enough detail to tell | B-02, F-07 |
| P-21 | Analysis choices disclosed | departs | Topic 5; B-04, E-04 |
| P-22 | Scatter fits measurement | not enough detail to tell | C-03 (plotted points lie on smooth lines; no error bars) |
| P-23 | Alternatives for the upturn | departs | F-01, C-02 |
| P-24 | Direct magnetic probe | departs | F-01, F-02, E-01 |
| P-25 | Window and attribution of the oscillation | departs | D-01, E-04, E-06 |
| P-26 | Same orbit across the boundary | departs | D-01, E-05 |
| P-27 | Torque at several fields, with reference | departs | C-03, C-05 |
| P-28 | TDO resistive and susceptibility parts | departs | C-02 |
| P-29 | Pulsed-field temperature and heating | departs | Topic 2; A-04 |
| P-30 | Activation fit range and precedent | departs | E-09, E-10, E-11 |

## Effect on verdicts

No verdict changed.
