# Phase 5: Methods deep-dive

## Topic 1: Harmonic lock-in detection and the measurement circuit

**What the paper does.** Voltage excitation at 17.77 Hz from an NF LI5650; SR830 lock-ins detect ω and 2ω simultaneously on longitudinal and transverse probes (S2.A). The 2ω signal appears in the lock-in Y channel, as expected for an I² response to a sine drive, and the first-harmonic signals are in X (S4.B, Fig. S8). Frequency independence over 3.77–777 Hz at two fields (Fig. S9). Simultaneous ω/2ω acquisition removes drift between linear and nonlinear traces (Sec. II.A).

**What standard practice requires.** Grounding and drive configuration, current measurement, time constants and gain chain stated; harmonics from source distortion or overload excluded (T-LOW-NOISE-ELECTRONICS items 1, 5–8); current reversal at fixed probes [C-008].

**Assessment.** Sound for phase assignment and for excluding capacitive pickup. Gap: the current-setting element, the drive grounding (single-ended or floating), lock-in time constants, sweep rates and the rms/peak convention are not stated. Under voltage drive, a nonlinear two-terminal path (contacts) produces a 2ω current that the 2ω voltage probes then see; this is not measured. Contact I–V curves are shown only for one polarity on linear axes (Fig. S7), insensitive at the 10⁻³ level that matters.

**Claims affected.** B-05, D-09.

**What would close it.** State the circuit; measure the 2ω component of the current; show dV/dI vs dc bias at both polarities for the current contacts; reverse the current at fixed probes.

## Topic 2: Alternatives for the origin of the second-order signal

**What the paper does.** Excludes pickup (frequency), contact diodes (I–V), and thermoelectric voltages (magnitude estimate plus the anti-correlation with ρxx peaks) (S4).

**What standard practice requires.** For a gated 2D system in the quantum Hall regime, the gate-capacitive mechanism (drive and Hall potentials modulate the local density through the gate capacitance) is a known ordinary source of V ∝ I² responses. It was absent in an ungated control sample [C-001] (P-53).

**Assessment.** Gap. The mechanism is not discussed, although its predictions overlap the observations. It gives even longitudinal and odd transverse parities, a density-derivative (∂ρ/∂n) field dependence and hence a quarter-period offset from SdH, a finite longitudinal and zero transverse signal at B = 0, and thermal damping like the SdH amplitude. A rough reviewer estimate of its size follows. It uses dielectric constants assumed by the reviewer (Al2O3 εr ≈ 9, SiGe εr ≈ 15.5) that were not verified in this run, and a drain-grounded drive that the paper does not state, so it is an order-of-magnitude flag only. The gate capacitance is C ≈ [50 nm/(9ε0) + 36 nm/(15.5ε0)]⁻¹ ≈ 1.1×10⁻³ F/m² (≈ 110 nF/cm²), i.e. δp ≈ 7×10¹¹ cm⁻² per volt. Near 2 T, ρxx swings by ≈ 400 Ω over Δp/p ≈ 0.14 (Fig. 1b), so ∂ρxx/∂p ≈ 1.9×10⁻⁸ Ω cm². For a mean channel potential of ≈ 0.5 mV at ≈ 100 nA (Fig. S7f: ≈ 1 mV drives ≲ 0.15 µA at these fields), δρ ≈ 7×10¹¹ × 5×10⁻⁴ × 1.9×10⁻⁸ ≈ 6.5 Ω. Then V2ω ≈ I δρ L/W ≈ 10⁻⁷ × 6.5 × 5.7 ≈ 4 µV. The measured signals are a few µV at ≈ 100 nA (Fig. 1e). The estimate does not show that this mechanism operates. It shows that it cannot be dismissed on magnitude, and the paper does not test it.

**Claims affected.** D-03, D-05, D-09, E-02, F-01, G-01.

**What would close it.** Compare devices with different gate dielectric thickness, or an ungated reference; vary the drive grounding (source vs drain grounded, floating); test the relation R2ω ∝ ∂R/∂n predicted by the mechanism, using the measured gate dependence of R.

## Topic 3: Linear characterization

**What the paper does.** Hall and SdH density agree; mobility from S_H/ρxx(0); µ(p) power law; τt from µ and m*; τq from Eq. (S5); impurity distance from the Dingle ratio (S2).

