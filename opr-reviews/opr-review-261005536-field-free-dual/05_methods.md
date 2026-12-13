# Phase 5: Methods deep-dive

## Topic 1: Calibration of the two microwave tones at the junction

**What the paper does.** Vac is calibrated from the linear closing of the subgap window with √Pmw (SI Sec. 3, Eqs. 9–11), shown for 1.405 GHz on Device 1 (Supp. Fig. 10a) and for 2.81 GHz on Device 3 (Supp. Fig. 10b). One constant "P*mw = 0.23 W" is quoted. The ratio V1 = 2V2 is stated as fixed (p. 5). The two tones are combined in a "2–10 GHz power splitter" (Methods), and radiated from an open-ended coax.

**What standard practice requires.** Each tone's coupling to the junction is frequency dependent and must be calibrated separately in situ on the measured device, with the calibration constant and its uncertainty stated (P-23, P-41). Biharmonic Josephson experiments phase-lock the sources and monitor the phase [C-006].

**Assessment.** Gap. The f-tone calibration on Device 1 is sound. The 2f calibration on Device 1 is not shown; the quoted P*mw = 0.23 W does not match Supp. Fig. 10a, where the window closes at √Pmw ≈ 0.23 √W (≈ 0.05 W); the 1.405 GHz tone passes a splitter specified from 2 GHz; and the paper's own fit uses V2/V1 = 0.2. As a result, the ideal-diode condition is stated three different ways (B-09: 1.33, 2.10 and 1.54 Δ/e), and the semiclassical breakdown prediction disagrees with the data (E-05). The qualitative findings (diodes in both channels, phase reversal) do not depend on the calibration.

**Claims affected.** A-06, A-08, B-09, E-02, E-05.

**What would close it.** Subgap-closing maps at both f and 2f on Device 1, the conversion constant for each with uncertainty, and the resulting V2/V1 at the junction for every data set.

## Topic 2: Definition of the relative phase θ at the junction

**What the paper does.** θ is the relative phase of two "synchronized signal generators" (Methods). How the phase at the junction relates to the set phase, given different electrical lengths at f and 2f, is not stated. Fig. 3c has ηS = 0 at θ = 0, ±π and extrema at exactly ±π/2.

**What standard practice requires.** State whether θ is the generator setting or is offset-corrected, and how the offset was determined (P-8, P-41); [C-006] monitored the phase with a network analyzer.

**Assessment.** Gap in disclosure. The data are consistent with the symmetry prediction (zero at 0 and π), which suggests either a negligible offset or one removed using the device response itself; if the latter, the statement that asymmetry is maximal at θ = ±π/2 is partly by construction. The polarity reversal between θ and θ + π does not depend on the offset, so no verdict changes.

**Claims affected.** C-02, C-04 (no change).

**What would close it.** A statement of how θ at the sample was determined, and the offset used.

## Topic 3: Transport measurements and bias configuration

**What the paper does.** Four-wire DC measurements with an SMU, a ×10³ preamplifier and a multimeter; current bias for the supercurrent data (Fig. 3), voltage bias for the QP data (implied in Fig. 2 and drawn in Fig. 4a). Sweep direction is drawn only in Fig. 4c.

**What standard practice requires.** Bias configuration, series/source impedance and sweep direction stated per data set (P-24, P-38).

**Assessment.** Sound for the qualitative results; partial disclosure. The bias impedance matters for D-05: under the current bias used for the "absolute diode", reverse conduction cannot be suppressed by the device. The source resistance in the RSJ model (RS) is not related to the measured circuit.

**Claims affected.** D-05, C-07.

**What would close it.** Bias circuit and source impedance for each figure; both sweep directions for the hysteretic data.

## Topic 4: Replication and statistics

**What the paper does.** Main data on Device 1; QP diode and rectification on Device 2 (Ext. Fig. 8); Device 3 only for a calibration map. Single traces throughout; AC traces averaged over 500 sweeps. No uncertainties on η, Isw, VBD or Vac; no switching-current histograms.

**What standard practice requires.** Number of devices fabricated/measured/showing the effect (P-17, P-31); switching statistics for underdamped junctions [C-003: averages over 100 sweeps]; uncertainties on derived efficiencies (P-18, P-21).

