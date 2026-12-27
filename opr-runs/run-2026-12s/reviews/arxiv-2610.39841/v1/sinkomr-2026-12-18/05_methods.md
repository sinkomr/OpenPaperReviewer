# Phase 5: Methods deep-dive

## Topic 1: Sample growth and structure

**What the paper does.** Room-temperature sputtering of YIG, GGG, Pt and NiO, then one anneal at 800 °C for 80 min in air (p. 16). Cross-sectional HAADF and EELS on FIB lamellae (Figs. 1, S2). Two-terminal resistance (Fig. S1).

**What standard practice requires.** Lattice-resolved imaging of each interface plus a check of a representative area (large-area diffraction, XRD or Fourier transforms of each layer), as in [8] Fig. 1 (C-001); composition of the spacer after annealing.

**Assessment.** Gap. The imaging done is sound for what it shows (Fig. 1b,c; A-03, A-04). The images cover nanometre fields in one lamella of one sample (tGGG = 5 nm); particle size, areal coverage and the layer thicknesses after annealing are not given; Y and Fe diffuse into the "GGG" layer (A-05), so the spacer is a mixed layer and its paramagnetic nature is assumed. No XRD.

**Claims affected.** A-04, A-06, E-02.

**What would close it.** XRD rocking curves and reciprocal-space maps of the full stack; particle size and coverage statistics from several fields; EELS line profiles with atomic fractions.

## Topic 2: Magnetometry and the AP assignment

**What the paper does.** Room-temperature VSM (MicroSense EZ-9) on films, with Hc read from loops and dM/dH (Figs. 2, 4b, S3); PPMS VSM for temperature (Fig. S4). The AP window is identified between the soft-layer switching and the T-YIG switching.

**What standard practice requires.** An expected AP magnetization level from the layer thicknesses and Ms, and minor loops that show the layers reverse independently ([8] used control stacks with a single layer to assign the peaks, C-001).

**Assessment.** Mostly sound at 300 K: the M/Ms level in the window (about −0.25 ± 0.1 against −0.14 expected) agrees within reading uncertainty (B-02). Gaps: coercive fields are not tabulated; the Fig. S3 control is at 8-16 nm, not 5-7 nm; the standalone T-YIG film (Fig. S4d: Hc 3.3 mT at 300 K) does not match T-YIG in the stack (about 1.8 mT), so single-layer references are imperfect stand-ins.

**Claims affected.** B-01 to B-04, E-01, E-08.

**What would close it.** Single-layer YIG(30)/spacer and YIG(40)/spacer stacks with the same GGG/Pt-NP spacer, measured with the same loops; minor loops.

## Topic 3: FMR damping

**What the paper does.** Field-modulated FMR, 2-16 GHz, in-plane field, on three single-layer films on bare GGG substrates (Fig. 3). Kittel fit for |γ|, then a linear fit of HWHM linewidth against frequency for α and the intercept.

**What standard practice requires.** Damping from the slope over a range where the linewidth is linear, with the intercept reported, extrinsic contributions considered, and the measurement made on the layer as built into the device (P-23, P-24). [28] (abstract opened, C-009) reports α = 6×10⁻⁵ with 1.3 Oe linewidth at 9.6 GHz for epitaxial YIG; the standard of the method is not in doubt, and the recalled practice items are unverified judgement.

**Assessment.** The fit values reproduce from the plots (C-01). Gaps: the Pt-NP film's linewidth is not linear at low frequency and its uncertainty is 29%; ΔH0 is reported in figure panels only (5.8 mT for Pt-NP, 11 times that of YIG); the 22.5 ratio has no uncertainty (16-29 with propagation); each value is one film; the measured films are stand-ins without the bottom YIG (C-03).

**Claims affected.** C-01, C-02, C-03, F-03.

**What would close it.** FMR on the full junction stack, repeat films, and ΔH0 and fit ranges in the text.

## Topic 4: SSE device and signal origin

**What the paper does.** Pt (3 nm) detector on the annealed stack, SiO2 and a Pt heater strip; PPMS with Keithley 2400 and 2182 (p. 10, 18). Checks: parabolic current dependence (Fig. 4c), angular dependence (Fig. 4d).

**What standard practice requires.** The same checks, the temperature rise of the sample estimated, the heating current stated, and control stacks ([8]: temperature rise 2.7 K at 10 mA; controls YIG/NiO/Pt, NiO/YIG/Pt, YIG/Pt, MgO spacer; C-001) (P-26, P-29).

**Assessment.** Origin checks sound (D-02, D-03). Gaps: the heating current for the loops of Figs. 4b, 4e, 5, 6 is not given; no temperature-rise estimate; device dimensions not given; no single-layer control stacks with the same spacer and detector; the 1 T amplitude is 1.3-1.4 times the loop saturation value, unexplained (D-03).

**Claims affected.** D-01, D-03, D-05.

**What would close it.** Heating current, strip geometry and a ΔT estimate in Methods; single-layer SSE controls.