**What standard practice requires.** Dingle plot with fit window and uncertainty; m* from temperature damping; uncertainties (T-QUANTUM-OSCILLATIONS 1, 5, 6).

**Assessment.** Sound in approach, and the arithmetic recomputes (A-02, A-03, A-04). Gap: the τq fit is not shown, m* is assumed, and no value carries an uncertainty.

**Claims affected.** A-03.

**What would close it.** Show the Dingle and mass analyses.

## Topic 4: Scaling analysis at finite field

**What the paper does.** Temperature series 1.7–6.4 K at six fields at oscillation extrema; E2ω/Ex² plotted against σxx²; slopes plotted vs B; b and c asserted to be near zero (Sec. III.B, Fig. 3).

**What standard practice requires.** The scaling law relates powers of σ to powers of τ at B = 0, with scattering sources combined by Matthiessen's rule [C-002]. Precedent varies σ through phonon scattering at zero field and fits slope and intercept [C-008] (P-54).

**Assessment.** Gap, decisive for the mechanism claims. At µB ≈ 76–189, σxx ∝ 1/τ classically. In the SdH regime the 1.7–6.4 K changes in σxx come mainly from Landau-level thermal smearing (X(T) from ≈ 0.92 to ≈ 0.36 at 2.25 T), not from scattering. The fitted lines in Fig. 3(e,f) have intercepts as large as their range, contrary to the statement that b and c are near zero (D-04). No coefficients, uncertainties or residuals are reported (P-44–P-46).

**Claims affected.** D-03, D-04, D-05, D-06, D-07.

**What would close it.** Report all fitted coefficients; perform the scaling where τ can be varied independently (zero or low field; gate-tuned disorder); compute the expected temperature dependence at fixed B from the kinetic model.

## Topic 5: Model and simulation

**What the paper does.** Phenomenological Hamiltonian Eq. (3); symmetry analysis (S7, Table S1); formal QKE (S6); Fig. 4 simulation; tensor rotation (S10).

**What standard practice requires.** Stated fitted vs fixed parameters, overlay with data, sensitivity to parameters, available code (T-MODEL-FITTING 1, 6; C-AVAIL-2).

**Assessment.** The symmetry analysis is sound (F-02, F-04). Gap: Fig. 4 is not overlaid on data and differs from it in sign structure; parameters are adopted, not determined; the supplementary calculation omits terms listed in Table I; gz is not given; [110] and temperature dependence are not computed; no code.

**Claims affected.** F-01, C-06, D-07, F-03.

**What would close it.** Overlay and fit statistics; parameter table stating sources; [110] computation; code release.

## Topic 6: Replication across devices and orientation

**What the paper does.** One [100] and one [110] Hall bar shown; the 8-contact device of Fig. S6 is unidentified; the number of devices made and measured is not stated.

**What standard practice requires.** Device counts and yield; independent preparations; variation related to measured properties (T-REPRODUCIBILITY 1–3).

**Assessment.** Gap. Orientation dependence cannot be separated from device-to-device variation, a gap that weighs more because the model's λ is device-specific (C-04). Within one device, the contact-pair comparison (Fig. S6) is good evidence of internal consistency.

**Claims affected.** C-01, C-04, C-06, G-01.

**What would close it.** Several devices per orientation from one chip, or one device with channels along both axes.

## Topic 7: Data availability and reporting

**What the paper does.** No data or code availability statement; no uncertainties on any extracted quantity; the current in Figs. 2 and S6 is not stated; the gate voltage is not stated.

**Assessment.** Gap (P-1, P-2, P-3).

**Claims affected.** All quantitative claims, mildly.