**Assessment.** Gap, mostly optional for the qualitative claims. The effects are large and reverse with θ, which makes chance or drift implausible. The supercurrent diode is not replicated on a second device, and ηS ≈ 1 has no uncertainty.

**Claims affected.** C-01, C-03 (confidence Medium), D-02.

**What would close it.** Switching histograms at ±π/2 and 0, ηS with uncertainty, and the supercurrent diode on Device 2.

## Topic 5: Models and fits

**What the paper does.** A Schottky law fitted to the forward branch (n = 3.1, IS = 14.2 nA); an extended Tien-Gordon model with Dynes broadening and Gaussian voltage smoothing (σ = 3 µV), T = 200 mK, V1 = 291, V2 = 58 (printed "mV"); a modified overdamped RSJ model at ω = 0.001 with a source resistance (RS = 0.05 in Fig. 3f, Rs = 2 in Supp. Fig. 14).

**What standard practice requires.** Fit parameters tied to calibrated or measured values, residuals shown, a single parameter set tested across conditions (P-28–P-30); for mechanism claims, comparison with the competing model (P-9, P-42).

**Assessment.** Gap. The Tien-Gordon derivation is algebraically correct (E-01). The fit uses temperature, drive ratio and smoothing that differ from the stated experiment, is shown for one trace, and Supp. Fig. 12's axes are inconsistent with the data. The RSJ model is overdamped for a βC ≈ 200 junction and has inconsistent parameters between captions. Neither model is compared with the classical adiabatic picture the SI itself gives (Sec. 6), so the models do not discriminate quantum interference from classical rectification.

**Claims affected.** E-02, E-03, C-07.

**What would close it.** One parameter set fixed by calibration and bath temperature, applied to all amplitudes and both phases; an RCSJ simulation with measured parameters; an explicit adiabatic-limit comparison.

## Topic 6: Temperature and heating under strong microwave drive

**What the paper does.** Bath temperature 80 mK (Fig. 4 at ~100 mK). The QP regime needs junction-level drive ≈ 2Δ/e from generator powers of order 0.05–0.23 W before attenuation. The model uses T = 200 mK. No electron-temperature measurement, no statement on line filtering.

**What standard practice requires.** Electron temperature measured or bounded under the conditions of the claim; RF heating assessed (P-26, P-27).

**Assessment.** Gap, with limited consequences. Heating would broaden the QP onset and raise subgap leakage, which matters for the quantitative comparison with p–n diodes at 80 mK (B-06, F-04); it cannot create the θ-reversible polarity. The model's 200 mK suggests the electrons may be hotter than the bath.

**Claims affected.** B-06, F-04 (quantitative comparison only), F-06.

**What would close it.** The electron temperature from the undriven subgap current or a thermometer junction with the drive on.

## Topic 7: AC rectification measurement chain

**What the paper does.** Function-generator inputs at 10, 61 and 101 Hz; DL 1201 and Femto amplifiers; oscilloscope averaging over 500 traces.

**What standard practice requires.** Noise floor with the source impedance in place, gain calibration, and a background trace (drive off or sample response removed) (P-34–P-36).

**Assessment.** Sound for a qualitative demonstration; the θ-reversal acts as the background control. "Within the noise floor" is asserted without a stated floor; frequency independence rests on two frequencies.

**Claims affected.** D-01 (wording), D-02.

**What would close it.** The noise floor and a drive-off trace, and a sweep of fbias over at least a decade.

## Topic 8: Data, code and internal consistency

**What the paper does.** Data and code "available from the corresponding authors upon request". Several values differ between sections: R□ ≈ 10 kΩ·µm² vs RN·A ≈ 2560 Ω·µm²; ωp/2π ≈ 23 GHz vs ≈ 8.8 GHz from the given Isw and C; VBD ≈ 100 µV (text) vs ≈ 190 µV (SI Eq. 46); Vac ≈ 0.13 vs 0.12 Δ/e for ηS ≈ 1; P*mw; RSJ parameters; Supp. Fig. 12 units; reference list numbering.