## Topic 5: MJR extraction, processing and statistics

**What the paper does.** V_P at saturation and V_AP at the dV/dH minimum between two peaks; dV/dH from V(H) (Figs. 5, 6). Hc of T-YIG read from peak positions. One device per tGGG.

**What standard practice requires.** A stated rule for V_AP applied to raw data, noise-based uncertainty on V_P, V_AP and the ratio, repeat devices, and a ratio tied to a model (P-3, P-9, P-11, P-19, P-27).

**Assessment.** Gap. The rule for V_AP is stated and applied consistently, but the point read is on a sloping part of V(H) where dV/dH is 0.5-0.6 of the peak value (Fig. 6a); differentiation and smoothing are not described; no uncertainty or repeat exists; the headline is a maximum over temperature and devices at a point 20 points above its neighbour (D-05); the MJR is a signal ratio (D-06).

**Claims affected.** D-05, D-06, E-03, E-04, E-05.

**What would close it.** Raw and differentiated data with noise levels, V_AP at a range of fields to show sensitivity, repeat devices, and MJR with an uncertainty at fixed temperatures.

## Topic 6: Controls and alternative explanations

**What the paper does.** No-Pt control at 8-16 nm (Fig. S3); standalone films for Hc(T) (Fig. S4); NiO control for FMR.

**What standard practice requires.** For the interpretation of coupling (E-02, E-03): an independent coupling measurement at each temperature; for transmission (D-01, F-03): single-layer controls and a blocking spacer ([8], C-001); for the temperature dependence: separate measurement of the two layers' SSE coefficients and of GGG spin transport (C-005, C-003).

**Assessment.** Gap. Each ordinary alternative to the coupling interpretation (E-02, E-03) is argued, not tested.

**Claims affected.** D-01, E-02, E-03, F-03.

**What would close it.** Minor loops, field-cooled shifts, single-layer controls, and a sample series on one wafer.

## Topic 7: Availability and reporting

**What the paper does.** No data or code statement; SI supplied for every supplementary item the text cites (Figs. S1-S4).

**What standard practice requires.** Data deposit or a reason (P-1, P-2).

**Assessment.** Gap, minor: the processing of the SSE and FMR data is described in words only.

**Claims affected.** none directly.

**What would close it.** A data deposit with the loops of Figs. 4-6 and the FMR spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 5 |
| P-3 | Uncertainty on headline numbers | departs | D-05; Topic 5 |
| P-4 | Uncertainty carried into ratios | departs | C-02; D-05 |
| P-5 | Calibration | not enough detail to tell | A-02; Topic 4 |
| P-6 | Control where effect should be absent | departs | B-04; Topic 6 |
| P-7 | Pre-fixed analysis rule | complies | D-05 (V_AP rule stated); Topic 5 |
| P-8 | Alternatives tested | departs | E-02, E-03; Topic 6 |
| P-9 | Processing steps described | not enough detail to tell | Topic 5 |
| P-10 | Raw next to processed | complies (V(H) and dV/dH shown together) | D-04; Fig. 6a |
| P-11 | Robustness to processing | departs | D-05; Topic 5 |
| P-12 | Exceptional evidence for tier-3 | not applicable | no tier-3 claim |
| P-13 | More than one independent line | departs | E-03 |
| P-14 | Conclusions match results | departs | F-03; D-05 |
| P-15 | Same samples and values everywhere | complies | Fig. 6a (43%) against abstract; 6.50 mT (Fig. 3a) and 5.8 mT (Fig. 3c) are different quantities |
| P-16 | Numbers recomputable | complies | C-02 (22.5), A-07 (0.057%), D-05 (about 40%, within reading error) |
| P-17 | Figures show what the text says | complies in part | D-04, D-03 |
| P-18 | Separate measurements are different data | complies | Fig. 4e, Fig. 5 traces differ in noise and shape |
| P-19 | Number of samples stated | departs | not stated; D-05, E-03 |
| P-20 | Effect sizes with uncertainty | departs | D-05, E-03 |
| P-21 | Analysis choices disclosed | departs | D-05 (maximum quoted), E-04 |
| P-22 | Scatter fits measurement | complies in part | C-01 (Pt-NP low-frequency points), E-04 |
| P-23 | FMR fit range, intercept, non-Gilbert | complies in part | C-01; Topic 3 |
| P-24 | FMR on the stack as built | departs | C-03 |
| P-25 | Comparison sample matched | departs | C-03, F-03 |
| P-26 | Peaks assigned by single-layer controls | departs | D-01; Topic 4 |
| P-27 | V_AP at a plateau, tied to a model | departs | D-05, D-06 |
| P-28 | T dependence of layer coefficients separated | departs | E-03 |
| P-29 | SSE origin and ΔT checked | complies in part | D-02, D-03; no ΔT |
| P-30 | Epitaxy over a representative area | departs | A-04; Topic 1 |
| P-31 | Spacer composition after annealing | complies in part | A-05 (qualitative EELS) |

## Effect on verdicts

No verdict changed.