**What would close it.** Deposit data and code; state uncertainties and measurement conditions per figure.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code availability | departs | Topics 5, 7 |
| P-3 | Uncertainties stated | departs | A-03, C-05, D-06; Topic 7 |
| P-4 | Uncertainty propagation | departs | A-03, A-04 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 1 |
| P-6 | Null comparison | departs | B-04; Topic 2; note: complies in part (B = 0 transverse zero); no ungated reference |
| P-7 | Protection against expectation | not enough detail to tell | E-01 (selected intervals) |
| P-8 | Alternatives tested by measurement | departs | B-05, D-03, E-02, F-03; Topic 2 |
| P-9 | Tier-3 evidence strength | departs | B-08 |
| P-10 | Independent lines of evidence | departs | B-01, D-03; note: complies for the observation B-01, departs for the mechanism claims |
| P-11 | Conclusions matched to results | departs | C-04, G-01, G-02 |
| P-12 | Values beyond limits | complies | B-08; note: (mobility and densities ordinary); FQH at 1.7 K flagged |
| P-13 | Processing steps described | departs | A-03, C-05; note: departs in part (Dingle, digitization) |
| P-14 | Unprocessed data shown | complies | Fig. S8; B-01; note: (X and Y channels, raw traces) |
| P-15 | Robustness to processing | not enough detail to tell | E-01, B-08 |
| P-16 | Same value everywhere | complies | F-01; note: except α-coefficient notation between main text and SI |
| P-17 | Numbers recomputable | complies | A-03, A-04, B-06, C-05 |
| P-18 | Figures show what text says | departs | C-03, D-04; note: (Fig. 3e intercepts; no [110] linear data) |
| P-19 | Separate measurements distinct | complies | B-04; note: zero-field magnitude differs between data sets |
| P-20 | Number of samples stated | departs | C-04; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | D-06 |
| P-22 | Analysis choices disclosed | departs | D-06, E-01; note: complies in part (fields at extrema, selected intervals stated) |
| P-23 | Scatter consistent | complies | D-01 |
| P-24 | Contacts and ohmicity | departs | B-05; note: departs in part (one polarity, linear axes) |
| P-25 | Geometry conversion | complies | C-05; note: (L, W stated) |
| P-26 | Hall offset separation | complies | A-02; note: (±B decomposition for linear data) |
| P-27 | Hall model, single carrier | complies | A-05 |
| P-28 | Contact-pair independence | complies | B-01 |
| P-29 | Excitation level and frequency | complies | B-03, B-07 |
| P-30 | Oscillations vs 1/B, background | departs | A-03, E-01; note: complies in part (Fig. S3; background not shown) |
| P-31 | Density from frequency | complies | A-02 |
| P-32 | Effective mass from T dependence | departs | A-03; note: (assumed) |
| P-33 | Quantum lifetime analysis shown | departs | A-03 |
| P-34 | Quantized state criteria | departs | B-08 |
| P-35 | Gate leakage | not enough detail to tell | Topic 1; note: (measured, not shown) |
| P-36 | Capacitance vs Hall density | not enough detail to tell | Topic 2 |
| P-37 | Grounding and drive configuration | not enough detail to tell | Topics 1, 2 |
| P-38 | Pickup background | complies | B-07; note: (frequency independence) |
| P-39 | Lock-in phase | complies | Fig. S8; Topic 1 |
| P-40 | Filter and sweep settings | not enough detail to tell | Topic 1 |
| P-41 | Harmonic not instrumental or thermal | departs | B-05, B-06; note: departs in part |
| P-42 | Gain chain, rms vs amplitude | not enough detail to tell | Topic 1 |
| P-43 | Model form justified | departs | D-03, F-01 |
| P-44 | Residuals shown | departs | D-04 |
| P-45 | Fixed parameters | departs | D-04, F-01 |
| P-46 | Fitted uncertainties | departs | D-04, D-06 |
| P-47 | Device yield and count | departs | C-04 |
| P-48 | Independent preparations | not enough detail to tell | C-04 |
| P-49 | Variation related to properties | departs | C-04, F-03 |
| P-50 | Field at sample, remanence | not enough detail to tell | B-02 |
| P-51 | Sweep direction and hysteresis | not enough detail to tell | B-02, C-01 |
| P-52 | Sample temperature | not enough detail to tell | D-01; note: (PPMS, standard) |
| P-53 | Gate-capacitive mechanism tested | departs | Topic 2; E-02, D-09 |
| P-54 | Scaling applied in valid regime with intercepts | departs | D-03, D-04; Topic 4 |
| P-55 | Current reversal at fixed probes | not enough detail to tell | B-05; note: (drive and probes reversed together) |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts were written with these topics in view.