**What standard practice requires.** Data in a public repository with an identifier; code or a full description (P-1, P-2); each quantity with one value (P-3).

**Assessment.** Gap. None of the inconsistencies alone changes a headline, but together they prevent a reader from reconstructing the drive conditions.

**Claims affected.** A-01, A-05, B-09, E-02, E-05.

**What would close it.** A data and code deposit, and a corrected parameter table covering every figure.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code availability | departs | Topic 8 |
| P-3 | Same value everywhere | departs | Topic 8; A-01, B-09, E-05 |
| P-4 | Derived numbers recompute | departs | A-04, A-05 (ωp wrong); A-07, E-01 comply |
| P-5 | Figures show what text says | departs | C-02; E-02 (Supp. Fig. 12 axes) |
| P-6 | Separate panels, separate data | complies | B-03 (Figs. 2a/b mirrored, distinct traces); Figs. 4a vs Ext. 7 differ |
| P-7 | Null control shown | complies | B-08 (single tone); Fig. 3c at θ = 0, ±π |
| P-8 | Protection against expectation | not enough detail to tell | Topic 2 |
| P-9 | Alternatives tested | departs | E-03, E-04 |
| P-10 | Tier-3 evidence strength | departs | F-04, D-05 |
| P-11 | Independent lines of evidence | complies | F-02 (DC and AC, two devices for QP) |
| P-12 | Conclusions match results | departs | D-05, F-04, F-05, F-06 |
| P-13 | Values beyond established limits | complies | F-04 (η bounded by 1; ηS ≈ 1 matches [C-001]) |
| P-14 | Processing steps described | complies | SI 5.3 smoothing; Methods averaging |
| P-15 | Unprocessed data shown | complies | Figs. 2–4 show raw I–V traces |
| P-16 | Robustness to processing | not enough detail to tell | E-02 (σ only one value) |
| P-17 | Number of samples stated | departs | D-02; Topic 4 |
| P-18 | Effect sizes with uncertainties | departs | Topic 4 |
| P-19 | Representative-trace choice disclosed | not enough detail to tell | Topic 4 |
| P-20 | Scatter consistent with measurement | not enough detail to tell | C-01, C-03 |
| P-21 | Uncertainty stated | departs | Topic 4 |
| P-22 | Calibration uncertainty propagated | departs | Topic 1 |
| P-23 | Instrument calibration described | departs | Topic 1 |
| P-24 | Terminal and bias configuration | not enough detail to tell | Topic 3 |
| P-25 | Excitation and heating checked | departs | Topic 6 |
| P-26 | Thermometer and electron temperature | departs | Topic 6 |
| P-27 | RF heating, line filtering | departs | Topic 6; F-06 |
| P-28 | Model form and free parameters | departs | Topic 5; E-02, C-07 |
| P-29 | Residuals shown | departs | B-04, E-02 |
| P-30 | Fixed parameters match settings | departs | A-08, E-02, C-07 |
| P-31 | Devices made/measured/showing effect | departs | D-02; Topic 4 |
| P-32 | Independent fabrication of replicas | not enough detail to tell | D-02 |
| P-33 | Comparison with other results under stated conditions | departs | B-06, F-04 |
| P-34 | Noise floor stated | departs | D-01; Topic 7 |
| P-35 | Gain chain calibration | not enough detail to tell | Topic 7 |
| P-36 | Background/pickup trace | departs | D-01; Topic 7 (θ reversal serves as partial control) |
| P-37 | Field at sample near zero | complies | B-07, F-03 (Fraunhofer maximum at nominal 0) |
| P-38 | Sweep direction stated | departs | Topic 3 (only Fig. 4c) |
| P-39 | Efficiency defined as in literature | complies | B-02, C-03 ([C-001], [C-002]) |
| P-40 | Polarity follows drive symmetry | complies | B-03, C-04 |
| P-41 | Each tone and phase calibrated in situ | departs | Topics 1, 2 |
| P-42 | Quantum vs classical regime distinguished | departs | E-03 |
| P-43 | Switching statistics | departs | C-01, C-03; Topic 4 |

## Effect on verdicts

No verdict changed.
